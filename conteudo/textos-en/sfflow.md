# ideia
## A rule that wakes up by itself
Flow, trigger and validation share the same shape underneath: **when** something happens, **if** a condition holds, **do** this. Databases with rules like these have been studied since the 1980s, under the name of active databases. The advantage is that nobody has to remember. The price is in the name: nobody calls the rule. Whoever reads the program that saved the opportunity does not see, there, what else is going to run.

When two rules wake on the same event, someone has to decide which goes first. Each product decides in its own way.

| Where | Who chooses the order between two rules on the same event |
|---|---|
| the SQL standard, according to the PostgreSQL manual | the date of creation [@pgtrigger] |
| PostgreSQL 19 | the alphabetical order of the name [@pgtrigger] |
| Apex triggers, version 68.0 | nobody: the order is not guaranteed [@sfapex, p. 282] |
| different kinds of piece in Salesforce, version 68.0 | the published list, with 20 steps [@sfapex, p. 280-282] |

The second row looks odd and is honest: renaming a trigger may change a price, but anyone can predict when. The third is the one that brought down the Farol bookshop in the first pass.

## "It works" hides three questions
In 1992, Alexander Aiken, Jennifer Widom and Joseph Hellerstein separated what can be asked about a set of rules, and showed how to check each thing without running it [@aiken1992].

::: definicao Three guarantees
A set of rules **terminates** when, from any starting state, there comes a time when no rule has anything left to do. It is **confluent** when, for each starting state, the final state is the same in any permitted order. And it is **observably deterministic** when the sequence of what can be seen from outside, such as emails and messages, is also always the same.
:::

The three are independent. Two rules may always terminate and leave different values: that was Farol. They may leave the same value and send the emails in another order. A test with a single opportunity answers none of the three, because it sees one order and one starting state.

The problem has a history in Brazil. A dissertation from the University of São Paulo, from 1999, starts from the complaint Lúcia made at the bookshop: developers cannot get an overall view of the rules that already exist, and so do not know whether the set is confluent. The proposal was to write the rules as **decision tables** [@furtado1999]. Twenty-seven years later, the single page listing every automation on the object is still the best first step.

## "Flow or Apex?" is two questions, and they get confused
The first is about **when to act**: before or after storing, on this record or on another. Flow and Apex have a place at both moments. The second is about **who writes it and who mends it**. Changing the tool does not solve the first: a mistake of order in blocks is still a mistake of order in a program.

Salesforce's guide for architects, which we read on the site on 30 December 2026, adds a third recommendation: choose **one way in per object**, Flow or trigger, and avoid the two together. It is not on this lesson's list of works, because the site refused our automatic check of the address.

Other lessons cover the limits on each transaction, in [aula:sflimites], the road from test to production, in [aula:sfambientes], and who may see the record that the automation touched, in [aula:sfacesso].

# imagine
## What the oven explains and where it misleads
The bakery gets the main point right: before the oven, changing the dough costs little; afterwards, all you can do is wrap and notify. It gets another thing right too: whoever checks the weight sees the dough as it arrived, not as it was ordered.

In three places, the comparison fails.

- **Baked bread does not go back. A record does.** "Stored" is not yet "committed". If something fails before step 19 on the list, everything is undone, the warehouse task included. The real oven is the commit.
- **The bakery has one dough at a time. The load has two hundred.** If one comes out bad, the platform may take it off the tray and **bake the others again, from the beginning**. The hands that already worked work again. A whole defect in the part "Break it on purpose" lives there.
- **In the bakery, people talk.** Whoever does the filling tells whoever does the weighing. Automations do not tell one another. The only conversation between them is the value one left in the field and the other found.

# preveja
## The question forwards and the question backwards
"If I save this, what happens?" is a question asked **forwards**. "This value is wrong; what caused it?" is asked **backwards**. Nara asked the second, and it is the one that takes up the afternoon.

A British experiment from 2001 measured the difference in programs drawn as boxes joined by arrows. Sixty first-year students answered both kinds of question. Following the drawing backwards took longer in **all** the layouts tested, with arrows or with plain lines [@chattratichart2001, p. 5 and 6]. In a short program, which fitted on the screen, the difference did not show in the drawings [@chattratichart2001, p. 5]. These are beginners reading artificial drawings. Even so, the message fits the experience of people who give support: a Flow shows the outward journey well and helps less when you arrive at the end.

What can you do about it? Keep the trail back. A field called "last automation that changed the discount", filled in by whichever changes it, turns a backwards question into a reading.

## When the order is not written down, we invent one
Researchers from Chicago and Brown showed "if this, then that" rules to 153 people and asked what was going to happen. When two rules fired at the same time and nothing said which came first, the right answer was "it depends". **22.4%** got it. With rules that did not have this ambiguity, 83.6% did. Of those who were wrong, half assumed the order that seemed natural to them [@brackenbury2019, p. 8].

Knowing how to program helped a little. People who programmed were right more often and had **less** confidence in their own answer [@brackenbury2019, p. 9]. The rules were about home automation, the people were recruited on a platform for paid tasks, and they read rules already made instead of writing them. What you take to the bookshop is modest: "of course the discount comes first" is a sentence that deserves to be written down, because for the other person the opposite may be the natural one.

## "A drawing is clearer than code"
It depends on the question. A review of studies, signed by four researchers in the field, reports that flowcharts helped people understand nested conditions, and that no study found an advantage for them across the work of programming as a whole [@blackwell2001, p. 3]. In an experiment with a visual language widely used in laboratories, understanding the drawn version took **twice** as long as the text version [@blackwell2001, p. 4]. The explanation the authors prefer is not "pictures are worse". It is training: there is a way to read and to lay out a drawing, and almost nobody teaches it.

So, if your company chose Flow so that sales could read it, test the reading. Show a Flow to Nara and ask her to say what happens with £6,000. Ten minutes are worth more than the product's promise.

# rodar
## The same change of order gives 450 more or 50 less
The first pass showed two triggers and a sale of £6,000. It is tempting to conclude that one of the orders "gives a bigger discount". Run it with other values before you take that to a meeting.

```python rodar
from itertools import permutations


def discount(v):
    return v * 90 // 100


def voucher(v):
    return v - 500 if v >= 6000 else v


def finals(rules, start):
    out = {}
    for order in permutations(rules):
        v = start
        for rule in order:
            v = rule(v)
        names = " > ".join(r.__name__ for r in order)
        out[names] = v
    return out


for start in (5000, 6000, 6600, 6700, 7000):
    r = finals([discount, voucher], start)
    a, b = r["discount > voucher"], r["voucher > discount"]
    print(start, a, b, "difference", a - b)
```

Below 6,000, the order does not matter. From 6,000 to 6,666, starting with the discount leaves the price 450 **higher**. Beyond that, starting with the discount leaves the price 50 **lower**. The sign has flipped.

The sum explains it. Let $v$ be the value. With the voucher first, $v \ge 6000$ gives $0.9(v - 500) = 0.9v - 450$. With the discount first, the voucher only comes in if $0.9v \ge 6000$, that is, from $6{,}666.67$. Below that you are left with $0.9v$, which is 450 more. Above it, $0.9v - 500$, which is 50 less.

```svg alt="Step chart: zero difference up to 6,000, plus 450 from 6,000 to 6,667 and minus 50 after that" legenda="Above the line, starting with the discount leaves the price higher. Below it, lower. The sign flips at 6,667."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">discount first, compared with voucher first</text><path d="M50 150H384" stroke="#475569" stroke-width="2"/><path d="M50 150H149" stroke="#94a3b8" stroke-width="5" stroke-linecap="round"/><path d="M149 51H259" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><path d="M259 161H380" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><path d="M149 44V182" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M259 44V182" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 4"/><text x="99.5" y="138.0" font-size="15" fill="#c3cedb" text-anchor="middle" font-weight="400">the same</text><text x="203.94500000000002" y="75.0" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">+450</text><text x="319.445" y="187.0" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">−50</text><text x="44" y="155.0" font-size="15" fill="#a9b7c6" text-anchor="end" font-weight="400">0</text><text x="149.0" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">6,000</text><text x="259.00055" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">6,667</text><text x="200" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">value of the sale, in pounds</text></svg>
```

Two cautions come out of this. Someone who tested only with 6,000 would tell finance that the chosen order protects the margin, and would be wrong for every larger sale. And "first the discount, then the voucher" is a **commercial policy**: it decides how much a large school pays. It should not come out of a conversation among the people who program.

## Which pairs need a conversation?
With five automations, there are 10 pairs. With 20, there are 190. Nobody discusses 190 pairs. You can rule out almost all of them without running anything, by looking at **what each one reads and what each one writes**.

::: teorema Whoever does not touch what the other uses can swap places
Let each automation be a function that reads the fields in a set $L$, changes only the fields in a set $G$, and whose result depends only on what it read. If $G_1$ has no field in common with $L_2 \cup G_2$, and $G_2$ has no field in common with $L_1 \cup G_1$, then running 1 and then 2 gives the same as running 2 and then 1.
:::

::: demonstracao
Compare field by field. A field in $G_1$ is not in $G_2$, so only automation 1 writes it. It reads $L_1$, which automation 2 does not touch, and so writes the same value in both orders. The same holds, with the roles swapped, for a field in $G_2$. Nobody changes a field outside $G_1$ and $G_2$. Every field ends up the same.
:::

The program applies the theorem to the bookshop's sheet, with one extra piece: a supplier's voucher.

```python rodar
from itertools import combinations

sheet = {
    "Discount flow": ({"value", "discount"}, {"discount"}),
    "Value trigger": ({"value", "discount"}, {"final"}),
    "Region flow": ({"postcode"}, {"region"}),
    "Minimum rule": ({"final", "approver"}, set()),
    "Supplier voucher": ({"value", "final"}, {"final"}),
}


def clash(a, b):
    (reads_a, writes_a), (reads_b, writes_b) = a, b
    return sorted(writes_a & (reads_b | writes_b) | writes_b & (reads_a | writes_a))


free = 0
for x, y in combinations(sheet, 2):
    fields = clash(sheet[x], sheet[y])
    if fields:
        print(f"{x} / {y}: {', '.join(fields)}")
    else:
        free += 1
print("pairs with no clash:", free)
```

Of 10 pairs, 6 are free. Four are left, and each line says **because of which field**. It is the agenda for the meeting, already written.

```svg alt="Five automations; four links with the name of the contested field; the region one has no link" legenda="Each line joins two pieces that compete for a field, written beside it. A piece with no line can run in any position."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M80 60L200 140" stroke="#f472b6" stroke-width="2.5"/><path d="M200 140L88 236" stroke="#f472b6" stroke-width="2.5"/><path d="M200 140L306 236" stroke="#f472b6" stroke-width="2.5"/><path d="M88 236L306 236" stroke="#f472b6" stroke-width="2.5"/><text x="92" y="108" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">discount</text><text x="108" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><text x="294" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><text x="200" y="229" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">final</text><rect x="11.0" y="41" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="80" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Discount flow</text><rect x="131.0" y="121" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="200" y="145" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Value trigger</text><rect x="19.0" y="217" width="138" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="88" y="241" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Minimum rule</text><rect x="258.0" y="217" width="96" height="38" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="306" y="241" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Voucher</text><rect x="253.0" y="41" width="138" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="322" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="600">Region flow</text><text x="322" y="98" font-size="15" fill="#34d399" text-anchor="middle" font-weight="400">on its own</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">4 lines, 4 conversations</text></svg>
```

::: limite What the sheet does not see
The test is cautious: it points to a possible clash, not to a defect. "Discount flow" and "Value trigger" clash over the discount, and the published order already settles that pair. It also depends on the sheet telling the truth. An automation that reads the field by an indirect route, such as a formula, or that writes to another object that writes back, has to be listed with those reads and writes. And the condition that switches the automation on counts as a read.
:::

Elena Baralis and Jennifer Widom refined this idea in 1994. Instead of only comparing the names of fields, their method looks at the **conditions**: a rule that touches accounts below 500 and another that touches accounts above 5,000 use the same field and never meet [@baralis1994, p. 485]. If your sheet points to too many clashes, that is the next step.

# linhas
## The list of 20 steps, folded into six
The documentation for version 68.0 lists 20 steps [@sfapex, p. 280-282]. Learning them by heart does not help. Grouping them does.

| Steps | What happens | The question you ask here |
|---|---|---|
| 1 and 2 | loads the old record and puts the new values on top | who saved: a screen, a program, a load? |
| 3 and 4 | Flows before saving; then triggers before saving | do two of them write the same field? |
| 5 and 6 | validations; then duplicate rules | do they judge the value typed or the value left behind? |
| 7 | stores, without committing | |
| 8 to 18 | triggers after saving, assignment, old workflow rules, Flows after saving, totals on the records above, sharing | who here stores again and restarts the queue? |
| 19 and 20 | commits; only then do emails and asynchronous jobs go out | is what cannot be undone really after 19? |

The list changes with the version. The same manual warns that, up to version 53.0 of the API, Flows after saving ran in another position [@sfapex, p. 282]. An old text may be right for its time and wrong for you.

## Step 11 opens a door after the front desk
Old workflow rules can change a field at step 11. The manual says what runs again after that: the storing, the system's checks and the update triggers, **once**. And it says what does not: custom validations, Flows and duplicate rules [@sfapex, p. 281].

Think of Rubem's rule, which refuses a discount above 10% without approval. It looks at step 5. If a forgotten workflow rule puts in 15% at step 11, the record is stored with a value the validation would have refused. Nobody cheated. The front desk is on the fifth floor, and someone came in through the eleventh. If your company still has active workflow rules, start the inventory with them.

## Starting again is not repeating everything
When an automation stores the record itself again, the queue restarts. But a short note in the manual says that, in this **recursive save**, steps 9 to 17 are skipped [@sfapex, p. 280]. Step 14 is in the middle: Flows after saving. Anyone counting on one of them to react to the second change may be left without the reaction. It is one more reason to change the record itself **before** saving, when there is no second lap.

## Is comparing in pairs enough?
The sheet compares two automations at a time. With three or more, could the order among all of them still play a trick?

::: teorema If every pair swaps, every order gives the same result
Let $f_1, \dots, f_n$ be automations that run once each. If, for every pair and every state, running $f_i$ and then $f_j$ gives the same as running $f_j$ and then $f_i$, then all $n!$ orders lead to the same final state.
:::

::: demonstracao
Take any order. If two neighbours are not in the position you want, swap them. What ran before them has not changed, so they start from the same state. Since the pair swaps, the two leave the same state they left before. What runs afterwards also starts from the same place. So the final state has not changed. Swapping neighbours, like someone sorting cards in the hand, takes you from any order to any other in a finite number of steps. All of them have the same ending.
:::

This is the simple version of the result by Baralis and Widom, which also holds for rules that wake other rules [@baralis1994, p. 484]. They demand more: that one rule neither switches the other on nor off. And they are candid about its reach: the condition is **sufficient**, and it looks too strong, but there is no way to loosen it without giving the rules a **priority**.

The converse does not hold. Three automations may always give the same ending with one pair that does not swap. Imagine one that doubles the discount, another that squares it and a third that sets it to zero. Doubling and squaring do not swap: 3 becomes 36 or 18. But after the zero everything stays zero, and before it nothing matters. All six orders give zero. The sheet would point to a clash that, in that set, makes no difference.

Notice what this says about the Farol fix. The two triggers will **never** swap places without changing the price: that is arithmetic. Putting the rules in a written order did not make them compatible. It made the choice visible, with a name and a date. The priority is the decision that was missing.

# quebre
## The flag that works until the day of the load
Maré follows the first pass's plan: an Apex trigger reserves books. To stop it running twice in the same save, Ivana uses a well-known trick, a variable that starts as "I have not run yet" and changes after the first time. The manual shows the possibility: variables like this last for the whole transaction and can tell a trigger when to leave [@sfapex, p. 70].

It passes every test. Then a file arrives with one bad record in the middle.

The manual describes what the platform does when the load accepts **partial success**. It tries them all. If some fail, it sets those aside and tries **again** with the good ones, up to three times in total. The triggers run again [@sfapex, p. 168]. And the variable does not go back to its starting value [@sfapex, p. 282]. The program below imitates only that.

```python rodar
def save(batch, guard):
    memory = {"ran": False}
    pending = list(batch)
    for attempt in (1, 2, 3):
        reserved = {}
        bad = [r for r in pending if r["new"] == 0]
        if guard == "flag":
            act = not memory["ran"]
            memory["ran"] = True
            chosen = pending if act else []
        else:
            chosen = [r for r in pending if r["new"] != r["old"]]
        for r in chosen:
            reserved[r["id"]] = r["new"]
        if not bad:
            return attempt, len(pending), reserved
        pending = [r for r in pending if r not in bad]


batch = [
    {"id": 1, "old": 0, "new": 30},
    {"id": 2, "old": 0, "new": 0},
    {"id": 3, "old": 0, "new": 50},
]
for guard in ("flag", "compare"):
    turn, saved, reserved = save(batch, guard)
    print(f"{guard}: attempt {turn}, {saved} saved, reserved {reserved}")
```

With the flag, two records were saved and **no** book was reserved. Follow the sequence. On the first attempt, the trigger reserved and raised the flag. The bad record brought the attempt down, and the reservations were undone. On the second, the trigger saw the flag and left. The save succeeded.

```svg alt="Two attempts side by side; in the first the reservation is made and undone; in the second nothing is reserved; a yellow band, the flag, crosses both" legenda="What was stored is rolled back between attempts. The variable, in yellow, is not. It is what silences the trigger in the second."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="136" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">attempt 1</text><text x="300" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">attempt 2</text><path d="M218 12V154" stroke="#475569" stroke-width="2" stroke-dasharray="5 5"/><rect x="60" y="40" width="146" height="40" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="133" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3 records</text><rect x="230" y="40" width="146" height="40" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="303" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">2 records</text><rect x="60" y="94" width="146" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="133" y="117" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">reserved</text><text x="133" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">then undone</text><rect x="230" y="94" width="146" height="54" rx="8" fill="#141c26" stroke="#475569" stroke-width="2" stroke-dasharray="6 4"/><text x="303" y="117" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">nothing reserved</text><text x="303" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">and saved</text><path d="M133 184H368" stroke="#facc15" stroke-width="5" stroke-linecap="round"/><path d="M133 184V162l22 8l-22 8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M133 184H368"/></circle><text x="262" y="212" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the flag stays up</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400"></text></svg>
```

Nothing turns red. The screen says "2 of 3 saved", which is true. The defect shows up days later, in the warehouse.

The way out is in the guide on the site for architects and in the second half of the program: instead of remembering "I have already run", the trigger asks **"did the value change?"**, comparing the new record with the old one. That question has the same answer on any attempt. Keeping the codes of the records already dealt with, another common recipe, falls into the same hole as the flag: the list also survives the attempt that was undone. [aula:idem] gives a general name to the property that was missing.

## Comparing does not stop a ping-pong
The comparison solves the repetition. It does not solve two rules that disagree. In April, the bookshop has a discount cap of 10% and a loyalty scheme that guarantees **at least** 12%. Each rule acts only if the value would change.

```python rodar
LIMIT = 16


def cap(d):
    return min(d, 10)


def loyalty(d):
    return max(d, 12)


def save(discount, rules):
    history, changed = [discount], True
    while changed and len(history) <= LIMIT:
        changed = False
        for rule in rules:
            new = rule(history[-1])
            if new != history[-1]:
                history.append(new)
                changed = True
    return history, changed


for name, rules in (("cap only", [cap]), ("both", [cap, loyalty])):
    history, cut = save(15, rules)
    print(name, history[:6], "changes:", len(history) - 1, "cut off by the limit:", cut)
```

The values really do change, on every lap. The guard has nothing to hold on to. In the program, a limit of 16 changes ends the quarrel. It imitates one that exists: in version 68.0, a chain of triggers calling one another stops at 16 levels [@sfapex, p. 354], and the transaction fails with an error that the code itself cannot handle.

Theory says where to look before it happens. Draw a dot for each rule and an arrow from one to another when the first can wake the second. If the drawing **has no way back**, the set terminates [@baralis1994, p. 481-483]. If it has one, it may terminate, and someone has to explain why. Here the way back is "cap wakes loyalty, loyalty wakes cap", and there is no explanation. The fix belongs to the business: which of the two wins?

## The tools warn you little
A team at the University of Washington tested eight commercial products that let people with no technical training create rules. It wanted to know which known mistakes each one prevented. **All eight** allowed rules that contradict each other [@palekar2019, p. 141]. One of them is called Microsoft Flow, which is another product, not Salesforce's Flow. The study is from 2019 and looked at home automation.

The reason the authors give holds for any product: the tool can see that two rules are fighting, but it does not know which one you wanted. A warning would help. The decision would still be yours.

## The only experiment we found with Flow and Apex, read slowly
A dissertation from Aalto University, in Finland, did what internet debates do not: it taught both tools to the same 18 people, gave them the same task and marked it with the same cases [@kermanchi2022, p. 24-26]. The task resembles ours: an opportunity above 10 thousand creates a task, fills in a field and sends an email.

| | Flow | Apex |
|---|---|---|
| mean mark, from 0 to 10 | 9.10 | 7.28 |
| those with 2 or more years of programming | 9.08 | 8.67 |
| those with less than 2 years | 9.11 | 5.89 |

Source: [@kermanchi2022, p. 28 and 29]. The mean difference is 1.82 points. From the published test, we worked out a 95% interval of about 0.8 to 2.9. For people who program, the tools almost tie. For those starting out, Flow is worth three points.

Now, what you **cannot** take from it.

- **The order was the same for everybody**: Flow first, Apex a week later. The second time, people already knew the task. That should help Apex, and it lost all the same. The author recognises the problem [@kermanchi2022, p. 45].
- **The task asked for a solution that could handle large amounts of data** [@kermanchi2022, p. 55]. The three marking cases use **one record at a time** [@kermanchi2022, p. 69-72]. A solution that breaks with 200 could score 10. Maré's load is precisely what went unanswered.
- **They were 18 people who program**, some of them recently hired by the same company. Téo, who does not program and knows the business, is not in the sample.
- **The study measured writing for an hour**, not changing it two years later.

A detail for anyone who quotes it: on page 28, the text says that the less experienced people's mark in Apex was 5.39; the table on page 29 says 5.89. Both groups had nine people, and only 5.89 fits the overall mean of 7.28.

## What the forums tell, and what they cannot tell
A study of 301 posts from two forums about low-code tools found that almost every compliment has a mirrored complaint: quick to learn and a long curve; cheap and expensive; maintainable and hard to debug [@luo2021, p. 8 and 9]. People are not being inconsistent. They are at different moments: the first week and the second year. In another collection, of about 33 thousand posts, Salesforce accounts for close to 30% of the questions [@alamin2022, p. 42]. That measures who asks there, not how much difficulty each product causes.

# agora
## The Thursday when nobody could change 10 to 12
March. The first pass's decision is in force: the opportunity's discount left Téo's Flow and went into Ivana's trigger. The order lives in one place, and no school has received a wrong quote since.

Wednesday, six in the evening, this message reaches the group:

*"Everyone, Teachers' Week opens tomorrow, and I agreed 12% with four schools. Téo, can you change it for me? Nara."*

Until February, Téo would change it in twenty minutes. Now the number lives in a program. Ivana works Tuesdays and Wednesdays, and Wednesday is over. The next change goes out next Tuesday.

Téo has an idea, and writes to Nara alone: *"I'll make a Flow after saving that swaps 10 for 12 on those four. Nobody needs to wait."*

**Stop here.** Before you judge Téo, work out what he is proposing. The new Flow would write 12 after everything was done. The queue would restart, the trigger would redo the price, and Rubem's rule, which refuses more than 10% without his name, would bring down the whole save. Nara would see the same baffling refusal that opened this lesson. And there would be two writers on the same field, which is the defect the February change came to remove. He is not sabotaging anything. He is helping a colleague, with the tool that was left in his hands.

On Thursday, Lúcia gets the four of them together for half an hour. This is what was heard:

- **Nara**: "Two schools have already bought elsewhere. That was £9,000. The order looked lovely."
- **Téo**: "I used to answer to sales. Today I answer 'Tuesday'."
- **Rubem**, from finance: "I prefer the delay. Since it left the Flow, nobody gives a discount without my name."
- **Ivana**: "I have to say something against myself. I am paid by the day. Each of these requests is a day for me. I don't want to be the person who decides whether it is worth it."

Notice what came up. Nobody argued about Flow versus Apex. They argued about **who controls the speed of sales**. In February, moving a calculation looked technical. It also took a piece of Téo's job away, gave Rubem a control he had not asked for and turned a contractor into a compulsory stop.

**Lúcia's proposal** separates two things that had travelled together. **How** the sum is done, and in what order, stays in the trigger, with a test. **How much** the discount is becomes a configuration record that the trigger reads: percentage, minimum value, start and end dates. Téo edits that record. Above 10%, the validation rule still demands Rubem's name.

The price, said out loud:

| Who | Gains | Loses |
|---|---|---|
| Téo | changes the number in minutes | still cannot create a new rule on the opportunity |
| Rubem | his name is still required above 10% | has to answer the same day in a campaign week |
| Ivana | stops being the bottleneck | a day's work now, £900, and fewer days afterwards |
| Nara | a campaign that opens on the date | cannot promise 12% before Rubem says yes |
| Lúcia | the order in one place | one more piece to explain, and one more test, with 0, 10 and 15% |

There was a cheaper way out: having Ivana on call in campaign weeks, £900 each time. With two campaigns a year, the configuration record costs half as much within a year. If there were only one campaign, the money would tie, and being on call would leave one piece fewer to look after.

### What helps to read this scene
Beth Bechky studied a factory where engineering, technicians and assembly worked on the same drawings and the same machines. The abstract says two things at once: these objects **help** to solve problems between groups, and whoever has authority over them reinforces or redraws the border of each group's work [@bechky2003]. The Flow was an object like that. When Téo lost the screen, he also lost the daily proof that sales needed him. Applying the study to a bookshop is this lesson's reading.

On low code, a 2025 paper listened to 57 people at two multinational technology firms. The abstract concludes that freedom and standards have to be handled together and revisited over time, not chosen one against the other [@viljoen2025]. In Brazil, a dissertation from the Getulio Vargas Foundation, with 11 interviews, placed governance and agreement between business and technology among the main factors for success [@souza2024]. These are abstracts, interviews and people who agreed to talk about the subject. None measures how much is lost when the border moves without a conversation.

::: exercicio Five sentences to Téo, on Thursday morning
You are Lúcia and you saw the message he sent only to Nara. Write to him before the meeting. The message has to stop the parallel Flow without treating him as the culprit.
:::

::: solucao
*Téo, I saw your idea of a Flow for the four schools, and I understood why: February's change took this out of your hands, and I did not ask how you would serve a campaign. Please do not publish it. Your Flow writes 12 at the end, the queue restarts, and the 10% rule brings everything down: Nara would see that mysterious refusal again. At 10 o'clock I want to leave the room with a way for you to change the percentage without depending on Ivana. Bring the last three requests you could not meet: they are the argument.*

One point for each item: it recognises the reason before the request; it takes on the decision-maker's share; it says **why** the Flow does harm, with the technical fact; it asks for something clear, with a time; it gives him a part in the solution. Zero if the message says "you tried to get round the process".
:::

**One step up.** Whoever runs the bookshop would see three mistakes of their own. In February they approved a change that put a sales field in the hands of one person who comes in two days a week, and the question "and in a campaign week?" was not on the sheet. They paid by the day the only person able to unblock it. And they learned of the £9,000 loss from an angry message, because nobody was measuring how long a sales request waits. The next architecture decision should reach the table with one more line: *who gets slower because of this, and who told that person?* [aula:pessoachave] deals with the risk of only one person knowing.

## The automation sheet, filled in
One per object. It is the page Lúcia asked for in the first pass, with the columns that this lesson's defects showed to be missing.

| Piece | Step | Reads | Writes | Who decides the rule | Who mends it | If it runs twice |
|---|---|---|---|---|---|---|
| Region flow | 3 | postcode | region | sales | Téo | same value |
| Price trigger | 4 | value, configuration | discount, final | sales and finance | Ivana | same value |
| Discount validation | 5 | discount, approver | nothing | finance | Téo | nothing changes |
| Reservation trigger | 8 | items, old value | reservation | warehouse | Ivana | compares before acting |
| Task flow | 14 | status | task | warehouse | Téo | **creates another: fix** |

The last cell is a real finding. The sheet is not paperwork when someone fills it in hoping to find a problem.

## Exercises
::: exercicio 1. At which step?
Say before or after saving, and why: (a) putting the school's name in capitals; (b) creating a visit record linked to the new account; (c) telling the warehouse by email; (d) preventing a negative value.
:::

::: solucao
(a) Before: it is the record itself, and there is no second store. (b) After: the visit needs the account's code, which only exists once it is stored. (c) After the commit, at step 20: an email cannot be undone if the save falls at step 15. (d) Validation, at step 5, because it applies to the value the automations left behind, not only to the one typed.
:::

::: exercicio 2. How many schools were left without books?
A load through the bulk interface sends 1,000 opportunities in one request. The trigger receives 200 at a time. Usage limits are reset at each call; class variables are not [@sfapex, p. 71]. The trigger uses the "I have already run" flag. No record is bad. How many are left without a reservation?
:::

::: solucao
There are 5 calls to the trigger. The first reserves 200 and raises the flag. The other four find the flag up and leave. **800** are left without a reservation, and all 1,000 show as saved. A test with up to 200 records does not see the defect. The smallest test case is 201.
:::

::: exercicio 3. Prove that no way back means an end
Draw an arrow from rule $a$ to rule $b$ when $a$ can wake $b$. Suppose the start wakes a finite number of rules and each run wakes each neighbour at most once. Show that, if the drawing has no way back, the total number of runs is finite.
:::

::: solucao
With no way back, you can line the rules up so that every arrow points forwards. Let $N_b$ be how many times $b$ runs and $s_b$ how many times the start wakes it. Only those earlier in the line can wake it, so $N_b \le s_b + \sum_{a \to b} N_a$. The first in line has $N \le s$, which is finite. If all those before $b$ run a finite number of times, the sum is finite, and so is $N_b$. By induction, all are finite, and the total is a sum of finite terms. The argument fails in the ping-pong because there is no line there: each would have to come before the other.
:::

::: exercicio 4. Same ending, another story
Give an example of two of the bookshop's automations that always leave the same final record and still annoy someone when they change order.
:::

::: solucao
Two automations after the commit: one sends the school the email "quote approved", another sends "we have received your request". The record is the same in both orders. The school that reads "received" after "approved" rings to ask what changed. The set is confluent and is not observably deterministic [@aiken1992]. The fix: a single owner for that object's messages.
:::

::: exercicio 5. Find the value that separates the orders
The voucher becomes 300 and applies from 4,000. The discount becomes 8%. In what range of values does starting with the discount leave the price higher, and by how much? And beyond it?
:::

::: solucao
With the discount first, the voucher only comes in if $0.92v \ge 4000$, or $v \ge 4{,}347.83$. From 4,000 up to there, one order gives $0.92v$ and the other $0.92(v - 300) = 0.92v - 276$: a difference of **276** more. Beyond it, $0.92v - 300$ against $0.92v - 276$: **24** less. Test with 4,000, 4,347 and 4,348. The mistakes live on the border.
:::

## Qualifying question
::: exercicio 6. "Science has proved it: Flow for everyone"
The director of a fictional chain of laboratories read that people scored 9.1 with Flow and 7.3 with Apex. He wants to ban new code from July. The company has 60 automations on the Exam object, overnight loads of 40 thousand records, 5 people who administer the platform and 2 who program. In the last year, 7 incidents came from that object: 4 in the load, 2 through order between pieces and 1 through a formula error. Write the opinion, on one page.
:::

::: solucao
A good opinion does not defend Apex. It separates what the number shows from what the director wants to decide.

**What the study allows you to say.** In a short task, with 18 people who program, Flow gave better marks, above all to those with less than two years of practice. **What it does not allow.** Nothing about loads: the marking used one record at a time. Nothing about maintenance or about 60 pieces on the same object.

**What the company's own data say.** Of 7 incidents, 6 are about load and order, and the study measured neither. Banning code attacks what does not hurt.

**A defensible recommendation.** One way in on the Exam object, an automation sheet within 30 days, a rehearsal with 201 records and one with a bad record in the middle. On low-volume objects, Flow by default, with the 5 people. **Another, also defensible**: accept the ban outside Exam for six months and measure waiting time and incidents before and after.

Marking, from 0 to 10: **2** for citing sample and task; **2** for finding that the load was not tested; **2** for using the 7 incidents; **1** for noticing that 40 thousand records are 200 calls of 200; **2** for proposing a measurement with a date; **1** for saying what the director truly gains from his idea, which is not depending on 2 people. Anyone who writes that the study "is worthless" loses 2.
:::

## A research project that fits in one semester
**Question.** Does a sheet of what each automation reads and writes help people find the cause of a wrong value?

**Method.** Thirty people who administer or program receive two fictional cases with eight automations each. In one, they have only the tool; in the other, the sheet as well. The order of the cases and the presence of the sheet are drawn at random across four combinations, so as not to repeat the order problem of the Finnish study. The question is always asked backwards: "what put 15 here?".

**Measure.** Whether the cause was found, and the time taken, with the difference worked out within each person.

**Threats.** Whoever made the sheet knows where the defect is: ask someone else to write it. Eight automations are few next to sixty. And a newly made sheet is right; the one in real life ages. A third case, with a mistake planted in the sheet, measures how much it misleads.

# lembrar
## What is firm and what is a bet
| Statement | Support |
|---|---|
| pieces that neither read nor write what the other writes can swap places | proof, if the sheet is complete |
| if every pair swaps, any order will do | proof |
| with no way back in the drawing of the rules, the set terminates | proof |
| the order of the 20 steps, the 16 levels and the three attempts | documentation for version 68.0, read on 30 December 2026 |
| people guess the order when it is not written down | one experiment with 153 people, on home automation |
| Flow does more for beginners | one dissertation with 18 people and a one-hour task |
| Apex copes better with loads | the position of the supplier's guide; we found no independent measurement |
| one way in per object | the supplier's recommendation, consistent with the theory |

Of the 16 works on the list, five were read only as abstracts: the 1992 paper on database rules, the dissertation from the University of São Paulo, the factory study, the 2025 paper and the dissertation from the Getulio Vargas Foundation. Of those, the text says only what the abstract says.

## A debate that goes on
::: debate Should the order be fixed or should it not matter?
There are two schools. One wants a **written order**: a number for each piece, a list, one trigger that calls the others. The other wants pieces that **do not mind** the order, because every list ages. Theory shows that the second is better where it is possible, and that it is not always possible: discount and voucher do not swap places, and no program changes that. A reasonable combination is to make everything you can indifferent, with the sheet, and write down the order only for the pairs that are left. The list becomes short, and a short list gets read.
:::

A memory from the 2008 talk by the platform's chief architect helps to put the tool in its place: validation rules and formulas were presented as something business analysts could "code" [@weissman2008]. The promise was good and half true. Writing one rule came within more people's reach. Predicting what **sixty** rules do together is still work for a specialist, in any tool.

## Open questions
::: aberto Can the sheet be extracted by itself?
Flow and Apex are metadata, and a program can read both. Direct reads come out; indirect ones, through a formula, through another object or through a name put together on the spot, do not. A useful piece of research would compare the extracted sheet with the one from someone who knows the system, and count what each let through. What would change the conclusion: if the mistakes in the extraction are the very ones that cause incidents.
:::

::: aberto Who should be able to change what, and how do we know if we got it right?
The studies we read speak of a balance between freedom and standards and bring interviews. What is missing is measuring both sides in the same company: waiting time for those who ask and incidents for those who operate, before and after moving the border. The main threat is that companies move the border **because of** an incident, and would improve a little anyway.
:::

## When to review this lesson
At each edition, reread pages 280 to 282 of the Apex manual: the number of steps, the note on recursive saves and what step 11 does not repeat. If the platform comes to guarantee order between triggers, Farol becomes history. If someone measures Flow and Apex with 200 records and people who administer, replace our table with theirs.

## Five questions for Monday
1. Which automations write the same field on our most important object?
2. Does any trigger use an "I have already run" flag? Does its test have 201 records and a bad one in the middle?
3. Is there still an active workflow rule that changes a field after validation?
4. Which business number is trapped in a program, and who waits for it?
5. Who became slower with our last technical decision, and who told that person?
