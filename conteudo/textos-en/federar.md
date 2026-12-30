# ideia
## "Centralise" hides four choices
At the chain's meeting, Teresa defends the centre and Hugo defends the departments. Both use the same word for things that are decided separately.

| Choice | At the centre | In the departments |
|---|---|---|
| **Where the person sits** | Beside Teresa | Beside Hugo |
| **Who decides** | Teresa sets the shop code | Hugo chooses what the route measures |
| **Where the data lives** | One repository | One system per department |
| **Who pays** | A company budget | The Deliveries budget |

The four rows do not have to fall on the same side. A person can sit in Deliveries and apply a rule written by Teresa. The data can live in one place and have owners in eight departments. Many of the arguments about centralising are about the second row, and many of the solutions proposed change the first or the third.

This lesson is about the second. How to shape the teams is in [aula:topologies], the link between organisation chart and system is in [aula:conway], and the whole data mesh proposal is in [aula:mesh2].

::: definicao To federate, in this lesson
An arrangement in which each department decides its own subjects **by right**, and not as a favour, and in which the shared rules are decided **with the departments** and apply to all of them. It needs both halves. Autonomy with no shared rule gives you islands. A shared rule with no autonomy is a centre with branches.
:::

The definition follows Daniel Elazar's formula for federal countries, self-rule plus shared rule, as presented by the Brazilian political scientist Fernando Abrucio [@abrucio2005, p. 43]. He adds a difference that companies tend to skip. In a unitary state that decentralises, local power comes from the centre, and the centre can take it back. In a federation, the parts have rights of their own, guaranteed by a written pact [@abrucio2005, p. 43].

Apply the test to your organisation. If the board can undo the departments' autonomy with an email, what you have is **delegation**. It may be an excellent arrangement. Calling it a federation creates an expectation that the first budget cut will disprove.

## Five similar words, five different promises
| Word | What changes hands | Who can undo it |
|---|---|---|
| Relocate | The person changes address; the decision stays at the centre | The centre, at any time |
| Delegate | One decision, within a limit | Whoever delegated it |
| Decentralise | A set of decisions, with a budget | The centre, at some political cost |
| Federate | Decisions by right, plus a vote on the shared rules | Only the pact, by the route it lays down |
| Separate | Everything, the rule included | Nobody: you now have two companies |

The ladder is this lesson's own, and the names vary from author to author. It serves for a five-minute conversation. Ask Hugo and Teresa to point, separately, to the rung each of them has in mind. Often both say "federate" and point to rungs on either side of it. Hugo is thinking of separating. Teresa is thinking of relocating.

The option the chain chose, a core team with people in the departments, could be any of the first four rungs. What decides is the last column.

## Monarchy, feudalism and federation were already being compared in 1998
Kristin Weber wrote, in St. Gallen, Switzerland, one of the first doctoral theses on how to organise data governance. She recovers three names that Thomas Davenport and colleagues had given to ways of governing information [@weber2009tese, p. 156-158]. In a **monarchy**, one end decides everything. In **feudalism**, each department reigns over its own data. In **federalism**, a few decisions belong to everyone, and the rest is local.

| Criterion | Monarchy | Feudalism | Federalism |
|---|---|---|---|
| Shared vocabulary | very high | very low | very high |
| Access to data | low | very low | very high |
| Data quality | low | low | medium |
| Efficiency of management | very high | medium | medium |

The marks come from the 1998 comparison that the thesis adapts [@weber2009tese, p. 157]. Read them with two cautions. First, they are the judgement of authors, and not a measurement. Second, the column on the right does not win everywhere: it loses to monarchy on efficiency and only reaches "medium" on quality. Anyone who presents federation as the sum of the other two's advantages has left those two rows out.

## Three theories explain the same tension by different routes
**Knowledge is scattered.** Friedrich Hayek argued, in 1945, that knowledge of the circumstances of time and place does not fit into a centre, and that deciding well means leaving the decision with those who know them [@hayek1945, p. 524]. This is Hugo's argument. Nobody at the centre knows that the street of shop 12 closes on Wednesdays for the market.

**Preferences differ, and decisions leak.** The economics of local government looks at two numbers: how much places differ from each other, and how much one place's decision affects the others. Timothy Besley and Stephen Coate show that the relative merit of the two systems does depend on those two things, and for a less flattering reason than the textbook one: with the bill shared by all, each representative pulls spending towards their own place [@besley2003]. The central rule does not fall from the sky. It is negotiated by people with interests.

**People exaggerate.** Ricardo Alonso, Wouter Dessein and Niko Matouschek built a model in which managers know more about their own division and lean towards it. If the centre decides, they exaggerate their case to drag the decision. The more the centre looks for a compromise, the more it pays to exaggerate, and the worse the information that goes up [@alonso2008, p. 2-4]. The next part shows the result, which goes against intuition.

The three put different questions to Yara. What does only the department know? How far does one department's choice get in the way of the others? And how much does each one gain by distorting what it tells the centre?

## Size and maturity are two out of a longer list of conditions
The aim of this lesson mentions size and maturity. Weber's thesis lists seven external conditions that push the arrangement, taken from studies of IT management [@weber2009tese, p. 50]. The article she published with Boris Otto and Hubert Österle, based on a project with six international companies, brings this idea of contingency to data governance [@weber2009].

| Condition | Pulls to the centre | Pulls to the departments |
|---|---|---|
| Company strategy | Profit | Growth |
| Size | Small | Large |
| Range of products and markets | Similar | Different |
| Structure already in place | Centralised | Decentralised |
| Stance in the market | Defends a position | Explores what is new |
| Processes | The same worldwide | Local |
| Regulation | Strong | Absent |

Maturity appears separately, among the **internal** conditions: people's abilities and motivation, and their readiness to change. Very hierarchical companies find horizontal coordination and decentralised decisions harder [@weber2009tese, p. 51].

The table is useful, and it does not decide. In the same thesis, DB Netz, the company that looks after German railway infrastructure, appears with three conditions pulling to the centre and three others to the regions. The text calls this a *contradiction not yet resolved*, and the result was a mixture that caused tension between the regions and headquarters [@weber2009tese, p. 191]. Most real companies are like that. The chain of shops is too: it is large, has local processes and handles personal data.

## Without trust, autonomy does not last
One condition is missing from the table. Nicholas Bloom, Raffaella Sadun and John Van Reenen measured how far headquarters lets plant managers decide on investment, hiring, production and sales, in almost 4,000 firms in 12 countries. Firms based in **high-trust** regions decentralise much more. To get closer to a cause, they looked inside multinationals: trust between the parent's country and the subsidiary's goes with the subsidiary's autonomy [@bloom2012, p. 1663-1665].

The study is about factories and about trust measured by region, and not about data teams. Even so, it brings a question that no organisation chart answers. When Hugo gets a number wrong for the first time, will the board help him to correct it or take the autonomy back? If it is the second, better not to promise a federation.

# imagine
## The block of flats is right about the pipe and hides the residents' meeting
**Where it is right.** The colour of the living room does not go through the wall. The pipe does. That is the question that separates the subjects: does what I do here reach the neighbour? And the story shows that the neighbour below finds out late, through the ceiling. A different identifier also drips slowly.

**Where it misleads.** In the building, the pipe was put in by a builder, before anyone moved in. In a company, the pipes already exist, each in its own way, and people are living there while the work goes on. Standardising has the cost of breaking into a wall in an occupied flat.

**What it hides.** The story has a building manager and no **residents' meeting**. Who decided that the lift stops at midnight? If it was the manager alone, those who work at night were not heard. A shared rule decided by a few people is a rule of the centre bearing everybody's name. There is a second silence: the flats are not equal. The ground floor does not use the lift and pays for it. With shared data rules, the small department usually puts in the same effort as the large one for a smaller benefit.

# preveja
## We predict that more coordination calls for more centre
It sounds logical. If it is very important that the departments agree, put a person above them. Alonso, Dessein and Matouschek show that the reasoning fails when those who know also have an interest. As agreement becomes more important, managers come to need each other, talk better and exaggerate less **among themselves**. With the centre the opposite happens: each one knows that a compromise is coming and exaggerates to pull it their way. The model's result is that decentralising can win **even when coordination is very important** [@alonso2008, p. 3-4].

The result has a condition. If each manager only thinks of their own division and coordination matters, the centre wins [@alonso2008, p. 26]. The practical question for Yara, then, is about Hugo's bonus. If he is judged by Deliveries alone, his autonomy will cost Sales a great deal. The model appears in detail in [aula:ea]; what matters here is the advice: **before changing the organisation chart, look at what each manager gains when the neighbour gets it right**.

## We predict that a large company decentralises
The table in the previous part says so. Kristina McElheran examined who decided on system purchases in about 6,700 plants belonging to more than 3,000 firms in the United States. For sheer size, she found the opposite: more sales, more people and more plants went with a **more central** decision. What went with autonomy was the **diversity** of operations and the plant's share of the firm's sales [@mcelheran2010, p. 3-4 and 34].

In the study by Bloom and colleagues, on the other hand, larger firms are more decentralised [@bloom2012, p. 1665]. Both may be right. One measures technology purchasing, where buying together brings a discount and avoids systems that do not talk to each other. The other measures investment, hiring, production and sales.

The lesson for the case is to change the variable. "We have 8 departments" says little. "We have 8 departments that do 8 different things" says a lot. Eight identical shops call for a centre. Eight businesses call for something else.

## We predict that the departments want autonomy
Hugo does. The other seven departments may not. Kathrine Vestues and colleagues followed NAV, the Norwegian labour and welfare administration, when it began to hand responsibility for data to its development teams. Someone in the central team predicted what would happen: data is *way down on the list* of people who build systems, who think about whoever uses the screen [@vestues2022, p. 9]. At the German manufacturer called Alpha, studied by Philipp Kernstock and colleagues, filling in the catalogue was work that did not benefit the person doing it [@kernstock2024, p. 9].

A better prediction is an uneven one. One or two departments embrace it, some accept if people come with it, and others receive the responsibility as a punishment. Count how many there are of each kind before you design.

## We predict that the centre is neutral
In conversations about federation, the departments have interests and the centre has principles. That prediction is kind to Teresa, and wrong. The core team also gains and loses: more shared rules call for more core team, and more data in one place gives more importance to whoever looks after the place.

Besley and Coate find something similar in governments. Their central system is not a wise person looking down from above. It is an assembly of representatives, each with a region, sharing the bill between them [@besley2003]. The rule that comes out of it carries the bargain, and not the best answer.

The correction is cheap. When the core team proposes a rule, ask it to answer the same question it puts to the departments: **what do you gain from this, and what do you lose?** Teresa, in the first pass, answered without being asked. She loses control and gains time.

## We predict that the chosen arrangement will stay
Yara's meeting ends with a decision, and everyone predicts that it will hold for years. Today's right arrangement was chosen for 8 departments, five people and the trust that exists now. All three change. The organisation that NAV had suited a few systems that changed slowly, and stopped suiting it within two or three years [@vestues2022, p. 8].

A more useful prediction is to write down, beside the decision, **the fact that would overturn it**. "We discuss this again if the wait of departments with no person of their own goes above 15 days for two months." The first pass already did this in the decision table, with three conditions. What is missing is to give each one a number, an owner and a date in the diary.

## We predict that the identifier is a technical detail
At Alpha, the same customer could have different identities in different departments, and joining the data took a lot of manual work [@kernstock2024, p. 8]. At NAV, the doubt was which key should identify a person: the birth number for everyone, or one key per domain? Several were in use [@vestues2022, p. 10-11].

Two large organisations, two countries, and the same place for the leak. The case of shops 007 and 7 looks silly on paper, and it is the most common problem on the list. It goes unnoticed because no department feels it alone. It only hurts whoever crosses the data.

# rodar
## Yara's list is a sum with two numbers
Yara asked for two columns: what is expensive to do differently, and what only the department knows how to decide. The challenge in the first pass compared two scores. It is possible to go further and find out **when** the centre wins, with a small model.

There are $n$ departments. For any given rule, department $i$ has an ideal value $\theta_i$. It could be, for example, how many days to wait before calling an order late. It chooses $d_i$. Being far from the ideal is a nuisance, with weight $a$. Being far from the others is a nuisance too, because the data is crossed, with weight $c$ for each pair of departments:

$$ L = a\sum_i (d_i-\theta_i)^2 + c\sum_{i<j}(d_i-d_j)^2 $$

Call $S$ the amount by which the departments differ: $S = \sum_i(\theta_i-\bar\theta)^2$, where $\bar\theta$ is the average.

::: teorema When the single rule wins
Between the two extremes, each department at its ideal or all of them at the average, the single rule costs less exactly when $c\,n > a$.
:::
::: demonstracao
With a single rule, $d_i=\bar\theta$. The second term vanishes, and the loss is $aS$. With each department at its ideal, the first term vanishes, and the loss is $c\sum_{i<j}(\theta_i-\theta_j)^2$. That sum still has to be worked out. Add $(\theta_i-\theta_j)^2$ over all ordered pairs: $\sum_i\sum_j(\theta_i^2-2\theta_i\theta_j+\theta_j^2) = 2n\sum\theta_i^2-2(\sum\theta_i)^2 = 2nS$. Each pair was counted twice, so the sum over pairs is $nS$, and the loss is $c\,n\,S$. The single rule wins when $aS < c\,n\,S$, that is, $c\,n > a$.
:::

Two surprises come out of this.

**Size enters through the crossing.** The more departments exchange data, the more the single rule pays. With 3 departments, differing may still be cheap. With 8, the same divergence bothers 28 pairs. The sentence "we have grown, let us decentralise" holds for decisions that nobody crosses, and is reversed for those that everybody crosses.

**The difference between departments drops out of the sum.** $S$ multiplies both sides. Very different departments make the choice more **expensive**, whichever it is. They do not say which one to make. Anyone who argues "we are very different, so each for itself" has forgotten half of the expression.

## The agreed middle never loses, and saves half at most
Between the extremes there is a third way: each department moves towards the average, without reaching it.

::: teorema The gain from an agreed band
The smallest possible loss is $\dfrac{a\,c\,n}{a+c\,n}\,S$. It never exceeds the loss of the better extreme, and it is never less than half of it.
:::
::: demonstracao
Write $e_i=\theta_i-\bar\theta$ and try $d_i=\bar\theta+x\,e_i$, with $x$ between 0 and 1. The loss becomes $a(1-x)^2S + c\,n\,x^2S$. Differentiating and setting to zero, $x = a/(a+c\,n)$. Substituting, we reach $\frac{a\,c\,n}{a+c\,n}S$. This point is a minimum among all choices: $L$ is convex, and at $d_i=\bar\theta+x\,e_i$ the derivative in each $d_i$, $2a(d_i-\theta_i)+2c\sum_j(d_i-d_j) = 2e_i[-a(1-x)+c\,n\,x]$, is zero. Now call $p=a$, $q=c\,n$ and suppose $p\le q$. Since $\frac{q}{p+q}$ lies between $\frac12$ and 1, the loss $p\cdot\frac{q}{p+q}S$ lies between half and the whole of $pS$, which is the loss of the better extreme. The case $q\le p$ is the same.
:::

The result puts a price on the negotiating meeting. Agreeing on a band, "between 2 and 4 days, and each department declares its own", is always at least as good as the extremes, and the gain **has a ceiling**: half the cost of the better one. The largest gain appears when $a = c\,n$, the tie. Far from the tie, the band hardly helps. Spend meetings on the rules that are finely balanced, and decide the clear ones quickly.

::: limite Where this model does not hold
It measures distance, and many rules have no middle. The shop code is 007 or it is 7: there is no average of the two. For identifiers, codes and legal definitions, a small divergence costs almost as much as a large one. There only the extremes exist, and the first theorem decides. The model also assumes that everyone states their own $\theta_i$ sincerely. The previous part showed why they will not.
:::

```svg alt="Bars with three arrangements for the same rule: each department at its ideal, 120; all the same, 40; agreed band, 30" legenda="A shorter bar is better. Here differing costs three times as much as adapting. The single rule already solves almost everything, and the band takes off a little more."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">each its own</text><rect x="14" y="36" width="312" height="24" rx="4" fill="#fb8b8b"/><text x="336" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">120</text><text x="14" y="88" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">one rule</text><rect x="14" y="94" width="104" height="24" rx="4" fill="#6aaeff"/><text x="128" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">40</text><text x="14" y="146" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">agreed band</text><rect x="14" y="152" width="78" height="24" rx="4" fill="#34d399"/><text x="102" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">30</text><text x="14" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">loss of each arrangement</text></svg>
```

## Differing also teaches, if somebody compares
The model treats the difference between departments as pure cost. One benefit is missing. Eight departments that work out the route in eight ways are eight attempts to find a good way.

Suppose the quality of each attempt falls at random between 0 and 1. The centre chooses one way for everyone and gets 0.5 on average. If $n$ departments try on their own and then **all of them adopt the best**, the average of the best is $n/(n+1)$: 0.75 with 3 departments, 0.83 with 5 and 0.89 with 8.

::: demonstracao The best of n draws
The best of $n$ draws falls below $x$ only if all of them do, with probability $x^n$. The average value of a quantity between 0 and 1 is $\int_0^1 (1-x^n)\,dx = 1-\frac{1}{n+1} = \frac{n}{n+1}$.
:::

The economics of government calls this *laboratory federalism*, one of the topics in Wallace Oates's survey of fiscal federalism [@oates1999]. The name misleads, because a laboratory has somebody taking notes. If each department tries and **nobody compares**, the average of the eight stays at 0.5, and the company has paid the cost of differing without taking home the lesson. A core team that only polices standards loses half its usefulness. The other half is bringing the departments together, putting the eight ways side by side and spreading the best.

The sum also teaches when to stop. From the third department to the eighth, the gain is 0.14. From the eighth to the twentieth, 0.06. For learning, three or four different departments already give most of it, and the others can wait for the result.

## Spreading the same five people makes the wait seven times longer
The first pass treated requests as if they arrived one by one, in an exact rhythm. In life, three arrive on Monday and none on Thursday. Queueing theory deals with that, and brings a sum that goes against Hugo.

Compare two arrangements with the same five people, eight requests a month each. In the first, a single queue: whoever is free takes the next one. In the second, five queues, one per person, with a fifth of the requests in each.

```python rodar
from math import factorial


def wait_in_days(arrive, per_person, people):
    load = arrive / per_person
    free = sum(load**k / factorial(k) for k in range(people))
    top = load**people / factorial(people)
    full = top * people / (people - load)
    chance = full / (free + full)
    return 30 * chance / (people * per_person - arrive)


print("requests  one queue  five queues")
for month in (24, 32, 36, 38):
    joint = wait_in_days(month, 8, 5)
    split = wait_in_days(month / 5, 8, 1)
    print(f"{month:>8}  {joint:>7.1f} d  {split:>9.1f} d")

print("six people, 40 requests:", end=" ")
print(f"{wait_in_days(40, 8, 6):.1f} days")
```

With 32 requests a month, the single queue waits about 2 days. The five queues wait 15. The reason can be seen in any bank: with separate queues, one person stands idle while another has six people in front. The cost of spreading out appears **before** any discussion about standards.

The sum also brings a warning about the case. Five people handle 40, and 40 arrive. The first pass said that the queue *stops growing*, and that holds if everything is regular. With irregular arrivals and **no** slack, the wait in this model has no limit: the idle days do not come back, and the full ones pile up. With six people, the wait falls to about 2 days. Yara should ask for six, or agree with the departments that fewer than 40 will arrive. The reasoning is in [aula:little].

## Why the person at the next desk may still win
The separate queue only draws level if the person works faster because they are close. With 32 requests a month, total time, waiting plus work, is the same when they are about **44%** faster. With 36, about 30%. That is a lot. And sometimes it happens.

Hummy Song, Anita Tucker and Karen Murrell found such a case where nobody expected one. In an emergency department, they compared the single queue, with each patient handed to a doctor in turn, with a system in which each doctor had **their own** patients from arrival. Theory says to prefer the single queue. Length of stay was 17% **shorter** when patients belonged to a doctor, 39 minutes less for a case of medium severity. The interviews suggest the reason: feeling responsible, the doctors began to look after the flow, to chase tests, to free beds [@song2015].

It is a hospital, with doctors who control part of their own flow. It does not prove that analysts will do the same. It proves that the queueing sum has a hidden assumption, that people work the same way in both arrangements. Hugo is right **if** closeness changes the work. Teresa is right if it only changes the chair.

::: experimento Measure before you move anyone
Take 20 requests from one department, already resolved. For each one, split the time into three: waiting its turn, understanding the subject, doing the work. If most of it is **waiting**, you are short of people, and moving chairs makes it worse. If it is **understanding**, the person at the next desk may gain the 44%. If it is work, neither helps, and the question is what to automate.
:::

## The shared code gets more expensive with every month of waiting
Teresa wants to standardise now. Hugo asks to wait for the next rebuild of the system. Put both of them into one sum. Changing the code in one system costs $k$ hours, and the chain has $m$ systems, with a new one every two months. While the code is not shared, each month charges $h$ hours of repair and checking.

With invented numbers, $k = 30$, $m = 12$ and $h = 40$:

| When to standardise | Changing the systems | Accumulated repair | Total |
|---|---|---|---|
| Now | 12 × 30 = 360 | 0 | 360 h |
| In 6 months | 15 × 30 = 450 | 6 × 40 = 240 | 690 h |
| In 12 months | 18 × 30 = 540 | 12 × 40 = 480 | 1,020 h |

Each month of waiting costs 55 hours: 40 of repair, and 15 because every two months one more system is born with the old code. The second part is the one Hugo does not see, and it vanishes with a small rule: **a new system is born with the new code**, even if the old ones wait. With that rule, postponing the old ones only costs the repair. That is what Brazil did with its citizen and company numbers, as the next part shows: the new ones first.

Waiting may be right. If the Deliveries system is going to be replaced in three months anyway, reworking the old one throws 30 hours away. The sum shows how much is paid for waiting, and not that waiting is always a mistake.

## With no shared code, each pair of departments needs a translation
When each department has its own code, crossing data requires an equivalence table for each pair. With $n$ departments there are $n(n-1)/2$. With a shared code, each department keeps a single translation, from its own language to the shared one: $n$.

| Departments | Translations by pair | With a shared code |
|---|---|---|
| 3 | 3 | 3 |
| 5 | 10 | 5 |
| 8 | 28 | 8 |
| 12 | 66 | 12 |

```svg alt="On the left, five departments linked two by two with ten lines; on the right, the same five linked by five lines to a shared code in the middle" legenda="Count the lines. Each one is an equivalence table that somebody has to maintain: ten on one side, five on the other."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M172 78L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M146 158L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M146 158L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M62 158L146 158" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L104 28" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L172 78" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L146 158" stroke="#fb8b8b" stroke-width="2.5"/><path d="M36 78L62 158" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="104" cy="28" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="172" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="146" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="62" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="36" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="104" y="204" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">10 tables</text><text x="104" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">pair by pair</text><path d="M296 28L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M364 78L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M338 158L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M254 158L296 100" stroke="#34d399" stroke-width="2.5"/><path d="M228 78L296 100" stroke="#34d399" stroke-width="2.5"/><circle cx="296" cy="100" r="20" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="296" y="106" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">007</text><circle cx="296" cy="28" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="364" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="338" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="254" cy="158" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><circle cx="228" cy="78" r="13" fill="#17202c" stroke="#e6edf3" stroke-width="2.5"/><text x="296" y="204" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">5 tables</text><text x="296" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">shared code</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M296 28V80"/></circle></svg>
```

With 3 departments it is a tie, and that is why nobody cares. With 8, there are 28 tables for someone to maintain, and none of them has an owner. The row for the company with 3 departments explains why the problem arrives with no warning: the arrangement that worked at the beginning did not break, it became expensive.

# linhas
## Each rule answers four questions before it chooses a side
The two scores in the first pass are still good for a short meeting. For the rules that hurt, ask four questions, in this order.

1. **Is anyone outside harmed if each department does it its own way?** Personal data, money, the law. If so, the rule is shared, and the conversation is about how.
2. **Can it be translated later?** A time in different formats converts without loss. "Active customer" with two meanings does not convert, because the missing information was never stored.
3. **How many departments cross this?** A rule that two departments use is a matter for those two, and not for the company.
4. **What does the department know that nobody else knows?** Ask for a concrete example from last month. If none comes, it may be habit, and not knowledge.

| Rule at the chain of shops | Harm? | Translates? | Who crosses it | Where it belongs |
|---|---|---|---|---|
| Shop code | no | badly | all | shared, no exception |
| Who has access to a customer's telephone | yes | does not apply | all | shared, no exception |
| Definition of "delivered order" | no | no | Sales, Deliveries, Finance | agreed among the three |
| Days before calling it late | no | yes, if the dates are kept | two | band, with a declared value |
| Currency and time zone | no | yes | all | shared, because it is cheap |
| Names of internal columns | no | yes | none | department |
| Dashboard tool | no | does not apply | none | department, within the budget |
| Retention period | yes | no | legal team and owners | shared, with written exceptions |
| Stock target | no | does not apply | central purchasing | department, after hearing purchasing |

The third and fourth rows are the ones that "centre versus departments" cannot write. Between shared and local there are two more rungs: **agreed** among those who cross it, and a **band** with a declared value. Much of federalism lives there.

```svg alt="Four rungs from top to bottom: shared, agreed, band and free, with an example of each" legenda="Begin at the bottom rung and go up only for a reason. The higher you are, the more people have to agree before it changes."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="14" width="210" height="50" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="45" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">shared</text><text x="212" y="45" font-size="15" text-anchor="end" fill="#e6edf3">shop code</text><rect x="14" y="76" width="264" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="107" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">agreed</text><text x="266" y="107" font-size="15" text-anchor="end" fill="#e6edf3">"delivered order"</text><rect x="14" y="138" width="318" height="50" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="169" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">band</text><text x="320" y="169" font-size="15" text-anchor="end" fill="#e6edf3">days to call it late</text><rect x="14" y="200" width="372" height="50" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="231" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">free</text><text x="374" y="231" font-size="15" text-anchor="end" fill="#e6edf3">column names</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M8 252V24"/></circle></svg>
```

Begin at the bottom rung and go up only when one of the questions obliges you to. This is what Weber's thesis calls **subsidiarity**: only what matters to everyone goes up, and the departments act independently in the rest [@weber2009tese, p. 158].

## The pact fits on one page, and has rights on both sides
::: exemplo The chain's data pact, filled in
**1. What belongs to each department.** Reports, its own metrics, internal names, the priority of its work. The core team has no veto.

**2. What belongs to everyone.** The shop code; who has access to personal data; retention periods; the board's six metrics.

**3. How a shared rule is born.** Any department proposes. The text says what problem it solves and who pays for adapting. The departments that cross the data have ten working days to answer. The table decides: one person per department and one from the core team. With no agreement, Yara decides in five days and writes down the reason.

**4. How a shared rule dies.** Every rule lasts a year. If it is not renewed, it lapses.

**5. Exceptions.** With a reason, a date and a name. More than three exceptions to the same rule trigger a review of the **rule**.

**6. What the core team owes the departments.** A new shop's code within one working day. An automatic check that warns before anything breaks. Help in adapting what exists.

**7. What the departments owe the core team.** To use the shared code in everything that leaves the department. One person with time set aside, four hours a week.

**8. Those without people.** Departments with no data person stay with the core team, and keep their vote.
:::

Item 6 is what separates a pact from a set of regulations. Item 4 stops the rules from only piling up. Item 8 protects those who tend to vanish from the conversation: at a table of eight, the two departments with data people speak more.

Compare it with a real pact being formed. At NAV, the platform team decided to begin with few rules, so as not to become the big decision-maker, and was looking for a forum where producers and consumers could agree on the next ones [@vestues2022, p. 10-11]. It is item 3 being born in practice. The risk of that choice appears on the same page: the question of the identifying key was still open.

## The shared rule that the machine checks does not depend on Teresa
"I will have to write rules that people understand without me", said Teresa. Zhamak Dehghani takes the sentence to its limit: in her federated design, governance is **computational**, and the global rules are applied automatically by the platform to each data product [@dehghani2020].

Look at the smallest size this can have. The rule for the shop code, "three digits, with leading zeros, and the shop exists", fits into a query that runs before publishing.

```sql rodar
create table shops (shop text primary key);
insert into shops values ('007'), ('012'), ('031');

create table arrived (dept text, shop text, orders integer);
insert into arrived values
  ('Sales', '007', 120),
  ('Sales', '012', 80),
  ('Deliveries', '7', 110),
  ('Deliveries', '012', 79),
  ('Deliveries', '099', 4);

select c.dept, c.shop,
  case
    when not regexp_full_match(c.shop, '[0-9]{3}')
      then 'format: use three digits'
    when l.shop is null
      then 'shop is not on the register'
    else 'ok'
  end as checked
from arrived c left join shops l on l.shop = c.shop
order by c.dept, c.shop;
```

The message matters as much as the block. "Use three digits" teaches what to do. "Error 14" sends the person back to the centre's queue, and the gain is gone.

Not everything becomes a query. Bode and colleagues interviewed fifteen people involved in data mesh implementations. The move to federated governance was the main challenge they named, and automatic enforcement of the rules still had limits, above all in security, regulation and privacy [@bode2024, p. 10]. "Is this purpose compatible?" has no regular expression. Those stay with people, and the subject is in [aula:papeldado].

## An objection to the rule needs a reason that can be tested
Item 3 of the pact gives the departments ten days to answer. If the table requires all of them to approve, one silent department holds up the other seven, and that subject is in [aula:quemdecide]. If the majority decides, the five similar departments always beat the three different ones, which are the ones that suffer most from a bad rule.

One way between the two is to decide by **objection**. The rule goes through unless somebody presents a harm. To count, the objection answers three questions: what stops working, for whom, and what change in the text would solve it.

- "I do not like three digits" does not count.
- "We have 1,200 delivery points, and three digits only go up to 999" counts, and changes the rule.

The second example shows what is lost when the rule is written without those who use it. It also shows why the department needs someone with time to read the text. Silence for lack of people looks like agreement in the minutes.

## A shared code is a long-term promise: the case of Brazil's company number
In 2026, Brazil went through the experience that every chain of shops fears. The number that identifies companies, the CNPJ, began to accept **letters**. The tax authority explained that demand for new numbers was growing and that more combinations were needed. New registrations from July 2026 may have letters in the first twelve positions. The old ones do not change, both formats live side by side, and the length is still 14 [@receita2026, questions 2 to 7].

One centre decided, and the whole country adapted. The tax authority itself warns that there will be a **cost** for companies, which need to read the new format and recalculate the check digits [@receita2026, question 16].

```sql rodar
create table companies (cnpj text);
insert into companies values
  ('00530352000159'),
  ('12ABC34501DE35');

select cnpj,
       try_cast(cnpj as bigint) as stored_as_number,
       length(cnpj) as positions
from companies
order by cnpj;
```

Anyone who stored the CNPJ as a number was already losing the leading zeros in the first case, the same defect as shop 7. In the second, they lose everything. There are three lessons for the shop code. Store identifiers as **text**, even if they only have digits. Do not put meaning inside them: the tax authority made the letters random, with no link to the state or the nature of the company [@receita2026, question 18]. And choose a format that can stand growth, because the second change costs more than the first.

## One number does not join the registers by itself
Brazil's Law 14,534 of 2023 made the CPF, the individual taxpayer number, the *single and sufficient* number for identifying citizens in public service databases. Article 1 requires it on a long list of documents, from the birth certificate to the national health card. Article 9 gave **12 months** to adapt systems and services and **24 months** for the registers to talk to each other through that number [@lei14534, arts. 1 and 9].

The deadlines are the instructive part. The law settles the rule in one sentence. It gives twice the time for **interoperability**, because adopting a number is one job and linking the databases through it is another. We did not check how much of this has been met. For the chain of shops, the advice is to copy the form: one date for using the code in whatever is new, another for correcting whatever is old.

A person without the number must not become a person without a service. Every shared rule of identification has to say what happens to those who do not yet fit into it.

## Two bosses, one table
The option the chain chose puts a data person in Deliveries, with two bosses. The phrase "must be written down" deserves the text.

| Subject | Hugo, from the department | Teresa, from the core team |
|---|---|---|
| What to do this week | decides | is informed |
| How to model the route data | gives an opinion | gives an opinion; the person decides |
| Using the shared code | complies | decides |
| Holidays and working hours | decides | is informed |
| Annual review | writes about the result | writes about the craft |
| Training and career plan | frees the time | decides with the person |
| Disagreement between the two | goes to Yara within five days | goes to Yara within five days |

The last row is the one people forget. Without it, the bosses' quarrel is settled by the person with least power in the room. The rows on the review and the career matter too: away from the core team, this person loses colleagues of the same craft, and a [aula:comunidade] helps.

## Three ways of putting the person in the department
"One person in Deliveries" can be three different contracts, with different effects.

**On loan.** The person belongs to the core team and spends a quarter in Deliveries. They bring the standard, take back the subject and return. Good for a beginning and for a problem that has an end. The risk is leaving when they were beginning to understand.

**Shared.** The person belongs to both, with the table above. Good when half of the work depends on the subject and half on the craft. The risk is having two whole jobs in a single week. Write down the proportion, 60 and 40, and check it in the diary, and not in what people say.

**The department's own.** The person belongs to Deliveries, and the pact is the only tie with the core team. Good when the department already has more than one data person. The risk is technical loneliness: with no colleagues of the same craft, nobody reviews their work, and they leave.

The chain chose the second without saying so. If Deliveries has only one person, the first or the second protects them better. The third calls for at least two.

## Who pays for what belongs to everyone
The shared code benefits eight departments and gives work to one team. With no answer about money, the core team becomes the place where every department wants fewer people.

| Arrangement | Good effect | Bad effect |
|---|---|---|
| Central budget, outside the departments | Nobody hesitates to use what is shared | Departments ask without limit, because they do not see the price |
| Fixed share per department | Predictable | The small one pays like the large one, or the criterion is argued over every year |
| Charge by use | Shows what each request costs | Using the standard starts to cost money, and the department goes back to the spreadsheet |

One combination usually works: a central budget for what is **shared**, with a charge only for what a department **orders** for itself. Charging for the use of the identifier would be putting a toll on the street you want everyone to use. The study of the ways of sharing costs is in [aula:showback].

## Naming the areas does not give the data an owner
In the core team's second week, Teresa publishes the map of the chain's data areas. Nine subjects, each with a colour and an "owner" column. Where she did not know, she put the head of the department that uses the data most. Yara wants to take the sheet to the board on Thursday.

Hugo opens the map and discovers that he is the owner of the **customer's address**. Nobody had asked him. "I use the address. The shop writes it, at the counter. If it comes out wrong, I will be held to something I cannot repair."

Teresa's hurry was well meant: a map without names looks unfinished, and she knew that Yara would be asked about it. Hugo saw new work, with no budget, appear beside his name. He also knew, and said, that somebody had to look after that data, and that for now nobody did.

| what to take on Thursday | for | against |
|---|---|---|
| all nine names, and settle it later | a complete sheet | six people are owners without knowing it, and the first demand ends their trust |
| the map without the owner column | nobody complains | the gap disappears, and with it the reason to close it |
| two columns: *department the map points to* and *person who accepted, with date* | shows what exists and what is missing | six blank spaces in front of the board |

Yara takes the third. The part of the map that matters here:

| subject | person who accepted | department the map points to | link |
|---|---|---|---|
| order delivered | Hugo, 3 June | Deliveries | confirmed |
| customer's address | | Sales, which records it at the counter | supposed |
| shelf price | | Sales | confirmed |
| shop stock | Purchasing, 5 June | Purchasing | confirmed |

**Three out of nine with an accepted name.** The number is ugly and true. And the address row changed department, because the question became *who is able to correct it at the origin?*, and not *who needs it most?*.

### One system serves several departments, and that is not a defect
The till system appears in three subjects: order, price and stock. In the first version, Teresa tried to give the whole system to Sales, so as to have "a single owner". It did not work, because whoever maintains the program does not decide what the price means.

Martin Fadler and Christine Legner studied the subject through four company cases and separated three responsibilities: for the **data**, for the **platform** and for the **data product** made with it [@fadler2021]. We read the abstract. In the chain, those are three conversations about acceptance. The till team answers for the program. Sales answers for what "price" means. And the board's price dashboard has yet another person. The organisation chart changes, the system is replaced, and the subject remains: that is why the map is organised by subject. The system's row goes on another sheet.

The same scene, at the size of four teams, is in [aula:mapa]. There, correcting row by row improves the drawing. Here, it also hands out work, and so a person's "right" is worth less than their "accepted".

### What to say to someone being invited to become an owner
Bode and colleagues heard that taking on data is seen as extra work, without compensation [@bode2024, p. 10]. An honest invitation starts there. Teresa rewrites the message to the Sales manager:

- "What changes in your week: some two hours, to answer what the field means and approve changes."
- "What you gain the power to do: say no to a use, and require the counter screen to ask for the house number."
- "What does not come with it: repairing the system. That belongs to the till team."
- "What I offer: a person from the core team for the first two months."
- "You may refuse. In that case I take to Yara the question of who it should be, with your reason."

The last sentence has to be true. The manager accepted the price and refused the address until the screen changed. The cost of the choice: the address went another month without an owner, with those words written on the map, and the board saw it.

::: exercicio Read someone else's map
A data map for a chain of schools has twelve subjects and twelve owners, all heads of department. It was published eight months ago, and three of those heads have since moved to other posts. Write four questions you would ask before trusting the owner column.
:::
::: solucao
One version: "Which of these twelve people accepted, and when? What has each of them already decided about the data this year? Who is able to correct an error at the origin? Who took over from the three who moved?"

**Marking, from 0 to 5.** Asks about acceptance, with a date (2). Asks for a fact that shows the responsibility in use, such as a decision or a no (1). Separates who uses from who corrects (1). Deals with the change of post (1). Questions about the map's colours, tool or format do not count.
:::

**One step up.** A principal follows a single measure: how many subjects have an accepted name **and** a decision made by that person in the quarter. A director reads six blank spaces as a request for money and time that nobody had made to her yet. Filling in the column in an afternoon would have saved that conversation, and the chain would only have had it at the first error.

## Five conditions before handing a subject to a department
"Maturity" tends to become a mark on a scale. For this decision, five facts will do, and they can be checked in an afternoon. The full diagnosis is in [aula:maturdados].

1. **Someone with a name and time.** Four hours a week in the diary, and not "when there is time".
2. **A real request resolved** by the department, from start to finish, with the core team only watching.
3. **The shared identifier in use** in what the department publishes.
4. **An error already corrected** by the department, with notice to those who used the number.
5. **An agreed exit.** What happens if the person leaves.

If one or two are missing, federate with a date for completing them. If four are missing, the autonomy will exist only on paper, and the core team will work in hiding.

The way back also has to exist, and must not be a punishment. "If the post stays empty for two months, the core team takes on the requests, the department keeps the decisions, and we review it in 90 days."

## From the centre to a federation in five moves
The order matters more than the speed. Each move only begins when the previous one has left a fact that can be checked.

1. **Clean the queue.** Reread the 96 requests with those who made them. Close the ones that no longer matter. The fact: a queue that someone defends item by item.
2. **One identifier.** The shop code, with the automatic check switched on in warning mode, without blocking. The fact: two weeks with no new error.
3. **One volunteer department.** Preferably with a problem it feels, and not the most advanced one, which would teach the others little. The fact: a request resolved from start to finish without the core team.
4. **The pact, written after the first department.** Writing it earlier produces a text about imagined problems. The fact: an exception asked for and answered by the route laid down.
5. **The second department, with the first one helping.** This is where you find out what was a rule and what was that person's way of doing things. The fact: the second takes less time than the first.

If the second takes longer than the first, stop. What worked was a person, and not a design, and the lesson [aula:pessoachave] deals with that.

The automatic block in move 2 only comes after the warning. Switching on the barrier on the first day teaches people to go round it.

## Five signs that the federation is standing up
- **Time to cross.** How many days does a question that needs two departments take? If it falls, the shared rules are working. It is the most revealing measure, and the least measured.
- **Rules that died.** If none lapsed in a year, item 4 of the pact is decoration.
- **Exceptions per rule.** Many for a single rule point to the rule, and not to the departments.
- **The gap between the best department and the worst.** The average hides those left behind.
- **Who proposed the last five rules.** If all of them came from the core team, the table has become an audience.

None of them is "number of federated departments". That one goes up by itself, with a new organisation chart.

## Whoever writes the shared rule also needs a rule
The most political question is still missing. Whose is the table that decides for the whole?

Brazil's Supreme Court faced that question in 2022, when it judged the federal decree on data sharing. Besides the conditions for sharing, studied in [aula:papeldado], the court examined the **Central Data Governance Committee**. It declared unconstitutional the article that set its composition, with effect for the future, and gave the government 60 days to correct it. The committee should have an *independent and plural* profile, with other institutions taking part, and its members should have minimum guarantees against undue influence [@stf2022, decision and headnote, item 9].

Take the question from the case, and not the legal rule, which applies to public bodies. A table made up only of people who want to join the data will decide to join it. At the chain of shops, who speaks for the person whose telephone is in the customer table? And who speaks for the departments with no data person?

# quebre
## England: a national patient record that became local again
In 2002, the government launched the National Programme for IT in the NHS in England, with a forecast of 11.4 billion pounds. Its central piece was a detailed, integrated record for each patient, in systems delivered by a few suppliers hired by the centre, one per region [@nao2011, p. 4].

The National Audit Office followed it. In 2011, the count was this: four suppliers had become two. The number of acute trusts due to receive the system had fallen from 171 to 122. In London, delivery shrank so much that the 1,243 general practices left the programme. The saving from that reduction was 73 million on a contract of 1,021 million, because the original approach **had not worked**, and more had to be paid to tailor the systems to the needs of each trust [@nao2011, p. 6 and 9].

In 2009, the Department announced the change: systems led more locally, building on what each trust already had. The change brought another bill. With more different systems, the risk grew that trusts would not understand each other. The Department began to write standards, and estimated the cost of making the parts talk at no less than 220 million pounds [@nao2011, p. 8].

The case is often told as proof that centralising fails. The same report spoils the moral. The programme's **national** systems, such as the broadband network and the exchange of X-rays, were almost complete and mostly working [@nao2011, p. 4]. The centre was right about the pipe and wrong about the colour of the living room. Cable, network and image exchange are alike in every hospital. The way a ward works is not.

::: limite What the report did not examine
It assessed delivery, contracts and cost. It says that it did not measure the benefits of the systems or gather the views of health staff [@nao2011, p. 7]. Attributing the failure to centralisation is one reading. Poor contracts, technical ambition and suppliers in difficulty are in the text too.
:::

## Norway: the centre that worked stopped working without getting worse
Teresa's story happened on a national scale. At NAV, a knowledge department gathered the data of all the services into a single warehouse. It worked while the systems were few and changed little. When development moved to autonomous teams, changes went from four a year to about 1,300 a **week**, in the words of one person interviewed [@vestues2022, p. 8]. The central warehouse broke with every change nobody announced.

Nobody at the centre did anything wrong. What changed was the surroundings. It is the row with 25 requests in the first pass, with another number.

The federated way out created legitimate fears. The warehouse team asked who would see the whole. Its example is excellent: the unemployment rate does not come from any system. An unemployed person is someone who is *not* studying, *not* on sick leave and *not* temporarily laid off, and that is only known by crossing many domains [@vestues2022, p. 11]. No department owns that number, because it is born **between** them.

```svg alt="Three domains, education, health and payroll, with arrows that meet in a circle in the middle, unemployment, which belongs to none of them" legenda="Read from the outside in. Each department knows a part. The number in the middle only exists when the three meet."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="22" width="112" height="48" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="70" y="52" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">education</text><rect x="274" y="22" width="112" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="330" y="52" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">health</text><rect x="144" y="212" width="112" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="242" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">payroll</text><circle cx="200" cy="130" r="50" fill="#2a2140" stroke="#c084fc" stroke-width="3"/><text x="200" y="126" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">unemploy-</text><text x="200" y="145" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">ment</text><path d="M110 71L158 102" stroke="#94a3b8" stroke-width="2.5"/><path d="M158 102L152.8 92.3L147.0 101.2z" fill="#94a3b8"/><path d="M290 71L242 102" stroke="#94a3b8" stroke-width="2.5"/><path d="M242 102L253.0 101.2L247.2 92.3z" fill="#94a3b8"/><path d="M200 211L200 184" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 184L194.7 193.7L205.3 193.7z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M110 71L158 102"/></circle></svg>
```

Keep the question: which of your company's numbers are born between departments? They need someone in the core team, even in the most convinced federation. The study had 18 interviews and caught the change at its beginning. It does not say how it ended.

## Germany: responsibility that nobody wants and everybody disputes
At Alpha, the manufacturer studied by Kernstock and colleagues in 25 interviews, the central IT team had been overloaded for years. The federation came with an autonomous unit, a manifesto and a platform [@kernstock2024, p. 6, 8 and 10-11].

Two opposite problems appeared at the same time. Some data had nobody to take it on. Other data became a dispute, with more than one department saying it was theirs [@kernstock2024, p. 10]. One person summed it up: some have to take responsibility, others have to give it up, and that is always difficult [@kernstock2024, p. 11].

The sentence has two halves, and plans usually look after the first one only. Teresa loses something too. Someone who has spent ten years being the answer to every question needs a new role with the same respect, or they will defend the old one with technical arguments. The case brings another useful detail: Alpha's team sat under the research and development board area, and not under IT [@kernstock2024, p. 10]. Choosing the address was a decision about power.

The paper is sympathetic to the transformation, and the company was still in the middle of it. Treat the article's "best practices" as an account of a path under way.

## Australia: legitimate autonomy that turns into twelve months of waiting
Federation also fails when it goes well for each part. In Australian health, responsibility is divided between the national and the state governments, and each has its own laws. The 11 custodians heard by Varhol and colleagues describe different consent rules, different processes and complex requests that take up to 12 months. Those who took part supported standardised processes without exception [@varhol2025].

Each state protects its citizens with care. Anyone who needs an answer about all of them, such as a study of a rare disease, waits eight times. It is the toll by pair from the previous part, paid in months.

## Germany again: a central rule with nobody to enforce it
DB Netz shows the most discreet defect. The data stewards were at headquarters. The people who typed in the data were in the regions. The text of the thesis is direct: the stewards **had no authority** over those who typed, and so the central rules were hard to enforce [@weber2009tese, p. 191].

It had a committee, roles and a rule. The link was missing. A federal pact needs one of two things: the authority to demand, or a check that people cannot skip, with help in getting it right. With neither, the shared rule is a piece of advice.

## United States: at General Motors, the bonus did half of the work
Business history has a case older than the computer. Before 1918, the division managers of General Motors received a share of the profit of **their own** division, whatever the result of the company. Each looked after their own, at times against the whole. The article by Alonso and colleagues tells the way out, based on the memoirs of Alfred Sloan, who ran the company. He did not pull the decisions back to the centre. He created committees in which the divisions' engineers exchanged information without losing authority, and a bonus plan tied to **everyone's** result as well. Sloan gave the bonus a part almost as large as that of coordination [@alonso2008, p. 1-2 and 27-28].

The same text brings in the oil company BP in the 1990s. The exploration division was split into almost fifty units with autonomy, and their heads looked only at their own targets. The correction was similar: peer groups, and promotion that depended on helping the other units [@alonso2008, p. 28].

There are two caveats. The source of the first case is the manager himself, telling decades later what he did well. And both companies could pay large bonuses, which a town council cannot. The mechanism travels better than the instrument: if helping the neighbour appears nowhere in Hugo's review, the pact depends on kindness.

## Goiás: the centralisation that paid off, and what is not yet known
It would be unfair to tell only of the centre's failures. Gizelle Andrade de Aguiar, at the University of Brasília, compared the technology purchases of the Brazilian state of Goiás in two periods, before and after centralising them, from 2015 to 2018 and from 2019 to 2022. She found savings and shorter procedures, in a model she describes as **partially** centralised [@aguiar2023, p. 7 and 85].

It fits the theory. A desktop computer is alike in every department of government, and buying together gives strength. The author herself points out the limits: there was no consolidated data on the quality of what was bought, or on how many people worked on each stage [@aguiar2023, p. 88]. And before and after is not an experiment: between one period and the other there was a pandemic, which affected prices and timing. This last caveat is the lesson's own.

## In the crisis, those already decentralised held up better
Philippe Aghion and colleagues asked what happens in bad times. One view says that a crisis calls for central command, to take hard decisions. Another says that, in turbulence, local information is worth more. With data on firms in ten OECD countries and on American plants, they saw that firms that gave more power to local managers **before** the Great Recession performed better than centralised ones in the sectors hit hardest [@aghion2021].

The authors do not conclude that decentralising is always good. They write that it will be a poor choice in many environments. The result is useful against a reflex: cutting the departments' autonomy in the first difficult quarter, when it may be worth more.

## When "federate" means "the problem is yours now"
The ugliest defect is not one of design. The company has a queue of 96 requests and no wish to hire. Someone reads about federation. The departments receive the responsibility, a two-hour course and nobody to do the work. The central queue vanishes from the dashboard and reappears scattered over eight lists that nobody adds up.

Bode and colleagues record both faces of this. Those who take on the data see it as extra work, with no compensation. And there are companies that adopt the idea because it is fashionable, so as *not to miss the boat*, or that call the same old warehouse a *mesh* [@bode2024, p. 10-11].

One question separates federating from dumping: **how much of the centre's budget went along with the responsibility?** If the answer is zero, the right word is a different one.

Notice also who loses in each arrangement. At the centre, the departments with a weak voice lose, and stay at the end of the queue. In a federation, the departments with no people lose, and receive the duty without the means. In a third place, in both cases, are the customers, who have no chair in any design and appear as rows in the table.

::: debate Does the design matter that much?
**Yes.** The studies with thousands of firms find a relation between who decides and the conditions of the firm, and, in the crisis, between who decides and the result [@mcelheran2010; @bloom2012; @aghion2021].

**Less than it seems.** Clay Williams and Elena Karahanna followed two coordination efforts **inside the same** federated structure. What helped to explain the results were two mechanisms of the process itself: building consensus and aligning the units [@williams2013]. The same box on the organisation chart held different processes.

**What the lesson concludes.** The design decides which conversations are possible. It does not guarantee that they happen. Changing the structure without changing the conversation produces the same quarrel in another room.
:::

## How to read the next success story
You will hear a talk about a company that federated its data and multiplied its results. Six questions help to separate what it teaches from what it sells.

1. **Who is telling it?** The person who led the change is seldom the one who lost by it.
2. **When?** The first year shows enthusiasm. The studies read here, of NAV and Alpha, caught the organisations halfway.
3. **How many departments joined, out of how many?** Three out of eight, chosen from the best prepared, do not speak for the other five.
4. **What did the centre go on doing?** Almost always the answer is "a good deal". One person interviewed by Bode and colleagues says that their company's central team took on the twenty most critical datasets [@bode2024, p. 12].
5. **How much did it cost, with the departments' hours?** The core team's budget falls, and the work appears somewhere else.
6. **What improved for people outside the data team?** If the answer is "the architecture", nothing has improved yet.

None of them accuses the speaker. A good speaker answers all six in two minutes, and the answers are worth more than the slides.

## What we did not find
We looked for a study comparing organisations with centralised and federated data, with a measured outcome and some control. We did not find one in this search. The works on federating data that we read are case studies and interviews, recently begun and with people who had bet on the change. The evidence with many firms is about **other** decisions, such as system purchases, investment and hiring. Taking their conclusion over to data is this lesson's inference.

Kristin Weber herself warns that the effects of an organisational change may take years to appear, and that it is hard to prove that they came from it [@weber2009tese, p. 206].

# agora
## Exercises, from the rule to the arrangement
::: exercicio 1. Which rung?
Put each rule on a rung, shared, agreed, band or free: (a) the list of public holidays in each town; (b) what a "new customer" is, used by Sales and Marketing; (c) the database password; (d) the colour of the charts; (e) how many months the sales report compares.
:::
::: solucao
(a) **Shared** in where it lives, **local** in its content: a single table, filled in by whoever is in the town. A rule and its data can have different owners.

(b) **Agreed** between the two. The other six do not need to give an opinion.

(c) **Shared**, for security: someone outside is harmed.

(d) **Free**, with one exception: the choice has to work for people who cannot tell colours apart, and that is shared.

(e) **Free**, until the board compares departments. On that day it becomes a band or shared.
:::

::: exercicio 2. The turning point
For one rule, crossing divergent data costs 1 point per pair, and adapting costs 6 points per unit of distance. (a) From how many departments does the single rule beat each for itself? (b) With 8 departments and $S = 10$, work out the three losses.
:::
::: solucao
(a) The single rule wins when $c\,n > a$, or $n > 6$. With 6 there is a tie. With 7, the single rule wins.

(b) Single rule: $6 \times 10 = 60$. Each for itself: $1 \times 8 \times 10 = 80$. Agreed band: $\frac{6 \times 8}{6+8} \times 10 \approx 34.3$. Close to the tie, the band saves a great deal: 43% on the better extreme. It is worth the meeting.
:::

::: exercicio 3. Redo Hugo's sum
Deliveries makes 5 of the 40 requests a month. Hugo wants a person of his own, who handles 8. (a) How busy is that person? (b) The average wait in a queue with one person is $\frac{\rho}{1-\rho}$ times the time for one request, where $\rho$ is how busy they are. How many days is that? (c) What happens to the other seven departments if the person comes out of the five at the centre?
:::
::: solucao
(a) $5/8 = 62.5\%$.

(b) One request takes $30/8 = 3.75$ days. The wait is $\frac{0.625}{0.375} \times 3.75 = 6.25$ days. For Hugo, who used to wait two months, that is excellent.

(c) That leaves 35 requests for four people, who handle 32. The centre's queue grows again by 3 a month. Hugo is better off because his person has 37.5% slack, and that slack came from the others. If the Deliveries person helps the centre when they are free, the whole gains again. That has to be in the pact.
:::

::: exercicio 4. Translations
A company with 6 departments buys another with 5. Each had its own shared code. (a) How many translations by pair would there be among 11 departments with no code at all? (b) What is the smallest number of new tables for the two companies to talk? (c) What is the risk of that cheap solution?
:::
::: solucao
(a) $11 \times 10/2 = 55$.

(b) One: from the first company's shared code to the second's.

(c) It becomes permanent without anyone deciding so. Every number in the new company comes to depend on one table, which needs an owner, a test and a review date. It is a good bridge and a bad foundation. The choice between keeping both and unifying is in [aula:dualrun].
:::

::: exercicio 5. Prove it
Show that, in the lesson's model, the saving of the agreed band over the better extreme is largest, in proportion, when $a = c\,n$.
:::
::: solucao
Write $p = a$, $q = c\,n$ and $r = q/p$, with $r \ge 1$ without loss of generality. The better extreme costs $pS$. The band costs $\frac{pq}{p+q}S = p\,\frac{r}{1+r}S$. The proportional saving is $1-\frac{r}{1+r} = \frac{1}{1+r}$, which falls as $r$ grows. Its largest value, for $r \ge 1$, is $\frac12$, at $r = 1$, that is, $p = q$. Swapping the parts of $p$ and $q$ covers the other case.
:::

::: exercicio 6. Eight ways or one
Eight departments work out in different ways the date promised to the customer. Keeping the difference costs 60 hours a month in checking. Unifying costs 200 hours, once. The core team proposes three months of comparison before choosing the best way. (a) How much does the comparison cost? (b) What has to happen in those three months for the expense to be worth it? (c) What sign would tell you to unify now?
:::
::: solucao
(a) The difference costs $3 \times 60 = 180$ hours more than unifying on the first day. The 200 for unifying are paid in both cases.

(b) Someone has to **measure the eight ways with the same ruler**, for example the fraction of promised dates that were met, with comparable orders. Without that, it is 180 hours of divergence with no learning. And it has to be agreed beforehand that the choice will follow the number, or the strongest department will win whatever the result.

(c) If customers are already being harmed by contradictory promises, question 1 of the lesson decides: someone outside is being hurt. Unify on an acceptable way and improve it later. Another sign: if two ways account for almost all the orders, compare only those two, in one month.
:::

## A qualifying case: the health cooperative and its nine units
A fictional health cooperative has nine units in three states. The president asks: "do we centralise the data or leave it with the units?". The facts do not agree with one another.

1. The centre has four data people. Three large units have two each. Six units have none.
2. The centre's queue holds 70 requests. Half came from the three units that already have people.
3. Each unit has its own patient number. A person treated at two units appears as two.
4. The largest unit has the best dashboard in the cooperative and refuses to change its number.
5. The regulator has asked for a single report per patient within nine months.
6. Last year, an attempt at a "central standard" was abandoned. The units say that nobody listened to them. The centre says that nobody answered.
7. The directors' bonuses depend only on the result of their own unit.
8. There is money for three hires, and no more.

**Question.** Recommend an arrangement, with what is shared, what is local, where the three people go and what happens in the first 90 days. Defend it before the director of the largest unit.

::: solucao A defensible answer, and where the panel presses
**What the facts say.** Fact 5 decides the identifier: shared, no exception, with a date. Fact 7 is the most dangerous. In the model by Alonso and colleagues, with directors who only think of their own unit and a strong need to agree, the centre tends to win [@alonso2008]. Federating everything without touching the bonus would be repeating fact 6. Fact 2 is a surprise: those who already have people are the ones who ask most. Perhaps what is missing is a standard, and not hands. Before hiring, read those 35 requests.

**The arrangement.** A core team that is strong in a few things: the patient number, access to health data, retention periods and the regulator's report. The three large units gain written autonomy in the rest. The six small ones stay with the core team, with a vote at the table. A federation that is **unequal on purpose**, with a date for review.

**The three people.** One in the core team, for the identifier. Two dedicated to the six small units, in rotation, sitting at the centre. Giving one to each large unit would reward those who already have. Another defensible answer puts one in the largest unit, to gain an ally. The cost is political, with the other six.

**The director of the largest unit.** She does not have to change the number on the inside. She has to publish with the shared number, with an equivalence table maintained by the core team. Offer to make her dashboard the model for the others. Ask in return for her presence at the table.

**The 90 days.** Month 1: read the requests, listen to the nine units about the previous attempt and publish what was heard. Month 2: the shared number in one large unit and one small one. Month 3: the automatic check and the first meeting of the table, with one rule to decide. In parallel, the president proposes that 20% of the bonus should depend on the single report.

**What sinks an answer.** Saying "hybrid model" without saying what goes where. Ignoring the bonus. Promising the report without the identifier. Blaming one side for fact 6. Forgetting that joining health registers can join **the wrong people**: two patients merged into one is worse than one split into two, and somebody has to check the doubtful cases.

**Another defensible position.** Centralise for nine months, because of the deadline, with a clause for giving it back. It is honest if the date for giving back carries a consequence. The panel will ask what prevents an extension.

**Marking criteria.** Used the deadline to decide the identifier (2 points). Saw the effect of the bonus (2). Treated unequal units unequally, with a reason (2). Read the queue before allocating people (1). Answered the director with an exchange, and not with an order (2). Spoke of the risk of joining the wrong people (1).
:::

## A research project that fits into one semester
**Question.** Are the data rules that an organisation has centralised the ones that most departments cross?

**Method.** List 40 rules in force. For each one, count how many departments use data that depends on it, from the query log, and note who decides it. Two people classify separately whether the rule translates or not. Compare the proportion of central rules among those crossed a lot and those crossed little, with a confidence interval.

**Prediction.** This lesson's model says that the rules crossed a lot should be shared. A rival theory says that the centre keeps whatever was always its own.

**Threats.** The number of departments that cross may be an **effect** of centralising: shared data comes to be used by more people. Use the log from before the rule, where there is one. Forty rules from one company do not speak for others.

**What would change the lesson.** If crossing does not separate the rules, the organisation's history weighs more than the economics of the model.

# lembrar
## What is firm and what is a choice
**Firm within the assumptions.** The single rule wins when the cost of differing, multiplied by the number of departments that cross, exceeds the cost of adapting. The agreed band never loses to the extremes and saves half at most. Separate queues wait longer, if people work in the same way.

**Measured, on other subjects.** Trust and diversity of operations go with local autonomy, and interdependence goes with centralisation [@bloom2012; @mcelheran2010]. These are studies of investment, hiring and system purchases.

**Reported in data cases.** Centres that become a bottleneck when the surroundings speed up, departments that do not want the new work, and numbers that are born between departments [@vestues2022; @kernstock2024; @bode2024].

**The lesson's choice.** The four rungs and the one-page pact.

## Three debates that continue
**Does the core team vanish with time?** Bode and colleagues suggest creating a unit that cuts across the domains and imagine that it may become obsolete once the platform applies the rules by itself [@bode2024, p. 12]. There is reason to doubt it. Every year brings a new rule that nobody has automated, and numbers such as the unemployment rate go on being born between departments. The honest discussion is about the **size** of the core team, and not about its end.

**Is inequality between departments a defect or a design?** Giving autonomy to three departments and not to six looks unfair. Giving all of them the same duty, with different means, is unfair too. Brazilian politics knows the problem well: Abrucio proposes looking at **coordination** between governments, instead of counting points for the centre or for the parts [@abrucio2005, p. 41-42].

**One centre or many?** Elinor Ostrom devoted her Nobel lecture in economics to forms of government with **many** centres of decision. In her work on metropolitan police forces in the United States, the mixture of large and small units took advantage of economies of scale in some services and avoided the losses in others [@ostrom2009, p. 408-411]. The suggestion for data is to decide by **service**, and not by company: store at scale, interpret close by.

## Open questions
::: aberto Does federating improve the data?
**Question.** Do quality and response time change after a department takes on its data? **Method.** Departments joining on different dates, preferably drawn by lot, with measurements before and after in all of them. **Data.** Errors found by the automatic check, time from request to answer, use outside the department. **Threat.** The best-prepared departments join first, and the difference comes from them.
:::
::: aberto How much is closeness worth?
**Question.** Does the person at the next desk manage the extra 44% of speed that the queue demands? **Method.** Rotation: the same person, one quarter in the core team and another in the department. **Data.** Time spent understanding the subject, per request. **Threat.** They learn in the first period and carry the gain over to the second. Alternate the order.
:::
::: aberto Who speaks at the table
**Question.** At a table with one vote per department, do the small ones change any decision? **Method.** Read a year of minutes and compare the initial proposal, the objections and the final text. **Data.** Objections by size of department and what became of each. **Threat.** Minutes record what someone thought was important to record.
:::

## For Monday morning
1. List the numbers the board looked at last month. Mark the ones that are born **between** departments. They need an owner in the core team.
2. Choose a rule that irritates people. Ask the four questions. Put it on the lowest rung that the answers allow.
3. Count how many departments cross your most important identifier. Look for someone storing it as a number.
4. Take 20 requests and separate waiting, understanding and work, before moving anyone.
5. Ask each manager what they gain if the neighbour gets it right. If the answer is "nothing", begin there.
6. Write the pact on one page. If it only has duties for the departments, it is a set of regulations: add what the core team owes.
7. Set the date on which each shared rule lapses.

**When not to use it.** With two or three departments and no queue, stay at the centre and put your energy into the identifier. With one data person in the whole company, the discussion is about hiring.

**What would make this lesson change its mind.** A study that compared departments joining by lot and showed that the shared identifier makes no difference, or that trust between managers does not matter. The first would bring down the model. The second would bring down the advice to look at the bonus before the organisation chart.
