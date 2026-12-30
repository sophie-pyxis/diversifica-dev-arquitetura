# ideia
## Four letters are four questions about what is known
The first pass separated the types by the action they ask for. There is an earlier separation, which explains why the actions differ. Take any sentence on the list and ask two questions. **Is this already true or false today?** And **is it up to us to choose?**

| Type | Already settled in the world? | Up to us? | What is missing |
|---|---|---|---|
| Risk | no; it may happen | in part | to prepare |
| Assumption | yes, and we do not know the answer | no | to look |
| Issue | yes, and we know | no | to resolve |
| Decision | yes, because someone chose | yes | to remember the reason |

The second row is the surprising one. "The records are legible" is not going to happen. They **already are** or are not legible, at this moment, inside the boxes. Nobody changes that with effort. The only thing that changes is what the team knows. That is why the right action is so cheap: open twenty boxes and look. A team that treats an assumption as a risk makes a plan for the case in which the records are not legible, and spends weeks preparing for a fact it could have checked on Tuesday.

::: definicao The four types, in this lesson
**Risk**: a future, uncertain event that affects the objective. **Assumption**: a statement the plan uses as true without anyone having checked it. **Issue**: a present, known fact that gets in the way of the objective. **Decision**: a choice made, with an author and a reason, which other people can use as a starting point.
:::

The definitions are this lesson's. A sentence about the future can be an assumption too, such as "the price of the disk will not rise". In that case there is nothing to look at today, and it behaves like a risk. The practical rule: if it can be checked now, it is an assumption; if only time will tell, write it as a risk.

## Professional bodies define them differently
The glossary of the British project management association has two definitions worth comparing with ours. Assumptions are statements **taken for granted as fact**, on which the business case rests. And an issue is something that is breaching, or about to breach, the **tolerance delegated** to whoever runs the project; it needs the sponsor's support [@apm2026].

The second definition is narrower than the museum's, and the difference is one of power. For the association, the full disk becomes an issue on the list only if Caio **cannot** resolve it with what he has. If he can, it is the day's work. The line exists to ask for help from above. Read that way, Abel's meeting looks different. The disk was on the right list with the wrong owner: Caio was the person the matter had got away from, not the person who could close it.

Both readings are useful, and a team has to choose. With the broad definition, the list shows everything that is broken. With the narrow one, it shows only what has to go up. The broad one grows fast. The narrow one hides things until it is late. One way out is to use the broad one for writing down and the narrow one for deciding what goes to the meeting.

## The D changes meaning, and nobody knows who invented the acronym
In material from tool makers and consultancies, the D appears as decision or as dependency, and the A as assumption or as action. We looked for the origin of the acronym in articles, theses and standards and did not find it. Nor did we find a study measuring whether teams with this list deliver better. Say so to anyone who presents it as a proven method. What exists is research on **each part**, and that is what this lesson uses.

The choice between decision and dependency is not only about a letter. A **dependency** is a wait: someone outside has to deliver something. It has a deadline and can fail. It has its own lesson in [aula:dependencia]. A **decision** waits for nobody. If the team needs both, use five types and forget the acronym. A neat acronym with a line in the wrong place is expensive.

## The assumption is the piece missing from every demonstration
Where does the idea that assumptions deserve a record come from? One of the clearest answers came from software engineering. In 1997, Pamela Zave and Michael Jackson separated three kinds of sentence in any project. The **requirement** $R$ says how we want the world to be. The **specification** $S$ says what we are going to build. And the **domain knowledge** $K$ describes the world as it is, whether or not we do anything; they note that such sentences are often called assumptions [@zave1997, p. 7]. The work is complete when it can be shown that:

$$ S, K \vdash R $$

The symbol $\vdash$ means "allows us to conclude". What we build, **added to what is true about the world**, guarantees what we want [@zave1997, p. 20, 29].

Apply it to the museum. $R$: anyone can read on the computer what is on the record. $S$: photograph the front of each one. That does not guarantee $R$. $K$ is missing: everything that matters is on the front, and the front can be read. If $K$ is false, the team can meet the specification perfectly, on time, and deliver twenty thousand useless photographs.

The formula has an uncomfortable consequence. **No test of what you built will find a false assumption about the world.** The photographs are sharp, the files open, the system passes everything. The error is in the other half.

## The law has already decided what may be assumed without proof
No work checks everything. The serious question is **who authorises** the assuming. Brazilian civil procedure had to answer it, because a judge cannot investigate every sentence either. The Code of Civil Procedure lists the facts that need no proof: those that are notorious, those one side states and the other confesses, those both admit as undisputed, and those the law presumes [@cpc2015, art. 374]. Everything else needs proof, and another article shares out who has the burden of bringing it [@cpc2015, art. 373].

The four doors help to examine a project's list.

- **Notorious.** "Everybody knows" holds for the city having a river. It does not hold for "everybody knows the database is copied at night".
- **Confessed by the other side.** Whoever loses by the fact admits it. "The supplier has warned that it will be late" is strong information. "The supplier guarantees it won't be" comes from whoever gains, and weighs less.
- **Undisputed.** Everyone in the room agrees. In a court there are two sides with opposed interests, and their agreement says something. In a team that thinks alike, agreement says little.
- **Presumed by rule.** Someone with authority has said that this may be the starting point. "The contract documentation stands until proved otherwise" is a presumption of that kind. It does not make the fact true. It says only who has to move if there is a doubt.

The last door is the one that the spacecraft in the part on what goes wrong went through. The comparison with a court is this lesson's, and it has a limit: a lawsuit seeks to end a conflict, and a project seeks not to deceive itself.

## What stays with the neighbouring lessons
How to write, score and close a **risk**, how many lines fit into a meeting and how often to look belong to [aula:registrorisco] and [aula:risco], in the business and leadership level. The trigger that brings a decision back for review is in [aula:adrvivo], and its full record in [aula:adr]. What stays here is what happens **between** the lists: how a line changes type, what falls when an assumption falls, which to test first and who needs to be the owner.

# imagine
## What the fridge teaches and what it hides
**Where it is right.** "Look at the leak" stays on the door because the question "whose is this one?" was never asked. The note does not need more text. It needs a name.

**Where it misleads.** Every note on the door is a **task**. People who live in the house know what milk is and where the shop is. No note says "we assume the pipe belongs to the building, not to us". And it is that sentence, which nobody wrote, that explains why the leak has been there since March: each person is waiting for the building manager, and the building manager has never heard of it.

**What it hides.** The door has an owner: it belongs to the household. A project's list has **readers with different interests**. The contractor reads "issue" as a demand. The management reads it as failure. Whoever wrote it may have hesitated for two days before sticking up the note. The length of the list measures the issues, and it also measures the courage of those who write them down.

# preveja
## The most dangerous assumption is the one nobody will list
Ask a team to write down the project's assumptions. What comes is almost always what already worries someone: the supplier, the money, the date. The ones that bring the plan down are left out, because nobody recognises them as assumptions. A handbook of analytic techniques published by the United States government describes the obstacle like this: they are ideas held to be true, often unconsciously, and so they are seldom examined [@primer2009, p. 7].

There is field support for the "we don't recognise them" part. Chen Yang and colleagues studied 24 software architects in industry. They make assumptions frequently. But the term is not used day to day, people understand different things by it, and the same sentence changes state over time: it was valid and stops being so, or the other way round [@yang2017]. We read the abstract.

So do not ask "what are our assumptions?". The question calls for a concept the person does not use. Ask: "**what would have to be false for this plan to go wrong even with everyone working well?**". Or, in front of each decision: "why didn't we do it the other way?". The answer to the second almost always begins with an assumption.

## "It's on the list, so someone is looking after it"
This prediction can be measured in a place where lists are compulsory and public: internal audit recommendations. Each one has text, a department responsible and planned follow-up. It is a list of issues with everything the handbooks ask for.

Rafael Frias studied the Federal Institute of Pernambuco. Of 1,389 recommendations issued since 2014, **13.25%** had been met. Another 9.5% were cancelled, 19.51% had their follow-up ended and 7.63% were still pending. The largest share, **50.11%**, had never been followed up [@frias2021, p. 20]. Half of the lines went onto the list and were not reread by anyone.

```svg alt="Bars: 13.3% met, 9.5% cancelled, 19.5% ended, 7.6% pending and 50.1% never followed up" legenda="Where 1,389 audit recommendations went since 2014. The last bar is this lesson's question. Data cited by Frias (2021); drawing made for this lesson."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="30" font-size="15" fill="#e6edf3" text-anchor="start">met</text><rect x="14" y="37" width="74.19999999999999" height="16" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="96.19999999999999" y="51" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">13.3%</text><text x="14" y="76" font-size="15" fill="#e6edf3" text-anchor="start">cancelled</text><rect x="14" y="83" width="53.199999999999996" height="16" rx="3" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="75.19999999999999" y="97" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">9.5%</text><text x="14" y="122" font-size="15" fill="#e6edf3" text-anchor="start">follow-up ended</text><rect x="14" y="129" width="109.256" height="16" rx="3" fill="#facc15" stroke="none" stroke-width="2"/><text x="131.256" y="143" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">19.5%</text><text x="14" y="168" font-size="15" fill="#e6edf3" text-anchor="start">not met, still pending</text><rect x="14" y="175" width="42.727999999999994" height="16" rx="3" fill="#c084fc" stroke="none" stroke-width="2"/><text x="64.728" y="189" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">7.6%</text><text x="14" y="214" font-size="15" fill="#e6edf3" text-anchor="start">never followed up</text><rect x="14" y="221" width="280.616" height="16" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="302.616" y="235" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">50.1%</text></svg>
```

Do not generalise the number. The same work cites a state court in which almost all recommendations had been met; there, however, the auditors went looking for the evidence themselves, since the departments did not reply [@frias2021, p. 39]. The difference between 13% and 99% is not in the list. It is in someone who goes back to it.

## "Each thing is almost certain, so the plan is almost certain"
The museum's plan rests on ten assumptions. Each has a 95% chance of being true. Before reading on, say a number: what is the chance that **all** of them are?

$$ 0.95^{10} \approx 0.60 $$

Four times in ten, at least one is wrong. If they are independent, that is the sum. If they share a common cause, such as one person having vouched for everything, the chance of all being right may be higher than 60%, and so may the chance of their falling together.

The consequence is a change of tone. "I think one of our assumptions is false" sounds like pessimism and is arithmetic. The team's work is not to defend all of them as true. It is to find out **which** one is not, while it is cheap.

## "Testing assumptions makes the team change its mind all the time"
Anyone who has lived through a project that changes direction every month has reason to fear this. A large set of experiments allows a check. Arnaldo Camuffo and colleagues brought together four randomised trials, in three European cities, with 759 firms, from start-ups to small established ones. One group, chosen at random, received an ordinary business course. The other received a comparable course with one practice added: writing down the theory behind the idea, drawing from it hypotheses that could fail, and testing them before going on.

Those who learned to test **gave up more often** on the idea, with 9.8 percentage points more chance of ending it [@camuffo2024, p. 12]. And they changed course in a different way: they became 8.3 points more likely to change **once**, and less likely to change more than twice [@camuffo2024, p. 16]. The fear was not borne out. Testing reduced the back and forth.

::: limite What the study lets you carry into a project
These are owners of small firms, not teams inside a large organisation. Ending was treated as a good result, for saving money on weak ideas, and that is an interpretation: we do not know how many good ideas died along with them. In the first of the four trials, the effect on giving up was small and uncertain; the precision came from adding the four together. The museum, besides, cannot "give up" on the records. What transfers is the mechanism: a written hypothesis, a test that can go wrong, a decision afterwards.
:::

# rodar
## What falls when an assumption falls
At the museum meeting, the question that changed everything was Abel's: "what happens if it isn't true?". Inês answered from memory, with one example. With six lines, memory copes. With forty it does not, and there is a way of making the list answer.

Jon Doyle solved this problem in the late 1970s, for programs that had to draw conclusions from incomplete information and go back on them later. His program keeps, next to each belief, the **reason** for believing it. When an assumption is disproved, it goes through the reasons and finds out which beliefs have lost their support [@doyle1979]. A project's list can do the same with one more column: **rests on**.

The program below has four assumptions and five decisions of the museum, invented for the lesson. A decision may have more than one sufficient reason. If one of them stays whole, it remains standing.

```python rodar
supports = {
    "photograph the front only": [["front legible"]],
    "hire a camera": [["photograph the front only"]],
    "number becomes file name": [["numbers unique"]],
    "send at night": [["network copes"], ["external disk"]],
    "return the boxes in June": [["photograph the front only", "number becomes file name"]],
}


def standing(assumptions):
    valid = set(assumptions)
    changed = True
    while changed:
        changed = False
        for decision, reasons in supports.items():
            supported = any(all(item in valid for item in reason) for reason in reasons)
            if decision not in valid and supported:
                valid.add(decision)
                changed = True
    return valid


base = ["front legible", "numbers unique", "network copes", "external disk"]
before = standing(base)
for fallen in base:
    after = standing([s for s in base if s != fallen])
    lost = [d for d in supports if d in before - after]
    print(f"if '{fallen}' falls: {len(lost)}")
    for d in lost:
        print("   ", d)
```

Read the result as a map of load. If the front of the records cannot be read, three decisions fall, and one of them is **returning the boxes in June**. Once they are returned, checking becomes far more expensive. If the numbers repeat, two fall. The network brings down nothing by itself: sending at night also works with the external disk.

Two assumptions with the same chance of being wrong deserve very different attention, and nothing in their **text** shows it. "The front is legible" and "the network copes" look like sisters on the list. The difference is in what has been built on top.

```svg alt="Three assumptions below support decisions above; the legible front brings down three, the unique numbers two, and the network none" legenda="Below, what is assumed; above, what was decided. The arrow means “supports”, and a fall passes along it. The network's is dashed because the external disk also supports that decision."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="130" y="12" width="140" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="200" y="31" font-size="15" fill="#e6edf3" text-anchor="middle">return</text><text x="200" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">the boxes</text><rect x="14" y="104" width="118" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="73" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">photograph</text><text x="73" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">front only</text><rect x="146" y="104" width="116" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="204" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">number as</text><text x="204" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">file name</text><rect x="276" y="104" width="112" height="46" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="332" y="123" font-size="15" fill="#e6edf3" text-anchor="middle">send</text><text x="332" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">at night</text><rect x="14" y="206" width="150" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="89" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">front legible</text><text x="89" y="243" font-size="15" fill="#fb8b8b" text-anchor="middle">drops 3</text><rect x="176" y="206" width="100" height="46" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="226" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">unique</text><text x="226" y="243" font-size="15" fill="#facc15" text-anchor="middle">drops 2</text><rect x="288" y="206" width="100" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="338" y="225" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">network</text><text x="338" y="243" font-size="15" fill="#34d399" text-anchor="middle">drops 0</text><path d="M110 104L154.0 65.3" stroke="#94a3b8" stroke-width="2.5"/><path d="M160 60L155.7 71.8L147.8 62.8z" fill="#94a3b8"/><path d="M60 206L60.0 160.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 152L66.0 163.0L54.0 163.0z" fill="#fb8b8b"/><path d="M218 206L209.5 159.9" stroke="#facc15" stroke-width="2.5"/><path d="M208 152L215.9 161.7L204.1 163.9z" fill="#facc15"/><path d="M204 104L200.7 68.0" stroke="#facc15" stroke-width="2.5"/><path d="M200 60L207.0 70.4L195.0 71.5z" fill="#facc15"/><path d="M338 206L334.6 160.0" stroke="#34d399" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M334 152L340.8 162.5L328.8 163.4z" fill="#34d399"/><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">the hired camera falls with the front too</text></svg>
```

::: teorema Adding a reason never brings a decision down
Call $V(A)$ the set of what stands when $A$ is the set of true assumptions. If $A \subseteq B$, then $V(A) \subseteq V(B)$. And if a decision gains one more sufficient reason, no $V(A)$ shrinks.
:::

::: demonstracao
The program starts from $A$ and adds, in rounds, every decision that has one whole reason. Compare the rounds starting from $A$ and from $B$. At the beginning, what stands with $A$ is contained in what stands with $B$. Suppose this holds up to some round. A decision added in the next round, starting from $A$, has a reason whose pieces all stand with $A$; by the supposition, they stand with $B$, and it enters there too. By induction, the inclusion holds in every round, and so at the end. For the second part, repeat the argument with the same $A$ and the two sets of reasons: every old reason remains available, so everything that entered still enters.
:::

The theorem gives a way out that teams forget. Faced with a heavily loaded assumption, testing is one option. The other is **giving the decision a second reason** that does not depend on it. The external disk did that for the network. For the boxes, it would be delaying the return of half of them.

The model has a limit. It treats each reason as whole or lost, and life has a middle ground: 5% of faded records do not bring down Inês's decision, and 60% do. Write the number that makes the difference next to the assumption.

## Which one to test first?
The challenge in the first pass compared the expected loss with the cost of the test and chose two assumptions to test. One question remains: if only one person can test, one thing at a time, where do they start?

It depends on what happens when a test fails. Imagine that **any** failure forces the team to stop and redo the plan. Then the aim is to discover the bad news, if there is any, spending as few days as possible. Each test $i$ costs $c_i$ days and has a chance $q_i$ of failing.

::: teorema Start with the smallest ratio of cost to chance of failing
If the tests are independent and the first failure ends the sequence, the average testing time is smallest in increasing order of $c_i / q_i$.
:::

::: demonstracao
Take any order and two neighbouring tests in it, $i$ and then $j$. Call $P$ the chance of reaching them without a failure. Their contribution to the average cost is $P\,(c_i + (1-q_i)\,c_j)$. Swapping the two, it becomes $P\,(c_j + (1-q_j)\,c_i)$. What comes before does not change. Nor does what comes after, because the chance of getting past both is $(1-q_i)(1-q_j)$ in either order. The difference between the first and the second is $P\,(q_j c_i - q_i c_j)$. It is positive exactly when $c_i/q_i > c_j/q_j$. So whenever two neighbours have the larger ratio in front, swapping them lowers the cost. Swapping until no such pair remains leads to the increasing order, and no order is better than it.
:::

The result is an old one and appears in Tonguç Ünlüyurt's review of sequential testing as the solved case from which the others start [@unluyurt2025, p. 7]. The proof above is this lesson's version. The program checks it with the museum's numbers, trying the six possible orders.

```python rodar
from itertools import permutations

tests = {
    "records legible": (2, 0.30),
    "numbers unique": (1, 0.20),
    "network copes": (3, 0.10),
}


def average_cost(order):
    total, chance_of_arriving = 0, 1
    for name in order:
        days, failure = tests[name]
        total += chance_of_arriving * days
        chance_of_arriving *= 1 - failure
    return total


for order in sorted(permutations(tests), key=average_cost):
    print(f"{average_cost(order):.2f} days:", " > ".join(order))
print()
for name, (days, failure) in tests.items():
    print(f"{name}: {days} / {failure} = {days / failure:.1f}")
```

The best order starts with the **repeated numbers**, not with the legibility of the records. The test is shorter, and a 20% chance of failing in one day yields more news per day than 30% in two. The gap to the second-best order is a tenth of a day. The gap to the worst is more than a whole day.

In the first pass, the solution put the records first. There is no contradiction: the questions are different. There, each assumption had its own damage, and the records have the largest. Here, any failure stops everything, and the size of the damage leaves the sum. Before copying a rule about order, say in one sentence what happens when a test fails. If in doubt, with tests this short, do both in the same week and save your energy for the next discussion.

## Stop to test, or carry on while testing?
The photography team arrives tomorrow, and Inês's sample takes two days. Someone proposes waiting. Someone else finds it absurd to leave everyone idle. The two things can be separated.

Each idle day costs a day's work, for certain. Each day worked on an assumption that may be false costs, on average, $q$ days of work to redo, where $q$ is the chance of its being false. With $q = 0.30$, carrying on for two days puts 0.6 of a day at stake on average. Stopping costs 2.

As long as what is done can be redone, **carrying on while testing almost always wins**, because $q$ is less than 1. The sum turns round in three situations:

- what is done on top **cannot be redone**: returning the box, publishing, demolishing;
- redoing costs **more** than doing: dismantling, telling those who have already used it, apologising;
- the test **never ends**: nobody owns it and it has no date, and the days add up.

The third is the trap. "Let's carry on and check later" is a good decision on day one. By day thirty, the expected loss is already nine days, and nobody remembers that there was something to check. Carrying on is cheap only with a day set for finding out.

## A forty-minute assumptions round
The analysts' handbook already quoted has a four-step method: write down the current conclusion, list the stated and unstated premises, ask why each one must be true, and keep only the indispensable ones [@primer2009, p. 9]. Adapted to the museum, with timings that are this lesson's suggestion:

1. **Five minutes.** Abel writes the plan on the board in one sentence: "by June, the twenty thousand records will be searchable and the boxes returned".
2. **Ten minutes, in silence.** Each person completes three times the sentence "this works only if...". No talking, so that the first idea does not become the only one.
3. **Ten minutes.** All the sentences go on the board. Repeated ones are grouped. Repetition is a good sign; a sentence that only one person wrote is a good sign too.
4. **Ten minutes.** For each sentence, three questions: can it be checked today? what falls if it is false? who would know? Cross out those that bring nothing down.
5. **Five minutes.** The three with the heaviest load get an owner, a test and a date. The rest go on the list, without a meeting.

People who work with the records every day need to be in the room. At the museum, the person who cleans the storeroom had already seen damp on one of the shelves. Nobody had asked, and she thought everybody knew.

## The museum's list, after the round
These are the lines that came out of it. The data are fictional. Notice that the last columns differ from type to type.

| Type | Line | Owner | Date | What closes it |
|---|---|---|---|---|
| Assumption | The front can be read on at least 95% of the records. Supports: front only; camera; returning the boxes | Inês | check by 18 March | sample of 200, including those from the damp shelf |
| Assumption | No record number repeats. Supports: file names; returning the boxes | Caio | check by 20 March | search for repeats in the accession book |
| Issue | The disk is full; the purchase is missing | Abel | 17 March | free space for two weeks |
| Risk | The scanner may arrive after April | Naila | review on 20 March | it arrived, or the camera is enough |
| Decision | Photograph only the front, because the back repeats the stamp | Inês | 2 March | does not close; falls if the first line falls |

The last cell is the most important in the table. The decision points to the assumption, and the assumption points to the decision. When Inês finishes the sample, both lines are settled together.

# linhas
## How a line changes type
The four lists are one, seen at different moments. What gives it life is the passages. Each has a rule.

```svg alt="An assumption that was false and a risk that happened lead to an issue; an issue leads to a decision; a decision leads back to an assumption" legenda="Follow the arrows. The yellow one, on the left, closes the loop: every new decision creates something nobody has checked yet."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="14" y="20" width="130" height="46" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="79" y="49" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">assumption</text><rect x="256" y="20" width="130" height="46" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="321" y="49" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">risk</text><rect x="135" y="132" width="130" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="161" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">issue</text><rect x="135" y="244" width="130" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="273" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">decision</text><path d="M100 66L152.6 124.1" stroke="#94a3b8" stroke-width="2.5"/><path d="M158 130L146.2 125.9L155.1 117.8z" fill="#94a3b8"/><text x="116" y="104" font-size="15" fill="#e6edf3" text-anchor="end">it was false</text><path d="M300 66L247.4 124.1" stroke="#94a3b8" stroke-width="2.5"/><path d="M242 130L244.9 117.8L253.8 125.9z" fill="#94a3b8"/><text x="284" y="104" font-size="15" fill="#e6edf3" text-anchor="start">it happened</text><path d="M200 178L200.0 234.0" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 242L194.0 231.0L206.0 231.0z" fill="#94a3b8"/><text x="212" y="214" font-size="15" fill="#e6edf3" text-anchor="start">a choice settles it</text><path d="M135 268H34V76" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M34 66l-6 11h12z" fill="#facc15"/><text x="44" y="214" font-size="15" fill="#facc15" text-anchor="start">and now</text><text x="44" y="232" font-size="15" fill="#facc15" text-anchor="start">we assume...</text></svg>
```

1. **An assumption that is confirmed** becomes a fact and leaves the list. Note how it was confirmed and when. "Checked on 200 records, 197 legible, on 18 March" serves whoever asks in June.
2. **An assumption that falls** becomes an issue, the same day, and takes with it the list of what rested on it. This is the passage most often forgotten. The team crosses out the assumption, relieved to have found out, and forgets the three decisions left with nothing under them.
3. **A risk that happens** becomes an issue. The old line is closed with the date, and the new one points to it. That way it is possible to know, later, which issues had been foreseen.
4. **An issue settled by a choice** generates a decision. "We bought the larger disk" has a cost and a reason, and someone will ask why.
5. **A decision made** creates new assumptions. Choosing to photograph only the front **created** the assumption about the front. This is the way back that makes the list a cycle. Every new decision deserves the question: what are we now assuming?

A line that changes type does not move in silence. Whoever moved it tells the new owner. The passage is the point at which things get lost, because each person thinks the other list has the matter.

## From conversation to list, sentence by sentence
Nobody speaks in lines. People speak in mixed sentences, and turning one into the other is the most practical skill in this lesson. This is an invented piece of conversation at the museum, with what each sentence becomes.

| Who | What they said | What it is |
|---|---|---|
| Naila | "The scanner should arrive in April, they're never late." | A **risk** disguised as certainty. "Never late" is the assumption behind it, and it can be checked with someone who has bought from them |
| Caio | "I've sorted the disk, only the purchase is missing." | An open **issue**. "Only" hides the part that is missing |
| Inês | "The back is all stamps, so we agreed not to photograph it." | A **decision**, with a reason. And an assumption: that it is a stamp on all of them |
| Abel | "Let's keep an eye on the damp." | Nothing yet. Who looks, where, and what would they do on seeing it? |
| Naila | "It would be good to have more people." | A wish. Ask what is not being done today for lack of people |

Three words work as signals. **"Only"** tends to cover what is missing. **"Always"** and **"never"** tend to cover an assumption. **"We"** tends to cover a line without an owner. Whoever is taking notes does not need to interrupt with a concept. A short question is enough: "missing from whom?", "how do we know?", "which of us?".

Read the lines aloud at the end and ask each person whether that is right. The translation is an interpretation, and whoever translates has power. "We don't have enough people" can come out on paper as "resistance from the team", and the person who spoke will not recognise themselves.

## Four fields in all of them, and one of each type's own
Every line has text, an owner, a date and a status. The temptation is to stop there, with a uniform spreadsheet. The field that generates action is the fifth, and it differs for each type.

| Type | The fifth field | The sentence it prevents |
|---|---|---|
| Risk | the sign that would warn us | "Nobody could have seen it coming" |
| Assumption | what rests on it | "It was only a detail" |
| Issue | what is missing, and from whom | "We're working on it" |
| Decision | the reason, in one line | "Someone decided that, I don't know who" |

"What is missing, and from whom" was the question that freed the disk. "We're working on it" describes effort. "Abel's signature is missing" describes a distance, and a person can cover it.

## Three dates that get confused
The "date" column hides three ideas. The one on Naila's risk is a **review** date: when to look again. The one on the disk is a **deadline**: when it needs to be resolved. The one on the assumption is a **validity** date: until when the team accepts going on without knowing.

The third is almost never written, and it is the most useful. It comes from a question: on what day will the first thing happen that is hard to undo and depends on this? The boxes go back in June. The camera is hired on 23 March. So the assumption expires on the 22nd, not "when we get to it".

Mixing the three produces the meeting Inês knew. A line whose review date has passed asks for a two-minute look. One past its deadline asks for help. An expired assumption asks for **someone to stop** the decision that was about to rest on it. All three turn red in the spreadsheet, in the same colour.

## Aviation postpones issues, and puts a clock on each one
Postponing an issue is not carelessness. An aeroplane may take off with certain equipment not working. What makes that acceptable is the form. Each airline has a **minimum equipment list**, approved by the civil aviation agency. It says which items may be inoperative, under what conditions and **for how long**. If the repair will not fit within the time, for reasons outside the company's control, the company has to ask for an extension **beforehand**, and the request is individual, for each item. The agency approves it or not [@anac2026].

Compare that with the office list. Four differences teach something.

**The time limit was decided before the fault.** People who are late, with a full aircraft, do not argue about whether a week is long. In a project, severity tends to be negotiated by whoever is in a hurry, at the worst moment.

**When the time ends, the permission ends with it.** At the museum, an overdue line stays there, with its date in red, and work goes on as before.

**A new deadline is an act, with someone who approves it.** It is not a cell to be edited. Someone outside the hurry has to agree, one line at a time. Extending 127 lines at once, as in the case we will see in the next part, would be impossible in that design.

**What is not on the list cannot wait.** A team can copy this in one sentence: "no disk space, exposed personal data and danger to someone are never postponed".

The rigour of aviation does not fit a project about paper records. What can be copied is the idea: **a postponed issue needs an automatic consequence when its time runs out**. It can be small. "If the disk has not arrived by Friday, photography stops" already changes Wednesday's conversation.

## The owner needs to have what is missing
In the first pass, the disk line moved from Caio to Abel. The rule behind it is short: **the owner of a line is the person closest to the work who can, alone, make the next thing happen.** Both halves matter. The first alone writes the name of someone who cannot. The second alone pushes everything up to the management, which does not know the matter and becomes a bottleneck.

A three-question test, asked aloud, before writing the name:

- What needs to happen next?
- Can you do that without asking anyone's permission?
- If not, whose "yes" is it? The line is theirs until the "yes". Then it comes back.

Notice that the owner changes **during** the life of the line. Abel has the disk until the signature. Caio has it back when the box arrives. A field with today's owner is worth more than one with the "overall owner", who never changes and never acts.

Nor should whoever writes the line down become its owner as a punishment. If pointing out an issue costs you keeping it, people learn not to point. Write "seen by" in a separate field, and say thank you.

## Procurement law uses the same criterion to choose the owner
The rule of the owner who can act has a legal version in Brazil. Law 14,133, on public procurement, allows a contract to carry a risk matrix, which shares out between the government and the company what may go wrong after signing. And it says by what criterion to share: the nature of the risk, who benefits from what was contracted and **each side's capacity to manage it best** [@lei14133, art. 103, § 1]. In very large works and services, the matrix is compulsory [@lei14133, art. 22, § 3].

The third criterion is the three-question test in other clothes. The contract does not ask whose fault it is or who has more authority. It asks who is best placed to avoid or bear the problem.

The law adds a piece missing from office lists: the allocation has a **price**. The risks handed to the company go into the value of the contract [@lei14133, art. 103, § 3]. Inside a team there is a price too, and nobody writes it down. Giving Caio the disk line costs hours of his. If the week was already full, something will drop out of it. Ask what, at the moment the name is written. A line accepted without making room for it is a promise made with another task's time.

The comparison stops there. A contract sets two parties against each other who may go to court. A team wants information to circulate, and treating each line as a clause makes people hide what they know. Anyone using the matrix in a real procurement needs legal support.

## What evidence closes each type
Closing without evidence is the most common way for a list to lie. The evidence depends on the type.

- **Assumption**: a number, a sample or a document, with a date. "The supplier confirmed" calls for the question: confirmed what, in writing?
- **Issue**: the effect has gone for the people who suffered it. Buying the disk does not close it. Photography working with space does.
- **Risk**: the moment at which it could happen has passed, or it was deliberately removed. The full conversation is in [aula:registrorisco].
- **Decision**: it is not closed. It is replaced by another, which says which one fell.

There is a fifth legitimate and rare outcome: **giving up**. "We will not resolve this; we accept photographs without a standard name on 300 records; decided by Abel." It is a decision. The line leaves the list of issues and enters the list of choices. It differs from letting it expire, which has the same effect and no author.

## "Confirmed" comes in steps
Closing an assumption means saying **how** it was checked. Four steps, from weakest to strongest.

1. **Somebody said so.** It is worth what the person is worth, and depends on what they gain from the answer.
2. **It is in a document.** The document says how things should be. On the Mars probe, the right unit was in the document, and the file carried another.
3. **It was measured in a sample.** It says how things are, in some of the cases. Ask who chose the sample: the records easiest to reach are often the best kept.
4. **It was seen in real use.** Someone did the whole task, with the real data, to the end.

You do not need to reach the fourth in everything. An assumption that brings nothing down is fine on the first. The one that supports returning the boxes cannot stop at the second. Write the step next to the word "confirmed", and the list begins to show where certainty is borrowed.

The steps are this lesson's own ordering. In the two Mars cases told further on, the error lived between the second step and the third: the paper said one thing, and the equipment did another.

## The best assumption is the one that checks itself
A person checks once. Then the world changes, and the assumption goes back to being one. "No number repeats" was true on the day of the search, and the following week records from another collection came in.

When it is cheap, swap the line for a **test that runs in the place where the assumption is used**. At the museum, the program that saves the photograph can refuse a name that already exists and tell Caio. The assumption stops depending on someone's memory. The spreadsheet that receives dates can reject one that is not in the agreed format. A file that comes from another team can carry its unit in writing, and the reader can stop if it is not the one expected. A check like that, at the entrance to the trajectory calculation, would have asked the question nobody asked; this is an inference of this lesson, and the report recommends unit checks in more general terms [@mco1999, p. 7].

Three cautions. The warning has to reach an owner, or it becomes noise. The test checks only what someone thought of checking. And the line does not vanish from the list: it changes to "checked automatically by ___; the person who gets the warning is ___". On the day someone switches the test off to speed up the program, that sentence will say what was lost.

## How to write the date so that the spreadsheet does not lie
The failure with the scanner contract has a deeper cure than formatting the column. Text is sorted from left to right. "20/02" puts in front the piece that matters least. If the date is written from the largest piece to the smallest, with zeros, the order of the text **is** the order of time.

::: teorema Year, month and day, with zeros, sort themselves
Write each date as `YYYY-MM-DD`, with four digits for the year and two for the month and the day. The alphabetical order of these words coincides with the order of the dates.
:::

::: demonstracao
All the words have ten characters, and the hyphens are in the same positions. Alphabetical order compares the first position in which two words differ. If it is in the year, the years have the same number of digits, and the first different digit decides which number is larger; the date with the later year comes after, whatever the rest. If the years are equal and the difference is in the month, the same argument holds with two digits. If year and month coincide, it is in the day. In all three cases, the word that comes later is the date that comes later.
:::

The zeros are not decoration. The last line of the program shows what happens without them.

```python rodar
uk = ["09/03/2026", "16/03/2026", "20/02/2026", "05/01/2027"]
iso = ["2026-03-09", "2026-03-16", "2026-02-20", "2027-01-05"]
print("day first:", sorted(uk))
print("year first:", sorted(iso))
print("no zeros:", sorted(["2026-3-9", "2026-10-1"]))
```

Without the zero, October appears before March. The year-first format is also the least confusing between countries: "03/04" is April in one place and March in another. On a list that circulates, write `2026-03-04`, or spell the month out.

# quebre
## A spacecraft was lost with all four letters in play
In September 1999, the probe Mars Climate Orbiter reached Mars and never answered again. The cause became famous: a program on the ground delivered the thrusters' force in pounds, and those who calculated the trajectory read newtons. One number was 4.45 times the other. The story usually stops there, as a joke about units. The investigation board's report tells another, and it has the four letters of this lesson.

**The assumption.** The documentation required metric units. Those who modelled the trajectory assumed that the data came as the documentation required [@mco1999, p. 6]. It was a reasonable assumption, and checking it would have taken little. There was a second, broader one: the navigation team imagined that the probe was very similar to the previous one, Mars Global Surveyor, and so did not set out to learn the differences [@mco1999, p. 22].

**The decision that did not travel.** One of the differences was important. The new probe's solar panels were asymmetrical, and the pressure of sunlight made it turn. The plan was to flip it every day to compensate. Studies concluded that this was not needed, and the manoeuvre was taken out of the plan. As a result, the thrusters came to be fired 10 to 14 times more often than navigation expected. The decision and its effect **were not communicated** to the navigation team [@mco1999, p. 21]. Each firing added a little of the unit error.

**The issue that was off the list.** During the spring and summer of 1999, people working on the calculation noticed that the figures did not match. The concern was reported informally [@mco1999, p. 13]. There was a recording system for that, with its own name: Incident, Surprise, Anomaly. The team used email. The board wrote that failing to use the record helped the problem slip through the cracks [@mco1999, p. 22]. Part of the team did not even know what the record was for [@mco1999, p. 24].

**The risk with a paper response.** There was a fifth correction manoeuvre, kept for an emergency. Shortly before arrival, someone asked for it. The request was discussed aloud and was not carried out: the analyses and tests it required had never been completed [@mco1999, p. 19]. The plan existed in the schedule and did not exist in the world.

The probe was to pass 226 kilometres above the surface. The calculations made afterwards indicated 57. The minimum for survival was 80 [@mco1999, p. 13-14].

```svg alt="Three altitudes above Mars: 226 km planned, 80 km minimum and 57 km worked out afterwards" legenda="The altitudes are to scale with one another. The dashed line is the limit. The error was not large against the journey; it was large against the margin."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M0 240Q200 224 400 240V300H0z" fill="#7c3f2a"/><text x="200" y="272" font-size="16" fill="#ffd9c7" text-anchor="middle" font-weight="700">Mars</text><path d="M150 46.7H388" stroke="#34d399" stroke-width="3"/><text x="142" y="51.68000000000001" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">226 km</text><text x="268" y="39.68000000000001" font-size="15" fill="#34d399" text-anchor="middle">planned altitude</text><path d="M150 166.4H388" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="142" y="164.4" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">80 km</text><text x="268" y="159.4" font-size="15" fill="#facc15" text-anchor="middle">minimum for survival</text><path d="M150 185.3H388" stroke="#fb8b8b" stroke-width="3"/><text x="142" y="197.26" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">57 km</text><text x="268" y="202.26" font-size="15" fill="#fb8b8b" text-anchor="middle">altitude worked out later</text><path d="M60 46L60.0 176.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 184L54.0 173.0L66.0 173.0z" fill="#fb8b8b"/><text x="72" y="112" font-size="15" fill="#fb8b8b" text-anchor="start">difference:</text><text x="72" y="131" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">169 km</text></svg>
```

Look at what was **not** missing. There was no shortage of competent people, nor of someone who noticed, nor of a recording system, nor of an emergency plan. The passages were missing. The assumption had nobody to check it. The decision carried no notice to those who depended on it. The issue did not reach the list where someone with power would see it.

::: limite Beware the clarity of whoever reads afterwards
The report was written knowing the ending. In any project there are dozens of figures that do not match, and most are nothing. The board had little time: it published in November, to protect the next probe, which was to land in December. It is not proved that the record would have saved the spacecraft. Something smaller is proved, and it is enough: there was information with which to ask the question, and no path to take it to someone who could stop.
:::

## The next spacecraft had the corrected list and fell to another assumption
The board hurried to save the second probe, Mars Polar Lander, due to land in December. It asked for units to be checked, training in the anomaly record, a daily meeting. That spacecraft was lost too. The report on it is as instructive as the first, and less often quoted.

The probable cause was this. The probe's feet had sensors to signal that it had touched the ground, and the signal shut down the engines. When the legs opened, still high up, the jolt could generate a false touchdown signal. The program kept the signal. At a height of 40 metres it began to pay attention to the sensors, found the stored "touchdown" and cut the engines [@mpl2000, p. 26].

Now the part that matters. The false signal **was known**: it had appeared in the tests of the legs opening. But those who designed the program did not know about it. The requirement to ignore the sensor before 40 metres existed, without saying why, and it was lost on the way into the program's document [@mpl2000, p. 121-122]. In the review, which was well attended, nobody raised the subject. The person responsible for the sensor was not present [@mpl2000, p. 124].

Three lessons for your sheet.

**A rule without a reason gets lost.** "Do not read the sensor before 40 metres" looked like a detail. "Because the opening legs generate a false touchdown" is something nobody would have cut. It is the decision's fifth field.

**The list corrects the last disaster.** The team checked units, which was the previous error. An assumptions round has to start from today's plan, not from yesterday's fright.

**Whoever knows needs to be in the room.** No list format replaces the person who saw the signal in the test. Ask, in the invitation: who has already handled this thing that we know only from documents?

The board considered that there was little doubt about the cause, and warned that data were lacking to rule out the others, because the spacecraft was not transmitting during the descent [@mpl2000, p. xi].

## A payroll system that already knew the answer
The second case has lists to spare. In 2016, the government of Canada replaced the system that paid its staff. A year later there were 494,500 outstanding pay requests and 520 million Canadian dollars in wrong payments, over or under [@canada2018, p. 2].

The promised saving depended on an assumption. Each adviser looked after 184 employee files on average. With the single centre, it would be 200. With the new system, 400. In July 2015, months **before** the launch, the department measured it: it was 150. The audit records that the expectation of doubling was kept, when the result called for the assumption to be reconsidered [@canada2018, p. 9].

This is a different case from the probe's. The assumption was written down. It was tested. **The test disproved it, and nothing happened.** The line did not become an issue, because nobody moved it.

The rest follows the pattern. Of 111 functions examined by the audit, 30 had been removed or deferred. Of those left, a fifth did not pass the tests and were not tested again. The pilot, which would have shown the system in real use, was cancelled because the system had defects too serious for a pilot [@canada2018, p. 4-5]. When fourteen departments said they were very worried, the project's leaders told senior officials that the problems were resolved or had a procedure for resolving them [@canada2018, p. 13].

And the fourth letter: the decision to go live **was not documented**, which was contrary to the project's own rules [@canada2018, p. 13].

There is a lesson about the "status" column. "Resolved" and "has a procedure for resolving it" are different things, and one sentence joined the two. If the list had had a field for the evidence, the second would not have fitted.

::: limite Whose account this is
The source is the report of parliament's public accounts committee, which summarises the audit. Audits exist to find failures, and parliament exists to hold the government to account. Nor does the case show that a better list would have prevented the disaster: according to the audit, those who decided had the information and chose the deadline. No list solves that. It makes the choice visible, with a name and a date.
:::

## The list where lines die of old age
Go back to Brazilian internal audit, with a recent case and public numbers. In 2026, the Federal Institute Fluminense reviewed 310 old recommendations. Met: 40, or 13%. Cancelled because they no longer made sense: 35. For 127, a **new deadline** was given. And 108, more than a third, were closed as not implemented, having passed the time limit, with an expression worth keeping: **tacit assumption of the risk** by the management [@iff2026, p. 4].

Read it slowly. The recommendation pointed to a weakness. Time passed. The rule says that, after enough time, the management is considered to have accepted the risk. Nobody said "I accept". Silence said it, as in [aula:assincrono], and here it closed 108 lines.

The rule can be defended. A list that never closes anything also lies, and the report argues that closing the old ones frees effort for those that still matter [@iff2026, p. 5]. The closure is honest, because the words used are "not implemented". What is missing is the act: someone who looks at the 108 and writes, with their name, which ones they accept.

The new deadline deserves the first pass's question: what will be different this time? Giving a new date to 41% of a list is the gesture of "keep it with Caio", repeated 127 times. It may be right, if something has changed. If nothing has, in a year those lines will be in the other group.

Why do the lines not move? Frias asked those who audit and those who are audited, at the Pernambuco institute. There emerged 33 factors. Among those both sides named are lack of structure, difficult relations between departments, dependence on other bodies, changes of management, other priorities and lack of knowledge in those who had to act [@frias2021, p. 124-125]. One auditor cited the absence of a deadline as one of the causes [@frias2021, p. 123]. Only part of that is repaired by writing better. The rest is power, people and time, and the list only shows where they are lacking.

## A more complete list, and no indicator any better
If the list were always up to date, would the result improve? It seems so. In medicine, someone tested it, with random assignment.

Health records have their own problem list, and it suffers from what you imagine. In ten institutions in three countries, Adam Wright and colleagues looked for people whose test indicated diabetes and checked whether the disease was on the list. The proportion ran from 60.2% to 99.4%, with a mean of 78.2% [@wright2015]. One of the features of the best was shared responsibility: the list did not depend on doctors alone.

Later, the group built a prompt. When the data suggested a disease missing from the list, the system proposed adding it with one click. Four health systems drew lots for who would see the prompt. The list improved a great deal: 4.6 times as many problems added. And the indicators of quality of care, measured in one of the systems, **did not change** significantly [@wright2023].

::: debate What does the experiment say about project lists?
**Against the list:** it can become perfect without anyone being better cared for. Recording is not treating.
**In favour:** the study's team recalls that the list serves other purposes, such as informing whoever sees the patient next, and that the indicators used may not capture that. Those who already knew about the diabetes may already have been treating it.
**This lesson's reading:** the prompt solved the **writing down**. It did not touch who acts, with what time and what power. It is the same distance as between the disk line with Caio's name and the line with Abel's. If your improvement is only in the list, expect a result only in the list.
:::

For whoever runs the project, the study suggests a measure. Do not count how many lines are filled in. Count how many **changed something outside the list** in the last month. At the museum, the nine-minute meeting changed two.

## The spreadsheet changes what you wrote
Inês trusted a wrong order. The problem is bigger than hers, and science has measured it in public. Spreadsheet programs convert certain texts into dates by themselves. A gene called SEPT2 becomes 2 September. Mark Ziemann and colleagues examined articles in 18 genetics journals, from 2005 to 2015, and found damaged gene names in 704 of the 3,597 articles with lists in spreadsheets: one in five [@ziemann2016].

The warning was widely publicised. Some genes were **renamed** to escape the conversion. Five years later, a broader search with a better detector, in articles from 2014 to 2020, found errors in 3,436 of 11,117: 31% [@abeysooriya2021]. The two rates cannot be compared directly, because the method changed. The modest conclusion is enough: knowing about the defect did not remove it.

For the project's list, three precautions. Write the date with the year first. Check any code that looks like a date, such as "MAR-3" for the third box of the Maritime collection. And, once a month, read ten lines of the spreadsheet against the memory of whoever wrote them. If three are wrong, this week's issue is the spreadsheet.

## A technique recommended everywhere and tested little
The assumptions round sounds like good sense, and it is honest to say how much is known about it. The United States government handbook recommends it and illustrates it with a case told after the event: a series of crimes in 2002 in which it was assumed, too early, who the culprit was and what car they drove [@primer2009, p. 8]. An example chosen by someone who already knows the ending shows how the technique **could** have helped. It does not show that it helps.

Stephen Coulthart went to check. In his doctoral thesis at the University of Pittsburgh, he surveyed 80 analysts at an intelligence agency: one in three never used these techniques. In his review of a sample of the literature, he found moderate to strong support for three of them. The key assumptions check **is not** among the three [@coulthart2015]. We read the abstract. Lack of evidence is not evidence that it does not work; it may be that nobody has measured it.

Camuffo's study gives indirect support, on other ground. What can be said today: writing hypotheses and testing them changed decisions in experiments with small firms. That a list of assumptions improves projects is plausible and has not been demonstrated. The round costs forty minutes. Do it for the price, and measure.

## A machine that finds assumptions
Assumptions are written where nobody looks for them. Chen Yang and colleagues read the comments in the code of nine machine learning tools and found 3,084 sentences in which someone said they were assuming something, spread over 1,775 files. One of them, about copying data between devices, was false in certain cases. The issue it caused had been open for more than 17 months, with thirteen people involved [@yang2021, p. 1].

A later study by the same group asked programs to recognise assumptions in texts from two projects. A smaller model, trained for the purpose, was right very often, with an F1 score of 0.96. Conversational models, with no specific training, scored between 0.62 and 0.89 [@yang2024, p. 1, 22]. These are versions that have since changed, and texts from only one kind of project.

There is a limit that none of these numbers shows. The programs find assumptions that are **written**. The one that brought down the probe was nowhere written as an assumption: it was in the documentation as a requirement fulfilled. Use the machine to sweep minutes and messages and bring candidates. Leave to people the question "this works only if...".

## Who loses with a well-made list
- **Whoever has their name on the line.** An issue with a name and a date is a working tool and, in the wrong hands, a performance file. If the list appears even once in a staff appraisal, it ends the next day. Write that rule at the top of the sheet.
- **Whoever was not at the meeting.** Lines land on absent people. No name goes in without a "yes" from the person themselves.
- **Whoever does the invisible work.** Keeping the list tidy, chasing politely and telling the owners takes hours. It tends to fall to the same person every time, and almost never appears as work. Take turns, or recognise it.
- **Whoever is outside the project.** "Issue: residents complain about the noise" turns someone's pain into an obstacle to the objective. Rewrite it from the side of those who suffer and see whether the owner stays the same.

## When not to use it
In a team of four people who talk every day, a task board and a sheet of decisions are enough. In an incident, whoever is in command decides, and the list comes later. When the client demands the list as proof of diligence, keep theirs, short, and yours, useful, and tell people which is which. And when lines come back every month with a new date, stop writing. The problem is not in the list. Take **one** line to the management, the one that hurts most, with the question: are we going to resolve it, or accept it?

# agora
## Exercises, from a line to a project
::: exercicio 1. Which type is it?
Classify, and rewrite if necessary: (a) "The new system accepts accents"; (b) "The power may fail on moving day"; (c) "The accountant has had no access since Monday"; (d) "We are going to use the other school's template"; (e) "The council will release the money in August"; (f) "The team lacks commitment".
:::

::: solucao
(a) **Assumption**: it can be tested today, with an accented name. (b) **Risk**. (c) **Issue**; it still has to say whose job the access is. (d) **Decision**, with no reason. Write "because it has already passed inspection" and ask what it now assumes: that the two schools have the same rules.

(e) A mixed case. If the money **has already been** approved, it is an assumption, and a phone call checks it. If it still has to be voted on, it is a risk. The sentence hides which of the two. (f) None of the four. It is a judgement about people, with no fact. Ask what happened: "three tasks went overdue without notice in May". That is an issue, and its cause is not yet known.
:::

::: exercicio 2. The right owner
"Issue: the report cannot be finished because the purchasing department does not send the data. Owner: Lívia, the intern who prepares the report. Deadline: Friday." Apply the three-question test and rewrite.
:::

::: solucao
What needs to happen next? Purchasing sends the data. Can Lívia do that alone? No. Whose "yes" is it? The head of purchasing's, or that of someone who can ask that person. The line becomes: "the May file is missing, from purchasing. Owner: Otávio, head of reporting, until he has agreed it with purchasing. Wednesday. After that, Lívia finishes the report by Friday".

The original line made an intern responsible for another department. On Friday, the delay would have been hers. The new one puts the conversation between two people of equal weight.
:::

::: exercicio 3. What falls?
A school fair has these decisions: D1, "hold it in the yard", resting on S1, "it will not rain", or on S2, "the marquee arrives in time"; D2, "invite three classes", resting on D1 and on S3, "the yard holds 200 people"; D3, "hire a sound system", resting on D1. What falls if only S1 is false? And if S1 and S2 are? Which assumption would you test first?
:::

::: solucao
Only S1 false: D1 stays up thanks to the marquee, and nothing falls. S1 and S2 false: D1, D2 and D3 fall. S3 false: only D2 falls.

S3 is the first to test. It is already true or false today, measuring the yard takes an hour, and no other reason replaces it. S1 is not an assumption: it is a risk, because only the day will tell. The answer to rain is to look after S2, with a phone call and a deposit. The exercise shows why the marquee is worth more than the weather forecast: it is a second reason.
:::

::: exercicio 4. The order of the tests
Three assumptions: A takes 4 days and has a 50% chance of being false; B takes 1 day, with 10%; C takes 2 days, with 40%. Any failure stops the plan. Find the best order and the average time. From what chance of failure should B be the first?
:::

::: solucao
The ratios are $4/0.5 = 8$, $1/0.1 = 10$ and $2/0.4 = 5$. The order is C, A, B. The average time: $2 + 0.6 \times 4 + 0.6 \times 0.5 \times 1 = 2 + 2.4 + 0.3 = 4.7$ days. Starting with the shortest test, B, C, A, would give $1 + 0.9 \times 2 + 0.9 \times 0.6 \times 4 = 4.96$.

B moves ahead of C when $1/q < 5$, that is, with more than a 20% chance of failing. "Start with the quickest" is a good rule only when the chances are similar.
:::

::: exercicio 5. When testing is not worth it
Show that, if no result of the test would change what the team is going to do, the test should not be done, however likely the assumption is to be wrong. Then give an exception.
:::

::: solucao
Let $a$ be the planned action. The value of the test is the difference between the average result of choosing **after** knowing and that of choosing now. If, for each possible result, the best action is still $a$, the two are equal, and the test is worth zero. As it costs something, the balance is negative.

The exception lies outside the sum: telling someone. Even if the museum is going to photograph only the front whatever happens, knowing that 10% have faded makes it possible to say so to those who will do research. The action "tell the truth" is an action too. Whoever builds the model tends to leave it off the list.
:::

::: exercicio 6. Read someone else's list
A fictional list has 48 lines: 30 risks, 2 assumptions, 14 issues and 2 decisions. No line has changed type in six months. What do you suspect, and what do you ask first?
:::

::: solucao
Three suspicions. With 14 issues and no risk that became an issue, either all the issues were unexpected or nobody links one line to another. Two assumptions for a whole project suggest that the question was not asked. And 14 issues in six months without a new decision suggest that choices are being made off the list.

First question, addressed to those who do the work, not to whoever fills in the list: "what was the last difficult choice you made, and where is it written?". It opens up the others. Avoid starting with the 30 risks. They are the tidiest part and the least informative.
:::

::: exercicio 7. The dashboard that improved
After a clean-up drive, a fictional dashboard shows: lines with an owner, from 40% to 100%; lines with a date, from 55% to 100%; average time a line stays open, from 60 to 9 days. The management wants to give the team a prize. What three checks would you make first, and what result of each would change your mind?
:::

::: solucao
1. **How many owners know they are owners?** Draw ten lines at random and ask. If half do not know, the 100% is typing. 2. **How did the lines close?** Separate resolved, cancelled and reopened under another number. An average of nine days may be a drive of cancellations, as on the Fluminense list. 3. **What changed outside the list?** Ask people who suffered from three of the closed issues whether things got better.

If all three hold up, the result is good. The experiment with health records shows why the third is indispensable: there, completion rose a great deal, and the care indicators stayed where they were. As for the prize, be careful with the target. Rewarding closed lines teaches people to close lines.
:::

## A qualifying case: school meals and the app
::: exercicio 8. The case
A fictional network of 40 schools is going to replace paper orders for school meals with an app, on 1 August. Today is 10 July. You inherit the coordination and this list, with six lines:

1. Assumption: "all the schools have internet". No owner. No date.
2. Risk: "resistance from the cooks". Owner: Marli, supervisor. Review in August.
3. Issue: "the app does not accept special diet orders". Owner: supplier. Status: "in hand". Opened on 2 May.
4. Decision: "paper ends on 31 July". No author.
5. Assumption: "the cooks place orders once a week". Owner: Marli. Confirmed.
6. Issue: "12 tablets are missing". Owner: Renato, from IT. Deadline: 5 July.

Further facts, invented. The pilot was run in three schools in the centre. Marli confirmed line 5 by asking two head teachers. There are 61 children with severe allergies or diabetes. The chief nutritionist found out about line 3 yesterday. The education secretary has already announced the date on the radio. The supplier replies that special diets are "planned for the next version".

You have a thirty-minute meeting with the secretary tomorrow. Write: (1) the rewritten list; (2) what falls if each assumption falls; (3) what you take to the meeting and what you ask for; (4) what cannot be known by then.
:::

::: solucao A defensible answer, with comments
**(1) The list.** Line 3 goes to the top and changes owner. The supplier cannot own an issue of the network: it does not answer for the children. Owner: the chief nutritionist, who has the knowledge, together with whoever coordinates, who can keep the paper. "In hand" becomes "no date; planned for the next version". Line 2 is not a risk; it is a judgement. The fact behind it has to be found: what did the cooks say? Line 4 gains an author and a reason, or stops being a decision. Line 5 goes back to being an assumption: two head teachers are not the cooks, and nobody asked in the outlying schools. Line 6 is five days overdue; it still has to say whose "yes" the purchase needs. Line 1 gets an owner and a date: ringing 40 schools takes a day.

**(2) What falls.** If the internet fails in some schools, use of the app falls **in those**, and line 4 falls entirely, because paper ends for all. If orders are more frequent, the designed routine falls, and perhaps the delivery contract. The decision that all the lines hold up is number 4. It is the one in danger, not the app.

**(3) The meeting.** One sentence first: "from 1 August, 61 children will have no safe way for their food to be ordered". Then a decision to ask for, with three options. Keep paper only for special diets, in all schools, until the new version has been tested by the nutritionist: it preserves the date and creates two paths. Start only with the schools that have been checked: slower, safer. Postpone everything: the cleanest, and the most costly for whoever made the announcement. **I recommend joining the first two.** Price: two processes for some months and double work in the kitchens. Review: when special diets pass a test with real cases, not when the version comes out.

The possible harm here is a child's health. It does not enter the expected loss sum, nor is it traded against the date.

**(4) What is not known.** How many schools have internet in the kitchen, which is not the same as in the office. Whether the supplier has a date. What the cooks think. Tell the secretary all three, with the day on which each will have an answer.

**Another answer also holds up:** postponing everything by a month. It is better if the calls show many schools without the conditions, because two processes in forty kitchens also produce mistakes. The choice depends on a fact that can be obtained in a day. Saying so to the secretary is part of the answer.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Priority | Deals with the six in order | Puts diets at the top | Shows that they make line 4's decision unsafe |
| Types | Keeps those on the list | Corrects 5 | Corrects 2 and 5 and says which fact is missing in each |
| Owners | Chases the supplier | Changes the owner of 3 | Separates who knows, who can and who does |
| Request | "We need support" | Three options with a price | Recommends, gives a condition for review and says what is not known |

## A sheet to start today
Copy it, delete the examples and use it. It fits on one page on purpose.

- **At the top:** what this project wants to deliver, in one sentence. And: "this sheet is not used to appraise people".
- **Assumption:** this works only if ___. It supports ___. To be checked by ___, by day ___, because on that day we will ___.
- **Risk:** ___ may happen. The sign would be ___. The person watching is ___, again on day ___.
- **Issue:** ___ happened, and those who suffer are ___. ___ is missing, from ___. By day ___. It will be resolved when ___.
- **Decision:** we chose ___, because ___. It was decided by ___, on day ___. We now assume that ___.

The last space links the last line to the first. If it stays blank in every decision, the sheet is being filled in, not used.

## Five signs on Monday, and what to do with the answer that has not come
The museum's list now has 38 lines. Inês does not reread them all. On Monday, before opening her messages, she looks for five signs, in ten minutes. The habit is the author's practice.

| Sign | What Inês found this Monday |
|---|---|
| An item stuck for days | The camera contract, unchanged for eight days |
| A request without an owner | "Somebody needs to look at the insurance for the boxes" |
| A document not reviewed, close to its date | The text about returning the boxes, due on Thursday |
| A week above the hours | Caio, with three lines due on Wednesday |
| A decision spoken and not written | Abel said in the corridor that room 2 closes in May |

All five give warning **before** the day of the deadline. But notice Caio's name. Inês could take the table to the meeting and ask why everything is with him. It would be a quick way of teaching people not to put their own name on any line.

She goes to his desk. "Three things of yours are due on Wednesday. Was that a choice, or did they pile up?" They piled up. Two lines had landed there because he was the first to mention the subject. One goes back to Abel, who can sign. The other depends on an answer from outside.

This is where a list tends to get stuck. The manufacturer of the boxes has not yet said how much damp they can take. Naila wants to stop the returns until the answer comes: "if the box ruins the record, there is no way back". Abel wants to carry on: "the carrier has been paid". Both are protecting something costly.

| Way out | In favour | Against |
|---|---|---|
| Stop everything until the manufacturer answers | No record is at risk | Four stages wait for a question that affects only one |
| Carry on as if the answer were good | The calendar moves | The guess becomes a fact, and nobody remembers that it was a guess |
| Use a provisional answer, the most cautious one, and hold only what depends on it | Almost everything moves | The provisional answer costs more, and may stay for ever |

They chose the third. The line stopped being an "open question" and gained five parts:

- **What is missing, and why:** the box's maximum humidity; the manual does not say.
- **Who supplies it:** the manufacturer, through Naila's contact, by the 27th.
- **What applies until then:** the lowest limit among the boxes the museum already uses.
- **What is held up:** only the damp shelf. The other three carry on.
- **When the provisional answer ends:** on the 27th. If there is no answer, Abel chooses between having it measured in a laboratory and changing the box.

The last part keeps caution from turning into habit. Without it, in two years somebody will ask why the damp shelf was never returned.

Does looking every week help? There is good evidence that **monitoring your own progress** helps you meet goals. Benjamin Harkin and colleagues gathered 138 randomised studies with 19,951 participants: the average effect was 0.40, by convention between small and medium. It was larger when progress was recorded and when it was reported to other people [@harkin2016]. We read the abstract. Those are each person's goals, and not the lines of a project. Nor does the study ask what happens when "reporting to others" means exposing somebody to their manager. That is why Inês's round begins at a desk, and not on a big screen.

**The price of the choice.** The provisional limit made the team run a dehumidifier that may not have been needed. And ten minutes every Monday belong to Inês. They went into her job description, so that they would not become a favour.

::: exercicio Your Monday round
Look for the five signs in a real list of work. Choose one unanswered question and write the five parts of the line. Then write the first sentence you would say to the person whose name came up most.
:::
::: solucao
An example of a line: "The number of people enrolled is missing, because enrolment closes on the 30th. Supplied by: the office, by the 31st. Until then, 80 applies, the most the room can hold. Only the order for snacks is held up. On the 31st, with no number, we buy for 60 and say so." First sentence: "I saw four lines of yours this week. What would you take off here, if you could?".

**Marking, from 0 to 5.** The signs come from the list, and not from memory (1). The provisional answer is marked as provisional, with an end date (1). Says what is held up and what moves (1). The provisional answer errs on the less dangerous side (1). The sentence opens a conversation, and does not call anyone to account (1).
:::

**One step up.** A principal reads the expired provisional answers across several projects: they show where the house runs on guesswork. A director looks at the sign of the week above the hours and asks the question nobody below her can ask: which of these three things do I stop asking for?

## A research project that fits into a semester
**Question.** In projects that keep lists of assumptions, how often does an assumption fall, how long does it take to become a recorded issue, and what happens to the decisions that depended on it?

**Method.** A trace study of open-source projects and of lists published by public bodies. Select sentences in comments, discussions and minutes by words such as "assume" and "suppose". Two people classify them separately and measure their agreement.

**Data.** For each assumption: the date it was written, the date it was disproved, if it was, the date of the first record of the issue and the number of changes linked to it. At least 300 assumptions in ten projects.

**Analysis.** Time until it falls, with a survival curve, since many will not have fallen by the end of the study. Compare those written in a visible place with those written only in the code.

**Threats to validity.** Only assumptions someone wrote down appear, and the worst are the others. A project that writes more may be more careful in everything. And "disproved" depends on someone having noticed.

**Ethics.** The traces are public, and the people did not expect to be studied. Publish results per project, without the names of those who wrote the wrong assumption.

# lembrar
## What is firm, what is reasonable and what remains to be measured
**Firm.** A specification that has been met does not guarantee the result without the knowledge of the world that completes it; that is a matter of logic. The best order of tests, when the first failure ends everything, follows the ratio between cost and chance. Year-first dates sort themselves. And compulsory lists, with someone responsible and a text, can have most of their lines with nobody looking: the Pernambuco and Fluminense numbers are public.

**Reasonable.** Writing hypotheses and testing them changes decisions, with good experiments in small firms. The passages between types are the weak point: large cases show it, and cases chosen for their disaster do not prove a rule.

**Still to be measured.** Whether keeping this list improves projects; the closest experiment, in health records, improved the list and not the indicators [@wright2023]. Whether separating the four types helps more than a single list. How many of the assumptions that matter a team manages to find.

## The underlying debate: record or talk?
One side says the problem is **recording**. The probe was lost with the doubt stuck in emails. The Canadian decision left no paper. Write it down, and the matter will have somewhere to be followed up.

The other says the problem is **relationship**. The same board that asked for the record to be used also asked for a daily fifteen-minute meeting with everyone together, people from one team sitting with the other, and permission to insist until the matter was closed [@mco1999, p. 23]. In Canada, the warnings reached in writing those who were deciding.

Both are partly right, and what settles it is **where the information stops**. If it stops with a person who does not know whom to tell, recording is missing. If it reaches someone who can act and nothing happens, more recording only documents the refusal. Before creating another column, follow the last serious issue backwards and see on whose desk it stopped.

## Three open questions
::: aberto Does checking assumptions improve a project's result?
**Why it is open:** Coulthart found support for three analytic techniques, and this is not one of them [@coulthart2015]. Camuffo and colleagues found an effect on decisions in small firms [@camuffo2024].
**Method:** an experiment with teams assigned at random to hold, or not, a forty-minute round at the start and halfway through the project.
**Data:** how many assumptions fell, in which week, and the rework in days.
**Threat:** those who hold the round also talk more; give the other group forty minutes of free conversation.
**What would change the conclusion:** if free conversation yields the same, the merit lies in the time together, not in the technique.
:::

::: aberto Why does a disproved assumption stay in the plan?
**Why it is open:** in the Canadian case, the measurement existed seven months earlier, and the expectation did not change [@canada2018, p. 9]. The audit describes the fact and does not measure the cause.
**Method:** a study of matched cases: projects in which a contrary measurement appeared and changed the plan, and projects in which it did not.
**Data:** who received the measurement, in what form, how long there was to the public date and how much had already been spent.
**Threat:** cases in which the plan changed rarely become reports.
**What would change the conclusion:** if the publicly announced date is the main factor, the list matters less than the calendar of announcements.
:::

::: aberto Can assumptions be found that nobody wrote down?
**Why it is open:** the programs studied recognise sentences that declare an assumption [@yang2024]. The costliest ones have no sentence.
**Method:** give people and language models the initial plan of projects that have already ended and ask what would have to be true; compare with what in fact fell.
**Data:** how many of those that fell were foreseen, and how many false leads came with them.
**Threat:** the model may have read about the outcome; use projects with no public account.
**What would change the conclusion:** if the lists bring many hits and few false leads, the round can start from them.
:::

## What would make this lesson change its advice
If a good experiment shows that a free conversation finds as many assumptions as the round, stay with the conversation. If it shows that lists with four types are read less than a single list, merge everything and keep the question "what rests on this?". And if the teams that record most turn out to be those that resolve least, the advice becomes the opposite: fewer lines and more phone calls.

## For Monday
1. Take your project's most expensive decision and complete: "it works only if...". Stop at the third sentence.
2. Choose the sentence that can be checked today. Check it.
3. Open the list and look for an assumption already disproved that nobody has moved. There is almost always one.
4. In each issue, replace "in progress" with "___ is missing, from ___".
5. Look at the names. Cross out those who cannot do the next thing, and go and talk to those who can.

If there is time for only one, do the third. It is the line for which the team has already paid for the answer and has not yet used it.
