# ideia
## A dossier does not describe a system: it holds up a sentence
Zuleica chairs the co-operative and is not going to read five sheets to learn architecture. She is going to sign a sentence: *we can switch the top-up without anyone losing credit and without stopping the buses*. Everything in the folder exists to say why that sentence deserves a signature, and how far.

The lessons in this level taught you to make each part. [aula:c4cont] draws, [aula:adr] records, [aula:ameaca] asks what can go wrong, [aula:fitness] turns a rule into a test, [aula:corte] plans the way back. The project joins the five. What it teaches that is new is the **work between them**: linking each promise to a piece of evidence, and saying out loud where the link is missing.

::: definicao Solution dossier
A **dossier** is a claim about a change, divided into smaller claims until each one points to a piece of evidence that another person can repeat. A **gap** is a smaller claim with no evidence. A dossier is **ready** when every remaining gap is written down, with a name and a date, and whoever decides has read it.
:::

Notice what the definition does not ask for. It does not ask for everything to be proved. A dossier with no gaps is usually a dossier in which nobody looked.

## Safety engineering got here first
After serious accidents at a reactor, a factory and an oil platform, the United Kingdom began to ask those who run dangerous installations to **argue** why they are safe, instead of only complying with a list. The document that does this is a structured argument, supported by evidence [@hawkins2025, p. 1; @graydon2016, p. 2]. The root lies in philosophy. In the 1950s, Stephen Toulmin described what an argument is made of: the claim, the data, the reason that links one to the other, and also the **exceptions**, the cases in which the claim stops holding [@hawkins2025, p. 2].

[aula:respostaseguranca] tells how this idea entered information security. What matters here is another part: why so many of these documents failed. Richard Hawkins, of the University of York, gathers three complaints that keep coming back [@hawkins2025, p. 3].

| Fault | How it looks in an architecture dossier |
|---|---|
| **Looking only for what confirms** | Five tests, all about things the team already knew worked |
| **Assurance after the fact** | The ADR written on the eve of the panel, for a decision taken in March |
| **A paper exercise** | The flawless drawing that nobody has opened since approval |

In Brazil, Álvaro César Sobrinho's thesis, in Campina Grande, used an argument of this kind to link three things that usually live in different drawers: the regulator's requirement, the model of the software and the evidence that it complies. The case was a heart monitor [@sobrinho2016]. We read the abstract.

Back to Hawkins. His remedy is not a new notation. It is the order of the work: at each piece of the argument, stop and ask what could bring it down, before writing the next [@hawkins2025, p. 5]. That is what this lesson does with the case of Linha Verde.

## Two ways to bring down a piece of evidence
Whoever contests a claim can attack in two different places. They can show that it is **false**: "the way back does not work, it failed yesterday". Or they can show that the evidence **does not reach it**: "the rehearsal passed, and it did not test that" [@hawkins2025, p. 11]. The second attack is the commoner one in architecture and the less noticed, because the test is green and it is truthful.

Look at Linha Verde's sheet with that question. The way back was tested: with the wave at 0%, all hundred cards go to the legacy system. It passed. What did the test prove? That the **route** changes. The sentence the chair read is another: *we can go back without losing credit*. For that, the legacy system must hold the credits made in the new one, and what takes them there is arrow 5, the copy. **None of the five tests looks at arrow 5.**

Nobody lied. The phrase "way back" covered two claims, and the evidence for one was credited to the other.

```svg alt="A claim at the top resting on four parts; three have a tick below and the fourth, the data goes back, has a dashed question mark" legenda="Read from top to bottom. The sentence at the top needs all four. The rehearsal of the route is no proof that the data goes back."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="30" y="14" width="340" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="40" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">switch without losing credit</text><path d="M200 56V76M56 76H344M56 76V92M152 76V92M248 76V92M344 76V92" fill="none" stroke="#a9bdd3" stroke-width="2" stroke-linecap="round" /><rect x="12" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="56" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">one owner</text><text x="56" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">of balances</text><path d="M56 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="56" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M46 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="108" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="152" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">request not</text><text x="152" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">repeated</text><path d="M152 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="152" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M142 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="204" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="248" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">card is</text><text x="248" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">the owner's</text><path d="M248 148V176" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" /><circle cx="248" cy="200" r="22" fill="#173a30" stroke="#34d399" stroke-width="2" /><path d="M238 200l7 8l13 -16" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" /><rect x="300" y="92" width="88" height="56" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="344" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">the data</text><text x="344" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">goes back</text><path d="M344 148V176" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/><circle cx="344" cy="200" r="22" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="344" y="207" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="150" y="250" font-size="15" fill="#34d399" text-anchor="middle">tested</text><text x="338" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle">no proof</text></svg>
```

## A dossier with five parts has a sixth, and it is the world
The drawing on the sheet starts at the app. Ask Davi, the driver, who tops up cards, and he will answer: "the queue at the counter". Suppose, with invented figures, that three in every ten top-ups are made at the terminal's counter, in cash. The counter is not in the drawing. It writes straight to the legacy system, as it always has.

Now follow a card from the first wave. The person tops up in the app, and the credit is born in the new system. On Friday, they top up at the counter, and the credit is born in the legacy one. The copy runs in one direction only. **The balances have two owners from the first day**, and the rule "only the new top-up service writes balances" was approved because the inspection read the drawing, and the drawing had no counter.

Two more are absent. The bus has to **read** the balance to open the turnstile, and the sheet does not say how. And the money received has to reach the accounts, which live in the ERP. The lessons on ERP and CRM showed what happens when a sale does not meet the next document ([aula:pontaponta]).

That makes three missing arrows. No tool would find them, because a tool compares what is written with what is written. The context diagram ([aula:c4ctx]) exists for that conversation, and Linha Verde jumped straight to the containers.

```svg alt="The top-up in the centre, linked to six neighbours; four are dashed: people who pay in cash, staff at the counter, people who drive the bus and the ERP" legenda="The solid lines were already on the sheet or in the team's heads. The dashed ones appeared when someone asked Davi."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="120" y="116" width="160" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="150" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Top-up</text><rect x="12" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="68" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">people who</text><text x="68" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">use the app</text><path d="M68 66L150 116" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" /><rect x="144" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">people who</text><text x="200" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">pay in cash</text><path d="M200 66L200 116" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="276" y="14" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">staff at</text><text x="332" y="56" font-size="15" fill="#e6edf3" text-anchor="middle">the counter</text><path d="M332 66L250 116" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="12" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="68" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">payments</text><text x="68" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">operator</text><path d="M68 222L150 174" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" /><rect x="144" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">people who</text><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">drive the bus</text><path d="M200 222L200 174" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><rect x="276" y="222" width="112" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">the co-op's</text><text x="332" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">ERP</text><path d="M332 222L250 174" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 5"/><text x="200" y="300" font-size="15" fill="#fb8b8b" text-anchor="middle">dashed: missing from the sheet</text></svg>
```

## What this lesson hands over, and what stays with its neighbours
You leave with a completed dossier, a marking table and a route for your own. [aula:revisao15] looks after checking whether the sheets say the same thing. [aula:docdesenho] discusses the design document as a genre. [aula:visoesconjunto] chooses how many drawings to make. [aula:ondas] defends a long sequence of waves. Here, all of that becomes a single piece of work, with a mark.

# imagine
The stage folder gets one point right that many software teams forget: the inspection measures **what is on the plan**. A careful inspection of another stage will not do.

The picture misleads in three places.

**The whole stage can be seen from the pavement.** The inspector walks round it and counts the columns. A system has no pavement. She sees only what someone drew, and a column left out of the drawing does not show as a hole. That is why the software folder needs a part the stage can do without: the list of what nobody has checked.

**The stage comes down on Sunday.** The folder is valid for a weekend. Linha Verde's is valid for months, while the pieces change underneath it. March's inspection speaks of a facade that by May is another one. Evidence has a use-by date, like milk.

**The wind does not read the plan.** At the co-operative, people do read it, and the folder changes what they do. If the first page says "five out of five", Zuleica sleeps soundly and nobody arranges for someone to be on call. A stage folder describes the risk. Yours also **creates it or reduces it**.

# preveja
## Two specialists read the same argument. How many problems do they find in common?
Give the dossier to two experienced people, separately. The first notes 15 faults. The second, 18. How many are on both lists? Write down your guess.

William Greenwell and colleagues did this with a real safety argument, about reducing the vertical distance between aircraft in Europe. There were 15 and 18, and 29 different faults in all [@greenwell2006, p. 2]. The sum is short: $15 + 18 - 29 = 4$. **Four in common.**

Read it with the care the authors themselves ask for. Part of the difference came from the way of noting: one kind of error was repeated many times, one person stopped marking it and the other marked them all. Two readers, three documents and the same team that then created the classification is not much for a law. One of the documents, well written, had hardly any faults [@greenwell2006, p. 3-4]. The direction, though, serves for your panel: **a single reading, even a good one, leaves a lot behind**, and two people who agree on little are not being incompetent. They are looking from different places.

In all three documents flawed reasoning turned up, and the most frequent kind in the first was true evidence that does not support the sentence right above it. That is the case of arrow 5.

## Where does the error live in a dossier that looked right?
A team argues with care, revises forty times, brings in development, operations and a user to contest it. The system goes down all the same. Where was the fault: in a test, in a part or in the first line?

Kimio Kuramitsu told the case of a programming exercise service in Japan, in which he was the owner of the project. The argument grew from 4 to 134 elements over forty versions [@kuramitsu2016, section Aspen Cases]. The failure came in the middle of a class. The sentence "the servers can scale out" had never been tested with traffic, and nobody contested it: user and owner trusted it, because they knew little about the subject.

The deepest fault was at the top. The system had been designed for a hundred students handing in work **from home**, with at most five connections at the same time. Forty students in a room press the button together. The assumption in the first line was wrong, and all the evidence below it had to be redone [@kuramitsu2016, section Failure recovery].

Bring it to Linha Verde. "The facade can take it" was thought out for top-ups spread over the day. And on the fifth working day, when wages come in?

## What does it cost to run two systems for "three months"?
The sheet promises two systems for three months. Place your bet: in real ticketing projects, does running both cost what was planned?

The state of Victoria, in Australia, replaced the ticket for Melbourne's trains, trams and buses. The budget set aside 106.8 million Australian dollars to keep the old system going during the transition. About **200.1 million more than that** was spent [@vago2015, p. 6]. Almost three times the plan. The full case is in the "Break it on purpose" part.

One case is not an average. The same audit lists eleven other places, and none took less than three years to introduce its card [@vago2015, p. 6]. Linha Verde is tiny beside them. Even so, "three months" deserves the question the next part is going to ask.

# rodar
## The sum the inspection did not do
The inspection counted tests: five done, five passed. Another sum is possible, one that starts from the drawing. For each arrow, ask three things: **which decision created it, which threat was written against it and which test answers that threat?** The program does this with the five arrows on the sheet and with the three that appeared when Davi spoke of the counter.

```python rodar
TEST_FOR = {
    "someone else's card": "card owner",
    "repeated top-up": "repetition",
    "facade down": None,
}
ARROWS = {
    "1 app asks the facade": ("waves", "someone else's card"),
    "2 facade sends the wave": ("waves", "facade down"),
    "3 facade sends the rest": ("waves", "facade down"),
    "4 new service writes": ("waves", "repeated top-up"),
    "5 copy to the legacy": ("waves", None),
    "6 counter tops up": (None, None),
    "7 bus reads the balance": (None, None),
    "8 the day goes to the ERP": (None, None),
}


def missing(decision, threat):
    if not decision:
        return "decision, threat and test"
    if not threat:
        return "threat and test"
    return "nothing" if TEST_FOR[threat] else "test"


gaps = {a: missing(*parts) for a, parts in ARROWS.items()}
for arrow, gap in gaps.items():
    print(f"{arrow:26} missing: {gap}")
whole = list(gaps.values()).count("nothing")
print(f"whole arrows: {whole} of {len(ARROWS)}")
```

"Five out of five" and "two of eight" describe the same folder. The first sum has as its denominator **what someone remembered to test**. The second, what the system does. The inspection was not wrong. It was dividing by the wrong number.

Look at arrow 5. It has a decision and no threat. Nobody wrote "and if the copy falls behind or stops?", and so nobody missed the test. Arrows 2 and 3 are better off than they look: the threat is written down, and the hole has a name. **A declared gap costs a week. A silent gap costs whatever it costs.**

The table has a limit worth repeating. Arrows 6, 7 and 8 only got in because a person spoke. The program checks the list; it does not complete it.

## The rules of the design, running
An architecture rule written in prose can be read in two ways. Written as a test, in only one. The program below makes a day's top-ups in a minimal model: Iara presses twice in the app, with the same key, and Davi tops up at the counter. Four rules check the result in three situations.

```python rodar
REQUESTS = [
    ("p1", "Iara", "app", 20),
    ("p1", "Iara", "app", 20),
    ("p2", "Davi", "counter", 30),
]
CASH = 50


def day(counter_writes_to, copy_is_on):
    new, legacy, owners = {}, {}, set()
    for key, card, channel, amount in REQUESTS:
        at_counter = channel == "counter"
        owner = counter_writes_to if at_counter else "new"
        owners.add(owner)
        if owner == "new":
            new[key] = (card, amount)
        if owner == "legacy" or copy_is_on:
            legacy[key] = (card, amount)
    return new, legacy, owners


def check(new, legacy, owners):
    total = sum(amount for _, amount in new.values())
    here, there = new.items(), legacy.items()
    return {
        "one owner of balances": owners == {"new"},
        "going back loses nothing": here <= there,
        "going on loses nothing": there <= here,
        "the day matches the cash": total == CASH,
    }


CASES = {
    "loose counter": day("legacy", True),
    "copy stopped": day("new", False),
    "repair": day("new", True),
}
for name, case in CASES.items():
    print(name)
    for rule, passed in check(*case).items():
        print(f"   {rule:25} {'passes' if passed else 'FAILS'}")
```

**Loose counter** is the system as the sheet described it, plus the counter it forgot. Three rules fall at once. Notice that "going back loses nothing" passes: the legacy system has everything. It is the good half hiding the bad one, because *going on* would lose Davi's 30.

**Copy stopped** is the opposite. Everything looks healthy, the day matches the cash, and the way back has ceased to exist. If someone changes the wave to 0% that day, 50 vanish. The test of the route, the one that passed, would still be green.

**Repair** puts the counter behind the facade and watches the copy. All four pass. Iara's repeat does not appear as a rule because it is inside another: with 20 added twice, the day would come to 70, and not 50.

What the model lacks: network, delay, queues, two people at the same time. It proves that the rules **know how to fail**, and that is the least you should ask of a test before trusting it. [aula:fitness] discusses what to do with rules that have never failed.

## Which evidence expires when a part changes
In May, the team replaces the facade with a faster version. Which pages of the dossier stop holding? Omar Jaradat, Patrick Graydon and Iain Bate proposed noting, on each piece of evidence, the list of what was used to produce it, with the version. When something changes, a program points to the evidence that has expired [@jaradat2014, p. 1]. It is the idea behind `make`, which only rebuilds what has grown old, applied to arguments.

```python rodar
USES = {
    "repetition test": {"new service"},
    "card owner test": {"new service", "card register"},
    "return rehearsal": {"facade", "copy", "legacy"},
    "outage test": {"facade", "app"},
    "daily check": {"new service", "ERP"},
    "minutes of the 5% wave": {"return rehearsal", "outage test"},
}


def expired(changed):
    """evidence that uses, directly or not, what has changed"""
    marked, queue = [], [changed]
    while queue:
        part = queue.pop(0)
        for evidence, inputs in USES.items():
            if part in inputs and evidence not in marked:
                marked.append(evidence)
                queue.append(evidence)
    return marked


for changed in ("facade", "new service", "card register", "ERP"):
    print(f"changed: {changed}")
    for evidence in expired(changed):
        print(f"   redo: {evidence}")
```

The third line of the first change is the one nobody expects. The board's **minutes** expired too. The 5% wave was approved on the strength of two rehearsals made on the old facade. The decision may still be good, and it needs someone to read it again knowing that.

A warning about the first lines of the program: the list for each piece of evidence was written by a person. If the outage test also depends on the contract with the telephone company and nobody noted it, a change in the contract goes by with no alarm.

## How long does "three months" last?
The sheet has a price, three months with two systems, and a plan with rules: advance, wait or go back. The two are on the same page and were never compared. Suppose that, each week, the wave advances with a 70% chance, waits with 20% and returns to zero with 10%. Suppose the legacy system can only be switched off after **four good weeks in a row** with every card on the new one. The numbers are guesses for you to replace.

```python rodar
ADVANCE, WAIT, BACK = 0.70, 0.20, 0.10
END = 7  # three advances to 100% and four good weeks in a row


def one_week(chance):
    new = [0.0] * (END + 1)
    new[END] = chance[END]
    for point in range(END):
        # waiting at 100% resets the count of good weeks
        still = min(point, 3)
        new[point + 1] += chance[point] * ADVANCE
        new[still] += chance[point] * WAIT
        new[0] += chance[point] * BACK
    return new


def finished_by(weeks):
    chance = [1.0] + [0.0] * END
    for _ in range(weeks):
        chance = one_week(chance)
    return chance[END]


for limit in (7, 13, 26, 39, 52):
    print(f"by week {limit:2}: {finished_by(limit):4.0%}")
```

Seven weeks is the perfect plan, and it happens one time in twelve. Thirteen weeks, the three months on the sheet, are enough in **40%** of futures. For a 90% chance, you have to promise nine months.

```svg alt="Five bars: 8% by week 7, 40% by 13, 75% by 26, 90% by 39 and 96% by 52" legenda="The height is the chance that everything has finished by that week. The numbers come from the program, with invented chances."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">chance that the legacy is already off</text><path d="M20 200H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><rect x="30" y="189.2" width="46" height="10.8" rx="4" fill="#6aaeff" /><text x="53" y="181.2" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">8%</text><text x="53" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><rect x="102" y="146" width="46" height="54" rx="4" fill="#facc15" /><text x="125" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">40%</text><text x="125" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">13</text><rect x="174" y="98.75" width="46" height="101.25" rx="4" fill="#6aaeff" /><text x="197" y="90.75" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">75%</text><text x="197" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">26</text><rect x="246" y="78.5" width="46" height="121.5" rx="4" fill="#34d399" /><text x="269" y="70.5" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">90%</text><text x="269" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">39</text><rect x="318" y="70.4" width="46" height="129.6" rx="4" fill="#6aaeff" /><text x="341" y="62.4" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">96%</text><text x="341" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">52</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">week</text><text x="200" y="260" font-size="15" fill="#facc15" text-anchor="middle">yellow: the three months promised</text></svg>
```

There is nothing wrong with the plan. The rules that make it safe are the same ones that make it slow, and the sheet counted the safety without counting the time. The honest sentence for Zuleica: "four times in ten we finish in three months; I am asking for money for nine, and I will come back here in the third with what we have learned". If she can only pay for three, that does not change the sum. It changes the **decision**, and it is better to know on Monday.

The model's greatest weakness is treating every week as equal. The first ones teach more and fail more. Replace the 70, 20 and 10 with the figures from your first three waves as soon as you have them.

# linhas
## Six sheets, and the question that brings each one down
| Sheet | Claims that | The question that brings it down |
|---|---|---|
| 1. The sentence | The change deserves a signature | What would have to happen for you to say "do not switch"? |
| 2. The drawing | These are the parts, and this is how they talk | Who uses the system and is not here? |
| 3. The decisions | We chose knowing what we turned down | Which big decision did nobody record? |
| 4. Threats and rules | What we fear is being watched | Which arrow has no threat at all? |
| 5. The migration | We can get there, and we can come back | What is the last day on which going back works? |
| 6. The gaps | This we do not know yet | Who wrote this sheet, and was it the same person who wrote the others? |

The sixth sheet does not appear in the templates people copy. It is the one that most helps whoever decides, and the first to vanish when the deadline tightens.

## The drawing: start with the people and end with the arrows
The context level asks who needs the system and which systems it needs. For Linha Verde, the answer has four people and two neighbours: those who top up in the app, those who top up in cash, those who serve at the counter, those who drive; the payments operator and the ERP. Only after that do the containers make sense.

At container level, the project asks for a table beside the figure. The figure makes people understand. The table lets them check.

| Arrow | From, to | What travels | Waits for an answer? | If it fails |
|---|---|---|---|---|
| 1 | app and counter, facade | top-up request, with a key | yes, up to 3 s | the screen says "not confirmed" and keeps the key |
| 2 | facade, new top-up service | the request for cards in the wave | yes | the facade answers "not confirmed" |
| 3 | facade, legacy system | the request for the other cards | yes | the same as 2 |
| 4 | new top-up service, balances | one credit per key | yes, in the same transaction | nothing was written |
| 5 | new top-up service, legacy system | copy of the credit | no, it goes to a queue | the queue grows, and the person on call is told |
| 6 | bus, balances | query for the balance | yes, up to 300 ms | it uses the overnight list and accepts one ride |
| 7 | new top-up service, ERP | the day's total, by means of payment | no, once a night | the day stays open until someone closes it |

The last column is what separates a drawing from an architecture. [aula:c4din] helps when one of its rows needs a figure of its own. Notice that the counter lost the arrow it had: it joined the first.

## The decisions: four records are enough, if they are the right ones
A dossier with twenty ADRs hides the three that matter. To choose, use a single criterion: **record what would be expensive to find out again**. Linha Verde has four.

1. Waves behind a facade, and not a single switch.
2. The counter goes through the facade **before** the first wave.
3. With no signal, the bus accepts one ride and charges later.
4. The ERP receives one posting a day, and not one per top-up.

The second was born from Davi's question and changed the date of everything. The third looks like a programming detail, and is a decision about money: someone will travel with no balance, and the co-operative chose that over leaving a person at the stop. A technology team cannot take it alone.

The fourth comes from what was learned in ERP and CRM. With 2,000 top-ups a day, one document per top-up would be 60,000 a month in the ERP. Some contracts charge per document created by an outside system ([aula:licencaindireta]). With one posting a day for each means of payment, that is three a day, 90 a month. The price of the saving: the ERP can no longer answer whose top-up it was. That answer lives in the new top-up service, and the posting carries the count and an identifier that leads to the list. [aula:casoerpcrm] shows the same exchange with orders.

There is an accounting question hidden here, and it is not one for architecture: is money received for a ride that has not happened yet revenue? Take it to the accountant before choosing the account. The design only guarantees that she has both numbers, what was received and what has already been travelled.

### The level says who signs and shows what is missing from the page
Each record handed in carries three more lines: the level, who proposed it and who signs it. The ladder of five levels is an original model by Sophie Pyxis, the author of the course, and is explained in [aula:adr]. Reach chooses the step, and a costly undoing moves it up one. Applied to Linha Verde:

| Record | Level, and why | Who signs | What the level asks for and is still missing |
|---|---|---|---|
| 1. Waves and facade | **4 strategic**: it reaches the whole co-operative and its money | Zuleica, as chair, and Nair, for architecture | total cost over 3 years and a privacy analysis |
| 2. Counter first | **3 platform**: it changes the work of three teams | Nair, after comments from the counter | nothing |
| 3. One ride with no signal | **4 strategic**: it is a rule about charging, and not a detail of the reader | Zuleica and Nair, after hearing the drivers | a privacy analysis: the debt stays tied to the card |
| 4. One posting a day | **3 platform**: it would be 2, and redoing closed months in the ERP is expensive | Nair, with the accountant among the comments | nothing |

The last column is the one that does the work. The question about personal data was on sheet 6 with a date of 30 March, four weeks **after** the signature. Level 4 asks for it before. The honest way out is to ask for less: on 2 March, Zuleica signs only as far as gate 0, which moves no credit anywhere. The other gates wait for the missing fields.

Notice, too, what is not in the table. The library that generates the request key is level 1, operational. The team decides and writes a few lines. Asking the chair for that teaches her to sign without reading.

Does signing change the decision? In a forecasting tournament with over a thousand people assigned to groups at random, those who were held to account did better [@chang2017, p. 610]. It was not architecture. And someone who answers only for the process may shelter behind custom [@chang2017, p. 612]. That is why the record asks for the name **and** the reason.

## The people the dossier touches, on a sheet they may read
The drawing starts with the people who **use** the system. There is another list, shorter and harder: the people whose work changes because of it. The project asks for one page about them. It stays outside the panel's folder and follows a rule from the author's practice: **write only what you would show to the person concerned**.

| Who | What they protect | What they may lose | What the project owes them |
|---|---|---|---|
| Zuleica, the chair | the trust of those who elected her | the date she has already mentioned around | the bad news before the meeting, and not in it |
| Dona Lurdes, the counter | eight jobs and the people who pay in cash | the way of serving she worked out over years | an answer about the counter's future |
| Davi, the drivers | whoever is at the stop at 5 am | time in the garage testing readers | paid hours, and the credit for ADR 3 |
| Rogério, the app | the screen he promised to improve | the freedom to write directly | hearing what the rule took from him |
| Caíque, operations | the team's Sundays | sleep, for nine months | a written rota and time off after each rehearsal |
| The accountant | a day that closes | the detail of each top-up | the power to say no to ADR 4 |

Fill in the second column before the third. Whoever starts with what the person will lose tends to write "resists change", and that sentence would not belong on a sheet the person could read.

One row is missing, and it is the hardest to write: **Nair**. She protects the design. She may lose the image of someone who thought of everything. What she owes the others is to say early where she did not.

The last column becomes work. Two debts in that table fit in no architecture at all, the counter's and Zuleica's. Two later parts deal with them.

## The rules: what each one watches, where it runs and who wakes up
| Rule | Where it runs | When it fails |
|---|---|---|
| Only the new top-up service writes balances | in the pipeline, reading the database permissions | the change does not go in |
| The same key does not add twice | in the pipeline, with the repeated request | the change does not go in |
| Whoever does not own the card gets a "no" | in the pipeline | the change does not go in |
| Every new credit is in the legacy system within 10 minutes | in production, every minute | the wave does not advance; at 30 minutes, the person on call |
| The day closes: sum in the new service = cash = ERP | in production, at 5 am | the wave goes back to 0% |
| With the facade down, the app says so within 5 s | in rehearsal, once a month | the date of the next wave falls |
| The legacy system receives no requests after 30 November | in the pipeline, with a date | the pipeline stops and demands a decision |

That is three in the pipeline at every change, two in production, one in rehearsal and one with a date set. [aula:tiposfitness] gives these differences their names. What the project demands is that all three columns be filled in. A rule without the third is an alarm in an empty room.

The last rule is the strangest and the most useful. It **schedules its own failure**. On 1 December, if the legacy system is still receiving requests, the pipeline stops and someone has to choose: switch it off, or sign a new deadline with the price beside it. It is the decision on sheet 1 coming back to the table by itself.

## What each kind of evidence is worth
"Tested" is a word that covers very different things. Beside each claim, write the letter of the evidence it has.

| Letter | The evidence is | An example from Linha Verde |
|---|---|---|
| E | Someone experienced said so | "The supplier guarantees it" |
| D | It is drawn or decided | Arrow 5 exists in the diagram |
| C | It passed in a model or in the pipeline | The repeated request added once |
| B | It was rehearsed with the real parts | The facade was taken down on the Sunday |
| A | It was seen in production, by someone who did not build it | Dona Lurdes, at the counter, counted the cash |

The scale is this lesson's own. It does not say that everything needs an A. It says that the sentence above **cannot be stronger than the weakest evidence it depends on**. If the way back has evidence B and the copy has D, going back without losing credit has D.

## Why many small doubts make a large one
Zuleica's sentence is only true if all the parts are. How much can one doubt the whole, knowing the doubt in each part?

::: teorema The sum of the doubts
A claim $A$ holds whenever $A_1, \dots, A_n$ hold. Let $d_i$ be the chance that $A_i$ is false. Then the chance that $A$ is false is at most $d_1 + \dots + d_n$, **whatever the relation between the parts**. And the chance that all the parts hold together is at most $1 - \max_i d_i$.
:::
::: demonstracao
If $A$ is false, at least one $A_i$ is false, because all of them true would guarantee $A$. So the chance that $A$ is false does not exceed the chance that *some* $A_i$ is false. The chance of a union of events is at most the sum of the chances, because the sum counts more than once the cases in which two fail together, and never leaves a case out. That gives the first part.

For the second: "all hold" is contained in "$A_i$ holds", for each $i$. So its chance is at most $1 - d_i$ for every $i$, and in particular for the largest $d_i$.
:::

Three consequences, to use on Monday.

**Dividing into more parts does not reduce the doubt.** Six parts with 5% each allow up to 30% of doubt in the whole.

**There is no need to assume independence.** The sum holds even if the same tired team wrote all the tests, which is when multiplying chances deceives.

**The best day's work goes to the largest cheap doubt.** Exercise 10 shows the sum with six parts.

::: debate Does putting a number on doubt help or hinder?
**It hinders.** Patrick Graydon and Michael Holloway examined twelve techniques that calculate the confidence in an argument. Hardly any had been tested: the authors showed an example that worked. And the pair found cases in which the result made no sense. In one of them, twenty well-controlled hazards became **very low** confidence in the system, because the technique multiplied small doubts [@graydon2016, abstract and p. 45].

**It helps.** The theorem above shows that this effect is not only a fault of the technique. If the twenty doubts are real, the sum may well be large. What the criticism brings down is where the numbers come from. "5%" said by someone who never measured is an opinion with a decimal place.

**This lesson's position.** Use the sum to **put the work in order**, with rough numbers, and never show it to the board as "81% confidence". To the board, show the letter of the evidence and the list of gaps.
:::

## Why following the chain to the end finds everything that expired
The third program followed the evidence in a chain: the facade expired the rehearsals, and the rehearsals expired the minutes. Did it leave nothing behind?

::: teorema The list of expired evidence
Each piece of evidence has a list of what it used: parts or other evidence. Say that a piece of evidence **depends** on a part if the part is on its list, or on the list of some evidence it depends on. The procedure that starts from the changed part and keeps marking all evidence whose list contains something already marked comes to an end, and marks exactly the evidence that depends on the part.
:::
::: demonstracao
*It ends.* Each piece of evidence enters the queue at most once, because it only enters when marked, and is only marked if it was not already. The number of pieces is finite.

*It only marks what depends.* By induction on the order of marking. The first one marked has the part on its own list. One marked later has on its list something already marked: the part, or evidence that, by hypothesis, depends on it. In both cases, it depends.

*It marks everything that depends.* If a piece of evidence depends on the part, there is a chain from the part to it in which each link is on the list of the next. The first link after the part is marked when the part leaves the queue. Each marked link enters the queue and, on leaving, marks the next. So the evidence is marked.
:::

The theorem protects against forgetting a consequence. **It does not protect against an incomplete list.** If the minutes do not say which rehearsals they relied on, no change will expire them, and they will look eternal. The human work lies in writing the list on the day the evidence is born, when people still know what it needed.

## The migration: six gates and one last day
| Gate | To open it | Does it close behind you? |
|---|---|---|
| 0. Counter on the facade, wave at 0% | Two weeks with the counter's cash matching | No |
| 1. 5% of the cards | Facade taken down on purpose, and the app said so | No |
| 2. 25% | Two good weeks; a fifth working day among them | No |
| 3. 100% | The 5 am check closed for ten days in a row | No, while the copy runs |
| 4. Switch off the copy | Four good weeks at 100% | **Yes** |
| 5. Switch off the legacy system | Someone from accounts read an old statement in the new archive | Yes |

Gate 0 was not on the sheet. With it, the facade's first risk is run **without moving a single credit**: every request goes through it and still goes to the legacy system. If the facade is poor, you find out before any data is divided. [aula:strangler] shows the same manoeuvre in another case.

The right-hand column holds the most important information in the plan. The point of no return is not the 100% wave. It is the day someone switches off the copy to save a queue. Write that date in red, with the name of whoever may authorise it.

# quebre
## The shortcut that failed had a reason
In the short part, someone connected the facade straight to the balances, and the inspection stopped it. That was right, and it leaves a question with no owner: **why did the person do it?** Because the screen took a while to show the credit, and Davi complained on behalf of those waiting at the stop.

A rule that fails something without anyone hearing the reason pushes the shortcut to where the rule does not look. Next time, it will not be an arrow in the drawing. It will be a spreadsheet. The repair on the sheet, making the facade **ask** instead of write, works because it meets the reason. Every failure of an architecture rule deserves two lines in the dossier: what fell, and what need lay behind it.

## A real case: Melbourne's card
In July 2005, the state of Victoria signed the contract for a smart card for trains, trams and buses, called myki. It would replace a system that expired in 2007. Ten years later, the state's auditor-general published what it found [@vago2015]. Read it with Linha Verde's folder open beside you.

**The sentence.** The initial scope and contract were too ambitious and vague [@vago2015, p. x]. Two years became more than nine. The budget rose by 55%, about 550 million Australian dollars [@vago2015, p. ix].

**Living together.** The old system was only switched off in Melbourne in December 2012. The extra 200.1 million to keep it, which you saw in "Predict", are, in this lesson's reading, the price of a "three months" written without a sum [@vago2015, p. 5-6].

**Who was left out of the drawing.** Bus passengers were charged for the wrong zone. One of the reasons: if the driver did not key the right route into the console, the system guessed the stop by satellite. Three dates promised for the repair, in 2011, 2012 and 2013, went by. What reduced the problem was no longer relying on the driver's memory: the day's shifts were loaded beforehand, and the driver only had to select "next trip" [@vago2015, p. 34-35]. **Overcharging was by far the most common complaint** from the start [@vago2015, p. x].

**The evidence that did not reach the sentence.** The contractor reported that the devices were available 99.8% to 99.9% of the time. The public body sent people to look, and they found 95% to 98% [@vago2015, p. 30]. The contract paid an incentive from 99.5%.

```svg alt="Four pairs of bars: 0.1 and 2%; 0.1 and 4%; 0.2 and 5%; 0.2 and 3%" legenda="Compare the two bars in each period. Figures from the Victorian audit, converted here from available to out of service."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">time with devices out of service</text><text x="14" y="74" font-size="15" fill="#e6edf3" text-anchor="start">Jan to Mar 2012</text><rect x="150" y="48" width="3.6" height="16" rx="4" fill="#94a3b8" /><text x="161.6" y="61" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0.1%</text><rect x="150" y="68" width="72" height="16" rx="4" fill="#fb8b8b" /><text x="230" y="81" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2.0%</text><text x="14" y="126" font-size="15" fill="#e6edf3" text-anchor="start">May to Jul 2012</text><rect x="150" y="100" width="3.6" height="16" rx="4" fill="#94a3b8" /><text x="161.6" y="113" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0.1%</text><rect x="150" y="120" width="144" height="16" rx="4" fill="#fb8b8b" /><text x="302" y="133" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">4.0%</text><text x="14" y="178" font-size="15" fill="#e6edf3" text-anchor="start">Sep to Nov 2012</text><rect x="150" y="152" width="7.2" height="16" rx="4" fill="#94a3b8" /><text x="165.2" y="165" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0.2%</text><rect x="150" y="172" width="180" height="16" rx="4" fill="#fb8b8b" /><text x="338" y="185" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">5.0%</text><text x="14" y="230" font-size="15" fill="#e6edf3" text-anchor="start">Mar and Apr 2013</text><rect x="150" y="204" width="7.2" height="16" rx="4" fill="#94a3b8" /><text x="165.2" y="217" font-size="15" fill="#94a3b8" text-anchor="start" font-weight="700">0.2%</text><rect x="150" y="224" width="108" height="16" rx="4" fill="#fb8b8b" /><text x="266" y="237" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3.0%</text><rect x="20" y="264" width="16" height="14" rx="4" fill="#94a3b8" /><text x="42" y="277" font-size="15" fill="#94a3b8" text-anchor="start">according to the firm's alarms</text><rect x="20" y="286" width="16" height="14" rx="4" fill="#fb8b8b" /><text x="42" y="299" font-size="15" fill="#fb8b8b" text-anchor="start">according to those who went to look</text></svg>
```

Nobody needed to lie. Availability was calculated from automatic alarms, and a device could freeze its screen for passengers and go on talking to the back office [@vago2015, p. 30]. A sum by this lesson, supposing the visits were right: in each period, the alarm saw only between 2.5% and 6.7% of the time out of service. In the worst case, the devices were stopped 4% of the time, and the report counted 0.1%.

Translate that: "the facade was up 99.9% of the time, according to the facade". A part is not a good witness to itself. Linha Verde's availability rule has to be measured **from outside**, by a phone at the terminal that tries a small top-up every five minutes.

**The question nobody answered.** None of the bodies responsible assessed whether the promised benefits had happened [@vago2015, p. xiii]. The treasury asked to be excused from the review. One of its reasons: it had no access to the study that had justified the spending, a confidential document of another government [@vago2015, p. xiii]. The dossier existed and was out of reach of those who needed it.

::: limite What this case does not prove
It is a gigantic state project, with 23,500 devices and a contractor. Audits look for faults. The report itself points out that five years or more were common for cards in other cities [@vago2015, p. 5]. It does not show that a better dossier would have avoided the delay. It shows that plain questions, who operates, who measures, how long it lasts, went unanswered for years.
:::

## Eleven years later, the same city
In 2026, the same audit office examined the replacement **of** myki by a new system. The comparison is rare and good to read. Delivery now comes in phases. The new readers understand the old cards, there is always a working system, and going back is possible if a function fails [@vago2026, p. 2]. The lessons of gradual migration are there.

And some of the holes came back. Before signing, the department was warned that the contractor's schedule was optimistic and lacked detail. It did not deal with that and left it for later. Then came the dispute, six months of standstill in the contract, 18 months of delay and 136.8 million more [@vago2026, p. 8]. The new calendar has **no slack at all**, and the hardest phases still had no detailed plan. Among them is converting the old cards, with the balance inside [@vago2026, p. 8-9].

It is sheet 6 of a dossier, written by the audit. The gaps were known, and they were in a piece of advice. What was missing was having them **on the page that gets signed**.

## In Brazil: the card before the counter
Lucia Recena, in her master's at the Federal University of Pernambuco, told the story of ticketing projects in Brazilian cities. Two of them are worth a course.

**Belém, 1997 to 1999.** About 360,000 student cards were distributed. Many came out with swapped or duplicated photographs, and the register showed 581,000 students, close to double the number before. The bus companies and the public body disagreed over who would pay for the second batch. The city **went back to the old passes**, and 400,000 cards were written off [@recena2006, p. 45-46]. The way back existed, and was used. It cost the cards.

**São Paulo, the third attempt.** The system went live without validators on every bus and without enough points of sale, on routes from which the fare collector had been removed. With nowhere to buy a ticket, people stopped paying, evasion soared and the process was halted. The Bilhete Único, which began in 2004, kept the fare collector's post [@recena2006, p. 49].

The second case is Linha Verde's counter, on the scale of a metropolis. The drawing had card, validator and back office. **What was missing was the person with money in hand and nowhere to turn it into credit.**

The dissertation gathers the memory of documents and of specialists in the field, from the point of view of someone who argues that the public body should lead these projects. The companies might tell the story of Belém another way.

## The dossier lies when the sentence at the top is vague
"The system is secure, robust and scalable." No evidence supports it, because no evidence contradicts it. Greenwell and colleagues found ambiguous words among the faults of two of the three arguments they read, and in one of them the two readers did not agree on **which** were the ambiguous ones [@greenwell2006, p. 2-4].

Three repairs that fit on one line.

| Vague sentence | Sentence that can fall |
|---|---|
| "The way back is guaranteed" | "Until gate 4, going back to 0% takes less than 10 minutes and loses no credit" |
| "High availability" | "A phone at the terminal manages to top up in 99 of every 100 attempts, from 5 am to midnight" |
| "Protected data" | "Whoever serves at the counter sees the balance, and does not see where the person has been" |

The third brings up something the sheet did not say. The card keeps the time and the route of each ride. That tells where a person lives, works and prays. It is personal data the project never asked to have, and the dossier needs a line about it. [aula:cia] and [aula:menorpriv] give the questions.

## Six ways a handsome dossier deceives
Usman Gohar and colleagues gathered real objections to safety arguments, from ten papers, and organised them into seven families [@gohar2025, p. 3]. The sample is small, and they say so. We chose the ones that best serve an architecture panel and translated them.

- **The part stands for the whole.** Each service passes its tests. Nobody tested the conversation between them.
- **Nobody complained, so it is right.** Eight weeks without a ticket prove that there was no ticket. Dona Lurdes may have given up ringing.
- **The evidence is from another place.** "The same facade works at another co-operative", with a tenth of the cards.
- **The requirement grew old.** The three-second limit came from the days when the app only showed timetables.
- **The measure is the wrong one.** The facade's time is measured, and the person waits for the phone's.
- **The necessary passes for the sufficient.** "We have a backup" is true. Has anyone ever restored one?

Use the list the other way round: choose a family a day and try to bring down **your own** dossier with it.

## Who the dossier leaves weaker
A dossier gives power to those who write well. Dona Lurdes knows more about top-ups than anyone on the panel, and has never written an ADR. If the only way to disagree is a comment in the tool, she does not disagree. The gap at the counter would have reached the street.

There is another loss. Writing down who decided, on which day and on what evidence protects the organisation, and frightens whoever signs. In an organisation that punishes, sheet 6 will come back empty. In the Japanese case, each person's name was recorded beside the claim, and the author saw in this an incentive not to claim without evidence [@kuramitsu2016, section Accountability, rebuttals, and revision]. It may also be an incentive to **keep quiet**. Both readings fit the same design, and what decides is what happens to the first person who admits to not knowing.

Hence this lesson's rule for panels: the person who brought a gap is not the one who gets the task of closing it. If they are, nobody brings a second.

## Dona Lurdes's question was not about the screen
ADR 2 spent a week open to comments from the counter. The new screen got eleven suggestions. On the Friday, Dona Lurdes stays behind after her shift and asks something else: "when everyone tops up on their phone, does the counter close?".

Nair has three answers ready, and all of them are bad. "Nobody has mentioned closing" is true and dodges the question. "That isn't an architecture matter" is also true, and she is the one who brought the change. "Of course not" is kind, and she has no way of knowing.

**The question has a sum in it.** There are 2 thousand top-ups a day, 600 at the counter, 75 for each of the eight people. If the cash share falls from three in ten to one and a half, that will be 37 or 38 each. The project does not foresee this on any sheet. It does not foresee the opposite either. A decision of that size was hidden in a silence.

And there is a trade that nobody has said aloud. The project needs the counter to train, to test, to check the cash until it matches for two weeks and to say where the screen fails. It is asking eight people to help build something that may do without four of them. **They have already done that sum.** The architect was the last to know.

### Three routes, and the price of each
**Carry on and leave the subject alone.** The deadline holds. The suggestions stop, without anyone saying why, and the next hole in the design turns up in the street.

**Ask Zuleica for a job guarantee.** It is what calms people most. If she gives it in a hurry and cannot keep it, the loss will be greater than the silence's.

**Take the question to whoever decides, before gate 0, and write it on sheet 6.** It costs two weeks, because the board meets only at the end of the month. The answer may be one nobody likes. And the change gains an opponent with good reason, if the answer is yes.

Nair chooses the third. The new row on sheet 6 says: "What happens to the eight people at the counter if cash falls by half? It may cost us their help, and the trust of those with no phone. Zuleica, with the eight in the room, before gate 0." She shows the text to Dona Lurdes before showing it to the chair. (The sheet 6 you will read in "Your turn" is the one from the week before, and does not have this row yet.)

The answer came, and it was not a whole one. Nobody will be let go before the migration ends. After that, the co-operative **makes no promise**. Two people asked to learn the 5 am check. One looked for another job. Dona Lurdes went on pointing out faults, and began to say "I think" with less caution.

### What is known about calling in the people who use it
Jun He and William King brought together 82 studies on user participation in systems development. The benefit exists, and is minimal to moderate. It shows more in attitudes, such as accepting the system, than in productivity. Their recommendation separates two reasons for calling someone in: if you want acceptance, the person has to be truly involved; if you want a better system, they have to bring what they know about the work [@he2008]. We read the abstract. Linha Verde wanted the second and almost paid for it with only the appearance of the first.

There is a more uncomfortable result. Allan Lind, Ruth Kanfer and Christopher Earley showed that having a say before a decision makes the process seem fairer. Having a say **afterwards**, with no chance of changing anything, does so too, to a lesser degree [@lind1990]. We read the abstract. That can be read as a recipe: listen at the end, and people leave satisfied. It is the use this lesson refuses. If the decision has been taken, say that it has been taken, and ask only about what can still change.

::: exercicio Answer Dona Lurdes today
She asked whether the counter closes. You do not know, and those who decide will not meet for two weeks. Write what you would say, in up to six sentences.
:::
::: solucao
One version: "I don't know, and I should have asked that question before you did. This project may reduce the counter's work, and today nobody has decided what happens to you all if it does. I have no power to promise anything about jobs. What I can do is put the question on the sheet Zuleica has to read before we start, and this is how I've written it: may I show you? The meeting is on the 26th, and I've asked for the eight of you to be in the room. Until then, if you'd rather not help with the screen, I understand."

**Marking, from 0 to 5.** It admits not knowing, and that the question is a fair one (1). It says what lies outside your own power (1). It takes a concrete step with a date (1). It shows her the text before taking it upstairs (1). It leaves her free not to help, without punishment (1). Zero overall for promising that nobody will lose their job.
:::

**One step up.** A principal includes in every dossier the question "whose work shrinks if this goes well?", and asks it before asking that person for help. A director looks at the document in which she approved the project. The justification spoke of "efficiency gains in customer service". **The counter read that phrase months before Nair did.** Whoever signs for a saving without saying where it comes from leaves the architect, on a Friday night, with a conversation that was the director's own.

## When not to make a dossier like this
**If the change can be undone in a day**, one ADR and one test will do. [aula:reversivel] helps to tell them apart.

**If nobody is going to decide with it.** A dossier to "document" what is already live is another genre, shorter, and does not need rejected alternatives that nobody considered.

**If the question is whether the problem exists.** Before six sheets, spend a morning at the counter.

**If the hurry is real.** With the legacy system down, draw on a whiteboard, take a photograph, act, and write sheet 6 the next day. It is the only one that cannot be rebuilt later, because memory erases precisely the doubts.

# agora
## Linha Verde's dossier, completed
The six sheets below are the level's project, ready for the room. All of it is fictional. Read as someone who is going to sign: at each sentence, ask what evidence supports it and on which sheet it is.

::: exemplo Sheet 1. The sentence
**We ask for** authorisation to switch the card top-up, gate by gate, and 162,000 to keep two systems for up to nine months (18,000 a month). Who decides: the chair, on 2 March.

**What the signature on 2 March releases.** Gate 0 only. The others wait for the cost over three years and the privacy analysis, which ADR 1 does not have yet.

**We claim** that nobody loses credit and that no bus stops because of the switch. Weakest evidence this sentence depends on: **C**, the copy to the legacy system, tested in a model and not yet in production.

**Deadline.** Four chances in ten of finishing in three months; nine in ten, in nine. We come back here in the third month with the real figures.

**We turned down** a single switch, because a failure reaches 40 thousand cards at commuting time; and an API in front of the old system, because the one-day wait remains.

**We stop if** the 5 am check finds a difference that nobody can explain within 24 hours.

**What worries us most** is on sheet 6. Read it before signing.
:::

::: exemplo Sheet 2. The drawing
**Context.** Four people: those who top up in the app (7 in every 10 top-ups), those who top up in cash at the counter (3 in every 10), those who serve at the counter, those who drive. Two neighbouring systems: the payments operator and the ERP.

**Containers that run.** App, counter screen, facade, new top-up service, legacy system, bus reader. **That keep.** Balances, copy queue.

**Arrows.** Seven, in the table in the "Line by line" part, each with a verb, a wait and what happens if it fails.

**What this drawing does not show.** Where each part is installed. The facade has two copies in the same building, and one power cut takes down both.
:::

::: exemplo Sheet 3. The decisions
**ADR 1. Waves behind a facade.** *Context:* 40 thousand cards, buses that do not stop. *Decision:* divert 5%, 25% and 100%. *Price:* two systems and one part in everyone's path. *Turned down:* single switch; API over the legacy system. *Review if:* the check finds an unexplained difference, or the ninth month goes by. *Level:* 4, strategic. *Proposed by:* Caíque. *Signed by:* Zuleica and Nair, for now as far as gate 0.

**ADR 2. The counter joins the facade before the first wave.** *Context:* three in every ten top-ups are in cash and are written straight to the legacy system. *Decision:* replace the counter screen first, with the wave at 0%. *Price:* four more weeks and training for eight people. *Turned down:* copying in both directions, because it creates two owners ([aula:bidirecional]); leaving the counter to the end, because a card in the wave would have two balances. *Review if:* the counter queue goes above ten minutes. *Level:* 3, platform. *Proposed by:* Caíque. *Signed by:* Nair, after a week of comments with the counter. *New door for an attacker:* the counter screen, with one login per person.

**ADR 3. With no signal, the bus accepts one ride.** *Decision:* the reader uses the overnight list; if the balance does not cover it, it allows one ride and charges later. *Price:* up to 900 a month in unpaid rides, an estimate. *Turned down:* refusing the ride, because it leaves someone at the stop through our own failure. *Review if:* it goes above 2,000 in a month. *Level:* 4, strategic. *Proposed by:* Davi, for the drivers. *Signed by:* Zuleica and Nair. *Over three years:* up to 32,400.

**ADR 4. One posting a day in the ERP.** *Decision:* a total by means of payment, with a count and an identifier for the day. *Price:* the ERP cannot answer whose top-up each one was. *Turned down:* one document per top-up, 60,000 a month. *Review if:* accounts need the detail more than twice a month. *Level:* 3, platform. *Proposed by:* Rogério, who leads the app. *Signed by:* Nair, with the accountant among the comments.
:::

::: exemplo Sheet 4. Threats and rules
| Arrow | What can go wrong | Rule that watches | Evidence today |
|---|---|---|---|
| 1 | Someone else tops up or looks at a card | whoever is not the owner gets a "no" | C |
| 2 and 3 | The facade goes down | the app says so within 5 s | B, rehearsal of 22 February |
| 4 | The same request adds twice | one key, one credit | C |
| 5 | The copy stops and nobody notices | credit in the legacy system within 10 minutes | C |
| 6 | The reader is left with an old list | the driver sees the time of the list | D |
| 7 | The day does not close | top-ups = cash = ERP at 5 am | C |

**The rehearsal of 22 February.** Caíque took the facade down on a Sunday, at 3 am. The first time, 22 minutes until traffic was back on the legacy system. The third, 6. With 300 top-ups an hour at peak, that is 110 people waiting, or 30.
:::

::: exemplo Sheet 5. The migration
**Gates** 0 to 5, in the table in the "Line by line" part. One decision a week, on Mondays, by Caíque and Dona Lurdes. **Either of them may say "wait".** Moving on takes both.

**How to go back.** Wave at 0% in the configuration, 6 minutes in the last rehearsal. It holds until gate 4.

**The last day of the way back.** The day the copy is switched off. Only the chair authorises it, in writing.

**Switching off the legacy system.** Planned for 30 November. The rule with a date fails on 1 December. Before that: five years of statements read by someone from accounts in the new archive.
:::

::: exemplo Sheet 6. What we do not know yet
| Gap | What it may cost | Who will look, and when |
|---|---|---|
| Can the facade take the fifth working day? | A queue in the app when wages come in | Nair, before gate 2 |
| The facade's two copies share the same power supply | Everyone without top-ups | Caíque, by 20 March |
| Does the reader on 14 old buses understand the new list? | 14 buses not charging | Davi, at the garage, by 9 March |
| How long do we keep where each person has been? | Personal data without a reason | Zuleica with the legal office, by 30 March, before gate 1 |
| What does ADR 1 cost over three years? | Signing the price of nine months as if it were the whole | Accounts and Caíque, by 20 March |
| Does the ERP supplier charge for the daily posting? | An unexpected bill | Accounts, before gate 0 |

**What this sheet cannot list:** what nobody thought of. Three people from outside the team read it: a driver, a counter clerk and the accountant. The second added the line about the old buses.
:::

Check the joins. The 162,000 on sheet 1 is 9 times 18. Now apply the rule of the weakest evidence. Sheet 1 says that the weakest is C. On sheet 4, the row for the bus has D, and the sentence at the top promises that "no bus stops". **Sheet 1 is stronger than it should be.** Either row 6 gets a rehearsal at the garage, or the sentence changes. A dossier completed by a lesson has a gap too, and you have seen how one is found.

## If you would rather start from a system that exists
Your dossier may be about an invented system, one from your work with the names changed, or an open project. Three projects by the author of this course can serve as a base, under the MIT licence. Make a copy in your own account (a *fork*) and work on that. All three run on your computer. The first two use synthetic data, were never put on a real cloud and say so. The lesson is complete without them.

| Project | What to reuse | What has to be yours | Done when |
|---|---|---|---|
| [case-ml-scoring-api](https://github.com/sophie-pyxis/case-ml-scoring-api): a credit score API that can be called twice | `docs/architecture.md` links each quality to a test; eight short ADRs; the split between rules and adapters | The C4 context, which the folder does not have as a figure. A new rule: `service.py` imports neither web nor database. A plan for replacing SQLite with another database while requests arrive | The rule fails when you put `import sqlite3` into `service.py`, and passes again when you take it out |
| [case-beverage-sales-lakehouse](https://github.com/sophie-pyxis/case-beverage-sales-lakehouse): sales loads that only appear once checked | ADR 0004, superseded by 0005, with the flaw that led to the change | The migration plan for those who still open the table's folder directly. The README admits that these readers see unaudited data | The plan has gates, a last day for going back and a dated rule that fails direct access |
| [adr_hub](https://github.com/sophie-pyxis/adr_hub): an archive of decisions that knows which one held on each day | ADR 0008 separates the day a decision is approved from the day it takes effect | Your own four ADRs, with both dates. Say in which interval the new decision was already approved and the old one still held | Another person answers, with your records alone, "which rule held on 10 April?" |

Choose one, and not all three. What the panel will assess is the third column. Copying the finished drawing and changing the colours shows within five minutes.

## How to mark a dossier
There are 20 points. Use it for yours and for someone else's.

| Criterion | 0 | 1 | 2 | Weight |
|---|---|---|---|---|
| **The sentence** | A topic or an adjective | A claim that can be false | Also says who decides, when, and what would make you stop | 1 |
| **The drawing** | Boxes with no verbs | Coherent context and containers | All the people and all the arrows, with what happens on failure | 2 |
| **The decisions** | Only what was chosen | Alternatives, price and review | The expensive decisions are all there, each with its level, who proposed it, who signs it and the fields the level asks for. Someone outside technology took at least one | 1 |
| **The rules** | "We will test it" | One runs and has already failed once | Every threat has a rule, a place and a person, or a declared gap | 2 |
| **The migration** | A date | Gates with criteria | The last day of the way back, evidence that the data goes back and a deadline with its chance | 2 |
| **The evidence** | "Tested" | The kind of evidence beside the claim | The sentence at the top does not exceed the weakest evidence | 1 |
| **The gaps** | There is no sheet 6 | There is one, written by the team | Someone from outside added a line | 1 |

**From 16 to 20:** go to the room. **From 11 to 15:** go back to the rows with zero or one. **Up to 10:** the idea may be excellent, and nobody can tell yet.

Above the total there are two vetoes. A dossier **fails** if it says the way back works without showing that the data goes back. And it fails if it has no sheet 6. The weights are this lesson's choice. If you change yours, change them before reading.

**Separately, five marks about the people.** They stay out of the total of 20, so that nobody makes up for an unproven way back with a good conversation. Give one mark per item: someone who loses by the change was heard **before** the decision, and a page changed because of it; the sheet about the people could be read by each of them; whoever signs knew the worst news before the panel; it is written down whose work shrinks if this goes well, and who answers for that; whoever brought an idea appears with their name beside it. **From 0 to 2**, put the panel off by a week and go and talk.

A master's class in the Netherlands uses tables like this one, in a course in which four people study and document a real open source system. The teaching team published theirs, row by row [@vandeursen2017, p. 7-9 of the report]. Two results from the class survey matter to you. A quarter did not find the review they **received** useful. Nobody said that **writing** one was useless [@vandeursen2017, p. 4 of the report]. There were 48 answers out of 104, and it is opinion, not a measure of learning. Even so: mark someone else's dossier before handing in yours.

## Forty minutes with the panel
An outline that fits the time and leaves room for what matters.

1. **Four minutes.** Read sheet 1 aloud, and sheet 6 straight after it. The gaps before the drawing.
2. **Six minutes.** The drawing, following **one** top-up: Dona Lurdes's, in cash, on Friday at 6 pm.
3. **Ten minutes.** The worst threat, with the rule failing on the screen. Break something on purpose and show the red.
4. **Fifteen minutes.** Questions. One person notes those that nobody could answer: they go on sheet 6.
5. **Five minutes.** Whoever decides says what they decided, in their own words.

The third step is the one panels remember. A green screen asks for trust. A screen that turns red when it should **shows** why to trust.

## Eight questions the panel will ask
| Question | What a good answer contains |
|---|---|
| What is the weakest part? | A line from sheet 6, the date and what is done until then |
| Who uses the system and was not heard? | A name, or "nobody from the night shift; we talk on Thursday" |
| If you go back at 7 am on a Monday, what does the person at the stop see? | The sentence that appears on the screen, and not the name of the part |
| Which of your tests has already failed? | The day, the reason and what changed |
| Why not buy it ready-made? | The ADR that says so, or the admission that it is missing |
| Who removes the temporary part? | A person, a date and a rule that demands it |
| What does the ERP see of this? | The three numbers that have to match |
| What would you do with twice the money? | A gap that would leave the list. "Nothing" will do too, if it is true |

## Before the panel, with someone who has already promised
Sheet 1 says four chances in ten of finishing in three months. A week before the panel, Nair finds a line from Zuleica in the local paper: "in three months, credit will land at once". She spoke in good faith. The first sheet, months ago, said three months, and it was Nair who wrote it.

Taking the new number straight to the panel would be correct and cruel. Zuleica would hear it in front of six people, with the interview in everyone's memory, and would defend the date. Softening the number on the sheet would be kind and false. That leaves a conversation between the two of them, which carries a risk of its own: **looking like a private deal**. So Nair decides beforehand what is not for sale. How to tell it is open to discussion. The 40% is not.

"Zuleica, the three-month date came from my first sheet, and I was wrong: I counted the perfect plan. I've redone the sum. We have four chances in ten of making it. With nine months, it's nine in ten. That will be on the first page on Monday, and I didn't want you to read it there."

Zuleica is silent. Then she says: "do you know how many times I've repeated that?". And, a little later: "what if we take that box off the page and I explain it in person?".

It is a human request, and the answer is no. Those who sign with Zuleica, and those who will hold both of them to account a year from now, read the page. Nair offers what she can give: to put beside the deadline what the co-operative **can** announce now. "Before the first wave, the whole counter will be on the new screen, and not one credit will have changed place." It is smaller than the promise in the paper. It is true.

**What it cost.** Zuleica corrected the date in public, and a board member used that against her. For some weeks, Nair lost the quick access she had to the chair. Architecture did not win the panel with that gesture. It won the right to be believed in the third month, when it comes back with the real figures.

::: exercicio Ninety seconds with someone who promised
Choose a promise that someone above you has already made and that your sums do not support. Speak aloud, for up to ninety seconds, and record it. Then listen once, counting only the sentences in which **you** appear as part of the mistake.
:::
::: solucao
**Marking, from 0 to 5.** The news comes in the first twenty seconds (1). It gives the number and what it assumes (1). It owns your part, if there is one, and does not invent one if there is not (1). It says what will not change on the page (1). It offers something true that the person can say in public (1).

Take a mark off if you used "unfortunately" to put off the number. Take two off if you asked the other person for secrecy: the private conversation is there to give time, and not to decide in the panel's place.
:::

**One step up.** A principal never hands over a date without the odds written beside it, because she knows that the date travels alone. "Three months" fits in a headline. "Four chances in ten" does not. A director, in Zuleica's place, notices what she did with the first sheet: she thought the deadline was splendid, did not ask how it had been worked out, and went to tell people. **If good news gets no questions and bad news gets twenty, the team learns which of the two to bring.**

## A written answer: "architecture blocked it"
The panel wants to see the rule that fails something. The team wants to see what you do with the person whose work failed. This part of the hand-in is a message.

::: exercicio Monday, 8.10 am
The shortcut that linked the facade to the balances was failed on Friday. Rogério, who leads the app, writes to Zuleica, copying Nair:

"In our version, the credit showed up at once. Architecture blocked it. Davi asks me about it every day at the terminal, and, frankly, this facade is no good."

What Nair knows:

1. The automatic message said only "rule 1 failed".
2. ADR 1, signed by Zuleica and by her, says that the balances have one owner.
3. The repair, having the facade ask instead of write, was suggested in a comment at 7 pm on Friday. Nobody told Rogério.
4. Rogério measured 40 top-ups in the late afternoon. Six went over the 3 seconds the design promises.

Write Nair's answer, in up to ten lines, copying Zuleica. Then, in two lines, say what hypothesis you form about what lies behind the message and how you would check it.
:::
::: solucao
**An answer that holds up.** "Rogério, you are right on two points. Friday's notice quoted the rule without giving the reason, and our suggestion sat in a comment that nobody showed you. The rule exists because, with two parts writing, the same top-up can be added twice. It is in ADR 1, which Zuleica and I signed. Davi needs to see the credit early, and that still stands: I propose that the facade ask the new top-up service. Shall we look at it together today, at 2 pm? Your six slow top-ups are a problem with the design, and not with your team. I will bring the facade's measurements on Wednesday. If it does not fit within the 3 seconds, the ADR goes back to the table."

**The hypothesis.** The facade took away a choice that used to belong to the app team, and perhaps that is what bothers them. Check by asking, at 2 pm: "what did you stop deciding because of it?". Whatever the answer, 6 in 40 are still slow. **An objection can arrive with a fear beside it and be right.**

**Marking, 10 points.** Acknowledged architecture's two failures: 2. Gave the reason for the rule in a sentence Davi would understand: 2. Took the six top-ups seriously, with a name and a date: 2. Offered a path that serves Davi: 1. Said what would reopen the decision: 1. Treated Rogério's motive as a question: 2. Lose 3 for asking Zuleica to impose the rule, and 3 for talking to her about Rogério's character.
:::

## Exercises
Companies, people and figures are fictional.

::: exercicio 1. Basic: claim, evidence or gap?
Classify: (a) "the new top-up service is idempotent"; (b) "on 22 February, 3 am, the facade was taken down, and the notice appeared in 4 seconds"; (c) "we do not know whether the old reader understands the list"; (d) "we use the best practices in the market"; (e) "the supplier is certified".
:::
::: solucao
(a) A claim. It can be false, and brings no evidence yet. (b) Evidence, with day, time and result. (c) A gap, and a good one: it says exactly what is missing. (d) None of the three. Nothing contradicts it. (e) Evidence **of something else**. The certificate speaks of the supplier; ask which claim in the dossier it supports. If none, it goes.
:::

::: exercicio 2. Basic: what expires?
Linha Verde replaces the card register, from which the new top-up service reads who owns what. Use the third program's list. Which evidence expires? Which evidence **should** expire and is not linked?
:::
::: solucao
According to the program, only the card owner test. One link is missing. The first wave chooses cards by a number taken from the register. If the numbering changes, a card may switch sides in the middle of the wave, and the return rehearsal was done with the old numbering. "Card register" should be on the rehearsal's list.

The lesson is in the second half. The program answers correctly for the list it was given.
:::

::: exercicio 3. Intermediate: start on Monday?
Work out the decision in the short part again with these invented figures. In the week of the first wave, the chance of the facade going down at peak time is 10%. Without a rehearsal, going back takes 60 minutes. With one, 6. At peak there are 300 top-ups an hour. Putting it off for a week costs 2 thousand people waiting a day for credit, as they already do today. (a) How many people go without a top-up, on average, on each path? (b) What does the average hide? (c) Decide.
:::
::: solucao
(a) Without a rehearsal: $0.1 \times 300 = 30$ people on average. With one: $0.1 \times 30 = 3$.

(b) That nobody lives the average. In nine weeks out of ten, zero people. In the tenth, 300 people at the same time, not knowing why, with someone looking for the procedure. And the 2 thousand on the other side lose nothing they have today.

(c) Rehearse first. The difference between the paths is one week of a service that **is already like this**, against a bad day that nobody has practised. Starting on Monday can be defended if the date has an outside reason, such as the end of the legacy contract, and if the facade serves only the 2 thousand volunteers. Whoever answers "the risk is 10%" without giving the size of the bad day has not yet informed the person who decides.
:::

::: exercicio 4. Intermediate: the gift top-up
Zuleica wants Tom to be able to top up Iara's card. Write the ADR in up to eight lines, say which rule on sheet 4 changes and what **may not** change.
:::
::: solucao
**ADR 5. Topping up someone else's card.** *Context:* families top up for one another at the counter, and the app refuses. *Decision:* any identified person may **add** credit to a card by its number. *Price:* a mistyped number credits a stranger; the screen shows only the initials before confirming. *Turned down:* requiring the owner's authorisation, because Iara's grandmother does not use an app. *Review if:* there are more than five mistakes a month.

The rule "whoever is not the owner gets a no" splits in two: **adding** becomes allowed, and **looking** is still forbidden. Tom may give Iara 20 and may not see how much she has or where she has been.

What may not change: one key, one credit. And the change to the test goes in on the same day as the ADR's. If the test is deleted first, for a few days nobody will know whether looking was left open on purpose.
:::

::: exercicio 5. Intermediate: how many gaps did nobody see?
Davi and Caíque read the dossier separately. Davi found 12 problems. Caíque, 10. Five were on both lists. (a) How many different ones were found? (b) Estimate the total by the ratio used in [aula:antiadr]. (c) Why is this estimate probably **low** here?
:::
::: solucao
(a) $12 + 10 - 5 = 17$. (b) $12 \times 10 / 5 = 24$. Seven would be missing.

(c) The sum supposes that every problem has the same chance of being seen, and that one person does not influence the other. The visible problems appear on both lists, raise the number in common and pull the estimate down. The counter, before anyone mentioned it, had zero chance for those who only read the drawing. The sum estimates what **that kind of reading** would let through. For the rest, change the reader: call the accountant.
:::

::: exercicio 6. Intermediate: a rule that demands the exit
Write, in precise prose or in code, the rule "the legacy system receives no requests after 30 November". Say where it runs, what it shows on failing and what stops someone from only changing the date.
:::
::: solucao
**Rule.** "If today is after 30 November and the facade's configuration still has the legacy system as a target, fail." It runs in the pipeline at every change **and** once a day, because in December there may be no change at all.

**Message.** "The legacy system should have been off since 30/11 (ADR 1). Each month costs 18,000. Switch it off through gate 5 or record a new deadline with the chair."

**Against the silent change.** The date does not live in the test. It lives in the ADR, and the test reads it from there. Changing the date demands changing the decision, which has another person as its reviewer. Nothing stops two people from agreeing on it. The rule ties nobody down: it guarantees that the postponement is a **choice with a name**, and not something forgotten.
:::

::: exercicio 7. Advanced: five days, six doubts
The main sentence depends on six parts. The table gives today's doubt, the doubt after the work and how many days it takes.

| Part | Today | After | Days |
|---|---|---|---|
| One owner of balances | 2% | 2% | 0 |
| Repeated request | 2% | 2% | 0 |
| Card owner | 3% | 3% | 0 |
| Copy to the legacy system | 15% | 4% | 2 |
| Counter | 20% | 3% | 4 |
| Facade going down | 25% | 5% | 3 |

(a) What is the limit of the total doubt today? (b) With five days, where should they go? (c) And with nine? (d) If the parts are independent, how much is today's doubt? Why not use that number?
:::
::: solucao
(a) $2+2+3+15+20+25 = 67\%$. It is a ceiling, and not a forecast.

(b) The gain per day: copy, $11/2 = 5.5$ points; counter, $17/4 = 4.25$; facade, $20/3 = 6.7$. Facade and copy fit into the five days and remove 31 points: a ceiling of 36% is left. The counter alone would remove 17.

(c) Everything fits into $2+4+3 = 9$. The ceiling falls to $2+2+3+4+3+5 = 19\%$.

(d) $1 - 0.98 \times 0.98 \times 0.97 \times 0.85 \times 0.80 \times 0.75 \approx 52\%$. The number is smaller and depends on a false assumption: the same team, the same hurry and the same drawing with no counter produced all six parts. When one fails, the others become more suspect.

Notice what sum (b) does not say. The counter is the second largest doubt, comes last in the queue and involves three in every ten people who top up. If it is left for later, so is gate 0.
:::

::: exercicio 8. Advanced: the witness to itself
A device is out of service for a share $p$ of the time. Its alarm notices only a fraction $c$ of that time. (a) Write the reported availability and show that it is never lower than the true one. (b) In the Australian case, in one period, 99.8% was reported and the visits saw 95.0%. How much is $c$? (c) The contract demands 99.5%. In 200 visits at random, you find 3 devices out of service. Can you state that the demand was not met? And with 10? Use the fact that, with 0.5% out of service, the chance of seeing 3 or more in 200 is 8%, and that of seeing 10 or more is less than one in a million.
:::
::: solucao
(a) What is reported is $1 - c\,p$. As $0 \le c \le 1$, $c\,p \le p$, and so $1 - c\,p \ge 1 - p$. The error runs one way only: the alarm **always** favours whoever is being measured.

(b) $c = 0.2/5.0 = 4\%$.

(c) With 3, no. A service within the contract would give that result eight times in a hundred, and the accusation would be hasty. With 10, yes, if the visits were truly at random. If the inspector went to the stations with the most complaints, the 10 speak of the worst stations.

Write this into the contract **beforehand**: how many visits, drawn how, by whom, and which number ends the discussion.
:::

::: exercicio 9. Advanced: three dossiers, one shared part
Three projects at the co-operative use the same facade: top-up, student pass and bicycle hire. Each dossier claims "if the facade goes down, going back takes 6 minutes", with the same rehearsal as evidence. (a) What is wrong with three correct dossiers? (b) Which claim does none of them make? (c) Where should it live?
:::
::: solucao
(a) The rehearsal was done with **one** project going through the facade. With three, the failure belongs to all three, and the same person on call has to move three routes back. The 6 minutes hold for the first.

(b) "The facade can take all three on the same day, and one person can get all three off it." No project owns it, and so none writes it.

(c) In a fourth dossier, a short one, of the facade itself, with an owner and with the sum of the peaks. The three then point to it. It is the mistake of the part for the whole, on the scale of an entire organisation, and the reason solution architecture does not end at the edge of one solution.
:::

## A qualifying question: the water bill
::: exercicio 10. What would you sign?
The water authority of Lagoa Mansa, which is fictional, is going to replace the system that turns meter readings into bills. The ERP issues the charge. Today is 20 April. The team asks for authorisation to switch off the old one on 1 July. Facts in the folder:

1. The sentence on sheet 1: "no household will receive a wrong bill".
2. The new system calculated in parallel for eight weeks, for 52 thousand households. The **total** billed matches the old one, with a difference of 0.02%.
3. In an annex: 988 households have a different amount in the two systems. Half are higher, half are lower.
4. Another annex: 701 of those households are on the social tariff. There are 9,360 households on the social tariff.
5. The 14 rules of the design are green. Three of them have not run since March, when the pipeline changed.
6. The way back was rehearsed in February. In April, the readings table changed format.
7. Meter readers correct readings by telephone with the control room, which writes to the old system.
8. The contract for the old system renews for 12 months on 1 July, for 240,000, if nobody gives notice by 2 May.

(a) Which claims in the folder have no evidence, or expired evidence? (b) Which fact decides? Show the sum. (c) What should be done by 2 May? (d) Write the sheet 1 that you would sign, in up to eight lines.
:::
::: solucao
**(a)** *"No household"* is already false: there are 988 differences, and nobody knows which system is right in each. *The total that matches* proves nothing about the households, because half up and half down cancel out. *The 14 rules:* 11 have evidence, three have a memory. *The way back:* evidence expired by the change of format. *The drawing:* the meter reader is missing, and so is the arrow for the telephone. While it exists, switching off the old system switches off the corrections.

**(b)** The fourth. Among households on the social tariff, $701/9{,}360 = 7.5\%$ differ. Among the other 42,640, there are 287, or 0.67%. The difference is **eleven times** more common among those with the least room to pay a wrong bill. That points to a cause, probably the discount rule, and not to noise. And it turns a technical defect into an injustice with an address.

**(c)** The date of 2 May is real, and allows three answers. *Giving notice* saves 240,000 and takes the net from under a system with 988 bills in doubt. *Letting it renew* buys a year and the temptation to use all of it. *Negotiating three to six months*, with the letter of notice ready for the 30th, is the one this lesson defends. If the company refuses, renew: 240,000 divided by 52 thousand households is less than five each, and a wrong bill costs more than that to whoever receives it. Giving notice can also be defended, if the old system can be kept for consultation only and the social tariff goes on being calculated in it. You have to say how.

**(d) A possible sheet.** "We ask for authorisation to move the bills **without** the social tariff to the new system on 1 July, and for time until October for the others. We claim that, in the 42,640 households without the social tariff, each difference was explained, one by one, before the cutover. Today 287 are missing. We claim nothing yet about the 9,360 on the social tariff: 701 differ, and we are looking for the cause. The old system stays on, with a six-month contract under negotiation. The three stopped rules run again this week, and the way back will be rehearsed again on 10 May, with the current format. Corrections by telephone will be written to the new system before any cutover. We stop if one household is overcharged and the explanation takes more than two days."

**Marking criteria.** (1) Saw that the equal total hides 988 differences: 1 point. (2) Compared the rates of the two groups, with a number: 3. (3) Treated stopped rules and the old rehearsal as expired evidence: 2. (4) Put the meter reader in the drawing: 1. (5) Gave a dated answer on the contract, and stated the price: 1. (6) Exchanged the impossible sentence for one that can be checked: 1. (7) Wrote who is protected while the cause does not appear: 1. Those who asked for "more tests" without saying which get 3. Those who split the groups another way, by district or by meter reader, and justified it, earn the mark for item 2.

Splitting by tariff also has a risk, and deserves a line: the group that stays on the old system may become the group nobody puts first. Put the October date in the same rule that demands the switch-off.
:::

## Your project, in four meetings
Work in a pair, if you can. Each meeting takes an hour and a half.

1. **The sentence and the people.** Write the claim. List who uses, who operates, who pays and who loses. Talk to one of those people before the second meeting.
2. **The drawing and the arrows.** Context, containers and the table with the "if it fails" column. Count the arrows with no threat.
3. **Decisions and rules.** Three to five ADRs, with level and signature. Get **one** rule running, and make it fail in front of your partner.
4. **Migration and gaps.** Gates, last day of the way back, deadline with its chance. Write sheet 6 and hand it to someone from outside, with one question: "who uses this and is not here?".

Then swap with another pair and mark with the table. Your dossier improves the moment you read someone else's.

## A research outline for a semester
**Question.** Does having to fill in, for each arrow, decision, threat and test make teams find more gaps than asking for a dossier with the same sections?

**Who.** From 20 to 30 teams of three people, from courses or companies, randomly allocated to two groups.

**Design.** All receive the description of a system with ten planted gaps: five visible in the text and five that only appear by asking a person available in the room, who answers whatever is asked. One group uses the table by arrow. The other, a template with sections.

**Measure.** Gaps of each kind found, counted by two people who do not know the group. False alarms. Number of questions put to the person.

**Threats.** Whoever plants the gaps knows the hypothesis; ask another team for them. Three hours are not three months. And the table may make the team look only at the arrows it drew.

**What would change the conclusion.** If the table finds more gaps in the text and **fewer** of those that depend on asking, it is a good second step and a terrible first one.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| The doubt in the whole does not exceed the sum of the doubts in the parts | proved here, without assuming independence |
| Following the chain of lists finds all expired evidence | proved here, **if** the lists are complete |
| An automatic alarm never reports more time out of service than there was | proved here, for alarms with no false positives |
| Two experienced readers find different faults | seen in one small study, with three documents |
| Ticketing usually takes years, and running both systems is expensive | documented by an audit, with a list of twelve places |
| Calculating the confidence in an argument gives a trustworthy number | contested; twelve techniques examined, hardly any tested |
| A dossier with declared gaps leads to better decisions | a bet by this lesson |
| "Three months" ends in three months in 40% of cases | a sum with invented chances; redo it with yours |

## What is in dispute today
::: debate Is the dossier written before or alongside?
**Before.** The decision needs a document to be taken, and whoever signs cannot sign a moving target.

**Alongside.** Written at the end, it becomes a defence of what was already done [@hawkins2025, p. 3]. In the Japanese service, the argument was revised forty times, and it was the revision after the failure that found the wrong assumption at the top [@kuramitsu2016, section Failure recovery].

**This lesson's position.** Sheet 1 and sheet 6 are born on the first day and change every week. What gets frozen is a **version**, with a date, for each gate. Whoever signed gate 1 did not sign gate 3.
:::

::: debate Who should check the dossier?
**Someone from outside.** Those who built it look for what confirms. An independent review is part of the York method [@hawkins2025, p. 5].

**The people who suffer from the error.** Kuramitsu bet on them: development, operations and user contest one another, because each would pay for the other's mistake. The operator raised nine objections before the service opened. The user raised hardly any, for knowing little of the subject [@kuramitsu2016, sections Development agreement and Service agreement].

**Where that leaves us.** The case shows both things. Interest without knowledge stays silent, and knowledge without interest signs. A panel needs a person of each, and someone who translates.
:::

::: debate Can an artificial intelligence assistant write the objections?
**It can help.** A list of families of objection, like that of Gohar and colleagues, is a good route for a machine to follow, and there are groups testing this [@gohar2025, p. 2].

**It does not settle it.** It contests what is in the folder. The counter was not. And a dossier written and contested by the same tool agrees with itself very elegantly.

**Use it like this.** Write your objections first. Then ask for its own, and keep on sheet 6 the ones you could not answer.
:::

## Open questions, and how to investigate each one
::: aberto Does a better dossier lead to a better switch?
Hawkins proposes the method and illustrates it with an example; he does not measure the result [@hawkins2025]. **Question:** do migrations with gaps declared at approval have fewer emergency returns? **Method:** gather 40 to 60 finished migrations, count the declared gaps without knowing the ending and compare by size. **Threat:** good teams write better **and** migrate better. **Would change the conclusion:** no relation after separating by the team's experience.
:::

::: aberto How long does a piece of evidence go on holding?
Jaradat and colleagues mark evidence as suspect when a part changes [@jaradat2014, p. 1]. In a system that changes every day, everything becomes suspect. **Question:** which changes really invalidate a return rehearsal? **Method:** repeat the rehearsal after each of a hundred changes and note which would make it fail. **Threat:** a hundred changes in one organisation do not speak for another. **Would change the conclusion:** failures concentrated in one kind of change, which would allow rehearsing only when it appears.
:::

::: aberto Who writes gaps, and what happens to that person?
**Question:** does the number of declared gaps fall after someone is blamed for one? **Method:** read dossiers from several years in an organisation willing to open them, before and after known cases, and interview those who wrote them. **Threat:** those who kept quiet also keep quiet in the interview. **Would change the conclusion:** the number not changing, which would make the care this lesson asks for exaggerated.
:::

## One sheet for the eve of the panel
1. **Which sentence do I want signed, and what would make it false?**
2. **What is the weakest evidence it depends on?**
3. **Which arrow has no threat at all?**
4. **Does the data go back, or only the route?**
5. **What is the last day of the way back, and who may authorise it?**
6. **Which evidence has expired since the last version?**
7. **Who measures, and is it the same part that is being measured?**
8. **Who uses this and is not in the drawing?**

If there is time for only one, keep the eighth. The other seven can be answered with the folder open. The eighth can only be answered outside it.

## What would make this lesson change
- A study in which teams with the table by arrow let more forgotten people through than teams without it.
- Panels showing that sheet 6 was used to punish, and not to decide. The advice would become to protect before asking.
- A method of measuring confidence that has been tested against systems that failed. The letters would give way to numbers.

Here the level ends. It began in [aula:decisao], separating what is expensive to undo from what is detail. It ends with a thin folder that another person can read without you. **If they can disagree with you using the folder alone, the dossier is ready.**
