# ideia
## Two maps of the same place
A relief map shows the terrain. A map of councils shows who governs each piece of it. Both are about the same ground, and nobody expects the lines always to coincide. Subdomain and bounded context have that relationship.

::: definicao Subdomain and bounded context
A **subdomain** is a part of the problem that an organisation solves, whether or not there is a program for it. A **bounded context** is the stretch within which a model is defined and applies, typically a subsystem or the work of one team [@evans2015, p. 28].
:::

The difference has a consequence that helps to test each decision. A subdomain is something you *discover*, by talking to the people who do the work. A context is something you *decide*, and may change [@khononov2021, p. 39-41]. If the sentence starts with "the business has", it is about a subdomain. If it starts with "we will", it is about a context.

Eric Evans names two of the three categories in use today. The **core** is what gives the system its value; it should be small, and the strongest talent in the house goes to it [@evans2015, p. 40]. The **generic** is a cohesive part that is not the reason for the project; it may come ready-made, and people who work on the core should not be moved to it [@evans2015, p. 41]. **Supporting** is what lies between the two. Stefan Kapferer and Olaf Zimmermann, turning the vocabulary into a formal model, record all three: core, supporting and generic. And they write down the relation that causes most confusion: a context may implement *parts of one or of several* subdomains [@kapferer2020, p. 301].

Vlad Khononov adds a yardstick that the definitions above do not have: complexity. For him, core and generic are hard, and supporting has few rules, little more than data entry and input checks [@khononov2021, p. 6-8]. The courier rota in this lesson does not fit: it sets nobody apart and its rules are laborious. The yardstick turns the discomfort into a question. If the complication in a supporting part brings profit, it is turning into core. If it does not, it is a complication the company created without needing it [@khononov2021, p. 171]. The lesson adds a third answer: the rule may come from outside, such as a law or a labour agreement. That is why we classify by what sets the business apart, and use complexity as an alarm.

## Evans's argument is about people, not about modules
The advice to invest in the core is usually repeated as a budget rule. The original text offers a finer diagnosis. Highly skilled people are scarce and tend to move towards technical infrastructure or towards neatly defined problems that can be understood without knowing the business [@evans2015, p. 40]. In other words, without an explicit decision, talent drains away from the core.

The reason for keeping those people out of the generic part is human too: they would learn little about the domain there [@evans2015, p. 41]. The core is where the team builds up knowledge that nobody sells. Working on the generic part spends time and *builds nothing up*.

## Alignment is a target, and the matrix shows the distance
Put the subdomains in the rows and the contexts in the columns. Mark the cell when the context works on that subdomain.

```svg alt="Matrix with four subdomains in the rows and three contexts in the columns. Routes is marked under old system and under portal. Deliveries is under old system. Invoice is under billing. Rota has no mark at all" legenda="Read by row and then by column. The core is decided in two places, the old system looks after two subjects, and the rota has no place at all. An example made up for this lesson."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="207" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">old</text><text x="207" y="44" font-size="15" fill="#6aaeff" text-anchor="middle">system</text><text x="277" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">portal</text><text x="347" y="26" font-size="15" fill="#6aaeff" text-anchor="middle">billing</text><text x="164" y="87" font-size="15" fill="#facc15" text-anchor="end">routes (core)</text><rect x="176" y="62" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="207" cy="80" r="8" fill="#34d399"/><rect x="246" y="62" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="277" cy="80" r="8" fill="#34d399"/><rect x="316" y="62" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><text x="164" y="131" font-size="15" fill="#e6edf3" text-anchor="end">deliveries</text><rect x="176" y="106" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="207" cy="124" r="8" fill="#34d399"/><rect x="246" y="106" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="106" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><text x="164" y="175" font-size="15" fill="#e6edf3" text-anchor="end">invoice</text><rect x="176" y="150" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="246" y="150" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="150" width="62" height="36" rx="6" fill="#17402f" stroke="#34d399" stroke-width="2"/><circle cx="347" cy="168" r="8" fill="#34d399"/><text x="164" y="219" font-size="15" fill="#e6edf3" text-anchor="end">rota</text><rect x="176" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="246" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><rect x="316" y="194" width="62" height="36" rx="6" fill="#17202c" stroke="#3a4656" stroke-width="2"/><path d="M12 106h152M12 150h152" stroke="none"/><rect x="170" y="190" width="214" height="44" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="258" font-size="15" fill="#fb8b8b" text-anchor="middle">rota: no context looks after it</text></svg>
```

One mark per row and per column is full alignment. The deviations have practical names:

| What you see | What it usually means | Question to ask |
|---|---|---|
| a column with many marks | an old system that does everything | which row is core, and is it stuck there? |
| a row with many marks | the same subject decided in several places | who has the last word? |
| a row with no mark | work done by hand or in a spreadsheet | is this a choice or an oversight? |
| a column with no mark | software with no business subject behind it | why does it exist? |

The second situation calls for care. Two contexts in the same subdomain may be right, when the meanings do differ. That is the question of [aula:linguagem].

## Where the idea of not doing everything in-house comes from
The question "make or buy?" is older than software. The economics of organisations deals with it through *transaction costs*: what you spend on agreeing, measuring and charging for an exchange, on top of what you pay for the thing itself.

Richard Langlois summarises the version that is most useful to people who design systems, which comes from the work of Carliss Baldwin and Kim Clark. Producing is a network of tasks that pass material, energy and information to one another. A transfer becomes a transaction only when it crosses the boundary of a module, and then it has to be standardised, counted and compensated. When that is expensive, the transfer is better left on the inside [@langlois2005, p. 17-18].

Replace "transfer" with "data the context needs" and the test becomes practical. Messages have a thin crossing: recipient, text, received or not. You can buy that. Route planning exchanges dozens of facts a minute with customer service, the weather forecast and the mood of the traffic. Buying it would mean standardising the very thing the cooperative is still learning. This reading belongs to the lesson, and it completes the market test: besides *is it sold ready-made?*, ask *is the crossing thin?*

## Neighbours that get confused
A **business capability** also describes what the organisation does, and serves the conversation with the board. It is in [aula:capacidade]. **Module** and **microservice** are ways of building a context, and a context can live in any of them: see [aula:modular] and [aula:micro]. Khononov is stricter: each context should be a service or project of its own, and modules are for the lines inside it [@khononov2021, p. 41]. The **team** is who looks after it. The design of teams is the subject of [aula:conway] and [aula:topologies]. The relationship between two finished contexts is in [aula:mapa].

# imagine
The carnival group is right to separate *important* from *distinctive*. Without a coach there is no parade, and nobody awards points to the coach. Many arguments about classification end when someone says that sentence.

The comparison hides two things. The first is time. The theme is a new one every year, because carnival works that way. In a company, nobody puts a date on the day when the core became commonplace, and the team goes on polishing an advantage that its competitors already buy ready-made.

The second is the connection. The hired coach arrives, takes people there and leaves. A product you buy stays: it sends data, changes version, charges by use. Whoever hires the generic part still has to build and look after the door it comes in through. That is why the cooperative's messages got 10 days, not zero.

# preveja
## Classifying looks objective, and it is not
The lesson's two questions look like a test with an answer key. Evans warns that they are not. Different people, in the same team, pick slightly different elements when they point to the core, and *the same person* changes from one day to the next [@evans2015, p. 43].

That mismatch can be measured. Two people classify the same ten parts, separately. Counting the equal answers misleads, because some of the matches are chance. **Cohen's kappa** discounts chance: 1 is total agreement, and 0 is what you would expect from people who answer without looking, keeping the proportions of each one.

```python rodar
from collections import Counter

ana = "C C S S S G G G G C".split()
rui = "C S S S C G G G S C".split()

same = sum(a == r for a, r in zip(ana, rui)) / len(ana)
ca, cr = Counter(ana), Counter(rui)
chance = sum(ca[t] * cr[t] for t in "CSG") / len(ana) ** 2
print("same:", same, " by chance:", round(chance, 2))
print("kappa:", round((same - chance) / (1 - chance), 2))
```

The data are made up. Seven equal answers in ten sound good, and the index falls to 0.55. The three disagreements are between core and supporting or between supporting and generic, that is, between neighbours. That is where the conversation is worth having.

## 60, 45 and 50 per cent of the same thing
Kappa measures how much two people disagree. It does not say in which direction each of them errs, and on this subject the direction tends to be predictable: we find what we look after more important. The scene is composite and fictional, with made-up numbers.

A company maintains 3,200 lifts. Mirela, who answers for the architecture, has to propose what to build and what to buy. She asks three managers, separately: "of everything that makes a building renew with us, how much comes from your part?".

| Part | Who answers | First answer | After writing down what the other two do |
|---|---|---|---|
| remote diagnosis | Valter | 60% | 45% |
| contracts and billing | Celeste | 45% | 35% |
| parts inventory | Horácio | 50% | 35% |
| **total** | | **155%** | **115%** |

Nobody exaggerated on purpose. Juliana Schroeder, Eugene Caruso and Nicholas Epley found the same among authors of articles and in study groups: the shares people claim for themselves add up to more than 100%, and to more still in larger groups [@schroeder2016]. We read the abstract and the university's note, in which some eight-person teams went past 140% [@chicagobooth2015]. The authors' explanation is almost mundane: I see everything I did, and a part of what you did. Thinking about other people's contribution first reduces the excess. That is what Mirela asked for in the second round. The study is about work done in groups, and the step to "which part is the core" is ours.

### The label landed on six people
The map is ready. Diagnosis: core. Contracts: supporting. Inventory: **generic, available off the shelf**. Technically, every line can be defended.

Horácio built the inventory system eight years ago and manages the six people who look after it. The boundary of that context is also the boundary of his authority. On the slide, the word describes a piece of the problem. In the corridor, within the hour, it means "they're getting rid of Horácio's people". Two of them update their CVs that same evening, and one is the only person who understands the link to the supplier.

Celeste suggests changing the word. "Call it *strategic support* and be done with it." The room would calm down. The map would stop saying what it has to say, and the purchase would come in six months, with no warning.

### A conversation that changed the line, and not the tone
Mirela goes to Horácio and starts with what she does not know: "what does your system decide that a bought shelf wouldn't?". He does not talk about shelves. He talks about the van.

Every morning, a calculation picks which parts each technician carries. In 71% of call-outs, the right part was already in the van, and the lift was running again on the first visit. It used to be 48%. The renewal letters mention exactly that.

The lesson's question, "do clients stay because of this?", has an answer with evidence, and the answer splits Horácio's system in two. **Choosing what the van carries** is core. Counting bolts on the shelf is still generic. The first classification was wrong because it followed the organisation chart: one manager, one box.

This does not save everything, and pretending otherwise would be cruel. Two of the six people work on the van calculation. The other four look after what is going to be bought.

### Three questions that do not fit on one label
Mirela separates what the slide had joined together:

1. **What sets the company apart?** She answers that, with evidence, and the map says it in so many words.
2. **What gets bought, and when?** She decides that with Horácio, who knows the traps in the changeover.
3. **What happens to the people?** She does not answer, nor hint. She takes the question to those who can, the director and the people team, and **does not publish the map until there is an answer**.

The wait costs five weeks. Valter, who needed the money, complains with good reason. And the answer that comes is not the one anybody dreamed of: three of the four will run the changeover and then move to diagnosis, with paid training; for the fourth there is no settled place yet, and she hears that from the director, with a date for another conversation.

::: exercicio Before the meeting
You are about to present a map in which a colleague's system appears as "generic". She does not know. You have no power over anybody's job. Write what you say to her, in six sentences at most, the day before.
:::
::: solucao
One version: "Tomorrow I'm showing a map where inventory control appears as generic, and I wanted you to hear it from me. Generic means there is a ready-made product that does it; it is no measure of how good your work is. My recommendation is to buy next year. Can you see anything the product would not do, and that clients would miss? If there is, I'll change the line today. As for the people in your team, I don't decide and I don't know; I've asked the director, and she will talk to you all by Thursday."

**Marking, from 0 to 5.** Tells her beforehand, unprompted (1). Explains the word without sweetening it (1). States the recommendation instead of leaving it to be guessed (1). Asks a question capable of changing the map (1). Separates what is known about the people from what is not, with who will answer and when (1). Promising that "nobody will lose their job" forfeits the last point.
:::

**One step up.** A principal is wary of a map whose boxes match the managers, because the organisation chart may have drawn it. The director of this company gave the inventory system an award three years running, and asked for the map "to know where to invest" without saying what would become of whoever was left out. Both messages reached the same six people, and the second one arrived by slide.

## Three guesses that often fail
**"It is critical, so it is core."** A case study published in 2026 followed the choice of a cross-border payments system for a monetary authority. The system was essential to the mission and was *not* meant to set the organisation apart. The structured analysis recommended buying. The security argument, which at first seemed to call for building in-house, lost its force once it was clear that both options would have to meet the same requirement [@misra2026, p. 6-7]. The case is reported by those who propose the decision tool, and it serves as an illustration, not as proof.

**"It takes a lot of work, so it is core."** The courier rota is the most laborious part, rule by rule, and does not bring in one client. Effort measures difficulty. The core is measured by how much it would be missed by those who choose you.

**"What we enjoy doing is core."** This is the slip Evans describes when he says that talent gravitates towards infrastructure. One question helps: if a competitor copied exactly this part tomorrow, who would be worse off?

# rodar
## What the weights 7, 2 and 1 assume without saying so
The team divided 100 days in proportion to the weights. It looks neutral. There is a hidden assumption about what each extra day yields.

Suppose that a part with value $v_i$, given $x_i$ days, yields $v_i x_i^{\beta}$, with $\beta$ between 0 and 1. The exponent says how well the return resists fatigue: near 1, each day yields almost as much as the one before; near 0, the first days bring almost everything.

::: teorema The split that yields most
With $T$ days and total return $\sum_i v_i x_i^{\beta}$, $0 < \beta < 1$, the best split is unique and gives each part a share proportional to $v_i^{1/(1-\beta)}$.
:::

::: demonstracao
The sum is strictly concave, because each term is, and the set of possible splits is convex and bounded. So there is a maximum, and it is unique. No part gets zero, because the gain of the first instant, $v_i \beta x_i^{\beta-1}$, grows without limit as $x_i$ approaches zero.

At the maximum, a little time cannot yield more somewhere else. So all the marginal gains equal the same number $\lambda$: $v_i \beta x_i^{\beta-1} = \lambda$. Solving, $x_i = (\beta v_i/\lambda)^{1/(1-\beta)}$. The factor $(\beta/\lambda)^{1/(1-\beta)}$ is the same for every part, and what remains is the proportion $v_i^{1/(1-\beta)}$.
:::

```python rodar
def split(values, beta, days=100):
    # return of each part: value * days ** beta, with beta between 0 and 1
    strength = {n: v ** (1 / (1 - beta)) for n, v in values.items()}
    total = sum(strength.values())
    return {n: days * f / total for n, f in strength.items()}


values = {"routes": 7, "rota": 2, "messages": 1}
print("beta  routes    rota  messages")
for beta in (0.0001, 0.3, 0.5, 0.8):
    d = split(values, beta)
    print(f"{beta:4.1f}  {d['routes']:6.1f}  {d['rota']:6.1f}  {d['messages']:8.1f}")
print("if routes were worth 5, not 7, with beta 0.5:")
print("  routes", round(split({"routes": 5, "rota": 2, "messages": 1}, 0.5)["routes"], 1))
```

```svg alt="Four bars of 100 days. With beta 0, routes receive 70 days; with 0.3, 81; with 0.5, 91; with 0.8, almost all 100" legenda="Each bar is the same 100 days. From top to bottom, days keep yielding for longer, and the best split concentrates on the routes."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6">β: how much each extra day still yields</text><text x="50" y="65" font-size="16" fill="#e6edf3" text-anchor="end">0</text><rect x="62.0" y="44" width="182.0" height="30" fill="#facc15"/><rect x="244.0" y="44" width="52.0" height="30" fill="#6aaeff"/><rect x="296.0" y="44" width="26.0" height="30" fill="#94a3b8"/><text x="72" y="65" font-size="16" fill="#0f1419" font-weight="700">70</text><text x="50" y="107" font-size="16" fill="#e6edf3" text-anchor="end">0.3</text><rect x="62.0" y="86" width="211.6" height="30" fill="#facc15"/><rect x="273.6" y="86" width="35.4" height="30" fill="#6aaeff"/><rect x="309.0" y="86" width="13.0" height="30" fill="#94a3b8"/><text x="72" y="107" font-size="16" fill="#0f1419" font-weight="700">81</text><text x="50" y="149" font-size="16" fill="#e6edf3" text-anchor="end">0.5</text><rect x="62.0" y="128" width="235.8" height="30" fill="#facc15"/><rect x="297.8" y="128" width="19.2" height="30" fill="#6aaeff"/><rect x="317.1" y="128" width="4.9" height="30" fill="#94a3b8"/><text x="72" y="149" font-size="16" fill="#0f1419" font-weight="700">91</text><text x="50" y="191" font-size="16" fill="#e6edf3" text-anchor="end">0.8</text><rect x="62.0" y="170" width="259.5" height="30" fill="#facc15"/><text x="72" y="191" font-size="16" fill="#0f1419" font-weight="700">100</text><rect x="62" y="226" width="14" height="14" fill="#facc15"/><text x="82" y="239" font-size="15" fill="#e6edf3">routes</text><rect x="170" y="226" width="14" height="14" fill="#6aaeff"/><text x="190" y="239" font-size="15" fill="#e6edf3">rota</text><rect x="270" y="226" width="14" height="14" fill="#94a3b8"/><text x="290" y="239" font-size="15" fill="#e6edf3">messages</text></svg>
```

With $\beta$ close to zero, the result is 70, 20 and 10. **Dividing in proportion to value is the best choice only when returns fall off very quickly.** If they fall slowly, the sum says to concentrate much more. With $\beta = 0.5$, the core would take 91 days.

## What to do with a model you cannot calibrate
Nobody knows the $\beta$ of their own company. The model is useful for three other things.

**It shows the direction of the error.** The proportional split, which sounds bold to someone who had been dividing by requests, is the most *timid* of this family. You go further wrong by spreading than by concentrating, as long as the weights are right.

**It shows what is robust.** Changing the value of the routes from 7 to 5, with $\beta = 0.5$, moves their share from 91 to 83 days. The order does not change, and neither does the decision. A long argument between 7 and 5 does not pay for the time it takes.

**It shows what was left out.** The model treats the parts as independent. The cooperative stops without messages, however good the route. Essential parts have a *minimum* before any proportion, and that minimum is what the 10 days for messages pay for. An exercise further on works it out.

## Classifying in doubt: which of the two mistakes hurts more
Sometimes nobody knows whether a part is core. Waiting for certainty has a cost too. You can decide by comparing the two possible mistakes.

If you build something that was generic, you lose $W$: the time a ready-made product would have saved. If you buy something that was core, you lose $L$: the advantage that did not grow, plus the cost of leaving the product later. Let $q$ be the chance that the part is core. Building loses $(1-q)\,W$ on average, and buying loses $q\,L$. Building is better when

$$ q > \frac{W}{W + L} $$

If a mistaken purchase costs four times as much as a mistaken build, the threshold is $1/5$: a suspicion of 20% already justifies building. If buying can be undone in a few weeks, $L$ falls, the threshold rises, and the right thing is to buy and learn.

The formula changes the question for the meeting. Instead of "is it core or not?", which nobody knows, ask **"what does it cost to go back in each case?"**, which can be estimated. And it shows a third path: spend a little to reduce $L$, keeping the product you bought behind a translation of your own. The way out is part of the purchase.

::: limite A functional form is not a discovery
The choice of $v x^{\beta}$ is convenient, not measured. Another curve would give another split. What holds is qualitative: the proportional rule contains an assumption, and whoever uses it should know which one.
:::

# linhas
## The first question asks for evidence, and there is a cheap way to get it
"Clients say they stayed because of the routes" is the first line of the case because it is evidence from outside. Without it, classification turns into a vote. But there is also evidence from inside, which almost every team already has and does not use: the record of its own work.

Christina Schimpfle, in a dissertation at the Technical University of Munich, followed three teams at a large insurance company. Each user story, which is a small request described from the user's point of view, was linked to a subdomain. The result for 425 stories [@schimpfle2017, p. 103]:

| Situation | Share of the stories |
|---|---|
| fits one subdomain, without doubt | about 58% |
| is about screen design or technical, with no business subject | about 35% |
| touches more than one subdomain | about 4% |
| fits none | about 3% |

Take away the technical and design stories, and close to nine in ten of the rest fitted a single subdomain (58 of 65 points; the sum is this lesson's). It is an encouraging result for their map. The last two rows are the most useful: the 4% point to boundaries to review, and the 3% point to a missing subdomain. One was in fact added, and another area was redefined [@schimpfle2017, p. 103-104].

The price shows as well. Those who decide on the organisation liked having the numbers. The people in the teams said they had not yet benefited from them [@schimpfle2017, p. 107]. And it is a study in one company, with three teams and a short period of observation [@schimpfle2017, p. 119].

::: experimento Measure your map in an afternoon
Take your team's last 50 completed requests. Beside each one, write a subdomain, "technical", "more than one" or "none". Ask someone else to do the same, without seeing yours, and work out the kappa. Compare the share of the core with what the strategy says.
:::

## Write the core down on one page
A classification that is not written down falls apart in the first busy week. Evans proposes two cheap instruments. The first is the **domain vision statement**: about one page on the core and the value it brings, ignoring whatever does not distinguish this model from others, written early and revised when something new is learnt [@evans2015, p. 42]. The second is to highlight, in the working material itself, which elements belong to the core, because anyone who has to filter that in their head spends attention that the design needs [@evans2015, p. 43].

A test for the page, suggested by this lesson: replace the organisation's name with a competitor's. If the text is still true, it describes the sector, not the core. "We deliver with speed and quality" does not pass. "We combine deliveries from different clients in the same hill climb, without delaying any of them" passes, and it also tells the team what to measure.

The core may also not be software. Khononov warns that the advantage may lie in people's work, and then the system that helps them is not core [@khononov2021, p. 5-6]. At a music school, what brings students in is the way of teaching. The program that stores the sheet music is supporting, and the page about the core talks about lessons.

## Where to draw the line: count what crosses it
The second half of the lesson is the boundary. A good context keeps inside it whatever changes together. You can look at this with a list of past changes and the terms each one touched. The program tries every possible division of six terms and counts how many changes cross a boundary.

```python rodar
from itertools import combinations

changes = [
    ({"route", "stop"}, 9),
    ({"stop", "courier"}, 3),
    ({"shift", "courier"}, 6),
    ({"invoice", "client"}, 7),
    ({"route", "client"}, 2),
    ({"invoice", "route"}, 1),
]
terms = sorted(set().union(*(m for m, _ in changes)))


def partitions(items):
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for k in range(len(rest) + 1):
        for together in combinations(rest, k):
            left = [x for x in rest if x not in together]
            for other in partitions(left):
                yield [{first, *together}] + other


def crossing(p):
    return sum(times for m, times in changes if not any(m <= group for group in p))


every = list(partitions(terms))
print(len(every), "possible divisions of", len(terms), "terms")


def best_up_to(largest):
    fits = [p for p in every if max(map(len, p)) <= largest]
    return min(fits, key=lambda p: (crossing(p), len(p)))


for largest in (6, 3, 2, 1):
    best = best_up_to(largest)
    print(f"up to {largest} per context: {crossing(best):2} of 28 cross", end="  ")
    print(" | ".join("+".join(sorted(g)) for g in best))
```

Notice three things. There are 203 divisions for only six terms, and with ten there would already be 115,975. One context per term makes every change cross: this is the mistake of "every table becomes a context", now with a number. And the first line is a trap. The best score of all, zero, comes from not dividing anything.

::: teorema Counting crossings never asks you to divide
Merging two contexts never increases the number of changes that cross boundaries. So, measured by that number alone, a single context is always one of the best results.
:::

::: demonstracao
A change does not cross when all its terms are in the same context. If two contexts merge, whatever was in a single one stays in a single one. So no change starts to cross, and some may stop crossing. Merging until one context is left, the number only falls or stays the same, and ends at zero.
:::

The consequence is about method. Every tool that suggests boundaries needs a **second force** pulling towards division: a size limit, a cost of understanding, a team that no longer fits. Always ask what its second force is.

Here is a small version of that force: suppose that understanding a context costs in proportion to the pairs of terms it holds, $k s^2$ for $s$ terms, and that each change that crosses costs $c$. Merging two contexts of sizes $a$ and $b$, with $x$ changes between them, saves $c\,x$ and adds $k(a+b)^2 - k a^2 - k b^2 = 2kab$. Merging pays when

$$ c\,x > 2\,k\,a\,b $$

The formula is a model, and nobody knows the constants by heart. Its shape teaches something: small contexts merge with little conversation between them, and large ones merge only with a lot. The number of crossings that justifies a merger grows with the *product* of the sizes.

## Four tests for a boundary
1. **Word.** Each important term has a single meaning on the inside.
2. **Owner.** One person or one team answers for the definition and can say no. One team may look after several contexts; two teams do not share one [@khononov2021, p. 42].
3. **Change.** Most requests fit entirely in one context.
4. **Data.** A rule that must always hold does not depend on writing to two contexts at the same time. The limit of each write is the subject of [aula:agregado].

The tests may disagree. When the word asks you to separate and the change asks you to join, start together, with two internal modules and names of their own. Dividing later is cheaper than joining things that already have two databases. Khononov says where this matters most: around the core, the part that changes most and is least understood at the start. A wide context lets you get the line wrong on the inside, where the repair costs less [@khononov2021, p. 160-161]. It is advice from experience, with no measurement in the book.

Where the map comes from matters too. Eduardo Luiz Gomes, in a dissertation at UFRN, in Brazil, starts from models of the business processes and not from the existing system. The reason: maps taken from the code or from the team's experience may not mirror the reality of the organisation. The technique was developed with real processes of the urban mobility department of the city of Natal [@gomes2020].

# quebre
## A study that says it works, read slowly
"Does domain-driven design find the right size of service?" Hulya Vural and Murat Koyuncu tested the question with two sample systems already designed that way. For each one they created a more divided version and a less divided one, and measured three things: coupling that arrives, coupling that leaves, and cohesion. In both, the original design came first [@vural2021, p. 32729-32730].

The figures for the second system are published, so the reasoning can be redone [@vural2021, p. 32728]. The article puts each measure on a scale from 0 to 1, between the worst and the best of the three versions, and then combines the measures with equal weights. The program does a simplified version, with a plain average.

```python rodar
measures = {
    "more divided": (7.84, 110.8, 1.234),
    "original": (7.45, 107.5, 1.265),
    "less divided": (7.50, 114.1, 1.266),
}
columns = list(zip(*measures.values()))


def score(values):
    parts = []
    for i, (v, column) in enumerate(zip(values, columns)):
        position = (v - min(column)) / (max(column) - min(column))
        parts.append(position if i == 2 else 1 - position)
    return sum(parts) / 3


for name, values in measures.items():
    print(f"{name:15} score {score(values):.2f}")
for name, column in zip(("arrives", "leaves", "cohesion"), columns):
    print(f"{name:8} highest and lowest differ by {100 * (max(column) / min(column) - 1):.1f}%")
```

The order is the same as the article's. Now read the last three lines. In the original measures, the worst and the best version differ by between 2.6% and 6.1%. The 0 to 1 scale turns those small differences into 0.17 against 0.99. **With three versions, there will always be a 0 and a 1, even if all three are almost equal.**

There are other limits, some of them stated by the authors themselves: there are two examples, not enough for a general rule; static analysis does not see dependencies through events [@vural2021, p. 32730-32731]. Add that both systems are teaching examples, looked after on purpose. The study shows that the original design was not bad by these measures. It does not show that the method finds the best boundary.

## What is known about the effect in practice
Ozan Özkan, Önder Babur and Mark van den Brand rebuilt part of a real product with domain-driven design and asked people what they thought. The acceptance score was 84 out of 100, and the interviews speak of code that is clearer to understand and test [@ozkan2023, p. 25-27]. The report is careful about its own limits: the group was small, and what was measured was the *perception* of the developers [@ozkan2023, p. 31]. One of the authors worked full time on the product [@ozkan2023, p. 8]. They also recommend weighing the size of the code, experience and budget before starting, because the learning load is high [@ozkan2023, p. 30].

In the same group's review of 36 studies, the core hardly appears. Few papers mention it explicitly, almost always to talk about priority [@ozkan2025, p. 31]. This is worth keeping in mind: **the most recommended part of this lesson, investing in the core, is the least studied.** It rests on experience and on an economic argument, not on measurement.

## Machines that propose boundaries
Miguel Levezinho, in a dissertation at Instituto Superior Técnico in Lisbon, used a tool that groups entities by the way the code accesses them. In a real quiz system with 46 entities, it generated about 2,000 candidate divisions. The one chosen had four groups, and one of them kept **27 of the 46 entities**, with the lowest cohesion of all (0.212). The author reads this as a sign of entanglement: those entities are hard to separate without complicating everything [@levezinho2024, p. 58-59].

Notice what the machine found and what it did not find. It found where the knot *is*. It did not say what the business wants from that knot, or whether it is core. At UNISINOS, in Brazil, Diego Pereira da Rocha compared, in eight scenarios, the division made by a semi-automatic technique with that of a person who was an expert in the application, and reports similarities and differences between the two [@rocha2018].

Language models err on the other side. In the study by Tobias Eisenreich and colleagues, the three models tested suggested *smaller* contexts than those the company used. One of the people interviewed asked what the point would be of separating two parts that depend on each other. At times the suggestion was welcome. The authors suspect their own prompt, which said to question large contexts and never to join small ones [@eisenreich2026, p. 5-7]. It is the theorem of the previous part seen from the other side: give someone only the force to divide, and they divide too much.

## Buying goes wrong as well
Kai Petersen and colleagues gathered 22 cases of companies that chose between building, buying, using open source or outsourcing. The final decision was seen as negative in nine cases, as positive in seven, and as neither in the rest [@petersen2018]. The cases were not drawn at random, and perception is not outcome. Even so, it takes the shine off the phrase "it is generic, so buy it and move on".

One of the reasons may be what was left out of the conversation. Rob Kusters and colleagues started from 26 criteria in the literature and interviewed professionals at a single company. Nine more turned up, among them the house's experience with the component and its compatibility with what already exists. The authors conclude that the list is not yet complete [@kusters2016, p. 584-586]. In a survey with 188 responses, Markus Borg and colleagues found decisions dominated by expert judgement, with functional suitability acting as the first filter [@borg2019].

::: exemplo Four costs that the label "buy" hides
Using Langlois's division between fixed costs, costs that depend on time and costs per exchange [@langlois2005, p. 7-8], the cooperative can list what it pays on top of the monthly fee for messages (the application is this lesson's):

- **once:** choosing, negotiating, writing the connection and the translation;
- **per month:** following versions, renewing the contract, keeping someone who understands the product;
- **per message:** the charge, checking failures, helping whoever did not receive it;
- **on leaving:** exporting the history and rewriting the connection for another company.
:::

# agora
::: exercicio Classify, and say what would change your mind
A neighbourhood bookshop with an online store lists: (a) recommending books after a conversation with the reader; (b) issuing tax invoices; (c) running the exchange of second-hand books, with rules of its own; (d) taking payments. Classify them and, for each one, write a fact that would make you change your answer.
:::
::: solucao
(a) Core, *if* people come back because of it. It would change if a survey showed that they come back because the shop is close to home.

(b) Generic. It would change if the bookshop started selling invoicing to other shops.

(c) Supporting: it has a rule of its own, and no product fits. It would change to core if the exchange became the reason for the visit, and to generic if a product appeared that accepted the rules.

(d) Generic. It is essential and the same for everyone. Very little would change it.

If you did not find the fact that would change the answer, you are probably defending a taste.
:::

::: exercicio Read the matrix
Three subdomains and three contexts. Enrolment appears in "old system" and in "portal". Marks appears in "old system". Grants appears in none. "Reports" is a context with no row marked. Say what to investigate first.
:::
::: solucao
Start with enrolment, which has two possible owners: if both write, there are two truths, and the damage is daily. Ask who decides when they disagree.

Then, grants. Someone does this by hand. If the school is sought after for its grants, the core lives in a spreadsheet.

"Reports" may not be a context. With no model or rule of its own, it is a reading of the others. The old system with two marks is the most common case and the least urgent, unless one of the rows is core.
:::

::: exercicio The sum with a minimum
In the return model $v x^{\beta}$, with $\beta = 0.5$, values 7, 2 and 1 and 100 days, messages need *at least* 10 days, or nothing works. What is the best split?
:::
::: solucao
Without the minimum, messages would get 1.9 days, below what is required. Since the sum is concave, the best split under the constraint puts messages exactly at the minimum, 10. That leaves 90 days for the other two, in the proportion $7^2 : 2^2 = 49 : 4$.

Routes: $90 \cdot 49/53 \approx 83.2$ days. Rota: $90 \cdot 4/53 \approx 6.8$ days. The minimum of the generic part was paid almost entirely by the core, which lost 7.5 days, against 0.6 for the rota. Whoever negotiates minimums is, in practice, negotiating with the core.
:::

::: exercicio Kappa by hand
Two people classify 20 parts. They agree on 4 as core, 5 as supporting and 6 as generic. On 3 parts, the first says core and the second says supporting. On 2, the first says supporting and the second says generic. Work out the kappa. What does the pattern of disagreement suggest?
:::
::: solucao
Equal: 15 of 20, or 0.75. Totals of the first: 7 core, 7 supporting, 6 generic. Of the second: 4, 8 and 8. Chance: $(7 \cdot 4 + 7 \cdot 8 + 6 \cdot 8)/400 = 132/400 = 0.33$. Kappa: $(0.75 - 0.33)/(1 - 0.33) \approx 0.63$.

The disagreements have a direction: the first always classifies one step above the second. It is not noise. The two use different rulers for "sets us apart". Agreeing on one example of each step settles more than arguing over the five parts.
:::

::: exercicio Qualifying-exam level
A tool divides a system by minimising $c \cdot X + k \sum_j s_j^2$, where $X$ is the number of changes that cross boundaries and $s_j$ is the size of context $j$. (a) Show that, if $c/k$ is large enough and every pair of terms appears together in some change, the optimum is one context. (b) Show that, if $c/k$ is small enough, the optimum is one context per term. (c) What does this say about the "optimal division" the tool delivers?
:::
::: solucao
Let $n$ be the number of terms.

(a) With one context, the cost is $k n^2$. Any other division separates at least one pair, and the change that contains that pair crosses, so $X \ge 1$ and the cost is greater than $c$. If $c \ge k n^2$, the single context wins.

(b) With one context per term, the cost is $cX_1 + kn$, with $X_1 \le M$, the total number of changes. Any other division has a context with at least two terms. Whole sizes that add up to $n$, with at least one greater than 1, have $\sum s_j^2 \ge n + 2$, because $s^2 - s \ge 2$ when $s \ge 2$. Its cost is at least $k(n+2)$. If $cM < 2k$, that is, $c/k < 2/M$, the maximum division wins.

(c) Between the two extremes, the answer depends on the ratio $c/k$, which somebody chose. The tool optimises, and the decision was in the parameter. Ask to see the division with $c/k$ doubled and with $c/k$ halved: the boundaries that survive both changes are the ones that deserve trust.
:::

## A research plan that fits in two months
**Question.** Does the time spent follow the declared classification?

**Method.** In three teams, ask each person, separately, to classify the parts of the system. Work out the kappa. Then classify the requests completed in the last six months, with two assessors, and compare the share of each kind with what the leadership says it invests.

**Threats to validity.** A completed request does not measure hours. The teams that agree to take part may be the ones that are already well organised. And "core" sounds like praise: record the classifications before you explain what each one implies.

# lembrar
::: debate Should the boundary of the software follow that of the teams?
The mirroring hypothesis says that ties between people tend to correspond to the technical dependencies of the work. Lyra Colfer and Carliss Baldwin reviewed 142 studies. In firms and industries, mirroring is common without being universal. In open collaborative projects, most of them software, the studies did *not* support the hypothesis [@colfer2016].

The finding most useful to this lesson is the one in the middle. In industries where technology is on the move, they consider that partial mirroring tends to be better: the boundary of what is *known* is drawn wider than the boundary of what is *done* [@colfer2016]. In terms of contexts, buying the messages does not free the cooperative from having someone who understands messages. Those who buy without understanding do not know when the supplier got it wrong.
:::

::: aberto How much does investing in the core yield?
The review by Özkan and colleagues asks future research to look more at the strategic patterns, the core among them, which appeared little in the studies [@ozkan2025, p. 47].

**How to investigate.** Question: do teams that spend a larger share on what they declared core deliver more of what clients value? Data: requests classified blind, as in the plan above, and a measure from outside, such as clients staying. Method: follow several products for a year or more and compare each with itself when the share changes. Threat: companies that are doing well have slack to invest in the core, and the arrow may point the other way.

**What would change this lesson's conclusion.** If the share of the core had no relation to anything clients notice, the classification would remain useful for deciding purchases, and the advice about where to put people would lose its footing.
:::

::: aberto When does the core stop being the core?
The classification has an expiry date, and in this search we did not find a study that measures how long it lasts. A cheap signal, suggested by this lesson: once every half-year, ask the second question again about the parts of the core. *Is it sold ready-made, and does it fit?* If the answer has changed to yes, the advantage has become a commodity. How components evolve over time is the subject of [aula:wardley].

The opposite path has another symptom. Khononov notes that a supporting part on its way to becoming core tends to hurt first in the code: the new rules stop fitting the simple design [@khononov2021, p. 171, 173].

**How to investigate.** Gather dated decisions from several companies, with the classification of the time, and mark when the first equivalent ready-made product appeared. Threat: only companies that survived keep the record.
:::
