# ideia
## Each principle repairs damage done by the one before
The four principles usually appear as a list, recited like the seasons of the year. In Zhamak Dehghani's text they form a chain. The second exists because of what the first provokes, and so on down the line [@dehghani2020].

Start with the pain. A central team receives requests from the whole organisation and does not know anyone's subject. The first answer is **ownership by domain**: whoever understands enrolment looks after enrolment data. It closes the distance between the data and the person who understands it. It creates something else. There are now many places holding data, each thinking of itself, and the author herself warns that the old problem of silos would get worse.

Hence the second, **data as a product**. The area now has customers, and answers to them. That deals with the isolation. But publishing well is work: storing, transforming, documenting, watching. These are specialised skills, hard to repeat in every area, she says.

So along comes the **self-serve platform**, which does once what everyone would repeat. It deals with the cost. And it leaves one last problem: many well-made products that do not fit together. **Federated computational governance** agrees what has to be the same and hands the enforcement to the platform.

```svg alt="Four boxes joined by arrows. Ownership repairs distance and creates silos. Product repairs the silos and creates cost. Platform repairs the cost and creates pieces that do not fit. Rules repair the fit" legenda="Read from top to bottom. On the left, the principle. On the right, the damage it leaves for the next one. Stop on any step and you are left with that step's damage."
<svg viewBox="0 0 400 342" font-family="system-ui"><rect width="400" height="342" fill="#0f1419"/><rect x="12" y="12" width="132" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="78" y="48" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">ownership</text><text x="162" y="38" font-size="15" text-anchor="start" fill="#e6edf3">repairs: distance</text><text x="162" y="62" font-size="15" text-anchor="start" fill="#fb8b8b">leaves: silos</text><path d="M78 74V88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 97l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="98" width="132" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="78" y="134" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">product</text><text x="162" y="124" font-size="15" text-anchor="start" fill="#e6edf3">repairs: the silos</text><text x="162" y="148" font-size="15" text-anchor="start" fill="#fb8b8b">leaves: cost in every area</text><path d="M78 160V174" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 183l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="184" width="132" height="60" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="78" y="220" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">platform</text><text x="162" y="210" font-size="15" text-anchor="start" fill="#e6edf3">repairs: the cost</text><text x="162" y="234" font-size="15" text-anchor="start" fill="#fb8b8b">leaves: pieces that do not fit</text><path d="M78 246V260" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M78 269l-6 -10h12z" fill="#a9b7c6"/><rect x="12" y="270" width="132" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="78" y="306" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">rules</text><text x="162" y="296" font-size="15" text-anchor="start" fill="#e6edf3">repairs: the fit</text><text x="162" y="320" font-size="15" text-anchor="start" fill="#fb8b8b">leaves: who writes the rule?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M78 74V266"/></circle></svg>
```

The chain explains why "when one is missing, the others lose strength", the sentence this lesson opened with. It also hands you a test. If someone proposes adopting only the beginning, ask about the damage that will go unrepaired, and who will live with it.

::: definicao Data mesh, in this lesson
An arrangement of **responsibilities** over analytical data in which those who know the subject publish the data and answer for it, treat other areas as customers, use a shared platform so as not to build everything alone, and follow a few rules agreed by all and applied by the machine. It is a way of organising people and decisions. No program delivers it ready-made.
:::

The word "analytical" narrows things a good deal. Dehghani separates the data that makes the service run, such as the enrolment typed a moment ago, from the data that tells the story of the service over time. The proposal deals with the second kind, and recommends keeping the two concerns apart for now [@dehghani2020].

## "Necessary and sufficient" is a bet, and you can argue with it
The author wrote that she intended the four to be, together, necessary and sufficient [@dehghani2020]. The phrase comes from logic and promises two rather strong things.

- **Necessary:** if one is missing, the promise of growing with quality is not kept.
- **Sufficient:** if all four are there, it is kept, with no need for a fifth.

Notice the verb: *intended*. It is the designer's intention, not the finding of a study. To knock down the first half, one organisation that grew well without one of the four would do. To knock down the second, one that had all four and stalled for another reason, such as a shortage of people or a board that changed its mind.

Those who went into the field came back with answers that do not agree.

| Source | What it says about the four together | Where it speaks from |
|---|---|---|
| Dehghani, 2020 | Necessary and sufficient together, by intention | Author of the proposal, then at a consultancy [@dehghani2020] |
| Bode and others, 2024 | Interviewees value the combination. Made to choose, they put ownership and product first | 15 interviews [@bode2024, p. 8] |
| Winter and Hackl, 2025 | All of them adopt the principles, in different ways and to different degrees | Ten large Swiss organisations [@winter2025, p. 1] |
| Blohm and others, 2024 | Product, mesh and data fabric can exist apart; the full potential would come from combining them | Conceptual paper, no measurement [@blohm2024, p. 645] |
| Goedegebuure and others, 2024 | There are organisations the mesh does not suit | 114 practitioner texts [@goedegebuure2024, p. 17] |

Winter and Hackl add an observation that cools both sides. They record that actual implementations of the mesh are lacking, and that the analysis therefore has to go deeper [@winter2025, p. 12]. If almost nobody has all four in full, almost nobody has tested whether they are enough.

This lesson's position: treat the four as **complementary**, a word with a precise meaning that we will put into numbers in "Watch it unfold". Complementary is less than necessary. You can have a part and harvest something. What changes is how much each part yields without the others.

## Decentralising one thing tends to require centralising another
"Data mesh means decentralising data." The sentence is half right. Robert Winter and Tobias Hackl propose drawing the question on two axes: **who writes the rule** and **who carries it out** [@winter2025, p. 10]. Each organisation is a point on that map, and can move in different directions on each axis.

```svg alt="Map with two axes. Horizontally, who carries it out, from the centre to the areas. Vertically, who writes the rule, from the areas to the centre. The classic warehouse sits where everything is central; the mesh, where the rule is shared and the areas carry it out; islands, where everything belongs to each area" legenda="The mesh moves to the right and stays at the top. Move to the right and down at the same time and you reach the islands. The lesson's drawing, with Winter and Hackl's axes."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="64" y="20" width="160" height="110" fill="#17202c" stroke="#3b4a5c"/><rect x="224" y="20" width="160" height="110" fill="#173a30" stroke="#34d399" stroke-width="3"/><rect x="64" y="130" width="160" height="110" fill="#17202c" stroke="#3b4a5c"/><rect x="224" y="130" width="160" height="110" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="144" y="62" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">classic</text><text x="144" y="84" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">warehouse</text><text x="304" y="54" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">mesh</text><text x="304" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">shared rule,</text><text x="304" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">areas' hands</text><text x="144" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">rare: the centre</text><text x="144" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">carries out each</text><text x="144" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">area's rules</text><text x="304" y="180" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">islands</text><text x="304" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">each for itself</text><text x="144" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">the centre</text><text x="304" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">the areas</text><text x="224" y="284" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">who carries it out</text><text x="32" y="80" font-size="15" text-anchor="middle" fill="#a9b7c6">centre</text><text x="32" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">areas</text><text x="8" y="14" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">who writes the rule</text><path d="M186 116H252" stroke="#facc15" stroke-width="3" fill="none"/><path d="M262 116l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M186 116H254"/></circle></svg>
```

For the authors, a by-the-book mesh sits in the corner where the areas carry things out and the rule is central or agreed [@winter2025, p. 12]. Decentralise both and you do not reach the mesh. You reach the archipelago many companies are trying to leave.

They visited ten large Swiss organisations, among banks, insurers, industry and energy. The finding contradicts the slogan: governance was becoming **more** central, and ownership, for the most part, stayed where it was, according to each one's regulation and context [@winter2025, p. 1]. The theory of sharing decisions between the centre and the areas is in [aula:federar], and we will not redo it here.

## What it promises, and what belongs to the neighbours
| Question | Where it is |
|---|---|
| Does the organisation have the conditions for the four principles? | This lesson |
| What makes a set of data a product? | [aula:dataproduct] |
| Which rules does the platform apply, and how, across thirty domains? | [aula:sdlake] |
| What kind of team looks after the platform? | [aula:topologies] |
| Who answers for the use, the product and the queue? | [aula:donosdados3] |
| Why do systems end up shaped like the teams? | [aula:conway] |

Two neighbours cause confusion all the time. The **lakehouse** is a way of storing and processing, and can serve one central team or thirty areas. The **data fabric** bets on automating integration from the descriptions of the data. Blohm and others sum up the difference in emphasis: the fabric looks after supply, the product looks after consumption, and the mesh tries to join the two ends with rules of organisation [@blohm2024, p. 647]. None rules out the others.

And there is an origin that helps with the vocabulary. In the book Dehghani signs with Neal Ford, Mark Richards and Pramod Sadalage, the mesh appears as a relative of microservices, applied to analytical data [@ford2021, p. 389]. Anyone who has split systems into services will recognise the gain and the bill: each piece moves alone, and joining the pieces becomes somebody's work.

# imagine
## The garden is right about the water and hides who pays for it
**Where it is right.** Each family knows its own bed. The water, the tools and the three rules are shared, and without them each would dig a well. It is the chain of principles in miniature.

**Where it misleads.** One bed's tomatoes do not have to match another bed's cabbages. Data does. Knowing who is enrolled becomes valuable when you join it to who caught the bus. In a garden, a careless neighbour spoils little of yours. In a mesh, one badly written student number spoils everyone's sum, in silence.

**What it hides.** Somebody pays the water bill every month, and that person grows nothing. At the garden meeting, families show their tomatoes. Nobody shows the pipe. Keep that picture for the day the platform competes for money with a project that makes a good photograph. The story also leaves out what becomes of the gardener who looked after everything before the beds were divided.

# preveja
## "The queue stops growing, so the problem is over"
The first pass did the sum for the rate: with enrolment and transport out, 11 requests arrive and the centre handles 15. The queue stops growing. One question is missing, and almost every plan forgets it. **What about the requests already waiting?**

In four months of waiting for a decision, 36 were left behind. The new slack is $15 - 11 = 4$ a month. The old queue takes $36 / 4 = 9$ months to disappear. The education secretary, who approved a six-month trial, will look at the end and see people still waiting.

Now add the price the decision itself declared: half of one person's time to support the two areas. Suppose the team has five people and each handles three requests a month. Half a person is a request and a half. Capacity falls to 13.5, slack to 2.5, and the old queue takes more than 14 months.

```svg alt="Chart of the waiting queue over fifteen months, starting at 36. Ignoring the support work, it reaches zero in month 9. With the support for the areas, it reaches zero after month 14. A vertical line marks the end of the trial, in month 6, with 12 and 21 requests still waiting" legenda="The dashed line is the end of the trial. Compare where the two lines stand on that day. The plan is working in both, and neither has reached zero. The lesson's own sum, with invented numbers."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M48 30V216H382" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="40" y="221" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="40" y="163.4" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="40" y="105.8" font-size="15" text-anchor="end" fill="#a9b7c6">24</text><text x="40" y="48.2" font-size="15" text-anchor="end" fill="#a9b7c6">36</text><text x="48" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="112.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="177" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="241.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="306" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="370.5" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><path d="M177 34V216" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="185" y="46" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">end of trial</text><path d="M48 43.2L241.5 216" stroke="#6aaeff" stroke-width="3.5" fill="none"/><path d="M48 43.2L357.6 216" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><circle cx="177" cy="158.4" r="6" fill="#6aaeff"/><circle cx="177" cy="115.2" r="6" fill="#fb8b8b"/><text x="167" y="176.4" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">12</text><text x="189" y="109.2" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">21</text><text x="215" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">months</text><path d="M20 278H48" stroke="#6aaeff" stroke-width="4"/><text x="56" y="283" font-size="15" text-anchor="start" fill="#6aaeff">ignoring the support work</text><path d="M20 302H48" stroke="#fb8b8b" stroke-width="4"/><text x="56" y="307" font-size="15" text-anchor="start" fill="#fb8b8b">with half a person supporting</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">requests waiting</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M48 43.2L357.6 216"/></circle></svg>
```

None of this condemns the choice. It changes what you promise. "In six months the queue will have fallen from 36 to about 21, and both areas will be up and running" is a sentence that survives the review meeting. "We will get rid of the queue" does not.

## "Half the design gives half the result"
A tight budget suggests doing two principles now and two later. The intuition is one of proportion: half the spending, half the gain. For things that complete one another, proportion fails. One shoe costs half the pair and does not take you half the way.

That does not mean "all or nothing". It means the value of each part depends on those already there, and that order matters. It is the subject of the next section, and of the fight in the section on what goes wrong.

## "Whoever wants ownership most should get it first"
Aline, in attendance, was ready to start the next day. Willingness counts, and it is not always born in the areas: in the young companies in the study by Bode and others, the change tended to be driven from the top, with strong support from management [@bode2024, p. 15].

But willingness has reasons, and it pays to ask which. Sometimes the area wants ownership because it waits three weeks for a report. Sometimes it wants it because that data **measures the area itself**, and whoever publishes it decides what shows. The second reason can live alongside the first, in the same honest person. Come back to this when you meet Zulmira.

## "Once we adopt it, governance shrinks"
If the areas look after their own data, the centre should get smaller. The ten Swiss organisations were going the other way, with more central rules [@winter2025, p. 1]. It makes sense when you think about fit: the more hands publish, the more it matters that all of them write the student number the same way. What shrinks is the centre that **does**. The centre that **agrees** grows, at least for a while.

# rodar
## Sixteen combinations, and almost all of them lose
Four principles, each present or absent, make $2^4 = 16$ combinations. Let us give hours to all of them. The numbers are invented; what matters is the shape of the sum.

Count the balance of hours a month. Alone, each principle costs more than it returns.

| Principle alone | Monthly balance | Why |
|---|---|---|
| Ownership | −8 per area | The area learns and builds everything by itself |
| Product | −6 per area | Documenting, promising and answering customers |
| Rules | −4 per area | Meetings, and checking done by hand |
| Platform | −40, once | Building and running it, whether it serves one area or ten |

Now the pairs. When two principles meet, one makes the other cheaper or more useful.

| Pair | Gain per area | What happens |
|---|---|---|
| Ownership and platform | +18 | The area stops building plumbing |
| Product and rules | +10 | The products can be joined |
| Product and platform | +8 | Publishing takes a day |
| Ownership and product | +6 | Whoever knows the subject writes the description |
| Rules and platform | +6 | The machine checks instead of a meeting |
| Ownership and rules | +2 | Less doubt about who decides |

The balance of a set is the sum of the single values plus the sum of the pairs present. The program works out all sixteen, for two areas.

```python rodar
from itertools import combinations

ALONE = {"ownership": -8, "product": -6, "rules": -4}
PAIR = {
    ("ownership", "platform"): 18,
    ("product", "rules"): 10,
    ("product", "platform"): 8,
    ("ownership", "product"): 6,
    ("rules", "platform"): 6,
    ("ownership", "rules"): 2,
}
ALL = ("ownership", "product", "rules", "platform")


def balance(group, areas):
    total = -40 if "platform" in group else 0
    total += areas * sum(ALONE.get(p, 0) for p in group)
    for (a, b), gain in PAIR.items():
        if a in group and b in group:
            total += areas * gain
    return total


rows = []
for k in range(5):
    for group in combinations(ALL, k):
        rows.append((balance(group, 2), " + ".join(group)))
for value, name in sorted(rows, reverse=True):
    print(f"{value:+4d}  {name or 'nothing'}")
```

Only one combination sits above zero: all four. Ten sit below −10, and among them is "ownership + rules", at −20, the favourite of anyone who wants to change the organisation chart without spending on technology. Keep that pair in mind.

An honest detail sits in the middle of the list. "Product + rules", with no ownership in the areas and no platform, breaks even at zero, the same as doing nothing. It is the central team learning to promise and to standardise better. With other numbers, quite plausible ones, it would turn positive, and would be the right advice for many organisations.

## Whoever accepts only what already pays never leaves the spot
Imagine a prudent director. Her rule: "I approve one principle at a time, and only if the balance improves this quarter". All four are negative alone. She turns down all four, rightly each time, and stays at zero for good. The +24 combination is there, and no path made of profitable steps reaches it.

::: teorema Gains that only add up create a valley at the entrance
Suppose every pair of principles has a gain greater than or equal to zero. (a) The more principles already exist, the greater or equal is the gain from adding one more. (b) If each one alone loses and the complete set gains, every path from the empty set to the complete one passes through a negative balance.
:::

::: demonstracao
(a) Adding principle $x$ to a set $S$ yields $a_x + \sum_{y \in S} b_{xy}$, where $a_x$ is the balance of $x$ alone and $b_{xy} \ge 0$ is the gain of the pair. If $S$ grows, the sum gains terms that are not negative. (b) The first step of any path goes from the empty set, with a balance of zero, to a set with a single principle, which is negative by hypothesis.
:::

The proof is short and the message is practical. **The valley exists in any order. What you choose is how deep it is.** With two areas and these numbers, starting with the platform takes the balance to −40 before it improves. Starting with rules, following with product and ownership and leaving the platform until last never goes below −8.

```svg alt="Two paths from zero to a balance of plus 24. The one starting with the platform falls to minus 40, then minus 20 and minus 4. The one starting with rules falls to minus 8, returns to zero twice and rises to 24" legenda="Both paths arrive at the same place. The lower one needs somebody to defend, for months, an expense of 40 hours with no result. Invented numbers."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M48 86H384" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="91" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="42" y="38.2" font-size="15" text-anchor="end" fill="#a9b7c6">+24</text><text x="42" y="179" font-size="15" text-anchor="end" fill="#a9b7c6">−40</text><path d="M56 86L134 174L212 130L290 94.8L368 33.2" stroke="#fb8b8b" stroke-width="3.5" fill="none"/><path d="M56 86L134 103.6L212 86L290 86L368 33.2" stroke="#34d399" stroke-width="3.5" fill="none"/><circle cx="56" cy="86" r="5" fill="#fb8b8b"/><circle cx="134" cy="174" r="5" fill="#fb8b8b"/><circle cx="212" cy="130" r="5" fill="#fb8b8b"/><circle cx="290" cy="94.8" r="5" fill="#fb8b8b"/><circle cx="368" cy="33.2" r="5" fill="#fb8b8b"/><circle cx="56" cy="86" r="5" fill="#34d399"/><circle cx="134" cy="103.6" r="5" fill="#34d399"/><circle cx="212" cy="86" r="5" fill="#34d399"/><circle cx="290" cy="86" r="5" fill="#34d399"/><circle cx="368" cy="33.2" r="5" fill="#34d399"/><text x="146" y="182" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">−40</text><text x="132" y="76" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">−8</text><text x="224" y="146" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">−20</text><text x="56" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="212" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="290" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="368" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="212" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">principles already adopted</text><path d="M14 250H40" stroke="#34d399" stroke-width="4"/><text x="48" y="255" font-size="15" text-anchor="start" fill="#34d399">rules, product, ownership, platform</text><path d="M14 274H40" stroke="#fb8b8b" stroke-width="4"/><text x="48" y="279" font-size="15" text-anchor="start" fill="#fb8b8b">platform, ownership, product, rules</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 86L134 174L212 130L290 94.8L368 33.2"/></circle></svg>
```

This agrees with an observation from people who sell and implement the idea. In a 2026 stocktaking, the consultancy where the term was born lists, among common mistakes, building the perfect platform before proving any value [@thoughtworks2026]. It is the opinion of an interested party, and it points the same way as the sum.

::: limite What these numbers do not license
The hours were invented, and the best order changes with them. If the platform saves only 6 hours per area instead of 18, the balance of the four with two areas falls from +24 to zero. The model looks only at pairs, ignores the time it takes to learn and assumes the gains are the same in every area. It is there to make the meeting say **where** each gain would come from. It is not there to predict yours.
:::

## Deep in a few areas beats shallow in all of them
With the same numbers, compare four proposals for the council.

| Proposal | Sum | Balance |
|---|---|---|
| Ownership and rules, in all four areas | $4 \times (-8 - 4 + 2)$ | −40 |
| All four principles, in one area | $32 - 40$ | −8 |
| All four principles, in two areas | $2 \times 32 - 40$ | +24 |
| All four, in all four areas, two of which have no data people | $2 \times 32 + 2 \times 0 - 40$ | +24 |

The 32 is what each area yields with all four present: −18 from the principles alone and +50 from the six pairs. In the last row I assumed that taking on ownership with no data people costs 40 hours instead of 8, between learning, getting it wrong and calling for help. The two unprepared areas then yield zero. The council would make twice the change to arrive at the same place.

The first pass's conclusion comes out stronger by another route: **breadth without depth costs more than nothing**. It depends on the platform being an expense that does not grow with the areas. The next question, how many areas justify building one, is in [aula:topologies] and [aula:sdlake].

::: experimento Redo it with your own pairs
Take the two tables and rub out the numbers. With three people from your organisation, fill them in separately, using only −, 0, + or ++. Compare. Where the sheets differ, you have a conversation to hold. The pair where most people write zero is the one the project is assuming without proof.
:::

# linhas
## What changes hands when ownership changes
"Enrolment takes on its own data." The sentence fits in the minutes and hides six transfers. If the minutes do not say which ones took place, each side will assume the ones that suit it.

| What passes to the area | Sign that it has passed | If it is left behind |
|---|---|---|
| The analytical data, with its history | The data's address belongs to the area | The area owns a copy |
| The description | Enrolment writes what "enrolled" means | The meaning lives with people who do not know it |
| The program that transforms it | The area changes and publishes without asking | Every fix goes back into the queue |
| The answer to whoever uses it | The phone that rings is Davi's | Noemi goes on answering |
| The time of whoever does it | Something came off Davi's list | Ownership is Saturday work |
| The right to say no | Davi has already turned down a request | The area has become a counter |

The original text speaks of the first three: data, description and processing travel together with the domain [@dehghani2020]. The last three are this lesson's, and they are the ones organisations forget. Among the people Bode and others listened to, some said that publishing for others was seen as extra work, with nothing in return [@bode2024, p. 11]. If you take nothing off Davi's list, that is exactly what you are asking for.

## A domain is not a department
When dividing ownership, it is tempting to copy the organisation chart. Sometimes it works. Two questions show when it does not.

**Where does this data come from?** The book by Ford and others separates three kinds of product in the mesh: the one that sits **next to the source** and exposes what an area does; the one that **aggregates** data from several sources; and the one **made to measure** for a use [@ford2021, p. 391-392]. The list of enrolled students is the first kind. "Students at risk of dropping out", which joins enrolment, attendance and transport, is the second. Nobody is born its owner. If the decision stays implicit, the central team inherits all the aggregates and becomes the warehouse again, under another name.

**Who understands the system?** Some teams are aligned with no business at all, such as the one maintaining the large management system. The people able to get data out of it are few, and spreading them across the areas leaves each area with a fraction of a person. Write the exception down instead of pretending it does not exist: "data from the management system is extracted by the centre; the meaning belongs to each area".

The consultancy that popularised the term describes the false domain precisely: the IT department renames its own teams after the systems, and nobody from the business joins [@thoughtworks2026]. The test fits in one question: **if the domain's name is the name of a program, who from the business answers for it?**

## The platform exists when Davi publishes without knowing anyone
Dehghani describes the platform in planes, according to who uses it. One plane looks after infrastructure. Another is the door for whoever develops the product, who states what they want without assembling the parts. A third looks at the whole mesh: finding a product, seeing where it came from [@dehghani2020].

The size of this is alarming. Tom van Eijk and others catalogued the design decisions for such a platform from 43 industry texts and six interviews. For the lowest layer alone, the table has dozens of parts, from connectors to quality checkers [@eijk2024, p. 1 and 5]. Nobody builds all that for two areas in six months, and nobody needs to.

The council needs a path that is complete and narrow. Four verbs serve as a guide.

| Verb | Minimum for Davi and Tomás | Can wait |
|---|---|---|
| **Publish** | A ready template, to copy and fill in | Several formats |
| **Check** | The three rules, at the moment of publishing | Rules for each area |
| **Find** | A page with the products and who answers for them | Clever search |
| **Go back** | Undo the last publication | Full history |

The fourth verb is the one that gives courage. Someone who knows they can undo will publish on a Thursday. Someone who does not know waits for Noemi. How to measure whether the platform already works, by the autonomy of its users, is in [aula:plataformatime].

## The fourth principle changes what counts as success
Dehghani's text has a table comparing the old governance with the new. Two rows deserve a pause [@dehghani2020].

One is about the **role**. The central group stops guaranteeing quality and starts defining **what counts** as quality. The area measures. The platform watches.

The other is about the **measure**. Success used to be the volume of tables governed. It becomes the number of connections between products, that is, how far a piece of data is used by people who did not make it. It is a deep swap. A dashboard showing "214 products published" measures the old habit with the new vocabulary. What matters is how many of them somebody from another area opened this week, and for what.

Which rules fit in the machine and which still call for a person is the subject of [aula:normacodigo] and [aula:sdlake]. Here is only a warning from a real case. At the Norwegian labour and welfare body, the research team pointed out a friction between the idea of opening products to everyone, so as to discover new uses, and European data protection law, which asks for the minimum of data and a stated purpose [@vestues2022, p. 13]. Brazilian law has similar principles, dealt with in [aula:lgpd]. "Data within everyone's reach" is a line from a presentation. The fourth principle also exists so that nobody takes it literally.

## A sheet of evidence, instead of a maturity score
This lesson's goal is to check conditions. A score from 1 to 5 checks nothing, because each person gives the score their mood suggests. The sheet asks for one **fact** per principle, and shows the most common disguise.

| Principle | A fact that convinces | Common disguise | Question |
|---|---|---|---|
| Ownership | A change published by the area, asking nobody, in the past month | A name on the organisation chart | What came off this person's list? |
| Product | Somebody from outside used it, complained and got an answer | A renamed table | When did a customer change the product? |
| Platform | A new person published on day one, with the page alone | A signed software contract | Whom did they have to call? |
| Rules | A publication refused by the machine, with the reason | A forty-page document | Show me the latest refusal |

The last row surprises people. A rule that has never refused anything may be a sign of excellent areas, and is usually a sign that it is not switched on. Ask to see.

Filled in for Vila Aurora before the trial, the sheet would say: ownership, no fact; product, none; platform, none; rules, three sentences in the minutes. That is no disgrace. It is the starting line, dated, to compare with six months from now.

## Three questions before the sheet: do you need it, can you, are you ready?
Before measuring conditions there is an order, proposed by this lesson: first the **need**, then the **ability** to change, and last the **preparedness**. It protects you from an expensive mistake, which is preparing with great care for an unnecessary change. The advice from Bode and others points the same way: examine the current arrangement, its defects and the size of the organisation thoroughly before deciding [@bode2024, p. 13]. Some interviewees described the opposite: companies looking at the mesh because of fashion [@bode2024, p. 10].

For the need, the review by Goedegebuure and others offers a useful reverse side. The industry's own texts recognise four situations in which the mesh may not fit [@goedegebuure2024, p. 17]:

- the organisation has no multi-skilled teams attached to business areas;
- data governance is immature, with no automated checking at all;
- nobody there knows how to build the platform;
- there are few sources and few uses.

Read it again with Vila Aurora in mind. It fails on at least two. That is why the first pass decided on two areas and six months, rather than a programme. And it is why refusing also has to be a possible answer.

## Twenty-five years earlier, a steel line had already asked this question
If the principles complete one another, why do organisations adopt pieces? Casey Ichniowski and Kathryn Shaw asked this about something else, in a place where it could be measured. They visited nearly identical steel finishing lines in the United States and studied working practices: teams, training, pay linked to quality, rotation, job security [@ichniowski1995, p. 3-4].

The likeness between the lines is what gives the study its strength. The product and the machine are the same. What varies is how people work. The measure is clean too: the share of scheduled time in which the line is actually running.

| Set of practices | Time running, approximate | Share of the 36 lines in 1992 |
|---|---|---|
| None of the new ones | 88% | 17% |
| Regular talks, and teams on paper | 90.5% | 42% |
| Many, but not all | 91.6% | 31% |
| All | 94.2% | 11% |

The numbers are on pages 14 to 18 of the paper [@ichniowski1995, p. 14-18]. Each step is worth something. The whole staircase is worth more. And only one line in nine had got there.

```svg alt="Bars with the share of the 36 lines in each set of practices: none, 17 per cent, running 88 per cent of the time; a few, 42 and 90.5; many, 31 and 91.6; all, 11 and 94.2" legenda="Bars: how many lines are on each step. On the right: how much the line runs. The best step is the least populated. Data from Ichniowski and Shaw, 1995."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">practices</text><text x="96" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">share of lines</text><text x="388" y="24" font-size="15" text-anchor="end" fill="#a9b7c6">time running</text><text x="12" y="62" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">none</text><rect x="96" y="44" width="68" height="26" rx="5" fill="#a9b7c6"/><text x="172" y="63" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">17%</text><text x="388" y="63" font-size="16" text-anchor="end" fill="#a9b7c6" font-weight="700">88%</text><text x="12" y="108" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">a few</text><rect x="96" y="90" width="168" height="26" rx="5" fill="#6aaeff"/><text x="272" y="109" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">42%</text><text x="388" y="109" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">90.5%</text><text x="12" y="154" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">many</text><rect x="96" y="136" width="124" height="26" rx="5" fill="#c084fc"/><text x="228" y="155" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">31%</text><text x="388" y="155" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">91.6%</text><text x="12" y="200" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">all</text><rect x="96" y="182" width="44" height="26" rx="5" fill="#34d399"/><text x="148" y="201" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">11%</text><text x="388" y="201" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">94.2%</text></svg>
```

Why did the others not copy? The **new** lines were born with almost everything. The **old** ones hardly ever leapt. They changed this or that at the margin, saw little effect, and that discouraged the rest [@ichniowski1995, p. 31 and 48]. It is the valley from the previous section, seen in a factory. At one of the few old lines that did leap, a manager named three things that had come together: part of the mill shut down, new managers and union leaders, and a participation programme [@ichniowski1995, p. 53].

Two consequences for data, by this lesson's analogy. A new area, or a service being rebuilt, is a much better starting place than the oldest area with the most complaints. And a pilot that adopts a single practice and "showed no results" has not proved the idea is bad.

::: limite Association, and in another world
The study compares factories; nobody drew practices by lot. Susan Athey and Scott Stern showed, in work from 1998 published in a journal in 2026, that the comparisons most used to prove that practices complete one another can mislead: something unseen, such as good management, makes the organisation adopt everything **and** do well [@athey2026]. I read the abstract. And steel is not data. In this search I found no study measuring combinations of the four data mesh principles.
:::

## School meals went to the municipalities, and water hardly did
Brazil has enormous experience of handing responsibility to those nearby. After 1988, the federal government wanted to pass the running of several social policies to states and municipalities, which were autonomous and could say no. Marta Arretche followed five of these policies in six states and asked why some went far and others got stuck [@arretche1999].

School meals crossed over completely. They cost little to set up and run, and the federal programme came with a design that made joining worthwhile. Water and sewerage hardly moved. The service was expensive, the state companies defended their contracts, and no programme helped the municipality to take it on [@arretche1999].

Her explanation swaps the question "do they have the capacity?" for a better one. The area does a **sum**: what I gain, what I spend, what I inherit. Capacity weighs, and heavily. But its weight depends on the size of the order and the help that comes with it. A well-designed policy of inducement makes up for part of the missing structure. And taking the centre off the stage, expecting the areas to step in because they feel like it, does not work [@arretche1999].

Bring that to Vila Aurora. "Meals has no data people" was the reason for refusing. It is a picture of today, not a destiny. Arretche's question would be: what order, with what help, would meals accept **in its own interest**? Perhaps publishing a single table, with the platform's ready template and half a person on loan for three months. Municipalities are not departments, and a secretary can command where the federal government had to persuade. Commanding gets you a name on the sheet. Data that is looked after needs the sum to come out right for whoever does the looking after.

## The clause for Tomás's holiday
"If the post is left empty, ownership returns to the central team." It is a good sentence with a hole in it: it deals with resignation, and the common case is absence. Suppose 22 working days of holiday and another 8 of leave and courses, in a year of 250. With one person only, transport data has nobody who understands it on $30/250 = 12\%$ of days. With two people who are away independently, both are missing together on $0.12^2 = 1.4\%$.

The second person does not have to be a full-time data person. They need to know how to do three things: undo a publication, warn the users and say whether a number is absurd. A complete clause would look like this.

::: exemplo The return of ownership, written before it is needed
**Absence of up to 10 working days.** Rita, from transport operations, covers the three tasks. No change is published. **More than 10 days, or Tomás leaving.** Ownership returns to the central team within 5 working days, with the description and the program together. **While it is at the centre.** Error fixes only; new requests wait. **To go back to the area.** Two people, and one publication made by each. **Rehearsal.** In May, Tomás spends a week not answering about data, on purpose. Whatever Rita cannot do becomes June's list.
:::

The rehearsal is the cheapest part and the most often refused. It looks like distrust. Say what it is: the way for Tomás to go on holiday without taking the phone.

# quebre
## Those who tell the success stories also sell the map
Before the cases, a check that holds for this whole lesson. Most of what is known about data mesh was written by people with something to gain from it, and that makes nothing false. It makes it necessary to ask.

| Source used here | Interest to declare |
|---|---|
| Dehghani, 2020 | Worked at the consultancy implementing the idea [@dehghani2020] |
| Bode and others, 2024 | Some of the authors are from a technology and services company; the interviewees work in the field [@bode2024, p. 1 and 7] |
| Thoughtworks, 2026 | Sells the implementation [@thoughtworks2026] |
| Goedegebuure and others, 2024 | University, summarising 114 practitioner texts [@goedegebuure2024, p. 1] |
| Winter and Hackl, 2025 | University; companies chosen by the access the authors had [@winter2025, p. 9] |

Missing from the list is the organisation that tried and gave up. I looked and found no reviewed study of that. Thoughtworks itself speaks of a quiet graveyard of stalled projects [@thoughtworks2026]. A quiet graveyard is the definition of the bias: the dead give no interviews.

## Ten Swiss companies and an arrow that does not point where it is said to
Winter and Hackl's study is good reading practice, because the abstract and the conclusion pull in slightly different directions. The abstract says governance is becoming more central and that ownership, for the most part, has not changed [@winter2025, p. 1]. The conclusion says they found a trend towards the mesh or, at least, none in the opposite direction [@winter2025, p. 12].

The two fit together, with some effort. In the authors' view, the mesh has central or agreed governance, so centralising rules brings you closer to it. But think of a company that only tightened the rules and left ownership as it was. A newspaper would say "adopts data mesh". The people who work there would say "now there are more forms".

There is also a choice of measure. The authors placed the companies partly by their technology, treating the warehouse as more central and the data lake as more decentralised [@winter2025, p. 10]. A data lake can be looked after by five people in one room. And not every company said what it intended to do [@winter2025, p. 12]. The study is useful precisely because it shows all of this. Take from it the question of the two axes, and leave the word "trend".

## The manufacturer that started with use cases and went back to the foundations
Philipp Kernstock and others interviewed 25 people about a German manufacturer, called Alpha in the study [@kernstock2024, p. 5-6]. Other parts of the case are in [aula:federar]. What matters here is the **order** in which things happened.

In 2018 an autonomous unit was born, to give product data a single structure. Its mandate grew until it was leading the adoption of the mesh. It won the board's support with a single use case that carried great weight, and kept it with one delivery after another. Only after giving priority to isolated cases did the group change course, to set up processes, technologies and rules that would hold for everyone [@kernstock2024, p. 10-11]. In the year of the research, 2023, that groundwork was still under way.

And the paper presents these steps as success factors of a change it describes in mid-journey. What the case shows clearly is something else: starting with a use case buys support, and the bill for the foundations arrives later, when the enthusiasm has changed. If you choose that order, tell the board on day one that there will be a second phase without photographs.

## Areas that do not talk build the same table
Distributed ownership has a defect of its own, which none of the four boxes repairs alone. Cayo de Oliveira, in a master's dissertation at the Federal University of Pernambuco, starts from it: each domain's autonomy raises the risk of similarly structured tables appearing in different places. He proposes treating tables as drawings of connections and looking for copies by comparing those drawings, with a person checking the findings [@oliveira2025]. I read the abstract.

The industry's texts recognise the same cost under other names: repeated data, repeated effort and more complexity to coordinate [@goedegebuure2024, p. 16]. The council does not need an algorithm. With two areas, fifteen minutes of talk a month will do: "what is each of us about to publish, and does the other already have it?" With thirty, the talk does not fit, and the tool begins to be worth it.

A second Brazilian piece of work shows where we stand. Lucas Gomes, in a specialisation monograph at the University of São Paulo, designed the move of a health system from the central model to the mesh and concluded that the problems of the centre become smaller [@gomes2025, p. 49 and 52]. The comparison was between two **designs**, with cases told by the companies themselves. The author takes care to say that the proposal does not suit all of health care. What we lack is someone who goes back two years later to count people, queues and errors.

## The board approved half the design
Thursday, fourth item of the day, at Águas do Vale, a fictional water company. Quitéria, principal architect, has twelve minutes. She asked for the four principles in two areas. She leaves with this in the minutes:

"Approved: ownership by area and common rules, for the whole company, from March. Platform and product will be reconsidered in the next budget."

In the corridor, Nair, the digital director, is radiant. "We did it! I can announce it at the board of trustees on the 14th." Quitéria is thinking of the pair that gave −40.

Nobody in that room behaved badly. Each of them is worth hearing.

**Virgílio, from finance**, approved what had no cost line and postponed what had one. Four years ago he signed off a "single platform" that cost three times the estimate and today serves one area. His question was reasonable: "why would this one be different?" Quitéria answered with a diagram. He wanted a limit on the loss.

**Nair** is the sponsor. Without her, the subject would never have reached the board. She has to show the trustees something in March, and "for the whole company" sounds better than "in two areas".

**Abelardo** coordinates the seven people of the central data team. He did not speak at the meeting. That night he sent a one-line message: "how many of us leave in March?"

**Zulmira**, from the losses area, was the keenest of all. She wants ownership now. Her data says how much treated water vanishes before it reaches the houses. It is also the number her area is judged by, with a bonus attached. She knows the subject better than anyone in the company. And in March she would begin to decide alone what counts as a loss.

```svg alt="The decision in the minutes at the centre, with four people around it. Virgílio fears another endless platform. Nair needs an announcement in March. Abelardo wants to know about the team of seven. Zulmira wants to publish the number that measures her own area" legenda="Read what each person is protecting. None of the four reasons appears in the minutes, and all four will decide what happens in April."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M98 62L200 142" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><path d="M302 62L200 142" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M98 218L200 142" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><path d="M302 218L200 142" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="8" y="12" width="180" height="84" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="98" y="36" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Virgílio</text><text x="98" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">not another</text><text x="98" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">endless platform</text><rect x="212" y="12" width="180" height="84" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="302" y="36" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">Nair</text><text x="302" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">something to</text><text x="302" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">announce by the 14th</text><rect x="8" y="168" width="180" height="84" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="98" y="192" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">Abelardo</text><text x="98" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">seven people:</text><text x="98" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">who leaves?</text><rect x="212" y="168" width="180" height="84" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="302" y="192" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Zulmira</text><text x="302" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">the number that</text><text x="302" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">measures her area</text><rect x="96" y="112" width="208" height="42" rx="8" fill="#f3ead2"/><text x="200" y="139" font-size="16" text-anchor="middle" fill="#1d2630" font-weight="700">minutes: owner + rules</text></svg>
```

**What research offers.** Two ideas, with limits. From the interviews comes the advice to start where the budget is, with gains that are small, cheap and visible [@bode2024, p. 13]. It supports Nair, and it is advice from 15 interviews. From the steel mills comes an explanation of Abelardo's message. On a line that had already lived through layoffs, workers gave the participation teams a nickname, a play on the initials that accused them of existing to cut working hours. Distrust undermined the practice. At another mill, not even job security written into the contract convinced people [@ichniowski1995, p. 51]. These are managers' accounts, from another industry and another time. The question they leave is a useful one: **what did this team see happen the last time it heard the word "autonomy"?**

The same study brings a temptation. Among the old lines, the threat of closure showed up alongside change. Someone may conclude that it pays to frighten people. The finding is an association in a few lines, and the same text shows fear destroying the trust the change needed. Frightening people is a moral choice, not a technique.

**The ways out Quitéria weighed.**

*Accept the half* and count on next year's budget. It keeps Nair happy and the subject alive. In April, twenty areas receive a title and one more meeting. In June, somebody will say data mesh does not work, with proof in hand.

*Refuse the half* and send the minutes back. It is consistent with the sum. It costs her the sponsor, who has already phoned two trustees, and perhaps two years until there is another chance.

*Trade breadth for depth.* The four principles, in a single area, with a spending ceiling Virgílio can bear if it goes wrong.

She chose the third, and went to Virgílio before going to Nair, because he was the one who had said no. She took one sheet: "One area, meter readings. Six months. A minimal platform, with four functions. If within three months nobody in the area can publish alone, we stop, and the loss is this much". The amount was written down. He read it twice and asked who would sign the stop. "I will", she said.

To Nair she gave a different line for the 14th: "in six months, you will see a meter reading corrected by the area itself, on the same day". It is smaller. Nair did not like it, and said so. She rewrote her speech and, ever since, Quitéria hears about meetings a little later than she used to.

To Abelardo she replied that same night. "Nobody leaves in March. Two of you move to building the platform. The others work through the queue, which will take at least nine months. What comes after that I do not know, and when I do, you will hear it before the minutes." The last sentence was true and uncomfortable. He thanked her for the first.

With Zulmira it went worse. Quitéria proposed that ownership of the losses data should wait, and that the **definition** of a loss should sit with a group of three areas, with regulation in the middle. "Do you think I would tamper with the number?" "No. I think that on the day it improves, nobody will believe it, and you will have no way of proving it." Zulmira stopped answering messages for a month. It may have been unfair to her. She was the best prepared person in the company, and she was left out because of the chair she sat in. The risk of a measure becoming a target is in [aula:goodhart].

::: exercicio The minutes that approved half
Your board approved the cheap part of your proposal and postponed the part that held it up. Write: (a) in two sentences, what happens in six months if nothing changes, without using "failure"; (b) the smaller counter-proposal, with a ceiling on the loss, a signal for stopping and the name of whoever stops it; (c) the message to the team that fears losing people; (d) an objection from the finance person that you think is **fair**, and what changed in the proposal because of it.
:::

::: solucao
(a) "Twenty areas will have a name on the sheet and no tools. Requests will go on arriving at the same team, now with one more meeting." (b) "One area, six months, 900 hours in all. If by the third month nobody in the area has published without help, we stop, and I am the one who decides." (c) "Nobody changes team before September. After that there is a decision that has not been made yet. I will tell you before it goes into the minutes, and I want to know which work you do not want to lose." (d) "The last platform tripled in cost. That is why the ceiling is written down, and the second area comes in only with a new decision."

**Marking, from 0 to 5.** Describes the consequence with observable facts, without a threat (1). The counter-proposal cuts breadth and keeps the principles that hold one another up (1). The signal for stopping can be measured and has an owner (1). The message to the team says what is certain **and** what is not yet known (1). The objection is presented at full strength, and it really changed something (1).
:::

**One step up.** A principal learns not to bring to the table a proposal that can be cut in half without anyone noticing. If the four parts hold one another up, they call for a single line in the budget, with one price and one name. And those who run the company have a less comfortable reading. Virgílio uses a form that approves item by item, and that form, all by itself, turned a set into a menu. Nair made the trustees a promise before asking what would fit into March. And neither noticed that Abelardo left without saying a word. His question arrived only because Quitéria had the habit of answering at night, which is not much for a company of a thousand people.

## Who loses when data is divided up
**The small area.** Meals has three requests a month and no data people. When the strong areas take on their data and the centre becomes a platform, it may end up served by whatever is left. Put into the agreement who answers for the areas that did not join.

**Those who needed to see the whole.** In the Norwegian case, the people producing statistics for the country feared losing sight of several domains at once [@vestues2022, p. 12]. Their doubt was not attachment: somebody has to answer for the questions that cross the areas.

**Those who are in the data.** A list of students in one place has one door. In four places, it has four. A family asking to correct an address needs all four to know. Write into each area's ownership who passes the correction on, and see [aula:titular].

**Those caught between the two.** Tomás answers to transport, uses the centre's platform and serves the education department. Three managers have conversations about him. If priorities clash, he is the one choosing in the dark. Agree beforehand who breaks the tie.

## When not to do it
- **A central team serves well, with a short wait.** Name owners for the meanings and carry on. It is "product + rules" without the rest, and in that sum it broke even.
- **The problem is wrong data at the source.** If the school office types without checking, distributing the analysis does not repair the register.
- **The organisation will change shape within months.** Dividing ownership by areas that will be merged in July means making two changes to keep one.
- **The intention is to cut people.** Call it by its name. Using the word autonomy for that ruins the idea for years, and people notice before the second meeting.

# agora
## Six months, with a proof in each one
Vila Aurora's trial has a deadline and lacks an itinerary. This one is the lesson's proposal. Each month ends with a **fact you can show**, not with a stage completed.

| Month | What gets done | Proof at the end of the month | If the proof does not come |
|---|---|---|---|
| 1 | The three rules, written by the four areas. Sorting of the 36 waiting requests | A signed sheet; the list of requests that still matter | Do not start the platform |
| 2 | Enrolment publishes one table with the provisional template, with someone from the centre alongside | Transport uses the table and complains about something | The table had no customer: change it |
| 3 | The platform checks the rule for the student number | An automatic refusal, fixed by the area | Postpone transport |
| 4 | Transport publishes. The centre only answers questions | A publication with nobody from the centre in the room | Stop and ask what got in the way |
| 5 | Rehearsal of Tomás's holiday | The list of what Rita could not do | Ownership is not ready to leave |
| 6 | Review with all four areas, including the two outside | Queue, errors, hours spent and one case told by a user | The outcome is to go back, and that is provided for |

Month 1 looks slow and is usually the most rewarding. Phoning the 36 people who are waiting brings down part of the queue without anyone writing a line: some requests were for a meeting that has already happened. Month 3 comes before month 4 on purpose. If the second area joins before the machine checks the rule, the student number will come out written in two ways, as in the first pass's story.

## Four signs that the warehouse is coming back
Ownership slides back to the centre without anyone deciding it. The signs are small.

- **"Do it for me this once."** The centre corrects an area's data because it is quicker. By the third time, it is the owner.
- **The exception with a name.** A "temporary" table at the centre joins two areas. Six months later the board decides with it, and nobody answers for it.
- **The rule that grows.** There were three. Now there are nineteen, and publishing calls for a specialist in rules.
- **The question that does not change address.** Users still ring Noemi. She answers out of kindness.

None of them calls for a telling-off. Ask for a date: "this fix goes back to enrolment on Friday". If Friday passes twice, the question is why the area cannot do it, and the answer is almost always time or tools. And in some cases the right answer is to leave it at the centre on purpose, and write that down.

## Exercises, from the symptom to the opinion
::: exercicio 1. Which principle is missing?
Read the symptom, say which principle is missing or weak, and which fact would confirm it. (a) "Every area publishes, and each built its own way of storing passwords." (b) "We have 80 tables published, and nobody from outside uses them." (c) "We joined sales to deliveries, and a third finds no match." (d) "The platform is excellent. All the requests still go to the central team."
:::

::: solucao
(a) Platform. Confirm it by asking two areas how many hours they spent on passwords this month. (b) Product: things were published without a customer. Confirm it with the access log and one question per table, "who asked for it?". (c) Rules: a common identifier is missing. Confirm it by looking at ten unmatched cases, because it may also be a typing error at the source. (d) Ownership: the areas have the tool and do not have the duty, or have no time. Confirm it by looking for what came off somebody's list.

In (d), "they need training" is a common answer. It may be true, and it almost always comes after the other one.
:::

::: exercicio 2. What to promise in six months
A central team handles 40 requests a month. 52 arrive, and 90 are waiting. Two areas will take on 18 requests a month, and supporting them takes the capacity for 4 away from the centre. (a) How long until the old queue disappears? (b) How many will be waiting at the end of the sixth month? (c) The areas are only ready in the third month. Redo (b).
:::

::: solucao
(a) $52 - 18 = 34$ arrive, and the centre handles $40 - 4 = 36$. The slack is 2 a month, and the 90 take 45 months. (b) $90 - 6 \times 2 = 78$.

(c) In the first two months, the centre is already supporting and still receives everything: it handles 36, 52 arrive, and the queue grows by 16 a month. That makes $90 + 32 = 122$. From the third to the sixth, four months with a slack of 2: $122 - 8 = 114$. The queue **gets worse** during the trial, with the plan going well. Anyone who does not say so beforehand will hear about it in July. It is also worth asking how many of the 90 still matter to anyone: one phone call per request is often the quickest repair.
:::

::: exercicio 3. The pair that carries the project
With the tables from "Watch it unfold", and one area: the four principles yield 32 before paying for the platform. (a) From how many areas does the set turn a profit? (b) The gain of the ownership and platform pair falls from 18 to 10. What now? (c) Which measurement, taken in one month, would tell you whether the gain is 18 or 10?
:::

::: solucao
(a) $32n > 40$ requires $n \ge 2$. (b) Each area yields 24. With one, $24 - 40 = -16$. With two, $48 - 40 = 8$. Still positive, with far less room. (c) Ask one person from the area to publish the same data twice, without the platform and with it, and note the hours. The second time benefits from what they learnt the first time. To reduce the effect, two people do it in swapped orders.
:::

::: exercicio 4. Prove it: joining the best is still the best
Suppose every pair has a gain greater than or equal to zero, and that $A$ and $B$ are two sets of principles with the **greatest** possible balance, $M$. Show that $A \cup B$ and $A \cap B$ also have balance $M$. What does this say to two people defending different combinations, both optimal?
:::

::: solucao
Write $v(S) = \sum_{x \in S} a_x + \sum_{\{x,y\} \subseteq S} b_{xy}$. Compare $v(A \cup B) + v(A \cap B)$ with $v(A) + v(B)$. The terms $a_x$ appear the same number of times on both sides. So does a pair contained in $A$ or in $B$: if it is in only one of them, it appears once on each side; if it is in both, it is in $A \cap B$, and appears twice on each side. That leaves the pairs with one element only in $A$ and the other only in $B$. They appear in $A \cup B$ and nowhere else. Since their gain is $\ge 0$,

$$ v(A \cup B) + v(A \cap B) \ge v(A) + v(B) = 2M $$

Neither term on the left exceeds $M$. So both equal $M$. $\blacksquare$

For the two people: if the gains really are never negative, joining the proposals spoils nothing. If in practice joining seems to make things worse, some pair has a **negative** gain, and the conversation should look for it. "Ownership in the areas" and "a central team that approves every change" is a frequent candidate.
:::

::: exercicio 5. Prove it or knock it down
"A study showed that companies with all four principles do better than those with one or two. Therefore the principles complete one another." Give three explanations that produce the same result without any principle helping another.
:::

::: solucao
**Good management.** Competent leadership adopts everything and also does the rest well. **Money.** Those with resources to spare manage all four and manage results. **Survival.** Those doing badly gave up at the second principle and left the sample of four. A fourth: the effects may only **add up**. If each yields 5 on its own account, whoever has four yields 20, and there is no complementarity at all.

To test whether they complete one another, you have to see whether the gain from adding a principle is **larger** where the others already exist, comparing similar areas or the same area on different dates. It is the problem Athey and Stern deal with in general [@athey2026].
:::

## A qualifying case: the Cerrado Federation of Co-operatives
::: exercicio 6. Data mesh in twelve co-operatives
The Federation, which is fictional, brings together 12 autonomous farming co-operatives. A central team of 6 people runs the data warehouse. The chair has read about data mesh and wants to "adopt all four principles by December". Facts, all invented:

1. 60 requests arrive each month, and the team handles 48. Half the requests come from 3 large co-operatives.
2. The 3 large ones have 7 data people between them. The other 9 have one, in total.
3. An analysis of 40 errors showed: 22 came from the register of producers, typed in different ways; 11, from a business rule the centre misunderstood; 7, from a technical fault.
4. The statutes give each co-operative ownership of its data. Two of them refuse to share prices.
5. The warehouse contract expires in ten months. The supplier is offering a package called "Complete Mesh".
6. The coordinator of the central team resigned on hearing of the plan. He stays until the end of next month.
7. The co-operatives pay the Federation per member, not by use.

Write an opinion of up to two pages for the chair: what to do first, what not to do, on what evidence, what you would say to the nine small ones, and when to review it.
:::

::: solucao A defensible answer, with comments
**The problem has three parts, and the mesh deals with one.** Of the 40 errors, 22 are born in the register. Distributing the analysis does not touch them. They call for a common rule and a repair in the typing, with or without a mesh. The 11 from a misunderstood rule are the argument for ownership in the co-operatives. The 7 technical ones belong to the centre.

**First, what is already urgent.** The coordinator leaves within weeks. Before any design, record what only he knows and ask what would make him stay. A plan that loses the central person on its first day has already shown a defect: he heard it as news.

**Next, the rule.** A single producer identifier and the way of typing the register, decided by all 12, with the nine small ones at the table. It attacks 22 of the 40 errors and holds for any architecture.

**Then, a deep pilot.** One or two of the three large ones, with all four principles, for six months. The three large ones ask for 30 of the 60. If two of them take 20 away, 40 arrive for a capacity of 48, minus the support. The old queue falls slowly: give the number.

**What not to do.** Sign up for the "Complete Mesh" because of the expiry date. A short extension of the current contract costs less than choosing in a hurry. And the package delivers, at best, one principle in four. Nor should you announce "by December".

**To the nine small ones.** "The centre goes on serving you, and you get priority in the room the pilot opens up. Nobody will be given ownership without people. Anyone who wishes can take on a single table, with help." And an honest warning: since everyone pays per member, the small ones are financing a platform that the large ones will use first. That has to be said and voted on.

**The two that will not share prices.** The statutes are on their side. The answer is an agreement about averages, with legal advice, and the matter should not hold up the register.

**Review** in six months, with three facts: one publication made without help, one publication refused by the machine and the rate of register errors. If no area has published alone, stop.

**Another answer that stands up:** no pilot now. Do only the register and hold the team steady for six months, because the coordinator's departure makes any change risky. It loses pace and the chair's enthusiasm. It gains a base.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Diagnosis | "The queue is the problem" | Separates queue from error | Shows that 22 of the 40 do not depend on the mesh |
| Scope | All 12 by December | A pilot | A deep pilot, with the fate of the old queue in numbers |
| People | Ignores the resignation | Records the knowledge | Reads the resignation as data about how decisions are made |
| Power and money | No comment | Notices the small ones | Shows who pays and who uses it first |
| Supplier | Buys the name | Is wary | Separates the contract's deadline from the architecture decision |
| Review | "Monitor it" | A date | A date, three facts and a criterion for stopping |

## A small study that fits in a term
**Question.** Does an area publish better when it receives ownership together with the platform, or one at a time?

**Method.** In an organisation about to connect at least eight areas, draw the order by lot. Half receive ownership and platform in the same week. The other half receive ownership and, eight weeks later, the platform. All end up with both. It is a draw of the calendar, not of rights.

**Data.** Weeks until the first publication without help; hours spent, noted in bands by the area itself; publications refused by the rule; and use by outsiders, over 16 weeks.

**Analysis.** The difference between the groups, with an interval. Eight areas show only large differences. Treat it as a pilot and publish the plan beforehand.

**Threats.** Areas talk to one another, and those waiting learn from those who started. The platform team improves with time, which favours the last ones. An area that already wanted ownership works harder in either group.

**Ethics.** No area goes without support in order to serve as a poor comparison. The result goes to them first.

# lembrar
## What is firm and what is a bet
| Statement | Status |
|---|---|
| With no negative gains between pairs, and each part losing alone, every path starts in a valley | Proved here, within the model |
| Stopping the inflow does not empty the queue already there | Arithmetic; the numbers are invented |
| Adopters report freer access and more speed | 15 interviews with adopters [@bode2024, p. 14] |
| Federated governance and the handover of responsibility are the hard points | The same interviews [@bode2024, p. 10-11] and a Norwegian case [@vestues2022, p. 12-13] |
| Adopting to different degrees is common; full implementation is rare | Ten Swiss organisations [@winter2025, p. 1 and 12] |
| Practices that complete one another yield more together | Measured on steel lines [@ichniowski1995]; for data mesh, I found no measurement |
| The four are necessary and sufficient | The author's intention [@dehghani2020] |

**How far I read.** Of this lesson's works, three were read only in the abstract: Athey and Stern, Oliveira, and the 1997 paper cited below. The others were read in full or in the parts stated in each reference. The book Dehghani devoted to the subject in 2022 was not read. I used her open articles and the chapter she signs with Ford and others.

## Debates that go on
::: debate All together or in pieces?
**All together.** If the parts hold one another up, half a mesh is the worst place to be. The steel study found the best results on the lines with the whole set, and the main paper from that group, from 1997, links higher productivity to sets of practices, in line with the theory [@ichniowski1997].

**In pieces.** The same steel study shows a gain from the very first steps [@ichniowski1995, p. 18]. The people Bode and others listened to report benefits even in the early phases [@bode2024, p. 15]. Nobody puts four things in place in one day.

**This lesson's position.** The two are talking about different axes. **In pieces across, whole in depth**: few areas, with all four principles in a minimal version. What does not stand up is the opposite, a thin slice for everyone.
:::

::: debate Does the name help or get in the way?
Two of the people Bode and others interviewed went so far as to suggest not using data mesh vocabulary inside the organisation, to avoid fashion and misunderstanding [@bode2024, p. 13]. On the other side, a name gathers people, money and attention; it is what put the subject on Nair's agenda.

One way out: use the name with those who approve and ordinary words with those who do. "Enrolment looks after enrolment data" can be understood without a course. The risk is having two conversations that never meet. A principal has to be able to translate one into the other, in public.
:::

## Open questions
::: aberto What happened to those who gave up?
**Why it is open.** The studies I read interview those who adopted, or who want to. **How to investigate.** Start from those who announced the change at events between 2020 and 2022 and look for each organisation today, including those that vanished from the subject. **Data.** What stayed, what went back to the centre, what the organisation says it would do differently. **Threat.** Those who gave up prefer not to speak, and those who speak may blame someone who has left. **What would change this lesson.** If most of those who gave up had gone deep in a few areas, our central advice is wrong.
:::

::: aberto Does the mesh suit a law that asks for less data?
**Why it is open.** Vestues and others point out that the principles of the mesh and those of data protection do not fully harmonise, and that nobody knows how to reconcile the two in practice [@vestues2022, p. 13]. **How to investigate.** Compare, in areas that took on ownership, how many personal fields are published and how many purposes are declared, before and after. **Threat.** Record-keeping improves along with the change, and it may look as if use has grown. **What would change this lesson.** If ownership in the areas reduces the fields published, because they know the sensitivity better, the fourth principle gains a new argument.
:::

::: aberto Who should publish the number that judges their own area?
**Why it is open.** Ownership by domain hands the data to those who understand it best and, sometimes, to those who lose most by it. In this search I found no study of this in data meshes. **How to investigate.** Follow indicators with bonuses attached before and after ownership passes, comparing them with an independent measure. **Threat.** The number may improve because the area began to look after the **work** better, not the number. That is precisely what you want to tell apart.
:::

## For Monday
Set aside an hour with three people: one from the centre, one from an area and one who only uses the data.

1. How many requests arrive each month, how many are handled and how many are waiting? Three numbers, no adjectives.
2. Of the last twenty errors, how many were born of a rule that only the area knows?
3. For each principle, write down one fact from the past month. If there is none, write "none" and move on.
4. Which area has two people who could cover each other's holidays?
5. What number would that area publish about itself?
6. If it goes wrong, who stops it, on what day, and how much will have been spent?

**What would make this lesson change its advice.** A comparison in which shallow breadth beat narrow depth. A platform so ready-made that it cost close to nothing to start, which would flatten the valley. Or a good study of organisations that went back to the centre and were better for it.

## To keep
Each principle repairs the damage done by the one before. The valley at the entrance exists in any order, and you choose the depth. Distributing ownership does not empty the old queue: say in which month it ends. Swap the maturity score for a fact. And when the board approves half, come back with fewer areas, not with fewer principles.
