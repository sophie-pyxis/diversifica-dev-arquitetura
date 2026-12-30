# ideia
## “Scale” lumps together four kinds of growth that need different remedies
When somebody says they “need to scale agile”, they may be talking about four things. **More teams on the same product.** **More products in the same company.** **More levels of decision**, from the team's backlog up to the annual budget. **More places**, with people in different cities and time zones. The stationery chain has a little of the first and a little of the second. A remedy made for the fourth would not help it at all.

Researchers do not use the same ruler either. Torgeir Dingsøyr, Tor Erlend Fægri and Juha Itkonen proposed counting **teams**: one team is small scale; two to nine, large scale; ten or more, very large scale. The border is not decorative. For them, a single coordination meeting still works for up to nine teams and stops working after that, when several become necessary [@dingsoyr2014, p. 3-4]. Kim Dikert, Maria Paasivaara and Casper Lassenius, in the review that the first pass cites, only accepted organisations with at least fifty people or six teams. The median of the cases they found was 300 people [@dikert2016, p. 19].

By the first ruler, the stationery chain, with five teams, is large scale. By the second, with forty people, it would not even enter the study. It is worth remembering that when somebody quotes “the research on agile at scale” to a company the size of yours.

::: definicao Agile at scale, in this lesson
The set of agreements by which **several teams that depend on one another** decide what to do, in what order and how to put the result together, while trying to keep cycles short and decisions close to the people who do the work.

Where teams do not depend on one another, there is no scale to deal with. There are several small teams.
:::

The second sentence of the definition removes a share of the requests from the conversation. Forty people in five independent teams are five one-team problems.

## The problem is older than agile and has a name: dependency
In 1994, Thomas Malone and Kevin Crowston gathered what computing, economics, organisation theory and other fields said about working together. Their synthesis fits on one line: to coordinate is to **manage dependencies between activities** [@malone1994]. The sentence changes the first question of a meeting. Instead of “which method shall we use?”, it forces people to ask “**which dependency are we managing?**”.

And dependencies are not all alike. The most widely used distinction is James Thompson's, from 1967. Nancy Staudenmayer sets it out in an MIT doctoral thesis on large software projects, which is where we read it [@staudenmayer1997, p. 33].

In **pooled** dependency, the parts do not touch. Each one holds up the whole, and all of them lose if one fails. It is the case of the stalls at the fair: they share the field and the till. In **sequential** dependency, what one produces is raw material for the other, in a known order. It is Stock's count reaching Counter. In **reciprocal** dependency, each one alters the other while it works. It is the country dance.

Thompson tied each type to a way of coordinating. For pooled, common rules. For sequential, a plan with dates. For reciprocal, mutual adjustment, with information exchanged during the work [@staudenmayer1997, p. 39].

```svg alt="Three pairs of teams A and B: in the first, joined only from below; in the second, an arrow from A to B; in the third, arrows both ways" legenda="From top to bottom the link tightens and the way of coordinating gets dearer. Colour does not mean quality: each row has the remedy that suits it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="16" y="20" width="50" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><rect x="116" y="20" width="50" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="41" y="48" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="48" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="36" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Pooled</text><text x="184" y="58" font-size="15" text-anchor="start" fill="#e6edf3">share only the till</text><text x="184" y="79" font-size="15" text-anchor="start" fill="#a9b7c6">a common rule</text><rect x="16" y="118" width="50" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><rect x="116" y="118" width="50" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="41" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="134" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Sequential</text><text x="184" y="156" font-size="15" text-anchor="start" fill="#e6edf3">B uses A's work</text><text x="184" y="177" font-size="15" text-anchor="start" fill="#a9b7c6">a dated plan</text><rect x="16" y="216" width="50" height="44" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2.5" /><rect x="116" y="216" width="50" height="44" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2.5" /><text x="41" y="244" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="244" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="232" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">Reciprocal</text><text x="184" y="254" font-size="15" text-anchor="start" fill="#e6edf3">each changes the other</text><text x="184" y="275" font-size="15" text-anchor="start" fill="#a9b7c6">adjusting, talking</text><path d="M41 64V76H141V64" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M66 140H106" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M114 140l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M66 140H112"/></circle><path d="M66 230H106" fill="none" stroke="#f472b6" stroke-width="2.5" /><path d="M114 230l-11 -6v12z" fill="#f472b6"/><path d="M116 247H76" fill="none" stroke="#f472b6" stroke-width="2.5" /><path d="M68 247l11 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 230H112V247H70"/></circle></svg>
```

The practical consequence rarely appears in a sales presentation. A weekly meeting for a **pooled** dependency is waste: a written rule would settle it. A quarterly plan for a **reciprocal** dependency fails for another reason: by the second week, both sides have already changed.

Apply it to the stationery chain's sheet. Training waits for a list from Payroll: a simple sequence, and a fixed day for sending it is enough. Delivery and Stock pick the school orders: a sequence that repeats, and a single list of priorities is enough. The collection times between Delivery and Counter may be reciprocal, because Counter changes the times on account of Delivery, and Delivery changes the route on account of Counter. Only this last case calls for conversation during the work.

Staudenmayer records the criticism. Thompson's scheme is theoretical, with no data behind it in the book, and other authors showed that tasks that never touch may also depend heavily on one another [@staudenmayer1997, p. 34]. Three teams that compete for the same specialist exchange nothing between themselves, and one holds up the other.

## Growth pushes towards rules, and uncertainty pushes towards conversation
In 1976, Andrew Van de Ven and colleagues studied what makes an organisation change its way of coordinating. Dingsøyr and colleagues use their classification, in three modes, to read a large Norwegian public programme [@dingsoyr2018, p. 8-9].

| Mode | How it works | Example at the stationery chain |
|---|---|---|
| Impersonal | Rule, plan, board, script. Hardly any talking required | The single list of priorities |
| Personal | One person talks to another | Yumi rings Payroll |
| Group | A scheduled or improvised meeting | The fortnightly conversation |

Three forces act on this mixture. More **uncertainty** about the task swaps the rule for conversation. More **dependency** between people increases personal contact. More **people** increases the use of rules and hierarchy [@dingsoyr2018, p. 9-10].

Notice the knot this ties for anybody growing in uncertain work. Size asks for rules. Uncertainty asks for conversation. The two forces pull at the same time in opposite directions, and no method undoes that pull. What each one does is choose where to give way.

Knut Rolland and colleagues reached something similar after following a large project for years. They reject three ideas common in the field: that agile and planning exclude each other, that autonomous teams and hierarchy exclude each other, and that scaling is a matter of adding up small teams. Their proposal is that planning and agility **make each other possible** at large scale [@rolland2023].

## Economics asked how far it pays to divide
Why not put one team on each little piece of the product and gain from specialisation? Gary Becker and Kevin Murphy answered in 1992, for the whole economy. Dividing work raises production, because those who concentrate on fewer things learn more about them. The classic explanation said that the limit to that division was the size of the market. They argue that the limit is more often something else: the **cost of coordinating** people who specialise in tasks that complete one another, together with the amount of knowledge available [@becker1992].

The point holds for the stationery chain. Separating Counter, Delivery and Stock brought a gain, since each became good at what it does. The six waits are the other column of the same sum. When it weighs too much, there are two ways out: make coordination cheaper or **go back on part of the division**. The second hardly ever enters the meeting, because joining two teams looks like a step backwards. According to the theory, it may be the right point. We read the article's abstract, and the step to teams belongs to this lesson.

## Two families disagree: manage the dependency or get rid of it
The well-known methods look like variations on a theme. Read with Malone and Crowston's question, they split into two families that really do disagree.

**The first accepts the dependency and manages it well.** SAFe is its best-known representative. It brings 50 to 125 people together in a stable group, which it calls a train, and has everybody plan together, for about two days, what will be done in the next 8 to 12 weeks [@putta2022tese, p. 19]. Among the gains that the [official planning page](https://framework.scaledagile.com/pi-planning) promises is precisely that of identifying dependencies between teams.

**The second treats dependency as a design defect and tries to remove it.** LeSS says it wants Scrum with multiple teams, and not multiple Scrums: one backlog, one person accountable for the product, one sprint, whether there are 3 teams or 33 [@lessprincipios]. Teams are complete, with no isolated specialists, so that each one delivers something whole [@lessframework]. The text that made Spotify famous follows the same direction: reduce as far as possible whatever blocks one team because of another [@kniberg2012, p. 6].

| | Manage | Remove |
|---|---|---|
| Starting question | How do we see and synchronise the links? | Why does this link exist? |
| Bet | A common calendar | Teams that deliver on their own |
| Main cost | The time of many people, for ever | Changing teams, systems and careers, once |
| When it fails | The link vanishes from the board and reappears in the work | Nobody can learn everything the product demands |
| Who feels it first | Those who spend two days in the room | Those who lose their team or their specialism |

Staudenmayer's thesis supports the second family, with a reservation. She studied six projects at Microsoft and Lucent. Those with the best performance treated the pattern of dependencies as something to be **designed**, with decisions at the start to lighten coordination. Those that only reacted to each dependency as it appeared ran late [@staudenmayer1997, p. 3, 202]. The reservation: the freedom to redesign has limits, because old technical and organisational decisions tie tasks to one another [@staudenmayer1997, p. 3]. These are six projects from two companies that were very strong in their markets, in the 1990s.

The stationery chain chose a little of each. The single list manages. The conversation about why Stock was receiving three sets of orders removes.

## At least twenty-two methods, and one was born in Brazil
Ömer Uludağ and colleagues listed 22 scaling methods published from 1997 to 2018 [@uludag2021, p. 127]. Most came out from 2011 onwards, created by authors of agile methods and by consultants who served large companies [@uludag2021, p. 130, 134].

One of them is Brazilian. The **Mega Framework** was created in 2011 at Universo Online, known as UOL, by Rafael Maranzato, Marden Neubert and Paula Herculano. Its authors told the survey that the first version derived from Scrum of Scrums, in which representatives of each team meet, and that the second took in ideas from Spotify [@uludag2021, p. 127, 130]. It is a good antidote to the impression that the only choice is between famous brands: a company looked at its own problem and put together its own answer.

The same study asked the creators of 15 of these methods why they had done it. The most common answers speak of adapting the organisation and of improving collaboration, coordination and synchronisation between teams [@uludag2021, p. 130]. Productivity, which is often the buyer's argument, was mentioned by none of the authors among the benefits [@uludag2021, p. 134]. Keep that detail for when you hear the promise.

## Four neighbours that solve something else
**Portfolio** decides which products to put money into. There may be a well-kept portfolio with no coordinated team, and the other way round.

**Team design** decides who looks after what. It comes before scale, and often makes it unnecessary. It is in [aula:topologies], and the relation between the design of teams and that of the system is in [aula:conway].

**Roles** decide who answers for each choice, the subject of [aula:papeis]. A scaling method adds roles; it does not say whether the old ones were clear.

**Architecture** decides which links exist in the system. A good part of the waiting between teams is a link between systems that somebody created years ago. [aula:arqagil] and [aula:emergente] look after that part.

When the cause of the waiting lives in one of these four, a scaling method organises it without touching it.

# imagine
## The fair is right about rehearsal and hides the owner of the field
**Where it gets things right.** The stall and the dance have opposite needs, and both are right. Nobody would call the pie stall “resistant” for not going to the rehearsal.

**Where it misleads.** At a fair, you can see from a distance who dances together. In a company, a dependency usually shows on the day somebody stops. The cake stall discovers that it shares a socket with the dance's loudspeakers when the lights go out. That is why the sheet of waits comes before the method: it shows who is dancing without knowing it.

**What it hides.** Whoever organises the fair has interests too. A full rehearsal with everybody makes a handsome scene, and displays power. Nobody photographs the stallholders' meeting at six in the morning to share out the socket. If your company always chooses the version that makes a good picture, ask who the fair is for.

# preveja
## We predict by size, and size predicts little
“There are five teams, so we need to scale.” The sentence seems reasonable because size can be seen, and waiting cannot.

In the largest study we found, with 4,013 teams, the size of the organisation hardly helped to predict the effectiveness of the team or the processes that sustain it: where there was a difference, the authors themselves class it as none, in practice [@verwijs2024, p. 15-17]. The **number of dependencies**, on the other hand, carried weight in another study. Elvan Kula and colleagues analysed data from 185 teams at the bank ING. Number of dependencies, project size, delivery history and the team's familiarity helped to explain a good part of schedule deviations [@kula2022]. We read the abstract of that work.

A caution, so as not to swap one mistake for another: the size **of the project** appeared in the second study, and the size **of the company** carried no weight in the first. They are different measures.

## We call slow whoever receives three sets of orders
The room at the stationery chain looked at Stock and saw slowness. Ubiratan showed three lists. The mistake has a familiar shape: we attribute to the person what comes from their situation.

Lisa Crofoot found the same scene on another scale. In her MIT master's thesis, which interviewed people at six organisations, a United States government programme with ten teams had five product owners, each aligned with a client. The teams received work from several of them. The person running the programme said that, in practice, the teams answered to several bosses, whose interests did not always match [@crofoot2020, p. 24, 26]. The programme already used SAFe, with joint planning and a dependency board. The method was installed, and Ubiratan's problem was still there.

The test fits into one question: “**who decides the order of what reaches you?**”. If the answer holds more than one name, the waiting has a cause that more meetings do not reach.

## We expect from the method a gain its users do not report
Abheeshta Putta and colleagues asked 100 people who used SAFe what had improved.

| Benefit | Agree that it improved |
|---|---|
| Collaboration between teams | 71% |
| Management of dependencies | 68% |
| Transparency | 66% |
| Reaching the market faster | 50% |
| Software quality | the least agreement of the eleven |

The four percentages and the position of quality are in [@putta2021, p. 180-181]. The list fits the theory: a method for coordination improves coordination. And it goes against the advertisement, since the SAFe website spoke, at the time, of a 50% gain in quality [@putta2021, p. 180].

Before using the table, look at who answered. More than half, 57%, had a role tied to the process, such as coaching teams in the method. Another 26% were in management. Those who develop software added up to 8% [@putta2021, p. 177-178]. It is like asking the organisers of the fair whether the fair was good.

## “More coordination never does harm” was tested, and it does
Intuition says that, when in doubt, more contact between teams helps. Robert Davison and colleagues put that to the test with 233 groups, each made up of three specialised teams of six people, in an exercise that looked like laboratory and field at once.

Direct contact between members of different teams, spread across everybody, could make the result **worse**. Coordination by liaison people and by the leadership helped, on one condition: only when it centred on the team most critical to the situation [@davison2012].

Thomas de Vries and colleagues add the other half, with 236 groups of 14 people in a simulation. People who know several functions ease the contact between teams, and also get distracted from specialised work. The gain came without the loss when there was coordination between a team in charge of integrating the whole and the specialised teams [@devries2016].

These are exercises, with teams put together for the study, and we read the abstracts. The reading for the stationery chain belongs to this lesson: centre coordination on Stock, with a few liaison people, instead of bringing everybody close to everybody.

# rodar
## How much the remedy has to get right to pay for itself
The first pass's challenge compared costs: 80 working days to plan all together, 1.9 days for the short meeting. The other half of the decision is missing. An expensive remedy may be worth it if it solves nearly everything, and a cheap one may be waste if it changes nothing.

The useful question is: **what share of the waits does this remedy have to remove to break even?** Let $E$ be what the waits cost, in working days, and $C$ what the remedy costs over the same period. It removes a fraction $e$ of the waits. It pays when $e\,E > C$, that is, when

$$ e > \frac{C}{E}. $$

Call that fraction the **break-even effectiveness**. In the stationery chain's quarter, the shop's four waits cost 72 days. If the other two cost the same per wait, 18 days each, the total for all six is 108.

| Remedy | Cost | Waits it reaches | Has to remove |
|---|---|---|---|
| Short meeting, one representative per shop team | 1.9 days | 72 | 2.6% |
| Two days of planning, shop only (24 people) | 48 days | 72 | 67% |
| Two days of planning, all 40 people | 80 days | 108 | 74% |

The table assumes eight people per team. Read the last column as a bet. The short meeting pays for itself if it avoids a tiny part of the problem: about one hour in every forty hours of waiting. Planning with everybody has to remove three quarters of **all** the waits. It may happen. Whoever proposes it ought to say why they believe so.

The sum also shows what is missing from it. Joint planning brings gains that are not avoided waits: getting to know people, hearing the same direction, turning down work that does not fit. If the board values that at 30 days a quarter, the break-even effectiveness falls from 74% to $(80-30)/108 \approx 46\%$. The figure of 30 is a guess, and it is now in plain sight, where somebody can dispute it.

::: limite What this sum does not see
It treats every wait as equal. A wait that delays a town's school supplies is not worth the same as one that puts off a course. It also assumes that people really stood idle. Those who wait usually pick up another task, and the real cost may be smaller, or may appear as half-finished work all over the place. The numbers are invented.
:::

## When it pays to put two groups in the same room
Large meetings get dearer in a misleading way. When more people come in, there are more people listening **and** more subjects to listen to. If each person brings a similar amount of subject matter, the length grows with the size $n$ of the group, and the cost, which is length times people, grows with $n^2$:

$$ C(n) = a\,n^2. $$

The constant $a$ comes from a known case. If 40 people spend 2 days, that is 80 working days, and $a = 80/1600 = 0.05$. With that constant, the shop alone, with 24 people, would spend 28.8 days, and the people system, with 16, would spend 12.8. Together, 41.6: a little over half of the 80. The smaller room costs less twice over, because it holds fewer people and also finishes sooner: 1.2 days for the shop, and not 2.

::: teorema The price of joining
With cost $C(n) = a\,n^2$, joining two groups of $n_1$ and $n_2$ people adds $2a\,n_1 n_2$ to the cost of coordinating each one separately. If the waits **between** the two groups cost $W$ per period and the joint meeting removes a fraction $e$ of them, joining only pays when
$$ e\,W > 2a\,n_1 n_2. $$
:::

::: demonstracao
The cost of the groups together is $a(n_1+n_2)^2 = a n_1^2 + a n_2^2 + 2a n_1 n_2$. The separate cost is $a n_1^2 + a n_2^2$. The difference is $2a n_1 n_2$. The waits inside each group are dealt with in both arrangements, and so do not enter the comparison. What the shared room adds is dealing with the waits between the groups, which is worth $e\,W$. Joining pays when the new gain exceeds the new cost.
:::

```svg alt="Square of side 40 divided into four parts: shop, 24 by 24; people system, 16 by 16; and two dashed rectangles of 24 by 16" legenda="The side is the number of people and the area is the price of the meeting. Joining the groups creates the two red rectangles: that is what the waiting between them has to pay for."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><rect x="20" y="40" width="129.6" height="129.6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><rect x="149.6" y="169.6" width="86.4" height="86.4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="149.6" y="40.0" width="86.4" height="129.6" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="20.0" y="169.6" width="129.6" height="86.4" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="84.80000000000001" y="98.80000000000001" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Shop</text><text x="84.80000000000001" y="121.80000000000001" font-size="15" text-anchor="middle" fill="#e6edf3">24 people</text><text x="192.8" y="208.8" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">People</text><text x="192.8" y="229.8" font-size="15" text-anchor="middle" fill="#e6edf3">16</text><text x="192.8" y="109.80000000000001" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">19.2</text><text x="84.80000000000001" y="217.8" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">19.2</text><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">days of work = area</text><text x="250" y="64" font-size="15" text-anchor="start" fill="#e6edf3">apart</text><text x="250" y="86" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">28.8 + 12.8 = 41.6</text><text x="250" y="122" font-size="15" text-anchor="start" fill="#e6edf3">added by joining</text><text x="250" y="144" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">19.2 + 19.2 = 38.4</text><text x="250" y="180" font-size="15" text-anchor="start" fill="#e6edf3">all together</text><text x="250" y="202" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">80</text></svg>
```

Apply it to the stationery chain. Between the shop and the people system, the price of joining is $2 \times 0.05 \times 24 \times 16 = 38.4$ days. The only wait that crosses the two products, the overtime one, cost 18. Even if the shared room removed it completely, 20.4 days would be missing. It would take three waits of that size, all removed, to pass break-even.

Between Counter and Stock, with eight people each, the price is $2 \times 0.05 \times 8 \times 8 = 6.4$ days, and the two waits between them cost 36. Removing 18% of them already breaks even. **The border of coordination comes from the waits, and not from the organisation chart or the number of teams.**

The first pass's fix used an agreed limit of three waits. This model reaches the same number between the two products, and that is a coincidence of the invented data. What carries over is the form of the question: the limit depends on how many people will be listening to what does not concern them.

::: limite Where the square exaggerates
A well-run meeting does not give each person equal time. SAFe planning, for example, alternates moments with everybody and moments by team, and the cost grows by less than the square. The model serves as a ceiling. If the gain does not even pay a gentler bill, with half the value, the decision becomes much firmer: here, 18 would still lose to 19.2, by a little.
:::

## Next quarter may lie to Helena
Helena set a condition: to see the count again at the end of the quarter. It is an excellent habit, with a trap inside.

Suppose that nothing really changes, and that waits keep arising at the same pace, six a quarter on average, independently of one another. The count for each quarter will vary all the same. A common model for counts of this kind is the Poisson, in which the chance of counting $k$ when the average is $m$ is $e^{-m} m^k / k!$.

```svg alt="Bars showing the chance of each number of waits, from 0 to 12, when the average is 6; the bars from 0 to 3 are yellow" legenda="Each bar is the chance that a quarter ends with that number of waits if the pace stays the same. The yellow ones add up to 15%."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M24 202H388" fill="none" stroke="#64748b" stroke-width="2.5" /><rect x="30.0" y="199.9" width="20" height="2.1" rx="3" fill="#facc15"/><text x="40.0" y="220" font-size="15" text-anchor="middle" fill="#facc15">0</text><rect x="57.5" y="189.2" width="20" height="12.8" rx="3" fill="#facc15"/><text x="67.5" y="220" font-size="15" text-anchor="middle" fill="#facc15">1</text><rect x="85.0" y="163.6" width="20" height="38.4" rx="3" fill="#facc15"/><text x="95.0" y="220" font-size="15" text-anchor="middle" fill="#facc15">2</text><rect x="112.5" y="125.3" width="20" height="76.7" rx="3" fill="#facc15"/><text x="122.5" y="220" font-size="15" text-anchor="middle" fill="#facc15">3</text><rect x="140.0" y="86.9" width="20" height="115.1" rx="3" fill="#6aaeff"/><text x="150.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="167.5" y="63.9" width="20" height="138.1" rx="3" fill="#6aaeff"/><text x="177.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="195.0" y="63.9" width="20" height="138.1" rx="3" fill="#6aaeff"/><text x="205.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="222.5" y="83.6" width="20" height="118.4" rx="3" fill="#6aaeff"/><text x="232.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="250.0" y="113.2" width="20" height="88.8" rx="3" fill="#6aaeff"/><text x="260.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><rect x="277.5" y="142.8" width="20" height="59.2" rx="3" fill="#6aaeff"/><text x="287.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><rect x="305.0" y="166.5" width="20" height="35.5" rx="3" fill="#6aaeff"/><text x="315.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="332.5" y="182.6" width="20" height="19.4" rx="3" fill="#6aaeff"/><text x="342.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">11</text><rect x="360.0" y="192.3" width="20" height="9.7" rx="3" fill="#6aaeff"/><text x="370.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="24" y="30" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">15% chance: 3 or fewer</text><text x="24" y="51" font-size="15" text-anchor="start" fill="#e6edf3">with nothing having changed</text><text x="388" y="242" font-size="15" text-anchor="end" fill="#a9b7c6">waits in the quarter</text><text x="388" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">average: 6</text></svg>
```

The chance that next quarter shows three waits or fewer, **with no improvement at all**, is 15%. A fall by half, celebrated with cake, would happen by chance in about one quarter out of seven.

And the real situation is worse than the model, because the average of six is not known either: it came from a single quarter. When two counts are compared, the question becomes how the total split between the two periods.

| Before | After | Chance of falling this much, or more, by luck |
|---|---|---|
| 6 | 3 | 25% |
| 4 | 1 | 19% |
| 4 | 0 | 6% |
| 6 | 1 | 6% |
| 24 | 12 | 3% |

Not even wiping out the shop's four waits would give strong proof. The same fall by half, with four times as much data, is already far more convincing. The right-hand column assumes an equal pace in both periods and splits the total down the middle, as in tosses of a coin.

There is a second mistake that travels with the first. Nobody measures waits in a quiet quarter. People measure when the pain is high. After a peak, it is normal to come down, with or without a method. Whoever brought the remedy at the peak gets the credit for the descent.

## What to measure, then
Four adjustments make Helena's measure harder to fool, with no need for a statistical test every quarter.

1. **Write down days, and not only occurrences.** “Counter was held up for three days” carries more information than “Counter waited”.
2. **Write down the reason in a few words.** If the single list was the remedy, waits caused by a swapped order should vanish, and the others should not. A remedy that improves precisely what it promised convinces more than a smaller total.
3. **Write the prediction first.** “We expect at most one wait over priorities in the shop. If there are three, the remedy has failed.” Agreed beforehand, the result is hard to reinterpret.
4. **Use those who did not change as a mirror.** Payroll and Training carry on as they were. If waits fall in both places, something from outside touched everybody: a slack quarter, a long holiday, a new recruit.

| Date | Who was held up | By whom | Days × people | Reason | Type |
|---|---|---|---|---|---|
| 12 March | Counter | Stock | 3 × 6 | three “urgent” requests on the same day | sequence, order swapped |
| 19 March | Delivery | Counter | 1 × 4 | collection times changed with no warning | reciprocal |
| 2 April | Training | Payroll | 2 × 2 | list of new starters with no agreed date | sequence, no date |

The last column uses Thompson's types, and it is the one that points to the remedy. The rows are fictional.

Be careful how the sheet is used. On the day the number of waits becomes a team's mark, waits stop being written down. Agree out loud that the sheet describes **links**, and not people.

# linhas
## SAFe, read by what it asks of each person
SAFe comes in versions of several sizes. The smallest, called Essential, turns around the train: a stable group of teams, of 50 to 125 people, that works in periods of 8 to 12 weeks [@putta2022tese, p. 19]. Each period begins with joint planning, usually of two days. The [page on the planning interval](https://framework.scaledagile.com/planning-interval) shows a typical design with four development iterations and one set aside for innovation and planning. The text presents this as a suggestion, and says it prefers shorter periods.

The train brings roles that a Scrum team does not have. The [page on the train](https://framework.scaledagile.com/agile-release-train) names four: whoever looks after the product as a whole, whoever looks after the system's architecture, whoever runs the train, and the people who answer for the business result.

Translate that into concrete requests. Of those who develop, the method asks two days a period in a large room and, before that, tasks detailed enough to estimate. Of the board, it asks that priorities stay put in the middle of the period. Of whoever runs the train, a full-time job. Of everybody, that the team's pace fit the train's.

Much of the material sits behind a login. The three pages cited were read in their open part, on 28 December 2026. What is stated here about the content of the method comes from them and from the thesis by Abheeshta Putta, defended at Aalto University.

Those who have lived through joint planning usually defend it. In the American government programme that Crofoot visited, the 83 people met for two days, and the person running it called that the best change ever made there. Before, each team planned alone, and collisions appeared when the work was put together [@crofoot2020, p. 25]. At Swisscom, the person running the train said two things in the same conversation: that the event is quite expensive and that it helps a lot, because a string only goes on the board when both sides agree [@crofoot2020, p. 46]. That is the most specific benefit we found: the dependency stops being one side's assumption and becomes an agreement between two.

## LeSS, read by what it forbids
LeSS is short because it works by restriction. Up to eight teams, of eight people each. **One** backlog, **one** person accountable for the product, **one** definition of done, **one** sprint, **one** product ready to ship at the end of it. No team with a single specialism [@lessframework].

Each “one” takes away something that somebody has today. A single backlog takes away each team's own list. A single accountable person takes away the power of three. No single-specialism team breaks up the database team, with its management and its careers. The site itself warns that LeSS demands deep organisational change and should not be treated as one more practice [@lessframework].

Planning has two parts. In the first, people from all the teams divide the items with the person accountable for the product. The second happens in each team, in parallel. For everything else, the recommended coordination starts with talking directly. There is a meeting that Scrum does not have: a retrospective of the whole, lasting at most 45 minutes per week of sprint, to improve the system and not one team [@lessframework].

Above eight teams, the name and the structure change. LeSS Huge divides the backlog into requirement areas, each with a person accountable for the area, and keeps a single product and a single sprint [@lesshuge].

## The hard part of LeSS was tried at Ericsson, and did not fit
LeSS bets on the complete team, able to pick up any item from the top of the backlog. One Ericsson organisation tried exactly that, without using the method's name, and Maria Paasivaara and colleagues followed the change with 45 interviews [@paasivaara2018, p. 2561].

The organisation grew from 2 to 15 teams in about two years, spread over five sites [@paasivaara2018, p. 2564, 2567], and started from component teams, with tasks that passed from hand to hand. It swapped them for teams that brought the specialisms together. The goal was for any of them to build any feature. Along the way, people concluded that this would not work: each component demanded deep knowledge, and one of the product owners said that nobody can be asked to learn more than one in two years [@paasivaara2018, p. 2564, 2578].

The way out lay in the middle. A few teams per **business flow**, such as billing or subscriptions, each group with its own piece of the backlog [@paasivaara2018, p. 2567, 2582]. It resembles the areas of LeSS Huge, and it appeared before the organisation was large enough for the method to prescribe them.

The lesson is not that LeSS is wrong. It is that the second family has a cost that only shows when somebody asks **how long it takes a person to learn the other's part**. At the stationery chain, someone from Counter learns to count stock in a week, and a team that does both jobs is possible. In a telephone exchange, it may not be.

## The meeting of representatives fails for a reason that can be fixed
Scrum of Scrums is the oldest practice in the field and the cheapest: one representative per team, a short conversation. Paasivaara and colleagues studied two large projects, with at least twenty teams each, in 58 interviews. The meeting with all the teams went badly in both. The audience was too wide for the subject to interest everybody. People did not know what was worth telling, and many ended up telling nothing [@paasivaara2012].

One of the projects split the meeting by feature, with three to five teams working on the same piece. That worked well, although coordinating the whole project remained difficult [@paasivaara2012]. One of the cases gathered by Dikert and colleagues tells the same story: the meeting served up to five teams and could not bear the global scale [@dikert2016, p. 27].

Crofoot heard the opposite in the organisations she visited: those who used the meeting found it useful [@crofoot2020, p. 52]. The two are compatible, and a detail from Swisscom explains why. At first, said the person running the train, the meeting discussed dependencies endlessly, every week. In time, the rule became another: bring only what you **cannot solve by yourself**; if your dependency is a single person, go and talk to them. The meeting with thirteen teams came to fit into one hour [@crofoot2020, p. 46].

A script that brings these lessons together:

1. **Invite only the teams that are linked to one another.** Use the sheet of waits to draw up the list.
2. **Before coming in, each person answers one question:** “what will my team do in the next two weeks that changes somebody's work here?”.
3. **With no answer, there is no need to come.** An announced absence is information, and not a lack of commitment.
4. **A problem between two people leaves the room with the two of them.**
5. **Three meetings in a row with nothing to discuss:** put an end to it.

## The string board showed one link in every seven
In SAFe planning, dependencies between teams become red strings on a board. Siddharth Bajpai followed one of these events at Swisscom, in November 2019, for his MIT master's thesis. Afterwards, he added the tasks from each team's boards and interviews, and built a matrix with every expected interaction [@bajpai2020, p. 21-22].

The board showed 32 dependencies. The matrix showed nearly **seven times** as many interactions [@bajpai2020, p. 26, 34]. The string records what is large and technical: this delivery cannot finish without that one. What disappears is the small and frequent: a validation, an afternoon of work together, a piece of information that is missing.

That explains a common complaint, that the plan looked splendid on Friday and fell apart on Wednesday. The plan was not wrong. It was **thin**.

The second finding is useful even to those who will never use SAFe. Bajpai compared two ways of predicting which teams would need to talk in an iteration.

| Prediction based on | Of the interactions that occurred, it predicted | Of those it predicted, occurred |
|---|---|---|
| Official design of teams and product | 41.9% | 16.5% |
| Interactions of the previous iteration | 53.7% | 51.3% |

The figures are in [@bajpai2020, p. 29]. The organisation chart guesses a lot and gets little right. **What happened in the last fortnight predicts the next one better than the official design does.** This comes from a single period, in a single programme, and what was measured was the plan, and not what really happened afterwards. Even so, it gives a cheap idea: before bringing everybody together, take last quarter's sheet of waits and invite the pairs that appear in it.

## The best meetings gave way to conversations
The programme that Dingsøyr and colleagues call Omega built a system for a Norwegian public body, from 2008 to 2012. At its peak it had 12 development teams and 175 people, nearly all in the same building, with a final budget of about 140 million euros. It was chosen because those who took part saw it as a success [@dingsoyr2018, p. 11-12].

The study found many more mechanisms than the manuals suggest: a demonstration every three weeks for everybody, meetings of representatives in each subproject, rotation of people between teams, themed lunches, visible boards, written guides, a master plan [@dingsoyr2018, p. 15]. The most interesting part is what happened to them. Several meetings **came to an end**. Those who took part said that the meetings had served to find out who knew what. After that, it was possible to go straight to the person [@dingsoyr2018, p. 20]. The authors consider it likely that the scheduled meetings of the beginning were the condition for the spontaneous conversations of the end [@dingsoyr2018, p. 21].

That changes the test of success for a meeting between teams. **It has worked when it is no longer needed.** A calendar that only grows is a sign that people meet without getting to know one another.

Other long studies confirm that the arrangement has to move. Marthe Berntzen and colleagues spent a year and a half in a growing organisation and saw each change, from a new client to a divided team, call for new mechanisms or adjustments to existing ones [@berntzen2023]. Dingsøyr and another team followed a public programme of ten teams that changed method along the way: they counted 27 mechanisms in the first phase and 14 in the second [@dingsoyr2022]. We read the abstracts of both.

Notice the limit of Omega. The data were collected after the end, from those who stayed, in a case chosen because it had gone well [@dingsoyr2018, p. 11, 22]. And the shared building helped in a way that a dispersed team cannot copy.

## Firefighters grow and shrink on the same day
Another field solved a similar problem under greater pressure. In the 1970s, bodies that fought wildfires in California analysed their large operations. The biggest problem was not a lack of resources. It was coordination: incompatible radios, different words for the same thing, confused lines of authority and mismatched objectives [@ibama2025, p. 8]. The answer was the Incident Command System, used today in Brazil as well. Ibama, the Brazilian environmental agency, publishes the training manual.

Three of its rules speak to this lesson.

**The structure follows the size of the problem, in both directions.** It expands and contracts with the incident, and unnecessary functions stay empty [@ibama2025, p. 18]. No scaling method we read says with the same clarity **when to take down** what it put up.

**Each person answers to one other person only** [@ibama2025, p. 75]. It is the opposite of Stock's three lists.

**Whoever coordinates looks after three to seven, with five as the ideal** [@ibama2025, p. 67]. The number recalls the three to five teams with which the meeting of representatives worked.

The distance matters too. A fire has command from the top down, an objective nobody disputes and a visible end. A product has legitimate dispute about what to do and does not finish. Copying the hierarchy would be a mistake. What carries over is the idea of a **temporary structure**: put it up for the peak, write down the signal that takes it down, and take it down.

## Spotify warned that it was a snapshot
In 2012, Henrik Kniberg and Anders Ivarsson described how some thirty teams at Spotify organised themselves in squads, tribes, chapters and guilds. The text carries a warning on its first page: the account was a picture of that moment, and by the time anybody read it things would already have changed [@kniberg2012, p. 1].

The model travelled all the same, as far as banks and government bodies [@conboy2019, p. 2]. What was rarely copied is the part that matters to this lesson. Spotify regularly asked each team **on whom it depended and whether that held it up**. Then it discussed how to get rid of the dependencies that blocked, above all those that crossed tribes. The result might be a change of priority, of organisation, of architecture or of technique [@kniberg2012, p. 6]. And meetings of representatives were hardly ever held, because most teams did not need them. They came up on demand, in projects that joined several teams for a few months [@kniberg2012, p. 7].

In other words, Inês's sheet of waits is in the original text. The names travelled, and the question stayed behind.

Putta's survey of 204 people gives a sign of what that costs. Willingness to recommend one's own method to a similar organisation averaged 2.6, on a scale of 5, among those using the Spotify model, against 3.95 for SAFe and 4.21 for LeSS [@putta2022tese, p. 56]. Nearly half the answers came from SAFe users, the other groups were smaller, and the sample was made up of volunteers [@putta2022tese, p. 48].

## One person for each delivery that crosses
Three of the six organisations that Crofoot visited used something she did not find in any of the well-known methods: one person who answers for **one delivery that cuts across teams**, from beginning to end. That person follows the dates on both sides, knows the situation and steps in when something gets stuck [@crofoot2020, p. 52].

The difference from a role in a method is the reach. Whoever runs a train looks after everything the train does. This person looks after one thing only, and the role ends when the delivery ends. For a small company, it is a proportionate remedy: the overtime wait, between Payroll and Counter, needs a name for three weeks, and not a calendar for ever.

## Five steps, from the cheapest to the dearest
Crofoot groups what she saw into five functions: reducing dependencies, identifying them early, bringing up those that emerge, tracking them and building shared understanding [@crofoot2020, p. 50]. The staircase below belongs to this lesson. It uses that list, Thompson's types and the break-even sum.

```svg alt="Staircase of five steps, from removing the link to planning with everybody together" legenda="Go up a step only when the one below does not solve it. Red is not forbidden: it costs the most and is the last to try."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="12" y="214" width="376" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="26" y="238" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">1</text><text x="50" y="238" font-size="15" text-anchor="start" fill="#e6edf3">remove the link</text><rect x="26" y="170" width="362" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="40" y="194" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">2</text><text x="64" y="194" font-size="15" text-anchor="start" fill="#e6edf3">agree the rule and the delivery day</text><rect x="40" y="126" width="348" height="36" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="54" y="150" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3</text><text x="78" y="150" font-size="15" text-anchor="start" fill="#e6edf3">give the crossing item an owner</text><rect x="54" y="82" width="334" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="68" y="106" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">4</text><text x="92" y="106" font-size="15" text-anchor="start" fill="#e6edf3">short meeting of representatives</text><rect x="68" y="38" width="320" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="82" y="62" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="106" y="62" font-size="15" text-anchor="start" fill="#e6edf3">plan with everybody together</text><text x="388" y="24" font-size="15" text-anchor="end" fill="#a9b7c6">more people held up</text><text x="12" y="268" font-size="15" text-anchor="start" fill="#a9b7c6">start here</text></svg>
```

| Step | Good for | Who pays | When to go up |
|---|---|---|---|
| 1. Remove the link | A wait that repeats for the same reason | Whoever changes the system or the team, once | If removing it costs more than two years of waiting |
| 2. Rule and delivery day | Pooled dependency or a simple sequence | Hardly anybody | If the rule is broken for good reasons |
| 3. Owner of the crossing item | One delivery, two or three teams | One person, for a time | If there are several at once |
| 4. Meeting of representatives | Three to eight teams that influence one another | An hour per team | If the representatives cannot decide |
| 5. Plan with everybody together | Many reciprocal links and a common deadline | Everybody, days each quarter | There is no step above |

The “two years” in the first row is a working criterion of this lesson, to start the conversation. Replace it with the time your company usually keeps a system.

The conversation often starts at the fifth step, because that is the one that comes with a name, a course and a certificate. The first four rarely have anybody to sell them. That observation belongs to this lesson, and the next part shows data that support it.

# quebre
## What the study of 4,013 teams says, and what it cannot say
Christiaan Verwijs and Daniel Russo compared teams using SAFe, LeSS, Scrum of Scrums, a method of their own, other methods and none. It is the largest comparison we found. The result, in figures, is this: knowing which method the team uses explains **1.2%** of the difference in effectiveness between teams. When the team's experience with agile and the size of the organisation come in, the model explains 38.4% [@verwijs2024, p. 17]. Nearly all of that comes from experience.

```svg alt="Two bars: the scaling method alone explains 1.2% of the difference in effectiveness; with experience and organisation size, the model explains 38.4%" legenda="The full bar would be 100% of the difference in effectiveness between teams. The method takes up a thread of it. Nearly all the rest of the green part comes from self-declared experience."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">how much of the difference each model explains</text><text x="16" y="62" font-size="15" text-anchor="start" fill="#e6edf3">scaling method alone</text><rect x="16" y="72" width="368" height="22" rx="4" fill="#17202c" stroke="#334155"/><rect x="16" y="72" width="4.4" height="22" fill="#fb8b8b"/><text x="30" y="89" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1.2%</text><text x="16" y="128" font-size="15" text-anchor="start" fill="#e6edf3">method, experience and size</text><rect x="16" y="138" width="368" height="22" rx="4" fill="#17202c" stroke="#334155"/><rect x="16" y="138" width="141.3" height="22" rx="4" fill="#34d399"/><text x="168" y="155" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">38.4%</text><text x="384" y="184" font-size="15" text-anchor="end" fill="#a9b7c6">4,013 teams</text></svg>
```

The text is right not to sell more than it has. The differences left over are so small that the authors class them as none, including SAFe's effect on team autonomy, which was negative [@verwijs2024, p. 16]. The opinion of those who receive the work, heard for 529 teams, also hardly changed with the method [@verwijs2024, p. 18-21].

Now read it by its gaps.

**It did not measure coordination.** It measured the team's effectiveness, seen by the team and by those who receive the work. The central promise of a scaling method is to reduce waiting **between** teams, and no question in the questionnaire measures that directly. The study shows that the method does not change life inside the team. On the waiting between them, it still owes us an answer.

**It does not know how many teams each organisation had.** The authors raise the possibility that a more complete method only shows its value when there are many teams, and leave that to further research [@verwijs2024, p. 23].

**One of the groups hardly exists in the second part.** Among the teams assessed by those who receive the work, only seven used LeSS [@verwijs2024, p. 26]. On satisfaction with LeSS, this study supports no conclusion.

**Experience was measured with one question**, answered by the team itself [@verwijs2024, p. 11]. Those who think themselves experienced tend to think themselves effective. Part of the 38% may be that echo.

**It is a snapshot.** It does not say what happens to a team that changes method.

**There is a declared interest.** One of the authors has a stake in a company in the field [@verwijs2024, p. 29]. That does not invalidate the work, whose data are public. It is information to give alongside.

The open version we read also carries three different totals for participants: 15,078, 12,534 and 11,376, depending on the page [@verwijs2024, p. 14, 20, 28]. The number of teams is always the same. We quote the teams.

::: limite So the method does not matter?
That is not what the study shows. It shows that the **choice between them**, on average, does not separate good teams from bad ones. A method may help one company a great deal and hinder another, and the average of the two may be zero. The authors' own advice is to choose by fit with each place's experience, culture and management [@verwijs2024, p. 24]. The sheet of waits is a way of measuring that fit before paying for it.
:::

## Popularity appears as a reason, and under that name
If the methods give similar results, what decides the choice? Putta asked. SAFe stood out from the rest for three reasons: being widely adopted, having plenty of training and support, and being well documented [@putta2022tese, p. 48]. In the case she studied in depth, at a financial organisation, five of the people interviewed could not say why the company had adopted the method. Another three mentioned its popularity among financial institutions [@putta2022tese, p. 58].

Kieran Conboy and Noel Carroll saw the same in 13 transformations followed over 15 years. The choice often came from one or two people who had read a book or gone to a talk, and at times nobody could say any longer where it had come from. One person summed up the regret: the company had imitated Spotify, and it was not a music company [@conboy2019, p. 4].

The theory for this dates from 1996. Eric Abrahamson called **management fashion** the collective, passing belief that a certain technique is at the forefront of progress. It is spread by consultancies, gurus, the business press and business schools. The finest point of the argument is that nobody is fooling naive managers. Those who launch fashions compete to **sense** what managers are already beginning to want and to hand that wish back in good rhetoric, before their competitors do [@abrahamson1996].

That explains Helena without belittling her. She had a real problem and saw an admired company doing something grand. The name of the method gave shape to a wish that already existed. And popularity has a real use: it is quicker to hire people who already know the roles, and there is ready-made material. A bank with more than 12,000 people, studied by researchers in Sweden, chose SAFe partly for that, and partly because it had the best chance of being accepted by decision-makers [@tengstrand2021, p. 6]. These are legitimate reasons. They are not evidence that the method reduces waiting.

The question that separates the two cases: “**if this method had another name and no famous client, would we still choose it for our waits?**”

## A Brazilian bank, seen from the inside
In 2020, Leonardo Feitosa and Wagner Ferreira followed an internet banking project at one of the largest financial institutions in Brazil. There were 98 professionals in four trains, in the institution's own version of SAFe, with more than 250,000 hours in all [@feitosa2021, p. 206, 210].

Deliveries grew: from 46 features in the first quarter to 146 in the third, while the teams went from 20 to 29 [@feitosa2021, p. 206, 210]. The study makes no comparison with a project without SAFe, so the growth proves nothing about the method.

What it documents best is the friction.

**The unexpected that comes from outside.** The greatest difficulty was work demanded by regulators in the middle of the period, with a deadline and a fine. It undid the joint plan. Lead time often went beyond 100 days [@feitosa2021, p. 212, 214]. A quarterly plan in a sector where rules arrive unannounced needs reserved slack, and not more detail.

**The attendance that is not attendance.** The authors recorded those who joined the meeting and stayed “on hold”, on another call at the same time.

```svg alt="Bars for attendance and idleness: daily meeting 77% and 5%; sprint planning 89% and 8%; train planning 92% and 18%" legenda="Compare the yellow bars. The largest meeting had the highest attendance and also the most people connected to another call at the same time."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">one project, one financial institution</text><text x="16" y="52" font-size="15" text-anchor="start" fill="#e6edf3">Daily meeting</text><rect x="16" y="58" width="200.2" height="14" rx="3" fill="#6aaeff"/><text x="224.2" y="71" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">77%</text><rect x="16" y="76" width="13.0" height="14" rx="3" fill="#facc15"/><text x="37.0" y="89" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5%</text><text x="16" y="116" font-size="15" text-anchor="start" fill="#e6edf3">Sprint planning</text><rect x="16" y="122" width="231.4" height="14" rx="3" fill="#6aaeff"/><text x="255.4" y="135" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">89%</text><rect x="16" y="140" width="20.8" height="14" rx="3" fill="#facc15"/><text x="44.8" y="153" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">8%</text><text x="16" y="180" font-size="15" text-anchor="start" fill="#e6edf3">Whole-train planning</text><rect x="16" y="186" width="239.2" height="14" rx="3" fill="#6aaeff"/><text x="263.2" y="199" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">92%</text><rect x="16" y="204" width="46.8" height="14" rx="3" fill="#facc15"/><text x="70.8" y="217" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">18%</text><rect x="16" y="238" width="16" height="12" rx="3" fill="#6aaeff"/><text x="38" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">present</text><rect x="150" y="238" width="16" height="12" rx="3" fill="#facc15"/><text x="172" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">on another call</text></svg>
```

The meeting with the most people present was also the one with the most people there in name only: 18% [@feitosa2021, p. 213]. It was the beginning of the pandemic, with everybody at home. The figure offers a cheap way of finding out whether a large meeting interests those who are in it.

**New name, old job.** Roles changed names. The role equivalent to Scrum Master came to look after several teams, follow indicators and support prioritisation, without the extra load showing in the salary. Rewards remained individual, and the authors tie that to high turnover [@feitosa2021, p. 213-215].

**Contractors left outside.** A third of the people on the project, 33 out of 98, came from consultancies. The training sat in a tool they could not open [@feitosa2021, p. 211, 214]. The organisation put that right later, in part. In Brazil, the law deals with the matter. When the service is carried out on the client's premises, the contractor's employees are entitled to the same conditions on a list of items. One of them is suitable training, provided by the contractor, when the activity requires it [@lei13467, art. 2, which added art. 4-C to Law 6,019]. Leaving a third of the people without training in the method is a coordination problem and may be a contractual problem as well. The reading of your case belongs to somebody qualified to give it.

The authors were consultants on the project itself. They say so clearly [@feitosa2021, p. 204]. The role gave access to what nobody from outside would see, and also too much closeness to the result.

There are more favourable Brazilian accounts. Alexandre Hernandes and Claudio Larieira conclude, at a large insurer, that technology governance combined with SAFe helped the organisation to become more agile. They heard four people in management or running the change itself [@hernandes2025, p. 6-7]. It calls for the same care as Putta's table: those who lead tell one part of the story. Juliano de Morais compared three digital portfolios at a state-controlled energy company. The return followed less the **number** of practices adopted and more the maturity of those that mattered in that case [@morais2026]. Of this one, we read the abstract. Both are single cases. Together with Feitosa and Ferreira, they suggest a better question than “does it work in Brazil?”: in which part of the work, and with which of the practices?

Greice Roman was already warning about this in 2016. In her master's dissertation at the Pontifical Catholic University of Rio Grande do Sul, she compared two teams from two large organisations. One had little agility, the other had more than half of the characteristics she was looking for. Her conclusion is that teams at large scale cannot be generalised [@roman2016, p. 112].

## Total freedom failed too
It would be comfortable to conclude that the best thing is to have no method. The Ericsson organisation tried that way out. To respect the teams, it let each one choose how to work, with no common base. The result: basic words, such as “done”, meant different things, those supporting the teams did not know where to begin, and people themselves asked for a common pace [@paasivaara2018, p. 2574-2576]. One of the study's four lessons is that the lack of a common base and common training may lead to a lack of direction [@paasivaara2018, p. 2589].

The review by Dikert and colleagues records the same tension in its numbers. Among the 42 cases, 11 mentioned **adapting the method carefully** as a success factor, and 6 mentioned **following a single way** [@dikert2016, p. 32]. The authors included accounts by those who had lived through the change, and only six works had a clear research method [@dikert2016, p. 10].

The two fit together, if the question is “common in what?”. A stationery chain needs “done” to have a single meaning and the shop's list to have a single order. It does not need the people teams to run sprints of the same length.

## Does ordering it help or hinder? The same review says both
A decision like Helena's comes from above. Is that good or bad? In 4 of the 42 cases, the order from above created resistance. When there was no clear goal, people thought the method would soon be swapped for another [@dikert2016, p. 20, 23]. In another 4, announcing that the change was **not negotiable** appeared as a success factor [@dikert2016, p. 32].

The contradiction shrinks when we separate what is being ordered. “We are going to stop making Stock choose between three sets of orders” is a decision only the board can take, and taking it firmly protects Ubiratan. “Everybody will hold the daily meeting at nine, standing up” is a decision the team takes better. **Be firm on the problem and the date, and flexible on the practice.** That division belongs to this lesson; the cases allow the reading and do not test it.

## Autonomy goes up in one place and down in another
“SAFe kills autonomy” and “SAFe gives autonomy” appear in the same research. Tomas Gustavsson, Marthe Berntzen and Viktoria Stray followed three organisations that adopted SAFe: a Swedish public body, a Scandinavian bank and a vehicle maker. There were 28 interviews and 17 visits [@gustavsson2022, p. 29].

| Went up | Went down |
|---|---|
| Seeing the whole and understanding why something is done | Choosing which feature to work on |
| Deciding with a longer horizon | Deciding how much to detail before starting |
| Asking for and offering help to other teams | |
| Showing the limit and turning down what does not fit | |

Most people said that the team's autonomy had increased [@gustavsson2022, p. 35-39]. The fourth item in the left-hand column is a surprise: with the plan in everybody's sight, it became more feasible to say no to the board.

The right-hand column carries the voice of those who produce. Features appeared in the backlog without the team knowing where they had come from, and people were tired of meetings to prepare for the meeting [@gustavsson2022, p. 38-39].

And there is a finding that deserves to be read aloud. At the public body, autonomy grew when the method specialists **left**, after a year. Several people thought they had been applying the book without looking at the place [@gustavsson2022, p. 36].

Casper Lassenius and Torgeir Dingsøyr propose that we stop speaking of autonomy as a single thing. They separate 21 types of decision, in three areas, and five levels of who decides, from the individual to the project [@lassenius2025, p. 1, 5]. It is a preliminary proposal, with an immediate use: instead of arguing whether the method “takes autonomy away”, list the decisions and mark who decides today and who will decide afterwards.

## The forecast that became a demand teaches people to forecast less
Start with the numbers, which are invented. A toll road operator has six teams that plan the quarter together: tolls, cameras, breakdown recovery, message signs, app and billing.

| Quarter | Items forecast | Items delivered | “Predictability” |
|---|---|---|---|
| 1 | 52 | 37 | 71% |
| 2 | 38 | 37 | 97% |

Evandro, the vice-president, showed the last column to the board as the great improvement of the year. Look at the two in the middle. The road received 37 things in both quarters. What changed was what people were willing to say out loud.

Between one and the other, there was a meeting. Evandro put up the list of the six teams, from the highest rate to the lowest. The signs team came last, with 4 out of 11. Jurandir, who leads it, explained that seven items depended on roadworks. “Then you shouldn't have promised”, replied Evandro. He did not shout. The sentence was enough, and the following quarter Jurandir forecast four.

Suzana runs the joint planning and saw it all from the front row. She also knew what had vanished. In quarter 1, the signs list included “warn of fog in the hills, depends on the roadworks”. It was a poor forecast and an excellent piece of information: it told the roadworks that somebody was waiting for them. In quarter 2, the item was nowhere to be found. The roadworks finished in August, and the fog went without a warning until November, because nobody else had said they needed one.

**Where the demand came from.** Evandro has a date with the body that oversees the concession, and a delay there becomes a fine. When he asks “can I count on this?”, he wants an answer that can bear a fine. The question is legitimate. The planning gave him a list of 52 wishes, without saying which of them would take weight. The teams wanted to be able to get a forecast wrong without a hearing. And Suzana had an interest she preferred not to look at: her bonus goes up with the predictability rate. The rise from 71% to 97% had paid her as well.

Economics has a name for what Jurandir did, the **ratchet effect**: if showing more today raises tomorrow's requirement, it pays to show less. Charness, Kuhn and Villeval set up the situation in a laboratory. Those doing the work held back output substantially when there was no competition between firms or workers. When there was, the effect nearly disappeared [@charness2011]. The second half is awkward for our explanation, because a ranking is a competition too. But there they were competing **for contracts**, free to go elsewhere. Jurandir competes for the right not to be shamed, and he cannot take the signs to another road. The transfer is this lesson's, and we read the article's abstract.

**The new design.** Suzana took Evandro a sheet with two lists, and not one.

- **Commitments.** At most one per team, with slack, signed by the team and by Evandro. These are the ones he can quote to the regulator. If one of them wobbles, the warning goes out the same day, and the conversation is about what to clear from its path.
- **Forecasts.** Everything else, as a range, with the dependency written beside it. Nobody calculates a rate on them. What gets measured is something else: how many dependencies came to light in time for somebody to act.

There was another reasonable way out, which was to keep the rate and stop showing it by team. It is less work and removes the shame. It leaves the incentive standing, which would go on paying Suzana for everyone to forecast little.

Evandro accepted, and the price fell on him first. The board's table lost its handsome line, and one board member asked why the 97% had gone. The list of commitments had six items, and he was hoping for twenty. Two teams said they felt less pressed and, at first, delivered less. Suzana asked for her bonus to stop depending on the rate before she proposed the change. Had she asked afterwards, the proposal would have looked like a sacrifice. Had she not asked, somebody would have noticed in the end.

::: exercicio Two lists for someone who wants one
Take the last forecast your team gave. Choose **one** item you would sign with a fine attached and write the commitment, with the condition that would bring it down. Choose another that you were only forecasting and write it as a range, with its dependency. Finally, answer in two sentences whoever says: “if you're not going to meet it, why tell me?”.
:::
::: solucao
Commitment: “The signs on the southern stretch show the right speed limit by 20 June. It falls if power at kilometre 40 is not back by 1 June; I will tell you on the 2nd.” Forecast: “Fog warning in the hills: July to September, depends on the roadworks releasing the post.” Answer: “We tell you because the roadworks need to know somebody is waiting for them. If this list is policed like the other one, it shrinks, and you find out about the fog from the newspaper.”

**Marking, from 0 to 5.** The commitment has a date, a condition and a day for the warning (2). The forecast is a range and names whom it depends on (1). The answer says what the forecast is good for to the person receiving it (1). Does not promise that all will go well, nor use uncertainty to dodge the commitment (1).
:::

**One step up.** A principal distrusts predictability that rises without delivery rising alongside it, and asks what has vanished from the list. A director or a vice-president looks at what was bought: with a sorted table and one short sentence, Evandro traded the information of six teams for a number for the board. The fog without a warning began on that screen. The three conversations that got mixed up there, forecasting, wanting and promising, are taken apart in [aula:estimativa].

## The quarter in which everything gets worse
Those who adopt a scaling method learn while they deliver. Dina Koutsikouri and colleagues followed a train at a Swedish manufacturer for a year, with 25 interviews and group conversations, from the point of view of those who work there. People described confusion, anxiety and a long period with less output, although the goal was to speed up. One person who tests software said they wanted to get back to the level of before [@koutsikouri2020, p. 157-159].

The break-even sum has to include that dip. If the shop's three teams yield 10% less for a quarter of 50 working days, that is $24 \times 50 \times 0.10 = 120$ working days, more than all of the quarter's waits, which came to 108. The 10% is invented. The order of magnitude shows that **the cost of learning may exceed the cost of the problem**.

Changing method several times repeats the dip. Conboy and Carroll tell of teams that went through four arrangements in three years. People either get annoyed and resist, or do something quieter: they change the names and go on working as before [@conboy2019, p. 4].

## What lies outside the company stays outside
Sarah Beecham and colleagues put together a list of 63 risks of projects carried out across several countries. Then they checked, in two long studies, which of them SAFe and Disciplined Agile helped to deal with. In one of the companies, 53% of the risks with the corresponding practice did not appear as a problem; in the other, 40% [@beecham2020, p. 36]. The authors warn that this may be coincidence, since a risk may never happen [@beecham2020, p. 40]. Those that persisted were mostly in the **environment**, outside the organisation's direct control, and the authors suspect that no method would reach them [@beecham2020, p. 1, 37].

It is the same wall the Brazilian bank ran into, with rules arriving in the middle of the quarter. A study at another bank, with four interviews, also placed outside regulation among the obstacles peculiar to the sector, beside the fear of shaking the trust of outsiders [@tengstrand2021, p. 8, 11].

For these risks, the remedy is a reserve, and not a meeting. Leave part of the period unassigned, as large as what new rules took over the last four quarters. If nobody measured, start measuring on the same sheet, with “regulator” in the column for who caused the wait.

## Who pays, and who does not appear in the sum
**Those at the far end of the contract.** Contractors with no training, teams in another country, night shifts. In the Ericsson case, the only site that did not go to the workshops on common values was the consultancy's, in Asia [@paasivaara2018, p. 2569, 2578]. The decision about being “one team” was taken without part of it.

**Those who care for somebody.** Two whole days in a room, perhaps in another city, are trivial for some and impossible for others. People who have small children, are under medical treatment or cannot bear eight hours of noise stay away, or go and pay dearly. Offer a way to take part in writing before the meeting, real breaks and a way of joining from a distance that is not second class. These are adjustments that help the whole group.

**Those who lose their post.** A method that promises fewer layers disturbs middle management. In the review by Dikert and colleagues, its role became unclear in 7 of the 42 cases [@dikert2016, p. 21]. And among the benefits that the creators of methods declared to Uludağ, one of them listed **reducing headcount** [@uludag2021, p. 132]. If that is the intention, those who go into the room have a right to know beforehand.

**Those who become more visible.** The same board that makes it possible to turn work down makes it possible to watch people. Transparency upwards, with no transparency downwards, is control. A test: can the teams see the list of decisions waiting for the board, and for how many days?

## When each answer is the right one
None of the three options in the first pass is naive. Each has its own ground.

| If the sheet of waits shows | And besides | Start with |
|---|---|---|
| Few waits, varied reasons | | No method. Solve them one by one |
| Many waits for the same team | It receives orders from several sides | A single list |
| Many waits for the same team | The order is clear and people or knowledge are short | Reinforcement or teaching, and not a method |
| Many reciprocal waits in one product, up to eight teams | People can learn one another's parts | The ideas of LeSS |
| Many reciprocal waits, dozens of people, common deadline | Deep specialisms, regulation, little experience | SAFe's joint planning, without the rest at first |
| Waits concentrated on one system | | Architecture before method |
| Many waits between different products | | Reviewing the design of the teams |

The rows are this lesson's judgement, based on the cases read. The fifth rests on a suggestion by Verwijs and Russo, who consider SAFe perhaps better suited to heavily regulated places with little experience of agile [@verwijs2024, p. 24]. It is their hypothesis, and not a result.

Notice the “without the rest at first”. Conboy and Carroll saw managers measure progress by adherence to the method, because that is what is quickest to count: how many tribes, how many teams in the meeting. And about 80% of the effort and strain went into the last 5% of the adoption [@conboy2019, p. 5]. You may use the fifth step for a quarter and hand it back.

::: debate Coordinate better or depend less?
**In favour of coordinating:** removing dependency is expensive and slow; there is knowledge that cannot be split; SAFe users report improvement precisely in collaboration and dependencies [@putta2021]; planning together creates relationships that later make meetings unnecessary [@dingsoyr2018].

**In favour of depending less:** the cost of coordinating comes back every quarter; the plan sees a small part of the links [@bajpai2020]; the projects with the best performance designed their dependencies at the start [@staudenmayer1997]; too much contact between teams may get in the way [@davison2012].

**Where the quarrel is false:** the two families work on different time scales. Coordinating relieves next quarter. Depending less improves the coming years. The mistake is to use the first for ever and never begin the second, because the meeting works well enough to hide the defect.
:::

# agora
## For Monday: forty minutes and one sheet
You do not need approval to begin. You need a sheet of paper and two weeks.

1. **Five minutes.** Write down the names of the teams and group them by product, from the point of view of the people served.
2. **Ten minutes.** Ask one person from each team for the last three times they were held up by another. Note date, days, reason.
3. **Ten minutes.** Classify each wait: pooled, sequential or reciprocal. When in doubt, ask: “while I wait, does what I do change what the other is doing?”.
4. **Ten minutes.** Circle the team that appears most often as the reason. Ask it, in private, from whom it takes orders.
5. **Five minutes.** Choose **one** step of the staircase and write down the prediction, with a date.

Take the board one sentence with four figures: “we lost so many days, so many of them at this point; the remedy costs so many; it pays for itself if it avoids this share”. If somebody has already arrived with the name of a method, do not fight the name. Ask which of the rows on the sheet it solves.

## Exercises

::: exercicio 1. What kind of dependency is this?
Classify each one and give the cheapest remedy. (a) Three choirs rehearse on different days in the same room, and at times find it locked. (b) The costume team only cuts the cloth after the director settles the colours. (c) The person writing the words and the person composing the tune of the same song work at the same time.
:::

::: solucao
(a) Pooled: the choirs exchange no work, they only share the room. A rule settles it, such as a key in a fixed place and a timetable. A meeting would be excessive. (b) Sequential: an agreed date for the colours, with a warning if it slips. (c) Reciprocal: each change in the words moves the tune. They need to talk during the work, and working close together helps. A plan with dates would give a false sense of control.
:::

::: exercicio 2. Break-even effectiveness
A school transport company has 60 people. The proposed joint planning lasts a day and a half each quarter. In the last quarter there were 5 waits, each holding up 8 people for 3 days. (a) What share of the waits does the planning have to remove? (b) The director says that the event is worth 30 working days in integration, even if it avoids no wait at all. What now? (c) What question would you ask her?
:::

::: solucao
(a) Cost: 60 × 1.5 = 90 days. Waits: 5 × 8 × 3 = 120. It has to remove 90/120 = 75%. (b) (90 − 30)/120 = 50%. (c) “What other form of integration would we buy with 30 working days?” If there is a better one, the event does not deserve that credit. Answer (b) is not wrong. It shows that much of the decision depends on a number nobody has measured.
:::

::: exercicio 3. To join or not
Two groups, of 30 and 10 people, plan separately. An earlier event with 50 people cost 100 working days. In the quarter there were two waits between the groups, of 10 days each. By the square model, does joining pay? And if the shared room only avoided half of the waits, from how many would it pay?
:::

::: solucao
$a = 100/50^2 = 0.04$. The price of joining is $2 \times 0.04 \times 30 \times 10 = 24$ days. The waits cost 20. Even removing all of them, it does not pay. With $e = 0.5$, we need $W > 48$, that is, five waits of 10 days. Before that, one person from each group talking every week costs far less.
:::

::: exercicio 4. The celebration
A team measured 8 waits in one quarter, adopted Scrum of Scrums and measured 4 in the next. The poster says “we cut waits by 50%”. Work out the chance of seeing a fall like that, or a larger one, if nothing had changed, and rewrite the poster.
:::

::: solucao
The total is 12. If the pace is equal, each wait falls into one of the two periods with a chance of 1/2. The chance that the second has 4 or fewer is $(1 + 12 + 66 + 220 + 495)/2^{12} = 794/4096 \approx 19\%$. An honest poster: “We counted 8 waits before and 4 after. It may be improvement and it may be chance. We are going to measure two more quarters and see whether the waits over swapped priorities, which the meeting ought to solve, are the ones that vanished.” It is less handsome and withstands a question.
:::

::: exercicio 5. Never in the middle? A proof
An organisation of $n$ people may divide itself into $g$ equal groups that coordinate internally. The cost of coordinating a group of $m$ people is $a m^2$. The waits are spread **evenly** over all pairs of people, with total cost $W$, and coordinating a group removes a fraction $e$ of the waits inside it. Show that the best choice is always one of the extremes: everybody together or nobody coordinated. What does that teach about scaling methods, which live in the middle?
:::

::: solucao
Each group has $n/g$ people, and coordinating all of them costs $g \cdot a (n/g)^2 = a n^2/g$. With waits spread evenly, the share that falls inside the groups is approximately $1/g$. The total cost is
$$ T(g) = \frac{a n^2}{g} + W - \frac{e W}{g} = W + \frac{a n^2 - e W}{g}. $$
If $eW > a n^2$, the fraction is negative, and $T$ is smallest when $g = 1$: everybody together. If $eW < a n^2$, the fraction is positive, and $T$ falls as $g$ grows: the more divided, the better, until nobody coordinates. There is no best middle ground.

The conclusion looks absurd because the premise is. Waits are **not** spread evenly. The middle ground, that is, trains, areas, tribes, only makes sense when waits concentrate somewhere and the groups are drawn around that concentration. **Copying another company's division copies its concentration of waits.** At the stationery chain, four of the six waits fitted into three teams, and that is why the middle ground won.
:::

## A qualifying question: the co-operative that bought the method
::: exercicio 6. Eleven teams, three products, one rule
A fictional health co-operative has 90 people in 11 teams. **Tests**: 4 teams, 32 people. **Bookings**: 3 teams, 26. **Invoices**: 4 teams, 32. In the last quarter they noted 26 waits, of 10 working days each on average.

- 15 waits inside Tests. An architect claims that 9 of them have the same cause: a database that all four teams alter.
- 6 between Bookings and Tests. 2 inside Invoices. 3 between Invoices and the other two.
- The board has already signed with a consultancy: two days of planning with all 90 people, every quarter. The argument is that “a large bank does it this way”. The contract may be reduced without penalty within the next 30 days.
- 20 of the 90 people are contractors, with no access to the training platform. Twelve of them are in Tests.
- A new regulation demands coordinated changes to all three products within 5 months.
- The Tests coordinator says the waits “have always been like this”. The Bookings coordinator says that the quarter measured was the worst in two years.

Write up to two pages for the board: what to do with the contract, what to coordinate and with whom, what to do about the regulation, how to know in six months whether it worked, and what would make you change your mind.
:::

::: solucao One defensible answer, with comments
**The starting sum.** The waits cost 260 days. Planning with everybody costs 180, and has to remove 69% of them to break even. Possible, and unlikely, since 9 of the 26 have a technical cause that no meeting removes.

**What to coordinate.** By the square model, $a = 180/90^2 \approx 0.022$. Joining Tests and Bookings adds $2a \times 32 \times 26 \approx 37$ days, against 60 days of waits between the two: it pays if it removes 62%. It is a reasonable, tight bet, and a fortnightly meeting of representatives tests the same idea for far less. Bringing Invoices into the room of the other two adds $2a \times 58 \times 32 \approx 82$, against 30: it does not pay in normal times.

**The database.** It is the largest single gain: 90 days a quarter. Ask the architect for the evidence on the nine waits, one by one, and a first separation in six weeks. If she is mistaken, that shows early and costs little.

**The regulation.** It changes the sum for five months. A legal deadline that crosses all three products creates dependencies that are not yet on the sheet. Here one planning event with everybody, **once**, may be worth it, followed by one person who answers for the delivery to the end. When the regulation is met, the arrangement ends. Reading the regulation belongs to somebody qualified to do so.

**The contract.** Reduce it within the 30 days: one event, aimed at the regulation, and support for the meeting between Tests and Bookings. There is no need to say that the board was wrong. The decision was taken before the sheet, and now there is a sheet.

**The 20 people.** Access to the training before the event, or the event does not take place. A plan made with a third of Tests uninformed will be undone by that third, with no ill will at all.

**How to know.** Bookings may be right: if the quarter was the worst in two years, part of the fall will come on its own. So measure by reason. Written prediction: waits over the database fall from 9 to at most 3; those between Bookings and Tests, from 6 to at most 2; those in Invoices do not change. If those in Invoices fall too, the cause lies outside the remedies.

**What would change the answer.** The nine waits turning out not to come from the database. The regulation revealing many reciprocal, permanent links between the three products. Or the representatives coming back every fortnight without the power to decide.

**Another answer that stands up.** Keep the whole contract for two quarters, because of the regulation, with a review date and the same measure. It costs about 180 days more and buys safety on a deadline that cannot be negotiated. It is better if the co-operative has missed a legal deadline before, or if nobody there has experience of running something that crosses products.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Use of the data | Counts teams or cites the large bank | Adds up waits by place | Separates by cause and is wary of the “worst quarter” |
| Remedy | One method for everything, or none | Different remedies by product | Treats the regulation as a temporary case, with a set end |
| Evidence | “Research shows it works” | Says that the choice of method matters little on average | Says too that this study did not measure waits |
| People | Does not mention the contractors | Asks for them to be trained | Shows that without them the Tests plan has a hole from birth |
| Learning | “Evaluate later” | Sets a number | Writes a prediction by reason and uses Invoices as a mirror |

## A research project that fits into a semester
**Question.** Does a remedy aimed at the point of greatest waiting reduce days held up by more than joint planning of equal cost?

**Method.** Twelve groups of three to eight teams, in different organisations. All of them note waits for eight weeks. Then, by drawing lots, half receive the targeted remedy and half the joint planning, for another twelve weeks. If drawing lots is not accepted, start on different dates and compare each group with itself.

**Data.** Days held up per wait, with reason and type, noted by those who were held up. A second person classifies a portion, without knowing which group it is in.

**Analysis.** The difference between the groups, with an interval, and the plan registered beforehand. With twelve groups, only a large effect will show. Say so in the title of the report, and not in a footnote.

**Threats.** Noting waits already changes behaviour. Those who run the joint planning may be more experienced. And the effect of a method may only appear after the learning dip, which twelve weeks may not cover.

# lembrar
## What is firm, what is measured and what is opinion
**It is a sum.** A remedy only pays for itself if it removes a share of the waits greater than the ratio between its cost and theirs. A small count, from a single quarter, hardly ever separates improvement from chance. Both follow from the premises written down, and fall with them.

**It is measured, with limits.** On the average of thousands of teams, the choice of method explains very little of the effectiveness reported [@verwijs2024]. The number of dependencies helps to explain delay, at one bank [@kula2022]. The planning board showed a small part of the interactions, in one programme [@bajpai2020]. Contact spread across teams may get in the way, in exercises [@davison2012].

**It is reported by those who live it.** SAFe improves collaboration and dependencies, according to its users [@putta2021]. Large meetings of representatives lose their interest, and small ones work [@paasivaara2012]. Meetings at the beginning become conversations at the end [@dingsoyr2018].

**It is this lesson's reading.** The two families, the staircase of five steps, the table of when to use each answer and the square model applied to meetings.

## Today's debate: the second generation, and now the agents
In 2016, Dikert and colleagues regretted that nearly everything known came from experience reports [@dikert2016, p. 10]. The picture has improved: there are large surveys, studies over several years and theses. What has not been settled is the heart of the matter. Nobody, in this search, showed by careful comparison that one scaling method **reduces waiting** between teams more than another, or more than none.

The talk, meanwhile, has already moved on. In December 2026, [SAFe's open pages](https://framework.scaledagile.com/pi-planning) advertise a version made for artificial intelligence, and the LeSS page presents itself as the discipline for redesigning the organisation in this era [@lessframework]. We did not find, in this search, an independent study to support either. The theory of management fashion predicts this movement: those who launch methods read managers' new wish and hand it back under the name of the moment [@abrahamson1996].

There is a serious question beneath the advertisement. If an agent writes in an hour what a team did in a week, the work inside the team shrinks, and the waiting **between** teams weighs more in the total. In that world, measuring waits matters more, and not less. It is a prediction of this lesson, still without data.

## Three open questions, and how to investigate each
::: aberto Does the number of teams change the answer?
**Why it is open:** Verwijs and Russo raise the hypothesis that complete methods are worth more with many teams, and could not test it [@verwijs2024, p. 23].

**Method:** repeat the survey asking how many teams share the same product, and measure days of waiting as well as effectiveness.

**Data:** waits noted by those who were held up, over four quarters.

**Threat:** organisations with many teams choose SAFe more often, and the comparison mixes size and method.

**What would change the conclusion:** if above ten teams the complete method clearly reduces waiting, this lesson's staircase needs a higher point of entry for large organisations.
:::

::: aberto How much autonomy is lost, in which decision and for whom?
**Why it is open:** the same adoption raises autonomy in some decisions and lowers it in others [@gustavsson2022], and the list of types of decision is still preliminary [@lassenius2025].

**Method:** apply the list before the adoption, and six and eighteen months later, to people in every role, contractors included.

**Data:** who decides each type of thing, according to each person, and how far the answers disagree.

**Threat:** people may answer what the method says, and not what happens. Ask for an example from the last week for each answer.

**What would change the conclusion:** if the loss is concentrated on those with least power, the positive average of the studies hides a transfer.
:::

::: aberto What happens to those who give up the method?
**Why it is open:** there are accounts of abandonment and of successive changes [@conboy2019, p. 3-4], and we did not find in this search a study devoted to them.

**Method:** interview people from ten organisations that left a scaling method, with documents of the time to correct memory.

**Data:** reason for adopting, reason for leaving, what stayed, what began to hurt again.

**Threat:** those who abandoned it are reluctant to talk, and those who talk have a polished version.

**What would change the conclusion:** if most kept parts and improved, abandonment is a form of adaptation, and the picture of failure is wrong.
:::

## What would make this lesson change its advice
If a well-made comparison shows that joint planning reduces waiting in small organisations, whether waits are concentrated or not, the fifth step stops being the last. If the sheet of waits proves unreliable, with teams that forget or hide, the starting point of everything falls, and another measure will be needed. Until then, the short rule stands with three additions: **count waits in days and by reason, go up the staircase one step at a time, and write down beforehand what you expect to see.**
