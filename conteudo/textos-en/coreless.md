# ideia
## "Without a core" describes the assembly, and not the responsibility
The name misleads anyone who hears it quickly. A bank without a core still needs a place that says how much money each person has. What the word proposes is something else: that this place, and those around it, can come from different suppliers and be replaced one at a time.

::: definicao Coreless, in this lesson
A design in which functions once gathered in a central system sit in separate pieces, joined by shared service definitions, with the intention of replacing one piece without replacing the others. "Without a core" means without **one product** at the centre. The obligations of the centre still exist.
:::

The official BIAN page tells how the idea evolved through four concepts, and it is worth reading what each one promises [@biancoreless].

| Concept | What it proposed | Verb used on the page |
|---|---|---|
| 1.0 | Small services for payments, offers and consumer loans, with pieces ready to swap | Develop a pilot |
| 2.0 | Choose the best supplier in each area and translate each one's messages to a common model | Focus, aim |
| 3.0 | Fetch, with consent, data the customer holds at another bank | Build on the previous one |
| 4.0 | Predict who may leave the bank and suggest offers | Demonstrate |

These are demonstrations. The page, read on 30 December 2026, does not show a bank that has replaced its central system in this way, nor cost, time or failure rate. That does not prove there is none. It says that the source of the idea does not offer the proof, and that the proof has to come from somewhere else.

## Between replacing everything and touching nothing there are three paths
The Federal Reserve Bank of Kansas City arranged the options of a bank with an old central system in three [@kcfev2024, p. 4-5].

| Path | What is done | What the study stresses |
|---|---|---|
| Full replacement | A new system in place of the old one | The riskiest and most expensive; usually the last resort |
| Replacement by components | One part at a time | Less risky, if the parts can be separated |
| Wrapping or augmenting | A new core alongside, linked to the old one | Less risky still; two systems to maintain over time |

Coreless is an ambitious version of the second, with a shared vocabulary and several suppliers. The study itself puts the condition in the same sentence: component replacement is a reasonable strategy **if** the institution can separate the components it already has, and separating may be hard after decades of layers piled up [@kcfev2024, p. 5].

A dissertation from the Technical University of Vienna reached the same point by another road. In 2019, Alexander Gruber designed an eight-step process to modernise central systems, module by module, using BIAN as the target architecture. He showed it to two experts. Both found the process feasible in general. One of them remarked that having the old system well divided into modules is a **precondition** [@gruber2019, p. 132]. Two experts are little evidence. Their warning, though, turns the sales pitch upside down: the replaceable piece is not what the project delivers at the end. It is what has to exist for the project to begin.

## The promise has a theory, and the theory has two halves
Melissa Schilling proposed that systems move towards more or towards less separation according to the forces in each case [@schilling2000]. Variety of suppliers and of needs pulls towards separating. Gains that only appear when the parts are made for each other pull towards joining. Nobody walks in one direction for ever.

Sendil Ethiraj and Daniel Levinthal took the question to a simulation. Dividing too much and dividing too little are two mistakes, and **they are not symmetrical**. With less division than the real structure calls for, the system improves slowly. With more division, each part improves its own figures, spoils those of the others, and the whole swings back and forth without progress [@ethiraj2004]. It is a computer model, and not a bank. It gives a name to a familiar scene: four teams that meet their targets and a customer who sees no improvement.

The second half comes from a study of aircraft engines. Stefano Brusoni, Andrea Prencipe and Keith Pavitt asked why manufacturers know more than they make. The answer: because the pieces evolve at different speeds and interact in ways nobody foresaw. Whoever coordinates suppliers needs to **know** what they bought, even without producing it [@brusoni2001]. Bring the sentence to the bank. Buying four pieces lets you stop building four things. It does not let you stop understanding them.

## Those who write the standard also sell
BIAN is an association of banks and suppliers. The coreless page presents the initiative with a panel of four institutions: two large banks, a technology consultancy and a maker of central systems [@biancoreless].

That does not make the material false. A standard without the suppliers at the table would not be implemented by anyone. It makes predictable what it stresses and what it leaves aside. A supplier that wants to get into a bank dominated by another gains when the piece becomes the unit of purchase. The one already inside loses. The large bank gains bargaining power. The small bank, which was not on the panel, receives the brochure.

For a principal, the consequence is practical. When someone presents coreless to the directors, say in one sentence who sponsors the idea and what they gain. Include yourself: if your team grows with the project, the room has a right to know. Neutrality, here, is putting the interests on the same sheet as the numbers, starting with your own.

## What stays with the neighbours
The detailed sum of running old and new together, with the rule for when to stop, belongs to [aula:dualrun]. Replacing everything at once is in [aula:bigbang], and removing it little by little, in [aula:strangler]. The old system from the inside, with the people who know it, is in [aula:mainframe]. Being tied to one supplier is in [aula:lockin], and the plan to leave, in [aula:saida]. What BIAN does not solve is in [aula:bianlimite]. Here there is one question: **when is it worth assembling the centre of the bank from pieces made by different houses, and what becomes yours on the day you assemble it?**

# imagine
## The bridge gets the bill right and is wrong about who holds the middle
The analogy is right about two things. Both bridges cost money at the same time. And the saving only comes at the end, when the old one is taken down.

It misleads on a third. On the bridge, every finished lane already carries cars by itself. A piece of a bank almost never works alone: the limits piece needs the accounts piece, and both need the one that records the customer. A more faithful picture would be a bridge in which every span comes from a different builder, with its own screws.

And it hides who stands in the middle. When a span creaks, each builder shows the report on theirs, and all the reports are right. The creaking is in the joint. Someone has to own the joint. On a bridge by a single builder, that someone came included in the price, and that is why nobody noticed them.

# preveja
## "If it is in pieces, the failure stays in the piece"
It is the most expensive guess in this lesson, because it has already been made by a large bank in Japan.

In July 2019, Mizuho finished the move to a new central system, MINORI [@mizuho2021, p. 3]. In 2021, from February to September, it had eight failures that affected customers. The Japanese financial authority investigated and recorded that the leadership trusted too much in one property of the system: that of limiting the impact to one part, even when something failed [@fsa2021]. With that trust, it went from construction to operation without defining what was needed to keep the system stable, moved people elsewhere and cut maintenance spending [@fsa2021].

The case is told in full further on. For now, keep the shape of the mistake. Separation into pieces is a **hypothesis about how failure spreads**, and not a property you buy. Hypotheses are tested: bring one piece down on purpose, in a rehearsal environment, and see what else falls.

## "With four suppliers, I depend on none of them"
The market in which the pieces are bought matters. In the United States, the same Federal Reserve Bank described three suppliers that, together, served more than 70% of the banks surveyed in 2022 and nearly half of the credit unions in 2020 [@kcmar2024, p. 1]. A new supplier that promised competition was bought by one of the three [@kcmar2024, p. 2]. Different pieces can end up with the same owner after you sign.

And dependence changes shape. With one supplier, you depend on them. With four, you depend on each one **and** on the four continuing to fit together. In terms of chance: if each piece is up 99.9% of the time, with no relation between them, a journey that needs all four is up $0.999^4 \approx 99.6\%$. That is about 35 hours of failure a year, against 9 for a single piece. The sum assumes independent failures, and real ones tend to come together.

What do the contracts say about this? Among American banks surveyed in 2020, more than half named as the most problematic clauses the **fees for connecting a third party's system** and the fees for upgrades [@kcmar2024, p. 4]. Notice: the first is exactly the price of composition, charged by the party that loses from it.

## "All the dashboards are green, so it is working"
Four suppliers, four contracts, four dashboards. Each one measures what it promised.

::: teorema Everyone complies, and the operation fails
There exist two services and two time contracts such that each service meets its contract on 100% of requests and, even so, some of the customers receive a wrong answer.
:::

::: demonstracao
Take the accounts piece, with a contract to answer within 4 seconds. Take the limits piece, which calls the accounts one, with a contract to answer the channel within 2.5 seconds. To meet its own, the limits piece waits 2 seconds and, with no answer, says "try again". Consider a request in which the accounts piece takes 3 seconds and posts the amount. It complied: $3 \le 4$. The limits piece answered in 2 seconds and complied: $2 \le 2.5$. The customer was told "try again" about an amount already posted.
:::

The program counts one hundred requests.

```python rodar
# seconds taken by the accounts piece, over 100 requests
accounts = [1.0] * 97 + [3.0] * 3

accounts_ok = sum(t <= 4 for t in accounts)
limits_answer = [min(t, 2.0) for t in accounts]
limits_ok = sum(t <= 2.5 for t in limits_answer)

gave_up = [t > 2.0 for t in accounts]
posted = [True for _ in accounts]
customers = sum(g and done for g, done in zip(gave_up, posted))

print("accounts met its contract in", accounts_ok, "of 100")
print("limits met its contract in", limits_ok, "of 100")
print("said 'try again' with the amount already posted:", customers)
```

Three customers in a hundred, and two perfect reports. The defect belongs to neither contract. It belongs to the difference between their time limits, which nobody wrote down. In a system from a single supplier, that difference existed too, and it was the supplier's problem. Whoever composes inherits the problem along with the freedom.

# rodar
## The whole curve fits on one line
The first pass showed three hypotheses for the cost of the old system. They can all be written at once.

Let $A$ be the monthly cost of the old system, $n$ the number of pieces, $c$ the monthly cost of each new piece and $\varphi$ the **fixed part** of the old one, the part that does not fall when a chunk leaves. With $k$ new pieces, and $k < n$:
$$ C(k) = A\left[\varphi + (1-\varphi)\left(1-\frac{k}{n}\right)\right] + kc $$
At the end, with all of them, $C(n) = nc$.

::: teorema When the bill rises from the first piece
For $1 \le k < n$, the cost with $k$ pieces is higher than today's if, and only if,
$$ c > \frac{A(1-\varphi)}{n} $$
The condition does not depend on $k$.
:::

::: demonstracao
Rearrange: $C(k) = A - (1-\varphi)A\frac{k}{n} + kc = A + k\left(c - \frac{A(1-\varphi)}{n}\right)$. Since $k > 0$, the sign of $C(k) - A$ is that of the bracket.
:::

The right-hand side is what the old system **stops charging** when a piece leaves. The rule is short enough to say in a meeting: each stage pays for itself only when the discount on the old one is bigger than the invoice for the new one. And if that does not happen in the first stage, it will not happen in the second or the third. The cost goes in a straight line in the wrong direction until the last day.

```python rodar
old, piece, n = 100, 20, 4


def cost(k, fixed):
    if k == n:
        return n * piece
    left = fixed + (1 - fixed) * (1 - k / n)
    return old * left + k * piece


print("fixed part | monthly cost with 0, 1, 2, 3 and 4 pieces")
for fixed in (0.0, 0.2, 0.5, 1.0):
    row = [cost(k, fixed) for k in range(5)]
    middle = 6 * sum(row[1:4])
    print(f"{fixed:5.0%} |", row, "| 18 months:", middle)
```

At Banco Alameda, with a piece at 20, the cut-off is at $\varphi = 20\%$. If more than a fifth of the old one is fixed, the bill rises from the start. That is why Amara's question to the supplier is worth more than Bento's drawing. The fixed part is in the contract, and not in the architecture.

```svg alt="Four lines of monthly cost for zero to three pieces. With nothing fixed, the line falls from 100 to 85; with 20 per cent fixed it stays flat at 100; with half fixed it rises to 122.5; with everything fixed it rises to 160. All drop to 80 at the fourth piece" legenda="Each line is a different fixed part of the old system. All of them reach the same 80. What changes is the path. Invented values, in thousands a month."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M50 24V250H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="224.5" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><path d="M50 219.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="183.5" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M50 178.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="142.5" font-size="15" text-anchor="end" fill="#a9b7c6">120</text><path d="M50 137.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="101.5" font-size="15" text-anchor="end" fill="#a9b7c6">140</text><path d="M50 96.5H300" stroke="#2a3646" stroke-width="1"/><text x="44" y="60.5" font-size="15" text-anchor="end" fill="#a9b7c6">160</text><path d="M50 55.5H300" stroke="#2a3646" stroke-width="1"/><text x="50" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="112" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="174" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="236" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="298" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="174" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">new pieces live</text><path d="M50 178.5L112 137.5L174 96.5L236 55.5" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M236 55.5L298 219.5" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="160" y="87.5" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">100%</text><path d="M50 178.5L112 163.125L174 147.75L236 132.375" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M236 132.375L298 219.5" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="138.75" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">50%</text><path d="M50 178.5L112 178.5L174 178.5L236 178.5" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M236 178.5L298 219.5" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="169.5" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">20%</text><path d="M50 178.5L112 188.75L174 199L236 209.25" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M236 209.25L298 219.5" stroke="#34d399" stroke-width="2" stroke-dasharray="5 5"/><text x="174" y="219" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">0%</text><circle cx="298" cy="219.5" r="6" fill="#e6edf3"/><text x="310" y="224.5" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">80</text><text x="392" y="40" font-size="15" text-anchor="end" fill="#a9b7c6">fixed part</text><text x="392" y="58" font-size="15" text-anchor="end" fill="#a9b7c6">of the old</text></svg>
```

## Stopping halfway has a cost that does not end
Programmes stop. A change of direction, a squeeze on money, a supplier sold. What happens to those who stop at stage $k$ and stay there?

With the fixed part at 100%, they pay $A + kc$ a month, for ever. With three pieces, that is 160 instead of 100. It is not one step short in the right direction. In cost, it is worse than never having started.

This calls for honesty at the beginning. If the reason for the project is **to save money**, every stage in between is a loss, and only the end justifies it. If the reason is another, such as launching products in weeks and not in months, each stage can pay for itself with that gain. Write $v_k$ for the monthly value that stage $k$ brings beyond the cost. Stopping at $k$ is acceptable when
$$ v_1 + v_2 + \dots + v_k \ge k\left(c - \frac{A(1-\varphi)}{n}\right) $$

Apply it to Banco Alameda: the offers piece has to bring in at least 20 thousand a month in products launched earlier. Will anyone in the commercial area sign for that number? If nobody will, the project is about saving money, and the directors need to know that it cannot stop halfway.

**A one-sentence test:** "if we stop after this stage, will it still have been worth it?". A sequence in which every stage answers yes can survive a change of directors. One in which only the last answers yes depends on political luck for two years.

## The freedom to replace is worth what you use of it
The strongest argument for composition is that a bad piece can be replaced. It is an option, in the financial sense: the right to do something later, with no obligation. Options have a price, and the price of this one is the joint.

Do the sum with invented numbers. The joint costs 28 thousand a month, 336 thousand a year. Suppose that, without composition, replacing a bad function costs 3 million, because it touches everything, and that with it the cost is 800 thousand. The freedom saves 2.2 million **at each replacement**. It pays for itself if there is one replacement every $2{,}200/336 \approx 6.5$ years.

Does your bank replace a central function every six and a half years? Some do. Many have spent twenty years with the same system, and not only because it held them: 61% of the American banks surveyed in 2022 had been with their supplier for more than ten years, and a good part of them meant to renew [@kcmar2024, p. 5]. The study points out that contract and switching cost explain part of that loyalty.

The sum leaves three questions for the room. Which piece would we replace first, and why? When did we last replace something of that size? And has the price of 800 thousand been tested, or is it what the brochure says? An option that nobody will exercise is a monthly expense with a pretty name.

There is also the value of being able to threaten. A supplier who knows that you can leave charges less. It is real and hard to measure. Do not put it in the spreadsheet; write it next to the spreadsheet.

## Does the five-month queue really belong to the core?
Banco Alameda refused to stay as it is because every new product waits five months. Before spending on pieces, open up the queue.

Olívia asked for the story of the last product launched, week by week. The result, invented for the lesson:

| What happened | Weeks | Does a new piece change it? |
|---|---|---|
| Waiting for the monthly meeting that approves products | 4 | No |
| Legal and risk opinion | 5 | No |
| Programming in the old system | 6 | Yes, falls to 2 |
| Waiting for the old system's quarterly change window | 5 | Yes, disappears |
| Training customer service | 2 | No |

That is 22 weeks, the five months. The new piece removes 9 and leaves **13**. Bento had promised seven weeks. To get near that, changes are missing that are not about technology: approving products every fortnight, and the legal opinion starting along with the design, and not after it. Both are cheap, depend on people with power over other people's diaries, and can start on Monday.

This table is often the most useful meeting of the project. It does not sink the piece, which still cuts nine weeks. It shows that the gain announced belongs to three areas, and that two of them did not yet know they had promised it.

## The price of a pause is twice what it looks like
In the decision of the first pass, stopping for six months to measure cost 120 thousand more than staying on the old one. Compare now with the real alternative, which is **going straight on**.

Both strategies go through the same months at 140 and at 160. The pause adds six months at 120. And it pushes the start of the 80s back by six months. Over the same horizon, the difference is $6 \times 120 - 6 \times 80 = 240$ thousand.

When is it worth it? When the pause can find early a defect that would cost more later. With invented numbers: finding the defect with three pieces live costs 900 thousand in rework; finding it with one, 200 thousand.

```python rodar
price_of_pause = 6 * 120 - 6 * 80
found_late, found_early = 900, 200

for chance in (0.1, 0.2, 0.35, 0.5):
    avoided = chance * (found_late - found_early)
    balance = avoided - price_of_pause
    print(
        f"chance {chance:.0%}: avoids {avoided:.0f}, costs {price_of_pause}, balance {balance:+.0f}"
    )
```

The break-even is at $240/700 \approx 34\%$. If you think there is less than a one-in-three chance that the first piece hides a serious defect, going straight on is cheaper on average.

Two corrections to the sum. The pause only finds the defect if someone is **looking for it**, with a test able to find it. A pause in which everyone waits costs the 240 and avoids nothing. And the average hides the size of the worst case: a bank that cannot stand losing 900 thousand in a year may pay 240 so as not to run the risk, even with a 20% chance. It is insurance, and insurance does not have to be profitable on average.

## And what if both stay, on purpose?
The third path in the Kansas City study rarely appears in the brochure: leave the old system where it is and put a small new core alongside, for the new products [@kcfev2024, p. 5]. It looks like a lack of courage. Do the sum before you judge.

At Banco Alameda, with the old system entirely fixed, wrapping costs 20 more a month, for ever. Composing costs 720 more in the crossing and afterwards, counting the 28 for the joint, 8 more a month. Over $H$ months counted from the start, with 18 of crossing, the two are equal when
$$ 20H = 720 + 8(H-18) \;\Rightarrow\; H = 48 $$

For **four years**, wrapping is cheaper. And it delivers a good part of what Banco Alameda wanted, because the new product is born in the new core and does not wait for the old one's window.

What the sum does not show weighs on both sides. In favour of composing: the old system keeps ageing, and those who know it keep retiring. The study warns that maintaining several cores costs money over time [@kcfev2024, p. 5], and the Turkish bank with 305 databases shows where that can end up. In favour of wrapping: nothing that works is touched, and giving up costs little.

The choice changes with the answer to one question: **do the old customers need the new products?** If they do not, two cores can last for years in peace. If they do, the same customer will live in both, and all the pains of line 4 appear: two balances, two customer records, a transit account. Write down, too, the date on which the decision comes back to the table. Provisional with no date is the polite name for permanent.

## Three Turkish banks, three ways of crossing
A sum in a notebook is one thing. H. Emre Hayretci, in a dissertation at Boğaziçi University, followed from the inside the migration of three large retail banks in Turkey between 2014 and 2020. There were 19 individual meetings and more than 260 hours of workshops [@hayretci2021, p. 17].

| | Bank A | Bank B | Bank C |
|---|---|---|---|
| Starting point | Mainframe and open systems living together for a long time | A single core on open systems | Mainframe, well divided inside |
| Core databases | 305 | 3 | 9 |
| Who planned | A central team | Each area | Areas, with a central body |
| Timescale | 2014 to 2019 | Planned until 2023 | Planned until 2025 |
| Where it hurt | Needs of the areas misunderstood | Common services built more than once | Time to set up the arrangement |

Sources for the table: [@hayretci2021, p. 24-25, 27, 29-30].

Look at the second row. Bank A was already living with two generations of system, and the dissertation records the large effort of synchronising data between them [@hayretci2021, p. 24]. Living together was not a phase of the project. It was the starting point.

None of the three is coreless: there is no mention of replacing the centre with pieces from different suppliers and a shared vocabulary. Bank C decided to use a ready-made product for what does not set it apart [@hayretci2021, p. 28-29]. The lesson that carries over is about time. The first took five years, with the bank running. A coreless plan of eighteen months for a whole bank has to explain what it knows that these three did not. What we do not know: the author publishes no cost and measures no result for customers, and the timescales of B and C were forecasts.

# linhas
## Line 1: "all or nothing" is a clause, and it can be negotiated earlier
The first line of the case says that the bill for the old system only stops at the end. It is the hypothesis that decides everything, and it comes from a text signed years ago by someone else.

Before drawing pieces, read four things in the old contract: whether there is a price per module; whether taking a module out changes the price, and from when; whether connecting a third party's system costs a fee; and how far ahead the end has to be announced. Then put the question to the supplier in writing. Their answer is a piece of project data, including when it is silence.

Timing matters. The time to negotiate the fixed part is **before** announcing the change, while you are still a customer who may renew. After the announcement, the supplier knows that you are leaving and that you need them until the last day. That does not authorise you to lie about your intention. It authorises you to ask early, as part of any renewal.

## Line 2: the order of the pieces is the order of what you want to learn
Four stages can be done in 24 orders. Three criteria compete.

**Less dependence.** The piece that talks to few others teaches you to replace without risking everything.

**Less exposure.** The Kansas City study tells of an American regional bank that replaced loans first and deposits afterwards, because loans have less contact with customers and a problem would show less. For deposits, it ran old and new together and moved one branch at a time [@kcfev2024, p. 5].

**More information.** The piece that tests your biggest doubt.

The third usually loses the argument, and it is the most valuable. If Banco Alameda's doubt is "can our team connect an outside piece to the record of balances?", the offers piece does not answer it. It barely touches the balance. It goes live to applause, and the doubt is still whole, now at 120 a month. One way out is to cut thin: a small part of the hard piece, for a small product, with a few customers who have been told.

## Line 3: the invoice for the piece is the visible part
"Each piece costs 20" is what the supplier charges. What becomes yours has another list.

| What appears in the proposal | What does not |
|---|---|
| Licence or subscription | Connecting the piece to the others, and reconnecting at each version |
| Supplier support | Finding out, at three in the morning, whose problem it is |
| Initial training | People who understand how the four behave together |
| Guarantee on the piece | Testing the whole, at every change to any of them |
| Availability report | A measure of the customer's journey, from start to finish |

The right-hand column is the price of the joint. A single system has these costs too. They are inside its price, and the ones who carry them out are its makers.

With $n$ participants that may talk to each other, there are $n(n-1)/2$ pairs. The four pieces and the old system make five participants and **ten** possible pairs. A common point in the middle, through which everyone passes, brings that down to five links. It is the natural design, and it creates a new piece that brings all of them down. Keep that trade in mind. The Mizuho case, further on, is about it.

## Line 4: while there are two, who states the balance?
At the stage when the accounts piece goes in, some customers live in the new system and some in the old. A transfer between the two groups crosses the border. For a few moments, the money has left one side and has not yet arrived at the other.

Three rules hold this together, and none of them comes with the piece.

1. **One owner per account, at every moment.** An account is in the old or in the new, never in both. The list of who is where is a record with its own owner, consulted by everyone.
2. **A transit account.** What has left and not arrived stays in a place with a name. The sum of old, new and transit is constant when nothing enters or leaves the bank.
3. **A daily check of that sum**, with someone who answers for the difference on the same day.

The second rule is the cheapest test there is for a composition. If the transit account does not return to zero at the agreed time, something got lost, and you know it before the customer does. How to match entries is in [aula:reconciliar]; which balance to show, in [aula:saldoreal]; where the version that counts lives, in [aula:fonteverdade].

The line also hides the way back. Swapping the offers piece for the old one again takes an afternoon. Undoing the accounts piece, after a month of entries in the new one, means taking the entries back. With every piece that stores data, going back becomes more expensive. Write, next to each stage, **until which day it is possible to go back** and who gives the warning when that day comes.

## Line 5: the message from the directors mixes two requests
"We want to see the saving in the first stage." The sum shows that the saving does not come. The request, though, usually carries another one: **we want an early sign that this works**.

That second request can be met. A first-stage sign would be: the product that used to take five months was launched in nine weeks; the piece was switched off and on again in a rehearsal, in 40 minutes; the daily check closed at zero for sixty days. These are facts that change the chance of success of the rest, and one of them can fail the project.

The Turkish dissertation saw both kinds of measure fail. The banks that measured progress with technical indicators struggled to keep the commitment of top management, because the value stayed vague. Those that measured with business indicators kept track well, and the quality and resilience problems showed up late [@hayretci2021, p. 32]. The author's recommendation is to mix them. This lesson's is narrower: at each stage, **one** number that the directors understand and **one** that can order a stop.

# quebre
## Mizuho, 2021: a full index in one piece, and 4,318 cash machines stopped
Sunday, 28 February 2021, the last day of the month. The bank is converting old savings accounts to a model without a passbook, in a batch.

**9.50 am.** In the time deposit system, an index file reaches 100% of its capacity. Updates to that product begin to fail. When an operation fails at the cash machine, the rule is to keep the card or passbook [@mizuho2021, p. 3-4].

**10 am.** The system tries to undo the operations that failed, and undoing also requires writing to the full file. Two errors pile up. The piece that coordinates all of MINORI's transactions begins to block the entrances, to avoid a complete stop. With that, operations that had nothing to do with time deposits begin to fail [@mizuho2021, p. 4].

**12.45 pm.** With two of the three parts of the cash machine system already closed, the cash machine menu stops working [@mizuho2021, p. 5].

**5.10 pm.** The team recognises that the entrances are blocked. More than seven hours have passed since the first error [@mizuho2021, p. 6].

**6.39 pm.** The entrances come back. **5,244** cards and passbooks had been kept, and up to 4,318 cash machines stopped. It was a Sunday. Many people stayed beside the machine, with no information, unable to leave without their card [@mizuho2021, p. 5-7].

```svg alt="Time deposits with a full index send an error to the central coordinator; the coordinator closes the entrances for cash machines, internet and other accounts, which had no defect" legenda="Follow the arrows. The defect is in the red box at the top. The three at the bottom had no defect at all, and stopped because they all go through the same coordination."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="100" y="10" width="200" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Time deposits</text><text x="200" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">index full</text><path d="M200 64V95" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 104l-7 -12h14z" fill="#fb8b8b"/><rect x="70" y="104" width="260" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="126" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Common coordination</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">closes the entrances</text><path d="M200 158V178H68V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M68 202l-7 -12h14z" fill="#a9b7c6"/><rect x="6" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="68" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Cash machines</text><text x="68" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">no defect</text><path d="M200 158V178H200V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 202l-7 -12h14z" fill="#a9b7c6"/><rect x="138" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Internet</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">no defect</text><path d="M200 158V178H332V190" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M332 202l-7 -12h14z" fill="#a9b7c6"/><rect x="270" y="202" width="124" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="332" y="224" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Other accounts</text><text x="332" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">no defect</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M200 64V178H68V200"/></circle><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M200 64V178H332V200"/></circle></svg>
```

The independent committee that investigated made an important distinction. It did **not** find a defect in the structure of the system. It found failures on the human side of operating it: the team did not know that the volume of the index grew, a change of specification had not been passed on, a warning sign the day before went unseen, and there was not enough supervision that Sunday [@mizuho2021, p. 7-8]. People who knew MINORI had been moved elsewhere when construction became operation [@mizuho2021, p. 9].

The financial authority went deeper. It listed four root causes. The last is the attitude of not saying what needs to be said and doing only what one is told [@fsa2021].

What to take to a composition:

- **Common coordination is the point where a small failure becomes a big one.** It is necessary. Test what it does when a piece fails, and not only when all goes well.
- **"Block to protect" is a decision with victims.** Block whom? Someone chose, in a project, that when in doubt the card is kept. There was a warning in 2018, with 1,821 kept, and the rule stayed [@mizuho2021, p. 7].
- **The team that assembled it is part of the system.** Dismantling the team on delivery is changing the system.

Limits. MINORI was commissioned by one bank and built with suppliers; it is not a case of coreless with BIAN's vocabulary. The report is a summary translated by the company itself. The link to this lesson is ours: it shows that "in pieces" and "the failure is contained" are two statements.

## The value on the balance sheet also has to be dismantled
A system under construction is usually recorded as an asset. It is worth something while someone expects to use it. When that expectation ends, the loss appears all at once.

**Nordea.** In 2018, the Nordic bank described the replacement of more than 400 old systems by a new central platform, one for payments, one for customer records and one data store; close to 750 thousand Finnish savings accounts had already been moved [@nordea2018, p. 4]. It was the number one priority in the change portfolio [@nordea2018, p. 10]. In the third quarter of 2019, with a new business plan, the bank tested its capitalised systems and recognised a loss of **735 million euros** [@nordea2019, p. 149]. The reason given: the useful life of some systems would be much shorter than expected and, in certain cases, it was decided to stop development or use.

Take care when telling this case. The report speaks of "IT systems" and does not say how much of the loss came from the central programme. It does not say that the programme failed. What it shows is the mechanics: a change of strategy shortens the life of what has already been built, and the money spent becomes a negative result in one quarter.

**Co-operative Bank.** The British bank began in 2006 to replace its central system. Almost nothing went into use. In 2012 the project was paused, and in June 2013, abandoned [@pracoop2015, p. 17-18]. The regulator examined how this appeared in the accounts. The asset was recorded in a sister company, and the bank treated the value as a debt owed to it, which improved its reported capital by about 300 million pounds in the 2012 exercise [@pracoop2015, p. 18]. At the end of that year, with strong signs that the system was not viable, it recognised a loss of 150 million. The other 148.4 million went in the middle of 2013 [@pracoop2015, p. 19].

What do these cases ask of an architect? That the decision to stop reaches those who look after the accounts **in the same week**. A sentence spoken in a technical meeting, "that piece will not be used", may have an accounting effect. The rule is the subject of [aula:ativo]; the conversation with the accountants is compulsory, and the ones who conclude are they.

## Everything migrated, and the queue changed place
Not every bad crossing is about a system that is down. Between April 2022 and July 2023, Deutsche Bank brought together on one platform, in four waves, the customers of Postbank and its own: twelve million on one side, seven on the other, according to the German press [@cashonline2026]. Waves, and not a leap. This lesson's recipe.

The data arrived. Customer service did not keep up. Customers' orders piled up to the point where, on 29 September 2023, the German financial authority appointed a special representative to watch over the bank until the backlog went down and orders were handled within a reasonable time [@bafin2023]. In November 2026, more than three years after the last wave, the same authority imposed a fine of eight million euros for complaints and transfers of investments handled outside the rules, and linked the problems to the migration. The decision was still open to appeal [@cashonline2026].

What Banco Alameda's plan of pieces does not have is a line for this: **how many more people in customer service, for how many months, at each stage**. A piece that goes in without an error still raises questions. The customer cannot find the button, the statement has another name, an old authorisation did not come across. If each stage raises a doubt in 1% of a million customers, that is ten thousand contacts. Add it to the curve before someone discovers it through the queue.

## Your supplier's supplier also confirms that it is ready
In the 2018 migration told in [aula:bigbang], TSB hired a company of its own group to supply and run the platform. Through that company came services from **85 suppliers**, eleven of them essential. The bank had no contract with any of the 85 [@pratsb2022, p. 67-68].

Close to the date, the contracted company asked four critical suppliers for a confirmation of readiness. Three answered. The regulator read the letters later. They were, in part, statements of good intention about tests still to come, and the bank leaned on them without checking whether anyone had questioned them [@pratsb2022, p. 8, 69].

Four pieces on the drawing may be thirty companies in practice. Two of your four may run on the same cloud, and "independent" stops being true. Ask each supplier for the list of those it uses to function, and cross the four lists. The name that appears twice is your common point.

## Fifteen years of contract, and the question left without an answer
On 2 December 2026, Brazil's federal audit court, the TCU, ruled on a complaint about the contracting of the central system of Banco da Amazônia, a state-controlled bank. The contract, from June 2025, runs for 15 years and is worth R\$ 2,062,400,370.80 [@atlastcu2026].

According to the news item that sums up the decision, the court found insufficient price research and a lack of justification for the term. The preliminary study provided for a review every five years, and the contract did not carry it. On the price, the technical area concluded that it could neither confirm nor rule out overpricing: one comparison suggested that it was dear, another suggested the opposite. The contract was **not** suspended or annulled. The bank has to present an independent price study within 180 days. Signs of deliberate steering were ruled out [@atlastcu2026]. We read the news item, and not the ruling.

One phrase matters for this lesson: fifteen years with no compulsory review. A central system outlives the managers who contract it. If the idea of composition is good for anything, it is good for **not** having to decide fifteen years at once. And one contract per piece, with four end dates, only delivers that if each has review, exit and return of data in writing. Four long contracts tie you down four times.

## The counterexample: one single core, and one single team
Commonwealth Bank, of Australia, told in March 2026 how it took its central system to the cloud. It is the story told by the bank, with praise and with no audit.

It did **not** divide the core. It moved nine applications from the same supplier, the central one among them. It held five dress rehearsals, and not the three planned. It was offline for three hours, against a limit of eight. Testing involved 54 teams [@cba2026].

The change the bank describes as its greatest operational gain was another. Before, eight groups each looked after one layer, watching their own dashboard. Afterwards, a single team, from end to end [@cba2026].

Put that next to Banco Alameda. A composition of four suppliers **creates** four dashboards. The Australian bank celebrated getting rid of eight. Both choices may be right, because they solve different problems: it had a core that already worked in real time, and what hurt was running it. Banco Alameda has a five-month queue to launch products. Ask first what hurts.

## Sunday, four green dashboards and fourteen people on a call
Back to Banco Alameda, a year later. People, numbers and suppliers are invented.

The second piece has gone in, the limits one. On a Sunday, at 11 am, customers begin to receive "try again" when paying bills. Some do try, and the limit is reserved twice. Íris runs the on-call team. She opens the emergency call.

The limits supplier shows its dashboard: 100%. So does the offers one. The supplier of the old system, where the accounts still live, says that nothing has changed on its side. The cloud is normal. They are all telling the truth. Fourteen people stay on the line for **1 hour 40**, until an analyst of Íris's puts the times side by side and sees that the limits piece was waiting 2 seconds for an entry that, that Sunday, was taking 3. There were 312 customers.

On Monday, Bento asks Amara to invoke the contracts. She had read both on Sunday. "Nobody breached anything."

```svg alt="Four green boxes at 100 per cent, limits, offers, old one and cloud, above a dashed red strip, the joint with no owner, which leads to 312 customers told to try again" legenda="The four dashboards tell the truth. What failed is in the strip between them, which appears in none of them. Invented numbers."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="8" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="51.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="51.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Limits</text><path d="M51 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="107" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="150.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="150.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Offers</text><path d="M150 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="206" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="249.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="249.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Old one</text><path d="M249 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="305" y="14" width="87" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="348.5" y="37" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="348.5" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">Cloud</text><path d="M348 70V104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="8" y="104" width="384" height="44" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="131" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">the joint: no owner, no dashboard</text><path d="M200 148V175" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 184l-7 -12h14z" fill="#a9b7c6"/><rect x="60" y="184" width="280" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="206" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">312 customers</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">were told “try again”</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2s" repeatCount="indefinite" path="M200 148V178"/></circle></svg>
```

**What each person was carrying.** The limits supplier's representative, Ulisses, feared that admitting to help would set a precedent for free work; he offered to change the waiting time, "as a change of scope". Íris had a team that had spent Sunday proving other people's innocence. Olívia saw an expense coming that was on no sheet. And Bento had told the directors, a year before, that with four pieces the bank would save 20 thousand a month.

**The possible ways out**, with the price of each once all four pieces are live:

1. **One supplier answers for the whole.** One of the four becomes the integrator, for 12% on the other invoices: that is $0.12 \times 60 = 7.2$ thousand a month. It is the cheapest on the sheet. The integrator starts to judge its own competitors, and to know more about your bank than you do.
2. **The bank answers for the whole.** Two people and an on-call rota, 28 thousand a month. The knowledge stays in the house. It is what the engine study recommends.
3. **An agreement among the four**, with a measure of the whole journey and shared redress. It costs months of negotiation, and only works if all of them agree to measure together.

Bento did the sum before everyone else and kept quiet. Way out 2 costs 28. The saving promised was 20. **With it, the project saves nothing.** He defended way out 1 with more energy than the subject called for.

It was Amara who noticed, and she chose to speak to him in the corridor, and not in the meeting. "Are you choosing the integrator or protecting the number?" He took the night to answer.

**What research says.** Ravi Bapna and colleagues studied arrangements with several suppliers that compete and depend on one another. Beyond the effort on its own task, each one has to put in a **helping** effort so that the others can do theirs. When only the result of the whole is visible, it becomes hard to know who failed to help [@bapna2010, p. 789-790]. The authors point to operational agreements between suppliers and to the guardian model as paths to be studied, and not as a proven solution [@bapna2010, p. 785]. A later study, which also has Bapna among its authors, with 49,057 large arrangements, found that the choice between one and several suppliers weighs on the result, and that the wrong choice tends to end badly [@bapna2023]; we read the abstract. It does not say that several is better or worse. It says that it depends, including on the customer's own capability. The number of people Íris has is part of the answer.

**What was decided.** The bank answers for the joint. The waiting time of each piece became Banco Alameda's rule, written on a sheet that all four sign. The measure that counts is the customer's: the bill was paid, once, within five seconds. And Bento went back to the directors.

He lost the number that had got the project approved. He gained the chance to defend it for the reason that was still true: the new product came out in nine weeks, and not in five months, because approval and the legal opinion had also changed. The directors could have said no. It would have been a reasonable answer, because what they had bought was a saving.

::: exercicio Correct your own number
You are Bento. Write the message to the directors, in up to six sentences, saying that the saving of 20 thousand a month will not come. You want the project to continue. Olívia receives the message too.
:::
::: solucao
One version: "A year ago I said that four pieces would save 20 thousand a month. That sum did not include those who answer for the links between them, and a Sunday with 312 customers affected showed that we need it: it costs 28 thousand a month. With that cost, the project stops saving and starts to spend 8 thousand more than today's system. It is still worth it if launching products in nine weeks is worth more than that; the commercial area presents that number on the 20th. If it is not, my recommendation is to stop at the second piece and to say what it costs to stay there. The mistake in the sum is mine, and the sheet revised with Olívia is attached."

**Marking, from 0 to 5.** States the old number, the new one and the difference (1). Says what was missing, without blaming the supplier or the on-call team (1). Gives the reason that still supports the project, with who will prove it and when (1). Includes the option of stopping (1). Owns the mistake in one sentence, without self-abasement (1). Hiding the correction in an attachment or calling it an "adjustment of assumptions" loses two points.
:::

**One step up.** A year before, the directors had said: "we want to see the saving in the first stage". Bento heard them, and brought a saving. Olívia had warned that lines were missing, and the minutes recorded "to be detailed". People who lead receive the sums they teach others to make. A principal asks, at approval, who answers for the joint and how much that costs, before looking at the total. A director does more: asks what was left out **and thanks whoever says it**, in front of everyone. The Japanese authority placed the lack of this among the root causes of eight failures.

## Who pays for the freedom to replace
**The person whose card was kept.** In any composition failure, the first to find out is whoever was in the queue. The measure of the journey exists to turn that order around.

**The on-call team.** Four suppliers are four phone numbers, four ways of raising a ticket, four sets of opening hours. The hour of investigation that belonged to the supplier now belongs to someone in the house, usually at night.

**Those who knew the whole system.** The person who understood the old one from end to end becomes a specialist in one part, or in none. The knowledge of the whole, which the engine study shows to be the most valuable, is theirs. Offer them the joint, with a post and with a name.

**The small bank.** The largest ones negotiate. In interviews with American community banks, the authors of the study heard that these sometimes pay the same as the large ones for the implementation of a new service [@kcmar2024, p. 5]. The freedom to choose pieces is greater for those with a team to join them.

## When not to compose
**What hurts is the cost.** If the aim is to pay less, try first to renew the current contract, with a price per module. It is a project of weeks.

**There is nobody to answer for the joint.** Without two or three people who understand the whole and want to stay, a single supplier, with a well-written contract, is more honest.

**The old one does not divide.** If nobody can draw the line where the first piece would come out, the first project is that line. See [aula:modular] and [aula:strangler].

**The bank is starting out.** Whoever has no old core can contract a whole new one, and save the energy for what sets it apart. Composition answers a problem of those who already have a history.

# agora
## The sheet for one piece, filled in
One per piece, before signing. An example from Banco Alameda, fictional, for the limits piece.

| Question | Answer |
|---|---|
| What problem it solves | Changing a limit rule takes 9 weeks |
| Measure that shows whether it did | Weeks between the request and the rule going live |
| What the old one stops charging when it goes in | Nothing until 2028, clause 7 |
| Most expensive month it creates | 140 thousand, in the second stage |
| Is it worth it if we stop here? | Yes, if three rule changes a year come out in two weeks |
| Who it talks to | Accounts, offers, channel |
| How long it waits for each, and what it answers if nothing comes | 5 s for accounts; "we are checking, do not repeat" |
| What data only it holds | Limits and reservations of the day |
| Until when it is possible to go back, and how long that takes | 30 days; 4 hours, rehearsed on 12/3 |
| Who it depends on behind the scenes | One cloud and two suppliers, listed |
| What was tested by bringing it down | Accounts out for 10 minutes; offers stayed live |
| Who answers for the joint | Íris, with a deputy |

Three blank answers are normal in the first month. If the row on the joint is blank on signing day, do not sign.

## Six clauses born of this lesson
Take them to the lawyers as questions, and not as finished text.

1. Price of the old system per module, with the date on which it falls when a module leaves.
2. Waiting time and answer of each piece **towards the other pieces**, and not only towards the channel.
3. A duty to help in an investigation that involves another supplier, with hours included.
4. The list of suppliers behind the supplier, updated at each change.
5. A short-term review of price and scope, and return of the data in a format that someone else can read.
6. Notice, well ahead, of the purchase or sale of the company, and the right to leave in that case.

The third is the one almost always missing, and it is the practical answer to the problem of the help nobody measures.

## A morning to find out whether you can start
1. **Thirty minutes.** Ask three people from the old system to draw, without talking to each other, the line where the first piece would come out. Compare the three drawings.
2. **Thirty minutes.** Read the old contract with the person who manages it. Note the fixed part.
3. **Thirty minutes.** Write the cost curve with the fixed part you found. Circle the most expensive month.
4. **Thirty minutes.** For each stage, answer: if we stop here, will it have been worth it?
5. **Thirty minutes.** Write the name of the person who will answer for the joint, and ask whether they accept.

If the three drawings of the first step do not look alike, you already have the result of the morning.

## Exercises
::: exercicio 1. The cut-off
The old system costs 300 a month, there are five pieces, and each will cost 40. (a) From what fixed part does the bill rise from the first stage? (b) With the fixed part at 50%, which is the most expensive month and how much is paid at the end?
:::
::: solucao
(a) The condition is $40 > 300(1-\varphi)/5 = 60(1-\varphi)$, that is, $1-\varphi < 2/3$, or $\varphi > 33.3\%$.

(b) With $\varphi = 0.5$, each stage adds $40 - 30 = 10$. The peak comes with four pieces: $300 + 40 = 340$. At the end, $5 \times 40 = 200$. The saving is 100 a month, a third of today's bill. The path is gentle because the discount of 30 covers almost the whole of the piece at 40.
:::

::: exercicio 2. Stopping at the second
At Banco Alameda, with a fixed part of 100% and a piece at 20, the directors decide to stop at the second stage with no end date. The commercial area says that the two pieces bring in 25 and 10 a month. (a) Was it a bad deal? (b) And if the fixed part were 50%?
:::
::: solucao
(a) The two pieces cost $2 \times 20 = 40$ more a month and bring in $25+10 = 35$. The loss is 5 a month. The first, on its own, would bring in $25-20 = +5$. The second brings in 10 and costs 20: it is the one that does not pay. If the plan could stop, the right stop was at the first.

(b) Each piece costs $20 - 12.5 = 7.5$ more. The two, 15, and they bring in 35. Stopping at the second leaves $+20$ a month. The same project, with the same technology, changes its answer because of one clause.
:::

::: exercicio 3. Is the pause worth it?
The team estimates a 25% chance of a serious defect in the first piece. Finding it late costs 900; early, 200. The test in the pause finds the defect 80% of the times when it exists. The pause costs 240. (a) Is it worth it, on average? (b) What would change the result more: a better test or a shorter pause? (c) The finance director approves the pause even with the answer to (a). Was she wrong?
:::
::: solucao
(a) What is avoided is $0.25 \times 0.8 \times 700 = 140$. Less than 240: on average, it is not worth it, by 100.

(b) A perfect test would take the avoided amount to 175, and the balance to $-65$. A three-month pause, with the same test, would cost 120, and the balance would go to $+20$. Shortening is worth more, **if** three months are enough for the defect to show. A mistake that only appears at the year-end closing shows up in neither.

(c) Not necessarily. She may be buying protection against the worst case, of 900. What she owes the table is to say so: "I know that on average it costs 100; I am paying so as not to risk 900 this year".
:::

::: exercicio 4. Find the joint
A customer records piece announces address changes "within 24 hours". The cards piece prints its batch every night, at 10 pm, with whatever address it has. Both contracts are met. (a) Describe the customer who is harmed. (b) Write the rule for the joint in one sentence. (c) Who signs it?
:::
::: solucao
(a) Someone who changed their address at 10 am and, at 10 pm, had the card sent to the old home, with the 24 hours still running. It may be someone who moved precisely to get away from the person who lives there.

(b) "No card leaves for an address changed in the last 48 hours without confirmation from the customer." The rule asks no piece to be faster. It changes what one of them does with the doubt.

(c) Whoever answers for the card journey at the bank. Both suppliers receive the rule; neither can create it alone.
:::

::: exercicio 5. Prove it
Show that, if $c > A(1-\varphi)/n$ and the project stops at stage $k < n$ with no other gain, the monthly loss grows with $k$. Then give the condition for finishing to pay off, within $H$ months counted from the end of the change, with each stage lasting $m$ months.
:::
::: solucao
Let $\delta = c - A(1-\varphi)/n > 0$. The monthly excess at stage $k$ is $C(k)-A = k\delta$, increasing in $k$.

The extra spending of the crossing adds stages 1 to $n-1$: $m\delta(1+2+\dots+(n-1)) = m\delta\,\frac{n(n-1)}{2}$. The saving at the end is $A - nc$ a month. Finishing pays off when
$$ H(A-nc) \ge m\,\delta\,\frac{n(n-1)}{2} $$
If $nc \ge A$, it never pays off as a saving. Check against the first pass: $m=6$, $\delta=20$, $n=4$ give $6\times20\times6 = 720$; with a saving of 20, $H = 36$ months.
:::

## A qualification case: the cooperative that received a brochure
::: exercicio 6. "Without a core in 24 months"
Cooperativa Mandacaru, fictional, has 220 thousand members and 34 people in technology. The central system costs 480 thousand a month and the contract ends in 30 months, with a five-year renewal. A consultancy proposes "coreless in 24 months, six pieces, BIAN compliant", at 65 thousand a month each, with a saving of 90 thousand a month. Facts gathered:

- The current contract has no price per module. The supplier answered that it "may consider" a discount of up to 30% if half of it leaves.
- The members' number one complaint is the time it takes to open an account: 11 days. Seven of them are document checking, done by people.
- Two people know the whole central system. One retires in 14 months.
- Two of the six pieces proposed come from the same company, bought last year.
- The chair of the board saw the brochure at an event and asks why the team "resists the future".
- The proposal does not mention who integrates.

Write the recommendation on one page and the answer to the chair of the board in three sentences.
:::
::: solucao A defensible answer, with comments
**The sum.** Six pieces at 65 are 390: a saving of 90 on paper. The joint is missing. With three people and an on-call rota, at 14 thousand each, that is 42, and the saving falls to 48. During the crossing, with no discount on the old one, the fifth stage costs $480 + 5\times65 = 805$ thousand a month. That is the number the board needs to see.

**The time.** Twenty-four months for six pieces, with the contract ending in 30, leaves six months of slack for a type of project that took a large bank five years. If it runs late, the cooperative renews for five years in the worst possible position.

**The problem.** What hurts the members is opening an account, and seven of the eleven days are people checking documents. No piece in the brochure touches that.

**Recommendation.** (1) Improve document checking now, outside the central system. (2) Negotiate now, with 30 months ahead, a two-year renewal with a price per module. (3) Put the person who is about to retire and two others to drawing where the first piece would come out; that drawing decides whether there will be a project. (4) One piece, one measure and one rehearsal of the way back before talking about six.

**To the chair.** "The idea of being able to replace one part without replacing everything is good, and we want to get there. The brochure does not say who answers for the links between the pieces or how much the most expensive month costs, which is 805 thousand. We will bring both answers and a first piece to the May meeting."

**Another defensible answer** replaces the whole system with a new one, from one supplier, when the contract ends. With 34 people and two who know the whole, it may be the most realistic. Whoever chooses it has to say what the cooperative will do over five years so as not to be in the same place.

**Marking, from 0 to 10.** Finds the most expensive month (2). Includes the joint in the sum (2). Links the proposal to the members' problem, and says that it does not solve it (2). Uses the retirement and the end of the contract as clocks (2). Answers the chair with neither defence nor sermon (2). Calling the proposal a scam loses two points: it is incomplete, and the chair's question is legitimate.
:::

## A small, feasible piece of research
**Question.** In failures that involve more than one supplier, how much of the time is spent finding out whose problem it is?

**Method.** Gather the last 30 incident reports of an organisation, with permission. For each one, mark three times: the first symptom, the moment when the cause was located and the end. Separate those that involved one supplier from those that involved two or more. Two people mark without seeing each other's answers.

**Measure.** The fraction of total time before the cause was located, with the median of each group.

**Threats.** Incidents with many suppliers may be longer for other reasons: compare within the same severity. The report is written afterwards, by those who were there. Thirty cases show rough size, and not fine difference.

**Use.** If the fraction is high, you have the price of the joint in hours, taken from your own house. It is a better argument than any number in this lesson.

# lembrar
## What is firm, and what is this lesson's choice
| Statement | Where it comes from |
|---|---|
| BIAN's coreless is an initiative with four demonstrated concepts | Official page, read on 30/12/2026 |
| The bill rises from the first piece if the piece costs more than the old one discounts | Proved here, in the model |
| Two contracts met can add up to a broken journey | Proved here, with an example |
| A system in pieces can fall as a whole through a common point | One documented case |
| Dividing too much is a different mistake from dividing too little | A computer model |
| Those who buy pieces need to understand them | A study of aircraft engines; the bridge to banks is this lesson's |
| The figures for Banco Alameda and Mandacaru | Invented |
| "Choose one piece, measure, decide" | This lesson's choice, with its price worked out |

**How far we read.** Three works were read only as abstracts: Schilling, Brusoni and colleagues, and the 2023 study by Bapna and colleagues. Of Ethiraj and Levinthal we read parts of the working version, and not the published paper. The TCU decision was read in a news item. The Mizuho case comes from a translated summary and from the authority's order. The Nordea and Commonwealth Bank cases are told by the banks themselves. We did not find, in this search, an independent study of a bank that has replaced its central system with pieces from different suppliers using BIAN's vocabulary.

## What is still argued about
**Is a shared vocabulary enough to replace pieces?** Thoughtworks, a consultancy that supports the idea, describes the coreless bank as free from supplier lock-in, and warns in the same text that BIAN does not solve it alone: you still need extensions of your own, to keep up with releases and to know well the architecture you have [@twcoreless]. The brochure usually quotes the first half. The proof that respecting the file does not guarantee substitution is in [aula:bianapi].

**Who should own the joint?** The guardian supplier promises a simpler life and concentrates power. The bank as integrator keeps the knowledge and pays for it. The authors who studied arrangements with several suppliers leave the question as a research agenda [@bapna2010, p. 785]. This lesson chose the bank. A bank with forty people may choose the opposite for good reasons.

**Does the regulator see four contracts or one bank?** For the customer and for the authority, the responsibility is the bank's. The TSB case shows what is demanded of those who did not see the suppliers behind the supplier [@pratsb2022, p. 83]. The Brazilian rules on contracting relevant services are in [aula:cmn4893].

## Three open problems, and how to investigate them
1. **Has anyone replaced the second piece?** The promise is to replace again, and not to assemble once. Method: follow banks that composed and record how many pieces were substituted in five years, and how much each replacement cost. Threat: only those for whom it went well agree to tell.
2. **How much does the joint cost?** Method: separate, in the technology budgets of a few banks, the hours of integration, joint testing and investigation. Threat: each bank classifies these hours in its own way.
3. **Do failures get smaller or only more frequent?** Method: compare duration and customers affected per incident before and after composition. Threat: the definition of incident changes along with the system.

## What would make this lesson change its advice
A set of banks, with data verified by third parties, in which the **second** replacement of the same piece cost much less than the first. That would show that composition creates a capability, and not only an architecture. Or a market in which the suppliers of old systems sell by module, with an automatic discount: the fixed part would fall, and the curve would turn inside out. The Kansas City study records steps in that direction, with plainer contract terms and services sold separately [@kcmar2024, p. 5]. These are suppliers' announcements, and not yet a measure.

## Six questions for Monday morning
1. How much of the old system do we stop paying when a module leaves, and on what date?
2. Which is the most expensive month of the plan, and who approved it knowing that?
3. If we stop after the next stage, will it have been worth it?
4. Who answers when all the dashboards are green and the customer cannot pay?
5. Which name appears twice in the list of our suppliers' suppliers?
6. What number have I already told the directors that I now know is wrong?
