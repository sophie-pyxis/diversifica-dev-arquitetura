# ideia
## The map is about influence, not about calls
The word "upstream" confuses people who come from system diagrams, because there the arrows show who calls whom. On a context map they show something else.

::: definicao Upstream and downstream
One group is **upstream** of another when what it does affects the success of the downstream project, and what the downstream group does has no significant effect on the upstream one [@evans2015, p. 28].
:::

Eric Evans's example is two cities on the same river: the pollution of one mainly affects the other. The definition speaks of *project success*, and that has three consequences.

**The call may go the other way.** Grants asks for the marks, so the call leaves from grants. The influence comes from marks. **Technology does not decide it.** A file sent by email and an API have the same direction of influence. **The map shows what exists.** Evans asks you to draw the terrain as it is and to leave transformations for later [@evans2015, p. 29]. A map that shows the relationship you wish for misleads the very people who need it.

## Three situations, and the relationships that fit each one
Evans distinguishes three degrees of dependence between two projects: one is upstream of the other; the two depend on each other, and neither succeeds alone; or they are free [@evans2015, p. 28]. The names taught in the lesson fit into that division.

| Situation | Relationships | Who adapts |
|---|---|---|
| mutual dependence | partnership, shared kernel | both, with joint planning |
| one upstream of the other | customer and supplier, conformist, anticorruption layer, open host service, published language | depends on the combination |
| free | separate ways | nobody |

One name is missing, and practice forces you to use it. When there is no boundary at all, only mixed models, Evans recommends drawing a line around the whole mess, calling it a **big ball of mud** and not attempting fine modelling inside. And he warns that it tends to sprawl into its neighbours [@evans2015, p. 38]. Putting that name on the map is not an insult. It is the information that only a protective layer will do there.

## The role of each side: what the formalism added
The names are not all of the same type, and a plain list hides that. Stefan Kapferer and Olaf Zimmermann, in Switzerland, turned the vocabulary into a language that a computer can check. The gain was to separate three things [@kapferer2020, p. 301-302]:

- **symmetric relationships**, in which both sides have the same role: partnership and shared kernel;
- **roles of the upstream side**: offering an open host service, publishing a language;
- **roles of the downstream side**: conforming, or protecting itself with a layer.

Customer and supplier is a special case of the upstream-downstream relationship, in which the downstream side has a say. So a single arrow can carry a role at each end: marks publishes a language, and grants protects itself with a layer. Saying only "it is an anticorruption layer" tells half the story.

They themselves point out that there is no consensus on how the patterns combine, and that the rules reflect their own interpretation [@kapferer2020, p. 302]. The work took the form of a tool in Kapferer's dissertation, which includes recovering maps from existing systems and drawing them [@kapferertese2020].

## Neighbours of this subject
The inside of a translation is in [aula:tradutor], and building the layer in front of an old system is in [aula:acl]. How a context finds its own boundary is the theme of [aula:contexto2]. The effect of team design on software is in [aula:conway], and the ways teams interact are in [aula:topologies]. What stays here is the relationship: who influences whom, and who pays.

# imagine
The river is right about direction and about indifference. The village upstream does not have to be wicked to dirty the water: it may not even know that anyone lives below.

It misleads on two points. In a river, the direction belongs to nature. Between teams, it can **turn round**. A supplier with one customer who pays half the bills discovers that water flows uphill.

And the river takes everything to everyone. Between systems, the effect of a change depends on what each one let in. The third village's filter works against what it knows. A new substance gets through. That is why the lesson's layer *stops* when an unknown code arrives, instead of letting it pass.

# preveja
## The downstream side feels it, and the upstream side does not notice
In the example, `classes` never even hears about the change in `marks`. That difference in view shows up when you ask real people.

Andrew Begel, Christopher Poile and colleagues studied, at Microsoft, a group of 300 people who made an application and depended on a platform team. They held 31 interviews and ran a survey with 775 people in the company. The application team saw the relationship as less helpful than the platform team did. The authors' explanation is the same as the lesson's: one side consumes what the other produces, has nothing to offer in return, and is left feeling that it is always asking [@begel2009, p. 1, 10].

The survey figures show how this becomes routine [@begel2009, p. 5]:

| Statement | How many people |
|---|---|
| work I depend on is changed without my knowledge, at least occasionally | 67% |
| I have to chase the people I depend on for news, frequently | 49% |
| the people I depend on tell me of their own accord, frequently | 34% |
| it is difficult to work with those teams because commitments are not aligned | 60% agree |

It is a single company, in 2009, with voluntary answers, and the interviews heard more people from the application than from the platform [@begel2009, p. 10]. The finding that matters most for the map is the asymmetry: if you are upstream and think the relationship is going well, that opinion is worth little. Ask the people downstream.

## How far a change goes
The common guess is that a change stops at the neighbour. The program follows the path. A conformist changes its own model, and so it *passes on* the change to whoever depends on it. A layer changes the translation and keeps the model.

```python rodar
context_map = [
    ("supplier", "marks", "conformist"),
    ("marks", "report card", "conformist"),
    ("marks", "grants", "layer"),
    ("report card", "portal", "conformist"),
    ("grants", "payments", "conformist"),
    ("portal", "app", "layer"),
]


def reach(source, context_map):
    change_model, change_translation, queue = set(), set(), [source]
    while queue:
        current = queue.pop()
        for upstream, downstream, relation in context_map:
            if upstream != current or downstream in change_model:
                continue
            if relation == "conformist":
                change_model.add(downstream)
                queue.append(downstream)
            else:
                change_translation.add(downstream)
    return sorted(change_model), sorted(change_translation - change_model)


model, translation = reach("supplier", context_map)
print("change their model:", model)
print("change only the translation:", translation)

protected = [(a, b, "layer" if a == "supplier" else r) for a, b, r in context_map]
model, translation = reach("supplier", protected)
print("with a layer right at the entrance:", model, translation)
```

```svg alt="The supplier changes. Marks, report card and portal, linked by conformist relationships, change their model. Grants and app, with a layer, change only the translation. Payments, downstream of grants, notices nothing" legenda="Follow the lines down. The yellow dash is a layer. The change travels wherever there is no layer and stops at the first one it meets."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 43L200 67" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M200 43L200 67"/></circle><path d="M170 101L124 125" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M170 101L124 125"/></circle><path d="M230 101L280 125" stroke="#a9b7c6" stroke-width="2.5"/><path d="M237 113h36" stroke="#facc15" stroke-width="6" stroke-linecap="round"/><path d="M104 159L104 183" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.2s" repeatCount="indefinite" path="M104 159L104 183"/></circle><path d="M104 217L104 241" stroke="#a9b7c6" stroke-width="2.5"/><path d="M86 229h36" stroke="#facc15" stroke-width="6" stroke-linecap="round"/><path d="M300 159L300 183" stroke="#a9b7c6" stroke-width="2.5"/><rect x="140" y="9" width="120" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="32" font-size="16" fill="#e6edf3" text-anchor="middle">supplier</text><rect x="140" y="67" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="90" font-size="16" fill="#e6edf3" text-anchor="middle">marks</text><rect x="44" y="125" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="104" y="148" font-size="16" fill="#e6edf3" text-anchor="middle">report card</text><rect x="44" y="183" width="120" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="104" y="206" font-size="16" fill="#e6edf3" text-anchor="middle">portal</text><rect x="44" y="241" width="120" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="104" y="264" font-size="16" fill="#e6edf3" text-anchor="middle">app</text><rect x="240" y="125" width="120" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="300" y="148" font-size="16" fill="#e6edf3" text-anchor="middle">grants</text><rect x="240" y="183" width="120" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="300" y="206" font-size="16" fill="#e6edf3" text-anchor="middle">payments</text><rect x="196" y="224" width="13" height="13" rx="3" fill="#fb8b8b"/><text x="216" y="236" font-size="15" fill="#e6edf3">changes its model</text><rect x="196" y="244" width="13" height="13" rx="3" fill="#facc15"/><text x="216" y="256" font-size="15" fill="#e6edf3">changes translation</text><rect x="196" y="264" width="13" height="13" rx="3" fill="#34d399"/><text x="216" y="276" font-size="15" fill="#e6edf3">notices nothing</text></svg>
```

The portal has no relationship at all with the supplier, and it changes its model. Payments is a conformist and feels nothing, because it depends on grants, which absorbed the change. **Being a conformist is not a decision about you alone**: you start transmitting what you receive.

The last line of the program shows the effect of a layer right at the entrance. Only marks has work to do. This holds for changes of *form*. If the school changes what "passed" means, no translation can keep the model of those who use that idea. And a layer does not protect you from the neighbour *going down*: that is the subject of [aula:cascata].

# rodar
## Where to put the layer: a cut problem
Translating at every arrow is expensive. Translating at none lets the change run. Suppose you know how much it costs to write and keep a translation at each arrow, and you want to protect some contexts from an unstable supplier. Which arrows do you choose?

Protecting a context means that *every* path from the supplier to it goes through some translation. A set of arrows with that property is a **cut**, and we are looking for the cheapest one.

```python rodar
from itertools import combinations

# arrow: (upstream, downstream), days to write and keep a translation there
cost = {
    ("supplier", "marks"): 9,
    ("marks", "report card"): 3,
    ("marks", "grants"): 4,
    ("report card", "portal"): 2,
    ("grants", "portal"): 5,
    ("grants", "payments"): 3,
}


def reaches(source, arrows):
    seen, queue = {source}, [source]
    while queue:
        current = queue.pop()
        for a, b in arrows:
            if a == current and b not in seen:
                seen.add(b)
                queue.append(b)
    return seen


def best_cut(protect):
    options = []
    for k in range(len(cost) + 1):
        for layers in combinations(cost, k):
            open_ones = [s for s in cost if s not in layers]
            if not reaches("supplier", open_ones) & protect:
                options.append((sum(cost[s] for s in layers), layers))
    return min(options)


for protect in ({"payments"}, {"portal"}, {"portal", "payments"}, {"marks"}):
    days, layers = best_cut(protect)
    print(sorted(protect), "->", days, "days:", "; ".join(" > ".join(c) for c in layers))
```

To protect the portal, the best answer is two layers, and neither touches the supplier. A single layer, at `marks > report card`, would cost 3 days and would not do: the change would arrive by way of grants. Notice too that protecting portal and payments together costs the same as protecting only the portal.

The program tries every set, which works only for small maps. For large ones there is a classic result. L. R. Ford and D. R. Fulkerson proved, in 1956, that the smallest cut between two points of a network has the same value as the largest flow that fits through it [@ford1956, p. 400]. Finding the maximum flow is fast, and the cut comes with it.

::: exemplo Checking a cut without trying them all
Think of the costs as the width of pipes. From the supplier to the portal, 2 fit through `marks > report card > portal` and 4 through `marks > grants > portal`. That is 6 in all, and the pipe `supplier > marks`, 9 wide, can take it. If 6 units manage to pass along open paths, no set of arrows costing less than 6 can close them all. Since the cut we found costs 6, it is the best one. The proof fits in one sentence, and it works for anyone who doubts the program.
:::

The model assumes that the costs of layers add up and that one translation stops everything. It answers *where*. Whether the layer is worth its price is the next sum.

## Conform or translate: the sum that decides
Let $m$ be the number of changes a year that come from upstream, $p$ the number of places in your code that use the outside model, and $h$ the hours to adjust each place. Conforming costs $m\,p\,h$ a year. A layer costs $B$ hours to build, spread over $Y$ years, plus $M$ a year to maintain, plus $t$ hours per change. The layer pays off when

$$ m\,(p\,h - t) > \frac{B}{Y} + M $$

```python rodar
def conform(changes, places, hours_per_place=2):
    return changes * places * hours_per_place


def translate(changes, build=40, years=3, keep=6, hours_in_layer=3):
    return build / years + keep + changes * hours_in_layer


print("changes/year  places  conform  translate")
for changes, places in ((1, 4), (4, 4), (4, 10), (12, 10)):
    c, t = conform(changes, places), translate(changes)
    print(f"{changes:12}  {places:7}  {c:7.0f}  {t:9.0f}")

for places in (1, 2, 4, 10):
    gain = 2 * places - 3
    text = f"{(40 / 3 + 6) / gain:.1f} changes/year" if gain > 0 else "never"
    print(f"{places:2} place(s), break-even: {text}")
```

The hours are made up; what you can reuse is the shape of the sum. With only **one** place using the model, the layer never breaks even, because each change costs more in the translation than it would cost directly. That is the layer that copies field by field. With ten places, little more than one change a year already pays for it.

The number almost nobody has is $p$, and it takes minutes to count: search the code for the names that came from outside. The sum leaves out the harm of a silent mistake, such as the grant refused in the example. When that harm is large, the layer is justified even if it loses on hours.

# linhas
## Which combinations make sense
With five marks that an upstream-downstream relationship can carry (customer with a say, open host service, published language, layer, conformist) there are 32 combinations. Kapferer and Zimmermann wrote rules to pick out the ones that make sense [@kapferer2020, p. 302-303]. The main ones make a short program.

```python rodar
from itertools import product


def faults(customer, open_host, published, layer, conformist):
    d = []
    if layer and conformist:
        d.append("protect or conform, not both")
    if customer and conformist:
        d.append("a customer has a say, a conformist does not")
    if customer and open_host:
        d.append("an open service is the same for everyone")
    return d


valid = warnings = 0
for combination in product([False, True], repeat=5):
    if not faults(*combination):
        valid += 1
        customer, _, _, layer, _ = combination
        warnings += customer and layer
print("combinations:", 2**5, " valid:", valid, " with a warning:", warnings)

print(faults(customer=True, open_host=True, published=True, layer=False, conformist=True))
```

Half are left. The two with a warning are those of a customer with a layer: possible, and unusual, because whoever has a say upstream should not need so much protection.

The reasons behind the rules teach more than the number:

- **Layer and conformist** are opposite answers to the same question. A context may use one for each neighbour, but not both for the same one.
- **Customer and conformist** exclude each other because of the say. A conformist accepts whatever comes.
- **Customer and open host service** exclude each other because of the promise. An open service is the same for everyone. Once a special field is made for one customer, it stops being open.

The third is the most debatable, and this lesson sides with caution. Many platforms have one API for everyone *and* a group of customers that influences the plan. You can say that these are two relationships with the same team. What matters is not promising both things to the same person without noticing.

## When translating for each one stops paying
With $n$ contexts that all talk to one another, each with its own model, there are $n(n-1)$ translations, one per pair and per direction. With a published language, each context translates into it and out of it: $2n$.

| Contexts | One to one, $n(n-1)$ | With a published language, $2n$ |
|---|---|---|
| 2 | 2 | 4 |
| 3 | 6 | 6 |
| 4 | 12 | 8 |
| 6 | 30 | 12 |
| 10 | 90 | 20 |

They break even at three, because $n(n-1) = 2n$ only when $n = 3$. The sum assumes that everyone talks to everyone, which is rare. Count the arrows on *your* map.

It also leaves out a price. Evans notes that using one side's internal model as the language of exchange freezes it: it can no longer change as its owner needs [@evans2015, p. 36]. The published language has to belong to nobody, with somebody to look after it.

## The map can be checked against the history
The map comes out of conversation, and conversation makes mistakes. The history of changes offers a cheap second opinion: if marks is upstream of the report card, the report card's changes should come *soon after* those of marks, and not the other way round.

```python rodar
# day on which each context changed, in a made-up half-year
changed = {
    "marks": [5, 31, 60, 92, 130, 158],
    "report card": [8, 33, 64, 95, 133, 161],
    "grants": [6, 47, 110],
    "classes": [3, 58, 128],
}


def followed(first, second, window=5):
    return sum(any(0 < b - a <= window for b in changed[second]) for a in changed[first])


def by_chance(second, window=5, days=180):
    covered_days = {b - k for b in changed[second] for k in range(1, window + 1)}
    return len(covered_days) / days


for a, b in (
    ("marks", "report card"),
    ("report card", "marks"),
    ("marks", "grants"),
    ("classes", "marks"),
):
    total = len(changed[a])
    print(f"{a} -> {b}: {followed(a, b)} of {total}", f"(by chance, {total * by_chance(b):.1f})")
```

The chance column is what gives meaning to the other one. It estimates how many changes would be followed by another within five days if the two were unrelated. From marks to report card, six out of six against one expected: the influence has a direction. On the way back, zero.

From marks to grants there is only one, close to chance, as you would expect of a team with a layer. From classes to marks, three out of three: the relationship exists, and the map says it is agreed in advance.

Two cautions. **After does not mean because of.** A shared deadline, such as the start of the school year, moves everyone. And silence misleads: a team that has given up following the supplier does not change either. Use the table to choose *which arrow to discuss first*, not to correct the map on its own.

## Sharing a piece or copying it: the sum behind the shared kernel
The shared kernel looks economical, because it avoids writing things twice. Evans treats it as an expensive intimacy: the piece should be small, and nobody changes it without consulting the other team [@evans2015, p. 31].

The price can be seen. Suppose $T$ teams, $m$ changes a year in the common piece, $w$ hours to make a change and $c$ hours that *each of the other teams* spends assessing and testing it. Shared, the piece costs $m\,(w + (T-1)\,c)$. Copied in each team, with every copy following every change, it costs $m\,T\,w$. The difference is

$$ m\,T\,w - m\,(w + (T-1)\,c) = m\,(T-1)(w - c) $$

The number of teams drops out of the decision: **sharing pays when assessing someone else's change costs less than making it again.** A tax calculation is hard to write and quick to test, and deserves to be common. A list of statuses with five words takes minutes to write and earns one meeting per alteration.

The sum assumes that the copies have to stay the same. If they *may* drift apart, copying does even better, and they were probably two concepts. That question belongs to [aula:abstracao].

## Reading a map out loud
A finished map is tested with sentences. For each arrow, complete:

1. "When ___ changes, ___ has to ___."
2. "The downstream side finds out through ___, ___ days in advance."
3. "If the downstream side asks for a change, ___ decides, and the answer usually takes ___."
4. "We agreed this on ___."

The third separates a *customer* from a *conformist* better than any definition. If nobody can complete it, the relationship is conformist, with hope. Evans describes that trap: the upstream side promises out of goodwill, the downstream side plans around the promise, and the delay lasts until it learns to live with what there is [@evans2015, p. 33].

The fourth usually stays blank. An automated test that runs on the upstream side, written together with the downstream side, fills the gap: the supplier changes without fear, and the break shows up before it leaves the house [@evans2015, p. 32]. That is the subject of [aula:contrato].

## A map to be checked, and not applauded
Célia is the technical lead across the school's four teams. She puts the conversations together, draws the map with nine arrows and posts it in the group: "what do you think?". Within an hour there are eleven replies. "Looks great!" "Very good, well done." Nobody corrects anything.

The praise is sincere, and it checked nothing at all. The question asked for an opinion of the drawing. Besides, disagreeing in public with the person who reviews your code costs a little, and agreeing is free.

In the author's practice, the map goes round **as rows**, and each row carries a label: *confirmed*, if someone on either side said so; *supposed*, if it was deduced. Each person receives only the arrows that touch their work and answers "right" or "change to".

| arrow | label | who answers | right, or change to |
|---|---|---|---|
| marks → report card, conformist | confirmed | Duda | right |
| marks → grants, with a layer | confirmed | Otto | right |
| classes → marks, customer and supplier | confirmed | Nair | right |
| report card → grants, resit notice | supposed | Otto | change: it ended last year |
| marks → grants, monthly attendance | supposed | Otto | change: it does not come from marks |
| classes → report card, class name | supposed | Duda | I do not know |

At the top, one sentence: "the comment that helps most is the one that knocks down a **supposed** row". And a date: "please answer by Friday. A row with no answer stays supposed. Silence does not confirm". Four corrections came back. The map improved more with them than with the eleven compliments.

### Why "what do you think?" does not work
People who design questionnaires know the problem: questions of the "agree or disagree?" kind pull towards agreeing. Scott Clifford and Andrew Engelhardt show that this leaning inflates positive answers and can even reverse the direction of relationships between measures [@clifford2026]. We read the abstract. The study deals with political attitudes, and the step to a map of systems is ours.

Interview research has a custom similar to Célia's, that of returning the result to the people who were heard. Linda Birt and colleagues sent a summary to 50 people, with a letter that said, in other words, that it could still change. Twenty-eight came back, or 56%. Most agreed, and a few pointed to statements that were not true of them [@birt2016, p. 16-17 of the manuscript]. Two lessons fit the map. Say that there is still time to change it. And count who did **not** answer, because the silence of part of the group is a result as well.

### The map of subjects is not the map of systems
The attendance row revealed a confusion. "Attendance" has two meanings at the school. For `classes`, it is the day's register: present or absent. For `grants`, it is the monthly percentage that keeps the benefit going. Both live in the same system, the Daybook. Célia had drawn a single box, with its name on it.

She had three ways out. Choose one meaning for everybody. Draw by system, one box per program. Or draw by **subject** and accept that one system may serve two. She took the third and made a second sheet, a small one, that says in which system each subject lives. The system will be replaced one day, and the subject remains. What is lost is the comfortable phrase "one system, one owner". How to separate the two meanings without a quarrel is the theme of [aula:linguagem].

### When a correction exposes someone
Otto had written "it does not come from marks" and stopped there. Célia went to talk to him, without the group. The percentage arrived through a spreadsheet, which he downloaded every Friday and kept on his own computer. He had been doing it for two years. "If you put that on the map, they will say I am the one at fault."

The worry was reasonable. The spreadsheet holds pupils' names, and the school has a rule about that. And without the spreadsheet, somebody would lose a grant by mistake. Otto had plugged a hole that nobody had seen.

| what to draw | for | against |
|---|---|---|
| leave it out | Otto is left in peace | the map lies about its most fragile arrow |
| "Otto's spreadsheet" | exact | becomes the name of a culprit |
| "weekly file, no agreed owner; risk: pupils' data" | states the fact and what is missing | someone will ask who downloads it, and Otto will have to answer |

Célia proposed the third and asked whether he wanted to present the row. He did: "I will show it, and ask for a direct feed from the Daybook". She told the head's office beforehand, together with Otto, because pupils' data on a personal computer does not wait for Friday's meeting. The price fell on Otto, who answered two awkward questions. The manual work ended within a month.

**Replacing a piece of the work of someone who is still on the team begins like this:** with the gap the person was covering, and only then with the rule they went round.

::: exercicio Rewrite the request
A colleague sent the map of a clinic's systems with the message: "here is the map, feel free to comment". Rewrite the request in up to five sentences, so that people correct it and do not only praise it.
:::
::: solucao
One version: "This map has 12 arrows, and 5 are my own suppositions, marked with an S. Each of you has received only the ones that touch your work. For each one, answer *right*, *change to...* or *I do not know*, by Thursday. What helps me most is knocking down a row with an S. If you cannot answer, let me know, because I will not count silence as right".

**Marking, from 0 to 5.** Asks for an answer row by row (1). Shows what is supposed (1). Accepts "I do not know" (1). Has a date and says what silence means (1). Invites people to knock rows down, without apologising for the map (1).
:::

**One step up.** A principal keeps the corrections next to the map: they show where the house's knowledge lives in one person only. A director looks at Otto's row and sees a benefit that depended on a Friday and a computer. Her question is how many other rows on the map are like that.

# quebre
## The river that flows uphill: when the consumer locks in the supplier
The definition says that downstream has no significant effect on upstream. Research shows a frequent exception.

Alexander Lercher and colleagues interviewed 17 practitioners from 11 companies about how they change their APIs. Twelve described how hard it is to convince consumers to move to the new version: there are not enough people, or nobody wants to touch what works [@lercher2024, p. 11]. Thirteen keep several versions live at the same time [@lercher2024, p. 8]. The supplier cannot switch off the old one, and the design of the API gets worse. The authors call this *consumer lock-in*, because it is the consumers who force the supplier to keep old versions going [@lercher2024, p. 15].

On the map, the arrow points down. In the work plan, half the effort goes up.

The size of the problem grows in a way that can be calculated.

::: teorema Waiting for the last consumer
If each of $n$ consumers migrates independently, with an exponential time of mean $\mu$, the mean time until *all* have migrated is $\mu\,(1 + \tfrac{1}{2} + \cdots + \tfrac{1}{n})$.
:::

::: demonstracao
The exponential distribution has no memory: whoever has not migrated yet behaves as if starting now. With $k$ consumers left, the next one to migrate takes $\mu/k$ on average, because the smallest of $k$ independent exponential times with rate $1/\mu$ is exponential with rate $k/\mu$. After that $k-1$ are left, and the reasoning starts again. Adding from $k=n$ down to $k=1$ gives $\mu\sum_{k=1}^{n} 1/k$.
:::

```python rodar
from math import exp


def mean_wait(consumers, months_each=3):
    return months_each * sum(1 / k for k in range(1, consumers + 1))


def all_within(deadline, consumers, months_each=3):
    return (1 - exp(-deadline / months_each)) ** consumers


print("consumers  until the last  all in 6 months")
for n in (1, 5, 20, 100):
    print(f"{n:9}  {mean_wait(n):6.1f} months  {100 * all_within(6, n):14.1f}%")
```

```svg alt="Bars: with 1 consumer, 3 months; with 5, 6.8; with 20, 10.8; with 100, 15.6. A dashed line marks the 3 months each one takes on average" legenda="The yellow line is the mean time of one consumer. The distance between it and the end of the bar is the extra wait the provider faces for having many."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6">consumers, and months until the last migrates</text><text x="52" y="67" font-size="16" fill="#e6edf3" text-anchor="end">1</text><rect x="62" y="46" width="51.0" height="30" fill="#6aaeff"/><text x="121.0" y="67" font-size="16" fill="#e6edf3">3.0</text><text x="52" y="107" font-size="16" fill="#e6edf3" text-anchor="end">5</text><rect x="62" y="86" width="115.6" height="30" fill="#6aaeff"/><text x="185.6" y="107" font-size="16" fill="#e6edf3">6.8</text><text x="52" y="147" font-size="16" fill="#e6edf3" text-anchor="end">20</text><rect x="62" y="126" width="183.6" height="30" fill="#6aaeff"/><text x="253.6" y="147" font-size="16" fill="#e6edf3">10.8</text><text x="52" y="187" font-size="16" fill="#e6edf3" text-anchor="end">100</text><rect x="62" y="166" width="265.2" height="30" fill="#6aaeff"/><text x="335.2" y="187" font-size="16" fill="#e6edf3">15.6</text><path d="M113 40V208" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="113" y="228" font-size="15" fill="#facc15" text-anchor="middle">mean of each one: 3</text></svg>
```

Each consumer takes three months on average, a made-up number. With 20 of them, the supplier waits almost eleven months, and the chance that all have left within six is 5.5%. The mean of each one did not change. **The last one sets the deadline.** The model is optimistic: it assumes that everyone will migrate one day, and in the study some had no intention of doing so.

## Four deadlines, four ways to split the bill
Daniel Lübke and colleagues describe strategies for those who offer an API [@lubke2019, p. 2, 4]. Seen through the map, each one shares out the cost differently (the reading in the last two columns is this lesson's):

| Strategy | Who pays more | Relationship it creates in practice |
|---|---|---|
| never switch off a published version | the upstream side | the consumer is in charge |
| guarantee it for a fixed period | both, with a date | customer and supplier, even with no meeting |
| keep two versions live | both, in rotation | open host service with notice |
| switch it off as soon as possible | the downstream side | conformist |

The last one exists. Six of the 17 people Lercher interviewed reported problems with government services, with last-minute changes and little contact. The authors explain it: the service is offered as a courtesy, with no contract behind it. And they note the irony: whoever acts like that escapes almost all the other problems on the list [@lercher2024, p. 13-14].

## Who pays is a cultural choice
Christopher Bogart and colleagues compared three open-source communities, with 28 interviews. The technical problem is the same, and the bill lands in different places [@bogart2016, p. 6-7]:

- in **Eclipse**, the value is stability, and whoever makes a change accepts high costs so as not to break anyone;
- in **R/CRAN**, the value is a consistent installation, and whoever makes a change should reach out to those affected, who have a few weeks to react;
- in **Node.js/npm**, the value is speed for those who publish, and a break is accepted when the version number announces it.

None is the right one. The study explains why copying another company's practice fails: it came with a value that was not copied along with it. Before you choose the relationship, answer: *what is expected of the upstream side, here?*

## Power, which the map does not draw
Two projects may have the same arrow and the same name, and be treated differently. Iris Figalist and colleagues studied two industrial software ecosystems, with seven interviews and two experts. Partners felt that the central company preferred the "important" ones. The central company answered that it cannot give everyone the same attention, and that partners apply pressure [@figalist2019, p. 192, 201].

"Customer" on the map means that downstream needs *enter* the upstream plan. It does not mean that all of them do. If there are ten customers, note down how the queue is decided. A customer relationship with no priority rule works as a conformist one for nine of them.

## Does the map really help? What the data do not show
Three claims have to be separated here.

**That ties between people follow technical dependencies.** There is support for this in companies. The review by Lyra Colfer and Carliss Baldwin, with 142 studies, finds the pattern often in firms and industries, and not in open collaborative projects [@colfer2016].

**That aligning the two improves quality.** Here the ground shakes. Wolfgang Mauerer and colleagues analysed 25 large open projects and found no relation between alignment and the amount of defects or of code churn, in the same period or with a delay [@mauerer2021, p. 1, 17]. They reread an influential study, by Marcelo Cataldo and colleagues, that had found an effect on the time taken to resolve requests: the coefficient of alignment there is $-0.05$, against $-0.4$ for the priority of the request. They conclude that the disagreement is more about interpretation than about data [@mauerer2021, p. 21]. The study covers only open projects, and coordination in companies may be different.

**That drawing a context map improves anything.** We did not find a measurement of this in this search. The review by Özkan and colleagues says that upstream-downstream relationships were mentioned in few studies and never analysed in depth [@ozkan2025, p. 31]. The argument for the map is still one of good sense and of accounts: it costs an afternoon, and it reveals the relationship that nobody had agreed.

::: limite The map ages
Rebecca Grinter followed three organisations in her PhD thesis, in 1996, and reached a sentence that works as a vaccine: decomposition implies *recomposition*. Dividing the system once does not end coordination; dependencies change as it evolves, and putting the parts together is continuing work [@grinter1996, p. 122-123]. A map with no date and no owner becomes decoration. Put both in the corner.
:::

# agora
::: exercicio Name what exists
For each case, say who is upstream, the relationship and the role of each side. (a) A city bus app reads the timetables from a file the council publishes, with a documented format, the same for everyone; the app uses the same field names. (b) Two teams launch together a screen that does not work without the other's service, and the service exists only for that screen. (c) The stock team takes requests from the sales team at the fortnightly meeting, and a sales test runs in the stock team's pipeline.
:::
::: solucao
(a) The council is upstream. On one side, open host service and published language. On the other, conformist.

(b) Partnership. The two succeed or fail together, even though the call goes only one way. It is the case Evans describes: the system being depended on has little value without the other.

(c) Stock is upstream, with customer and supplier. The test in the upstream pipeline is the part that turns goodwill into an agreement.
:::

::: exercicio Find the cut
The supplier points to A (cost 5) and to B (cost 4). A points to C (cost 2) and to B (cost 1). B points to C (cost 6). All are conformists. What is the cheapest set of layers that protects C? Prove that there is none cheaper.
:::
::: solucao
Candidates: closing the entrances of C costs $2 + 6 = 8$. Closing the supplier's exits costs $5 + 4 = 9$. Closing `A > C`, `A > B` and `supplier > B` costs $2 + 1 + 4 = 7$. After that, the change reaches A and stops there.

Proof: send 2 through supplier, A, C; 1 through supplier, A, B, C; and 4 through supplier, B, C. The limits are respected: `supplier > A` carries 3 of 5, `supplier > B` carries 4 of 4, `B > C` carries 5 of 6. That is 7 units. Every cut has to close that passage, so it costs at least 7. Ours costs 7.
:::

::: exercicio Is the layer worth it?
You use a supplier's model in 6 places, with 2 hours of adjustment in each. It changes 3 times a year. The layer costs 60 hours to build, should last 4 years, needs 5 hours a year of care and 2 hours per change. Does it pay? And if it lasts 2 years?
:::
::: solucao
Conforming: $3 \cdot 6 \cdot 2 = 36$ hours a year. Layer over 4 years: $60/4 + 5 + 3 \cdot 2 = 26$. It pays, with 10 hours to spare.

Over 2 years: $60/2 + 5 + 6 = 41$. It does not pay in hours. The decision depends on how long the relationship will last, a question for whoever negotiates the contract, not for whoever programs. If a silent mistake could hurt someone, add that risk before you decide by the sum.
:::

::: exercicio A deadline for switching off
An API has 12 consumers. Each one migrates with an exponential time of mean 2 months. What deadline gives a 90% chance that all have left? Compare it with the mean time until the last one.
:::
::: solucao
We want $(1 - e^{-T/2})^{12} = 0.9$. Then $1 - e^{-T/2} = 0.9^{1/12} \approx 0.99126$ and $T = -2\ln(0.00874) \approx 9.5$ months.

The mean until the last one is $2 \cdot (1 + \tfrac12 + \cdots + \tfrac1{12}) \approx 6.2$ months. Announcing the mean as the deadline would leave someone behind four times in ten: $(1 - e^{-3.1})^{12} \approx 0.58$, that is, 42% failure. A deadline is chosen by the tail, as in [aula:cauda].
:::

::: exercicio Qualifying-exam level
A company wants to measure the "health" of a map by the number of contexts that change their model when a context drawn at random changes. (a) Show that replacing a conformist relationship with a layer never increases this measure. (b) Give a map in which that replacement does not reduce it. (c) Explain why minimising the measure leads to a bad recommendation, and propose a repair.
:::
::: solucao
(a) For a fixed source, the measure counts the contexts that can be reached along paths made only of conformist arrows. Replacing an arrow with a layer removes that arrow from the propagation graph and adds none. Every path that remains already existed, so the reachable set can only shrink or stay the same. This holds for each source, and so for the average over them.

There is one detail: this is about the problem being *measured*. The number of contexts that change their *translation* may go up.

(b) A points to B and to C; B points to C; all conformist. Replace `A > C` with a layer. From A, C can still be reached through B. From B, nothing has changed. The measure stays the same, and someone paid for a useless translation.

(c) The minimum is zero, with a layer at every arrow: it is the most expensive map of all. The measure ignores the cost of translation. Repair: minimise the sum of the yearly cost of the layers and the expected cost of the changes that spread, each source with its own frequency. A second, more modest repair: fix the budget for layers and ask which set protects the most within it.
:::

## A research plan that fits in six weeks
**Question.** Do the two ends of an arrow give the relationship the same name?

**Method.** Choose ten pairs of teams with a known dependency. Give both ends, separately, the list of relationships with one example sentence each, and ask for three things: the name, who decides when a change is requested, and the last time a change arrived without notice. Work out the agreement. Compare the pairs that disagree with those that agree on the number of breaks recorded in the last twelve months.

**Threats to validity.** Ten pairs cannot support statistics: treat it as a study of cases. Someone who remembers a recent break tends to give the relationship a worse name, so ask for the name before you mention breaks. And the upstream team may answer as it wishes things were.

# lembrar
::: debate Collaborate more or depend less?
When a relationship hurts, there are two opposite pieces of advice, and both have evidence.

**Bring the teams closer.** Fourteen of the 17 people Lercher heard work closely with those who consume the API, with previews, conversation and joint testing [@lercher2024, p. 9]. In the Microsoft survey, 88% think that personal contact with the team they depend on helps [@begel2009, p. 7].

**Move the systems apart.** The same study by Lercher gives the excess a name: *tight organisational coupling*. Close collaboration shifts the effort to meetings and creates knowledge that lives in a few people's heads [@lercher2024, p. 14-15].

The way out is not the middle of the road for everything. Collaborating costs per *change*; separating costs once and per year. With few changes and few consumers, talking is cheaper. When both numbers grow, a published language, with a deadline and a test, replaces the conversation. It is the same shape as the sum for the layer, now in hours of meetings.
:::

::: aberto How do you warn those who depend on you?
In Lercher's study, all 17 people reported informal channels, and 7 did not know for certain who their consumers were [@lercher2024, p. 10, 12]. The authors propose two lines of research: automating the analysis of a change's effect, and finding a way of communicating that works between teams [@lercher2024, p. 15].

**How to investigate.** Question: does a notice generated for each consumer, with only the fields it uses, make it migrate sooner than a general notice? Data: call records, which show who uses what. Method: assign consumers at random to the two kinds of notice at the next change and compare the time to migrate. Threat: there are few consumers per API; several would have to be combined. Another: those who receive the tailored notice may tell the others.
:::

::: aberto Can people recognise the relationships on the map?
The review by Özkan and colleagues asks for more research on the strategic patterns, upstream-downstream relationships among them [@ozkan2025, p. 47]. Kapferer and Zimmermann say there is no consensus on how they combine [@kapferer2020, p. 302]. If not even people in the field agree, a map may give a false sense of precision.

**What would change this lesson's conclusion.** A study in which different teams, faced with the same cases, chose names almost at random. In that case it would be worth replacing the names with the four sentences in the line-by-line part, which ask for facts. The research plan above is a first step.
:::
