# ideia
## The word "customise" hides moves with very different prices

The first pass separated three routes. In the meeting room, though, hardly anyone uses those three words. The word people use is **customise**, and its meaning shifts with whoever is speaking.

- In SAP's vocabulary, *customizing* is the work of choosing options the product already contains. SAP's own official course talks about the "customizing object" that controls customers and suppliers [@saplearning2026]. Here, that is what we call configuring.
- In a University of São Paulo dissertation on small and medium-sized firms, *setting parameters* is choosing options, and *customising* is writing extra programs that complete the package [@vieira2004, p. 38]. Here, that is extending.
- In much of the international research, *customization* also includes rewriting the supplier's program [@brehm2001]. Here, that is changing the core.

Three people can leave the same meeting agreeing on "let's customise it" and have approved three different bills. So the first rule of this lesson is about language: **approve the move, not the word**. Say what will be touched and who will redo it.

In 2001 Lars Brehm, Armin Heinzl and Lynne Markus showed that the line between "custom-built software" and "off-the-shelf software" doesn't describe an ERP. Between switching on an option and altering the code lies a collection of intermediate routes, each with its own effect on the risk of the implementation and on how hard it is to upgrade [@brehm2001]. Minou Parhizkar, in a thesis defended in London, sums the collection up in seven items [@parhizkar2016, p. 46]. The table uses her names, with examples from Sabiá and a right-hand column added by this lesson.

| Route | At Sabiá Distribution | What the supplier can change without breaking you |
|---|---|---|
| Configuration | switching on Lívia's credit limit | almost everything, if the option still exists |
| Workflow | adding one more approval to purchasing | whatever lies outside the workflow design |
| Another supplier's piece | buying a ready-made routing module | whatever the other company promised to keep up with |
| Exit point | Bento's expiry rule | everything, except the point and what it hands over |
| New program in the ERP's language | a batch report written in house | whatever the report doesn't read |
| Interface | Amaro's map | everything, except the interface |
| Code change | Zuleica's old screen | nothing in the altered section |

Look at the fifth row. A new program alters nothing of the supplier's and can still depend on all of it, if it reads the internal tables. That is the case told in "Break it on purpose". The list of routes says **with which tool** the piece was made. The price comes from another question: **what does it lean on?**

::: definicao Configuring, extending and changing the core, in this lesson
Call everything the supplier writes and maintains $K$. Inside $K$ there is a set $P$ of **published** things: options, attachment points and interfaces that the supplier promises to keep or, when changing them, to announce.

**Configuring** is choosing a value within an option in $P$. What you store is data.

**Extending** is adding a piece $E$, written by you or by another company, where everything $E$ uses from $K$ is in $P$.

**Changing the core** is altering $K$, or adding a piece that leans on something in $K$ that isn't in $P$.
:::

The definition puts the code change and the piece that writes to the internal table on the same side. Both have the same illness: they depend on something another company can replace without owing you an explanation. The difference is that the first shows up on the upgrade list, and the second shows up nowhere. In terms of nasty surprises, the second is worse.

## The package was born with a trade: you change, they maintain

Why would a supplier care about what you alter? Because its business is to maintain **one** program for many customers. Ben Light described the trade in 2001: to avoid losing the right to maintenance and development, most organisations redesign their own processes along the lines of those in the package, and even so some customisation is usually needed [@light2001].

The sentence has two halves, and each side of an argument tends to remember only one. Those who sell remember the first: follow the standard. Those who use remember the second: something is always missing. Light's two case studies prove neither extreme right. The changes brought real benefit, and their effect on future maintenance needed to be weighed beforehand [@light2001].

## Missing for whom? Two kinds of misfit

Research calls the distance between what the organisation needs and what the package does a *misfit*. Two ideas help you examine that distance before spending money on it.

**A misfit can be real or perceived.** Joost van Beijsterveld and Willem van Groenendaal followed the implementation in four small and medium-sized firms. They preferred to adjust the system to the process when that was needed, and they often changed the system to solve a misfit that was only perceived [@beijsterveld2015]. That is Zuleica's case: the screen seemed to be missing, and what was missing was being able to find the fields.

**A real misfit can come from outside or inside, and be deep or shallow.** Siew Kien Sia and Christina Soh classified more than 400 misfits across three implementations [@sia2007]. On one axis, they asked whether the demand was **imposed** (a law, a regulator) or **voluntary** (a way of working the firm chose). On the other, whether it touched the package's **deep** structure (the way it represents the world) or its **surface** (a screen, a report).

| | Surface | Deep |
|---|---|---|
| **Imposed from outside** | more often, the organisation adapted | the majority became customisation |
| **Chosen in house** | nearly always, the organisation adapted | more often, the organisation adapted |

Only one of the four boxes ended, in the majority of cases, in changing the package: what is demanded from outside and strikes deep. The study's abstract adds that the number of misfits and the proportion of this type seemed to influence the project's success [@sia2007]. There were three sites, and the result describes what was done, not what would have been best. Even so, the table gives you a good first question: *who is obliging us to do this?*

```svg alt="A two by two grid. At the top, an imposed demand; at the bottom, one chosen in house. On the left, surface; on the right, deep. Only the imposed and deep box is marked as changing the package" legenda="Find the row first: who demands it? Then the column: does it touch the screen or the way the world is represented? Only the box with the thick border ended, in most of the study's cases, in customisation."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="170" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">surface</text><text x="320" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">deep</text><text x="10" y="70" font-size="15" fill="#a9b7c6" text-anchor="start">imposed</text><text x="10" y="90" font-size="15" fill="#a9b7c6" text-anchor="start">outside</text><text x="10" y="172" font-size="15" fill="#a9b7c6" text-anchor="start">chosen</text><text x="10" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">inside</text><rect x="100" y="36" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">more often,</text><text x="171" y="99" font-size="15" fill="#e6edf3" text-anchor="middle">firm adapts</text><rect x="250" y="36" width="142" height="90" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="5"/><text x="321" y="78" font-size="15" fill="#f9c6de" text-anchor="middle">most change</text><text x="321" y="99" font-size="15" fill="#f9c6de" text-anchor="middle">the package</text><rect x="100" y="138" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="171" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">nearly always,</text><text x="171" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">firm adapts</text><rect x="250" y="138" width="142" height="90" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="321" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">more often,</text><text x="321" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">firm adapts</text></svg>
```

## What deserves to be different

The business question is still missing. Vlad Khononov, writing about software design, separates three types of activity. The **core** one is what the company does differently from its competitors. The **generic** one is what everybody does the same way; it may be hard, but a tested solution already exists, and doing it differently brings no advantage. The **supporting** one has to exist, is uncomplicated and doesn't set anyone apart either [@khononov2021, p. 4 to 7].

Applied to the ERP, the criterion says: accept the standard in the generic, and save your energy for the core. That reading is this lesson's, and it has two traps.

The first is that everyone thinks their own part is core. Marc Haines studied five large implementations and found the opposite of what the speeches promise: customisations often had no link to strategic goals and, in some cases, ran against them [@haines2009].

The second is that standardising has a cost too. Jeanne Ross, Peter Weill and David Robertson, who argue for standardised processes, admit that these limit local innovation and that the move usually rips out perfectly good systems and processes, sometimes better than the standard. They add that this can be politically difficult [@ross2006, p. 27]. When someone tells you the standard is always better, remember that even those who promoted the idea wrote that reservation down.

## And when you can't even see the core?

In many products sold as a service, the question looks settled: the supplier's code is out of everyone's reach. The customer chooses options, uses published points and receives upgrades at a pace that isn't theirs. Someone might conclude that this lesson is about an old problem.

Only half of it is. Altering the code has gone. The dependence on what was never promised has stayed: the automation that reads the screen and looks for a button by its position, the spreadsheet that imports a file with no declared format, the report that uses an internal field that "has always been there". This lesson's definition puts all three outside $P$, and they break in the same way.

And the pace has quickened. With one upgrade a year, a fragile piece scares you once a year. With twelve, the chance of it being hit at some point in the year grows a great deal: if each upgrade has a 5% chance of touching it, twelve give $1 - 0.95^{12} \approx 46\%$. Whoever buys a service can no longer change the core and needs, more than before, to know what they are leaning on.

## Who owns the piece you added?

The question sounds legal and reaches engineering early, on the day the consultancy leaves. Law 9,609, Brazil's software law, gives three clues.

- A program made during a contract that has this as its purpose belongs, unless agreed otherwise, to whoever commissioned it [@lei9609, art. 4].
- Rights over a **derivation authorised** by the rights holder belong, unless agreed otherwise, to the authorised person who made it [@lei9609, art. 5].
- Whoever sells a program must, during the technical validity of the version, provide the services needed for it to work properly, *considering its specifications* [@lei9609, art. 8].

Read the three as questions to ask, not as an answer. Does your ERP licence authorise you to alter the program? If the consultancy makes the change, who keeps it? And is an altered section still within the specifications the supplier has to support? All three depend on the contract, and the person who answers is someone from the legal department. Your part is not leaving the question for later: a well separated extension is also a piece you can name, deliver and transfer. A change spread over forty lines of another company's program is not.

## Neighbours that look after one part each

- What makes a core small, and how a fence protects one piece from another: [aula:microkernel].
- Whether to buy, build or rent the whole system: [aula:makebuy].
- Whether the process or the system should change, during implementation: [aula:implantarerp].
- What to do when a version loses support: [aula:trocaversao].
- One supplier's own rules, with classes from A to D: [aula:saplimpo].

This lesson keeps the decision about **one** request, in a system that is already live, and about who pays for it later.

# imagine
## The flat gets the floor plan right and hides the neighbour

The analogy is right about what matters most: the pipe work uses a floor plan, and the demolished wall meant the plan was no longer valid for you.

It misleads in three places.

**In a building, you can see the wall.** Anyone who visits the flat notices what has changed. In an ERP, a change made six years ago by someone who has since left may not be written down anywhere. The upgrade finds it before you do.

**In a building, the bill reaches whoever knocked the wall down.** In a company, one department asks for the change, another makes it, and whoever is on duty the following year redoes it. One part of this lesson is about nothing else.

**In a building, the wall stands still.** The altered section of the core goes on receiving the supplier's corrections all around it. It is as if the building replaced the neighbouring walls every year, with you inside.

There is also something the analogy suggests without saying. Sometimes the wall has to come down: to let a stretcher through, for example. Nobody would say that the rule "never demolish" is worth more than the stretcher. What the building asks for is a design, a permit and the name of someone who answers for it. That is the shape of the exception you will fill in under "Your turn".

# preveja
## "Configuring is free"

The first pass put configuration down as the cheapest route, and it usually is. But the prediction "if it's an option, it costs nothing" fails, and there is a measurement of this in another kind of software.

Tianyin Xu and colleagues examined how thousands of customers of a storage system, and hundreds of users of two open-source programs, adjusted the settings. Only 6.1% to 16.7% of the settings were adjusted by the majority of people. Up to 54.1% were hardly ever touched [@xu2015, p. 308]. And the abundance got in the way: between 17.3% and 48.5% of configuration queries came from people who couldn't find the right setting or the right value [@xu2015, p. 308 and 309].

The study is about databases, servers and storage, not about ERPs. Moving from one to the other is this lesson's inference. The mechanism, though, is one Caetano knows: Lívia's option stayed off for two years because nobody knew it existed.

Two practical consequences:

- An option that is switched on also needs an owner, a written reason and a test. It doesn't break in the upgrade, but it may stop making sense.
- "Configurable" doesn't mean "decided". Leaving 40 options open to avoid choosing only pushes the choice onto whoever will use the system.

## "Only this once"

The second prediction is the most human. A small change looks like an isolated event. Meg Fryling, of the State University of New York at Albany, built a model of what happens afterwards. Approving a change alters the expectations of those who asked and those who watched. The pressure for new changes grows, and the willingness to change the process shrinks [@fryling2007, p. 10 and 11]. She calls it a slippery slope.

The work is a simulation model by a doctoral student, with stated assumptions, and not a measurement of several companies. But the idea fits what Sharif Gool and Lisa Seymour heard in an African oil company, years after the implementation: people were used to made-to-measure work, liked it and kept asking for it, and resistance appeared when they were offered the standard [@gool2018, p. 115].

So the better prediction is a different one: *what will this approval teach the people who are watching?*

## "If nobody has complained, the change is in use"

The same oil company revealed a reason the literature hadn't recorded yet: missing handovers. Someone would ask for a program, use it, move to another post and tell nobody who arrived. The new person would ask for another one, much the same, and the first would lie dormant inside the system [@gool2018, p. 114].

::: exemplo A prediction to make now
Write down on paper three changes or extensions in the system you know best. Next to each one, note without asking anyone: who asked for it, who uses it today, who would look after it if it broke on Monday.

If you have no system at hand, use Sabiá: there were three changes in the core last year, and nobody at the meeting said what they are for. How many of the three would you bet are still in use?

Keep the paper. "Your turn" has a query that answers this question with data.
:::

# rodar
## Marina's sum, with the doubt inside it

At the meeting, Marina compared 2 days plus 6 per upgrade with 5 days plus 1. The sum assumes that **every** upgrade touches the altered section. That is rare. The supplier changes some parts one year and others the next. What happens to the conclusion when this assumption falls?

::: teorema When extending starts to cost fewer days
Changing the core costs $a$ days now and $r$ days in each upgrade that touches the section, which happens with chance $p$. Extending costs $b$ days now, with $b > a$, and $t$ days of testing in every upgrade. After $n$ upgrades, on average:

- if $p\,r \le t$, the extension **never** catches up with the core in working days;
- if $p\,r > t$, it starts to cost less once $n$ passes

$$ n^* = \frac{b - a}{p\,r - t} $$
:::

::: demonstracao
The average cost of the core is $a + n\,p\,r$, because each upgrade costs $r$ with chance $p$ and zero otherwise. That of the extension is $b + n\,t$. The difference, core minus extension, is $(a - b) + n\,(p\,r - t)$. The first term is negative, since $b > a$. If $p\,r - t \le 0$, the sum never becomes positive. If $p\,r - t > 0$, it grows with $n$ and crosses zero at $n = (b-a)/(p\,r-t)$.
:::

With Bento's figures, $a = 2$, $b = 5$, $r = 6$ and $t = 1$. If every upgrade touches the section, $n^* = 3/5$: the extension wins before the first one is over, as the first pass showed. If the chance is one half, $n^* = 1.5$. And there is a limit: at $p = 1/6$ the two tie on each upgrade, and the extension never recovers its 3 days. Run the sum.

```python rodar
def core(n, p):
    return 2 + 6 * p * n


def extension(n):
    return 5 + 1 * n


print("core minus extension, in days")
print("chance    1st     2nd     5th upgrade")
for p in (1.0, 0.5, 0.25, 1 / 6, 0.1):
    gap = [core(n, p) - extension(n) for n in (1, 2, 5)]
    print(f"{p:6.0%}", *(f"{d:+7.1f}" for d in gap))
```

Read the 25% row. After five upgrades, altering the core is still half a day cheaper. The table doesn't favour the answer the lesson defended, and it is better for you to see that here than in a meeting, with someone asking the question nobody had prepared for.

So why does Sabiá extend? Because average working days aren't what hurts. Three things are missing.

**The chance is unknown.** Nobody at Sabiá knows whether $p$ is 10% or 100%, and the supplier doesn't publish that forecast. Whoever alters the core signs a contract in which another company chooses $p$.

**The deadline isn't an average.** The upgrade brings a tax rule with a date on it. If there are $F$ working days between the arrival of the release and the legal date, and a single person redoes the alterations one at a time, at most $F/r$ touched alterations fit. With 15 days and 6 per alteration, two fit. The third doesn't cost 6 more days: it costs a late tax rule. That is what happened the year before, with three alterations and 18 days.

**Testing isn't optional on one side only.** The altered core also needs testing once it has been redone. If Caetano's 6 days don't include that, the comparison started out crooked.

The honest summary is: in working days, the answer depends on $p$; in deadline risk, the alteration nearly always loses in a small team. When you present it, say both things in that order.

```svg alt="A ruler of 15 working days between the arrival of the release and the date of the tax rule. Three blocks of 6 days, one per alteration; the first two fit and the third runs past the date" legenda="Each block is an alteration to redo, by one person alone. The pink line is the legal date. The third block starts before it and ends after it."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">release arrives</text><text x="297.5" y="26" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">legal date</text><rect x="21.0" y="50" width="109.0" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="75.5" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">change 1</text><rect x="132.0" y="94" width="109.0" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="186.5" y="117" font-size="15" fill="#e6edf3" text-anchor="middle">change 2</text><rect x="243.0" y="138" width="109.0" height="36" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="2"/><text x="234.6" y="161" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">change 3</text><path d="M297.5 34V190" stroke="#f472b6" stroke-width="4"/><path d="M20 196H380" stroke="#a9b7c6" stroke-width="2"/><path d="M20.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="26" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M131.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="131.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><path d="M242.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="242.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><path d="M353.0 191v10" stroke="#a9b7c6" stroke-width="2"/><text x="353.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">18</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">one person's working days</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 196H353.0"/></circle></svg>
```

## "This is temporary": how sure are you?

The best argument for touching the core is a short life. The warehouse will close in three months; why spend 5 days instead of 2? The first pass's solution agreed, and warned that the warehouse "about to close" tends to stay open. The warning can be turned into a number.

If the warehouse closes on time, the core costs 2 days and the extension 5. If it doesn't close and lives through five upgrades, they cost 32 and 10. Call $q$ the chance that it does **not** close. The averages are

$$ \text{core} = 2 + 30\,q \qquad \text{extension} = 5 + 5\,q $$

and the two tie at $q = 3/25 = 12\%$. Altering the core because something is temporary only pays, in this sum, for someone who is more than 88% sure of the ending. Few people are that sure of anything three months ahead.

The useful question stops being "is it temporary?", to which everyone says yes. It becomes: *of the last ten things we called temporary, how many ended on the date?* If your organisation can't answer, use the extension. And if you still want to use the core, put the removal in someone's diary on the same day as the alteration.

## What if the company upgraded less often?

Someone always proposes it: if each upgrade has a price, skip a few. The sum proves that person right on one point, and it is worth knowing it before you reply.

Suppose the chance of a release touching the section is $p$, and that you roll $k$ releases into a single jump. The section has to be redone once if **any** of them touched it. The chance of that is $1-(1-p)^k$, which is smaller than $k\,p$ whenever $k$ is above 1. With $p = 50\%$ and three releases, redoing them one by one costs on average $3 \times 0.5 \times 6 = 9$ days. In one jump, $0.875 \times 6 = 5.25$.

The discount is real, and the sum left out what it buys. Three releases bring more changes to whatever your alteration reads. The test becomes larger and harder to explain: when something fails, there are three sets of release notes to search for the cause. And the tax rule halfway along doesn't wait for the jump. [aula:sapmapa] works out the upgrade rhythm that costs least; here only one message matters: **alterations push the company towards upgrading rarely**, and upgrading rarely makes each alteration more mysterious.

There is one more cost, and it doesn't belong to whoever programs. Huoy Min Khoo, Daniel Robey and Srinivasan Rao followed the upgrade of two products in one organisation and separated two essential expenses: implementing it, and the **learning of the people who use it**. Not everyone came out ahead; the benefit depended on people really adopting the new features [@khoo2011]. The screen that moved is work too.

## Whoever asks gains it all, whoever maintains shares it out

Now change the question. Instead of "which route is cheaper?", ask "why did Sabiá have three alterations in the core, if everyone knew it was a bad idea?".

One explanation needs no bad faith. Whoever asks receives the whole benefit. The cost of redoing falls on a team that serves every department, and each one's share looks small. It has the same shape as a common pasture, and the sum fits in a few lines. Suppose five departments, five upgrades ahead and an alteration that will be touched in all of them: 2 + 6 × 5 = 32 days. The benefits below, in days saved, are invented.

```python rodar
DEPARTMENTS = 5
COST = 2 + 6 * 5
requests = {
    "chain's code": 12,
    "colour label": 7,
    "old screen": 9,
    "tax hold": 40,
    "summary by route": 8,
}


def total(accepted):
    gain = sum(requests[r] for r in accepted)
    return gain - COST * len(accepted)


share = COST / DEPARTMENTS
alone = [r for r, v in requests.items() if v > share]
together = [r for r, v in requests.items() if v > COST]
print("cost:", COST, "| share per department:", share)
print("whoever asks accepts:", len(alone), "| balance:", total(alone))
print("the full bill accepts:", together, "| balance:", total(together))
```

Each department, on its own, does the right sum: 7 days of benefit against the 6.4 of cost that it feels. All five requests go through. The company as a whole loses 84 days. With the full bill on the table, only the tax hold would pass.

The way out this shape suggests isn't a ban. It is to make the person who decides see the 32 days, and not the 6.4. There is more than one way: charging the department, reserving hours, or only requiring whoever asks to sign the line "and in the next upgrades". Charging has effects of its own, good and bad, which [aula:showback] examines.

## The scene: "the chain's code", by Friday

The first request on the list has a history. The scene is composite and fictional.

Otávio runs sales at Sabiá. He closed a deal with a chain of 90 pharmacies and promised that shipments would go out with the chain's internal code printed on them, starting on Friday. Íris, from the consultancy that supports the ERP, replied the same afternoon: two days, altering the printing in the core. Today is Monday. Otávio brings the proposal already approved by himself and asks Marina to "please confirm it".

Nobody there is being dishonest.

**Otávio** is right to be in a hurry. The customer is a big one, and the promise was made before anyone told him that promising Friday was also choosing the route.

**Íris** offered what her contract allows: programming hours. Sabiá never asked the consultancy to say when a ready-made option existed, and never paid for that. Research records the pattern. People with less experience of the product find it harder to advise against an alteration, and some consultancies encourage it because it brings in hours; that is how the oil company study sums up the findings of earlier work, and it notes that there, where the staff were in-house and seasoned, this did not appear [@gool2018, p. 113].

**Caetano** stays quiet, and his silence has two layers. He knows he will be the one to redo it. And he also knows that the three old alterations are the reason nobody can manage without him. A clean core reduces the bad work and reduces, along with it, part of his importance. He doesn't tell anyone. Perhaps not even himself.

**Marina** answers for the architecture and is the boss of none of the three. What she has is a sum and a question.

She asks Otávio what the printed code is worth. He works it out with his team: without it, someone labels boxes by hand, and that comes to about 12 days of work over five years, besides the customer's irritation. Marina writes on the board:

| | Cost over 5 upgrades | It is worth 12. Anything left? | Ready on Friday? |
|---|---|---|---|
| Alter the printing in the core | 32 days | 20 short | yes |
| Piece at the shipment attachment point | 10 days | 2 left over | no: the following Monday |
| Label by hand | 12 days, spread out | a tie | yes |

The combination she proposes uses two rows: label by hand for the first week and put the piece in on the Monday. Otávio phones the chain. The buyer laughs: nobody there was going to use the code before next month.

The ending is too good to serve as a lesson, so keep the price. Three boxes in the first week went out with the wrong label. Otávio spent two days thinking that technology had shown him up in front of the customer. And Marina spent, in that conversation, some of the credit with him that she will need in another.

What changes the next meeting is something else. The following week, Marina went to see Íris and agreed on a new line in the proposals: *"is there an option or an attachment point that would do this? If so, why wasn't it used?"*. And she went to see Caetano, alone, and asked him to write down which of the three alterations he would be least sorry to lose. She didn't ask whether he was afraid of losing ground. She offered him the part of the conversation in which he knows more than anyone: in what order to undo them.

::: exercicio Five sentences for Otávio
Go back to that Monday. Write Marina's message to Otávio, before the call to the chain, in up to five sentences. Give yourself one point for each item:

1. The first sentence recognises what he wants to achieve, and not what he did wrong.
2. Both costs appear, today's and that of the next upgrades, with figures.
3. There is an alternative that protects the date or says which date is possible.
4. It is clear who decides, and that the decision may be the one he brought.
5. Nobody is to blame: neither the consultancy nor whoever made the promise.
:::

::: solucao
A version that earns 5: "Otávio, I want the chain to receive its shipments with the code, and we can start on Friday. Altering the printing in the core takes 2 days now and about 30 over the next five upgrades, for a gain your team put at 12. With a piece at the attachment point it is 10 in all, ready the following Monday. I suggest labelling by hand for the first week; if the chain won't accept that, the decision to alter is yours, and together we record the date the alteration comes out. Could you ask them today whether printing is essential this very Friday?"

A version that earns 2: "We can't alter the core, it's architecture policy. The consultancy shouldn't have offered this." It has a rule and a culprit. It has no figures, no alternative and no owner for the decision.
:::

**One step up.** Whoever runs the company would read the scene differently. Otávio is measured by contracts signed. The consultancy, by hours sold. Caetano, by tickets closed. Nobody is measured by upgrades delivered on time, which is what the whole company needs. As long as that is so, the next promise for a Friday is already on its way, and it won't be the fault of whoever makes it. The oil company dealt with this from the top: management set performance targets for using the standard, and the people interviewed knew the strategy [@gool2018, p. 115]. Targets get gamed too. Even so, they relieve Marina of being the only person who says no.

# linhas
## Line 1: what an upgrade does to what you altered

"Compared and redone by hand", says the case sheet. Inside, there are three versions of the same program: the supplier's **old** one, **yours**, made from it, and the supplier's **new** one. The job is to produce a fourth, containing both the novelty and your change.

SAP's documentation describes this job in a real product. In an upgrade, the standard objects delivered again replace the ones that were there. The system lists those you had modified and that were delivered again, and two transactions guide the adjustment, one for the data dictionary and one for programs, screens and the rest. If your change and the supplier's don't overlap, adoption can be automatic. If they collide, the adjustment is partly manual [@sapajuste]. The page belongs to an old version of the platform, and your supplier may have another mechanism. The three-version design is common to all of them.

It is tempting to read "automatic adoption" as "solved". Let's see why it isn't.

## The texts merge without conflict, and the rule changes its meaning

Suppose Bento had been given his rule inside the core: *refuse if fewer than 60 days remain*. In the new release, the supplier changed another line: it started storing the time to expiry in weeks. The two changes are on different lines. The program below imitates merging by text and then sends three boxes through.

```python rodar
base = [
    "weight = shipment['weight']",
    "days = shipment['days']",
    "ok = True",
    "if weight > 30: ok = False",
]
ours = base + ["if days < 60: ok = False"]
new = list(base)
new[1] = "weeks = shipment['days'] // 7; days = weeks"


def merge(base, a, b):
    merged = []
    for i, line in enumerate(base):
        if a[i] != line and b[i] != line and a[i] != b[i]:
            raise ValueError(f"conflict on line {i + 1}")
        merged.append(b[i] if a[i] == line else a[i])
    return merged + a[len(base) :] + b[len(base) :]


def decide(program, shipment):
    memory = {"shipment": shipment}
    exec("\n".join(program), memory)
    return "accept" if memory["ok"] else "refuse"


ready = merge(base, ours, new)
print("text conflicts: 0")
for days in (59, 60, 200):
    box = {"weight": 10, "days": days}
    print(days, "days | before:", decide(ours, box), "| after:", decide(ready, box))
```

Zero conflicts, and the shipment of medicine that expires in 200 days was refused. No tool that looks only at the text could have warned you. Bento's line is exactly as it was, and the word inside it now measures something else.

```svg alt="Three versions: the old one at the top; yours, which stops if days is under 60; the new one, which stores weeks in days. At the bottom, the two changes together, with no conflict" legenda="Follow the two arrows to the bottom box. The blue and yellow lines arrive intact. Read them one after the other and see what 60 has started to count."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="115" y="10" width="170" height="62" rx="8" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">old version</text><text x="200" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">days = days</text><path d="M160 72L100 104M240 72L300 104" stroke="#a9b7c6" stroke-width="2.5"/><rect x="10" y="106" width="180" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="130" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">yours</text><text x="100" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">if days &lt; 60, stop</text><rect x="210" y="106" width="180" height="62" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="300" y="130" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the new one</text><text x="300" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">days = weeks</text><path d="M100 168L160 200M300 168L240 200" stroke="#a9b7c6" stroke-width="2.5"/><rect x="60" y="202" width="280" height="82" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="226" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">merged, no text conflict</text><text x="200" y="248" font-size="15" fill="#facc15" text-anchor="middle">days = weeks</text><text x="200" y="270" font-size="15" fill="#6aaeff" text-anchor="middle">if days &lt; 60, stop</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 168L240 200"/></circle></svg>
```

Susan Horwitz, Jan Prins and Thomas Reps gave the problem a name in 1989. Tools that compare text guarantee nothing about the behaviour of the merged program. What matters is whether the changes **interfere**, that is, whether the difference in behaviour of one disturbs that of the other. Knowing this exactly is impossible in general; a safe approximation can be computed, which sometimes reports interference where there is none [@horwitz1989].

There is a simple condition that guarantees peace. It tells you where to look.

::: teorema When two changes don't get in each other's way
Think of two steps in a program, $A$ (yours) and $B$ (the supplier's). Call what $A$ reads $L_A$ and what $A$ writes $G_A$, and likewise for $B$. If

$$ G_A \cap (L_B \cup G_B) = \varnothing \quad \text{and} \quad G_B \cap (L_A \cup G_A) = \varnothing, $$

then each step produces exactly what it would have produced alone, and their order doesn't matter.
:::

::: demonstracao
Start in any state $s$. What $A$ writes depends only on the values of $L_A$. If $B$ runs first, it changes only what is in $G_B$, and none of that is in $L_A$. So $A$ reads the same values it would have read in $s$ and writes the same things. Since $G_B$ doesn't touch $G_A$, nothing $A$ writes is overwritten, nor was it overwriting anything. The argument is the same with the roles swapped. In both orders, the final state is $s$ with $A$'s writes in $G_A$ and $B$'s in $G_B$.
:::

In the boxes program, the supplier started writing something else into `days`, and Bento's rule reads `days`. The condition fails, and it fails on a word that appears in no conflict warning. The practical lesson fits in one question to ask of every old alteration: **what does it read?** Almost every team can say what the alteration does. What it reads is what the upgrade can change underneath.

Finding this by program is still hard. Léuson da Silva, Paulo Borba and colleagues, from the Federal University of Pernambuco and three others, created a tool that generates automatic tests to discover this kind of conflict. In the best combination, it found 9 of the 28 that existed in the sample [@dasilva2023, p. 2]. It gave few false alarms, three in 57 cases without conflict [@dasilva2023, p. 34]. The authors conclude that nobody should rely on it alone. These are changes in open-source Java projects, not in an ERP. What interests us is the direction of the message: the test you wrote because you know the rule is worth more than the one the machine made up.

## Line 2: the option keeps the choice, not the reason

Lívia switched on the limit of 10 thousand. The value gets through the upgrade without help. What doesn't get through is the reason. Three years from now, 10 thousand may be an ordinary order, and half the sales will be stuck in the approval queue because of a number nobody remembers choosing.

Configuration ages from the outside. The program goes on being right, and the world changes. The antidote is cheap: next to the value, three notes, saying who asked, why this number and when to reread it. If the ERP has no place for that, a shared sheet will do.

## Line 3: a published point is a promise, and promises have small print

TOTVS Protheus shows the barest form of an attachment point. At an agreed place, the standard routine asks whether a function with a certain name exists. If it does, the routine calls it, hands over a bundle of parameters and uses the answer to decide how to go on [@totvsponto]. The contract has four clauses: the **name**, the **moment**, what **arrives** and what **goes back**. Any one of them that changes breaks your piece.

Microsoft has published a list of what breaks those who extend its finance and operations products. It serves as an inventory of any supplier's small print. Among the items are: shortening a text field, reducing decimal places, changing the type of an answer, adding a parameter, making a field obsolete. The list warns that it isn't complete and goes as far as to include a change no compiler can see: altering the **responsibility** of a method [@msbreaking].

The other half of the contract is yours. The same documentation calls *intrusive* any customisation that can hold up an upgrade, and admits that tools catch only some of the cases; the rest is the responsibility of whoever writes it [@msintrusiva]. Rewritten for Sabiá, what it asks for is:

- don't depend on internal details, such as the order in which things are called;
- answer only when it concerns you, because there may be another piece at the same point;
- don't put something at the point that doesn't belong there: at a point for *validating*, validate;
- don't replace the standard behaviour without need;
- don't let the piece weigh anything when it isn't being used.

And there is one clause where suppliers' advice needs careful reading. TOTVS's public material for people who write these pieces recommends that, if there is an error, the default answer should be the one that does **not block** the routine [@totvsponto]. It is good general advice: a coloured label shouldn't stop dispatch. But Bento's piece exists to keep medicine close to its expiry date from reaching anyone. If it fails and the shipment goes ahead, the harm falls on whoever takes the medicine. Sabiá chose to stop, tell Bento and accept the queue. **The answer in case of failure is decided by whoever answers for the harm**, and not by whoever writes the code. Bring that question to the department ready-made.

```svg alt="Two lanes. In the top one, the coloured label fails and the shipment goes on. In the bottom one, the expiry rule fails and the shipment stops, with a warning to Bento" legenda="Compare the two lanes. The piece failed in both. What changes is the harm of going ahead, and so the agreed answer changes."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><rect x="10" y="34" width="130" height="64" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">coloured</text><text x="75" y="82" font-size="15" fill="#e6edf3" text-anchor="middle">label</text><path d="M140 66H200" stroke="#a9b7c6" stroke-width="3"/><circle cx="218" cy="66" r="18" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="218" y="72" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">!</text><path d="M236 66H262" stroke="#34d399" stroke-width="3"/><path d="M260 59l12 7-12 7z" fill="#34d399"/><rect x="276" y="34" width="114" height="64" rx="8" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="333" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">goes on</text><text x="333" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">no colour</text><rect x="10" y="132" width="130" height="64" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="75" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">expiry</text><text x="75" y="180" font-size="15" fill="#e6edf3" text-anchor="middle">60 days</text><path d="M140 164H200" stroke="#a9b7c6" stroke-width="3"/><circle cx="218" cy="164" r="18" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="218" y="170" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">!</text><path d="M248 142v44" stroke="#fb8b8b" stroke-width="7"/><rect x="276" y="132" width="114" height="64" rx="8" fill="#3d2020" stroke="#fb8b8b" stroke-width="3"/><text x="333" y="160" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">stops</text><text x="333" y="180" font-size="15" fill="#a9b7c6" text-anchor="middle">tells Bento</text><text x="218" y="22" font-size="15" fill="#facc15" text-anchor="middle">the piece fails</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 66H200"/></circle></svg>
```

## When two pieces live at the same point

A year after Bento's rule, Sabiá put another piece in the same place: it swaps the suggested batch for one closer to the route. Each passed its own test. Together, they give a result that changes with the order. If expiry is checked first and the swap comes afterwards, the shipment goes out with a batch nobody checked.

The theorem on two changes explains it with no need for a new case. The route piece **writes** the batch; the expiry piece **reads** the batch. The condition fails, and order starts to matter. Three precautions follow:

1. For each point, a list of who lives there, with what each piece reads and writes. It fits on a card.
2. If order matters, it is written down and tested, and not inherited from a file name or an installation date.
3. A piece that checks comes **after** those that alter. If the product doesn't let you choose the order, combine the two into one.

There is also the sum of the times. Ten pieces of 200 milliseconds each at the same point add 2 seconds to every shipment. None of them is slow, and the screen has become slow. That is where the first pass's "about ten" comes from: a common-sense limit, to make you count.

## How to know whether the point really is published

"It's in the documentation" isn't always enough, because there is documentation of internal things. SAP keeps, in an open repository, the list of the interfaces it has released for extensions. The list also contains objects that aren't released, with the name of the replacement when there is one, and it feeds an automatic check of the customer's code [@saplista]. The same page warns that the project's content is offered as is, with no promise of support.

The existence of the list teaches the criterion for any supplier. A point is published when you can answer yes to three questions: does it appear on a **list** made for that purpose? Does the list say what happens when it **leaves**? Can you **check** your piece against it, by machine, before upgrading? When the answer is "a consultant assured us", treat it as internal and write that on the sheet.

## Line 4: alongside, and what changes hands

Amaro's map lives outside. It doesn't block the invoice when it goes down, doesn't delay the upgrade and can change every week. In exchange, it now needs everything the ERP gave for free: access control, backups, someone to answer in the small hours. And it shows the lorry with the delay of the last query.

The first pass's criterion still holds: if the feature has to **decide** in the middle of a save, outside is a poor place, because the save starts waiting for the network. If it only has to **know**, outside is good. The cases in between, such as telling another system when the shipment is saved, call for an event, and [aula:sapinterface] compares the means in one product.

## Line 5: "the same as the old one" is information about the change

Zuleica's request was the only one that required touching the core, and the only one nobody could link to a lost sale. Marcus Rothenberger and Mark Srite gathered qualitative data from adoption projects and from consultants to find out why some companies customised heavily, although the usual advice was the opposite. The abstract points to four causes: redoing a function the standard already had, resistance to change with low acceptance of the project, little weight given to the implementation team's recommendations, and that team's lack of opposition to requests [@rothenberger2009].

The second cause is usually read as a defect in the people who use the system. Read it as data. "I want the old screen" may mean that the new one takes twice as many clicks, that nobody trained the team or that the person used to be quick and no longer is. Zuleica was saying she couldn't find the fields. Hiding 14 of them solved it, and that was only possible because someone asked. [aula:resistencia] covers the whole subject.

The fourth cause is about who sits on the other side of the table. Not objecting is a design choice too.

# quebre
## The day a supplier locked the door

What would happen if a supplier decided that nobody could alter the core any more? There is no need to imagine it. Microsoft did this with the ERP now called Dynamics 365, and told the story on public pages.

The product allowed *overlayering*: the company put a layer of code on top of the original, and the code on top was the one that counted. In this lesson's terms, it was changing the core with official support. The supplier replaced this model with another, extensions only, in stages [@msroteiro]:

1. In November 2016, it closed the platform models, the deepest part.
2. Then came the seals. A *soft* seal produces a warning when compiling; a *hard* one produces an error.
3. In release 8.0, all the product's models were sealed. Only extensions compile.
4. Those with code in the old model were given support for three years, starting in November 2017, on the previous release. The code doesn't move on to newer releases until it has been redone.

The stated reason is the one in this lesson: layers mean redoing, recompiling and testing everything; they get in the way of even small fixes and discourage customers from upgrading [@msroteiro].

Three details are worth more than the timeline.

**The supplier admitted that doors were missing.** Some changes possible in the old model can't be made by extension. For those, the way is to open one request per attachment point, explaining the scenario, the missing point and the effect on the business. The request doesn't come out as an urgent fix, and the page warns that no status shows when it will be planned [@mspedidos]. Your company's time has come to depend on another company's queue.

**The locked door changed who holds power.** Before, a partner with good programmers could do anything. Afterwards, it does what the points allow, and the one who creates points is the supplier. The customer gained lighter upgrades and lost the last way out. Both sentences are true.

**The one telling the story is the one who locked it.** The pages carry the promise of a lower upgrade cost. They don't carry the measurement. We didn't find in this search an independent study comparing customers' costs before and after. Keep the case as proof that a whole ecosystem can be moved in a few years, and not as proof of how much was saved.

For Sabiá, the case becomes a contract question: *can our supplier close the door we use? With how much notice?*

## A billion dollars, and nobody knows how much was customisation

[aula:makebuy] tells how the United States Air Force bought a package to replace hundreds of logistics systems, promised in writing not to modify it and cancelled everything in 2012, after spending 1.1 billion dollars. What matters here is a smaller piece of the same Senate investigation: what it could, and couldn't, say about the alterations.

The relationship it describes is clear. When the contractor proposed the process that came with the package, staff asked for the package to be altered [@senado2014, p. 3]. The leadership changed so often that nobody sustained the decision to change the work, and that turnover contributed to a large number of expensive customisations [@senado2014, p. 27]. Notice the order of the explanation: **the lack of someone to decide** comes before the excess of code.

The number, however, doesn't exist. Even after several requests, the Air Force couldn't say how much the customisations had added to the programme's cost [@senado2014, p. 28].

::: limite A number you will see quoted wrongly
On the same page there are "over 150 modifications", worth about 527 million dollars. It is tempting to write "150 software alterations cost half a billion". Read the whole sentence: they are modifications to the **contract**, and they covered management, design and the programme's logistics finances, among other things [@senado2014, p. 28]. The word is the same, and the object is another.

The report is also a political document: it was written by a subcommittee that wanted to change how purchases are made, leaning heavily on the contractor's account of its customer. What it shows is a plausible association in **one** case, and not the share of the failure that belongs to the alterations.
:::

A modest recommendation remains, one that would have changed that report: count. A list with date, hours and reason for each alteration takes minutes per item. Without it, whoever investigates your company's next problem will also write "they were unable to say".

## Inside a company that is trying to stop

Gool and Seymour interviewed 11 people at an oil company operating in several African countries: people who asked for alterations, in-house consultants, managers and technical staff. They had access to 990 change notes made between 2012 and 2016 [@gool2018, p. 113]. The company had used the ERP for more than ten years and had decided to reduce alterations, with a change of version in view.

The study separates what increased and what decreased made-to-measure programming. Read both columns looking for your own organisation.

| Pushed upwards | Pulled downwards |
|---|---|
| Training that taught the screen, and not the end-to-end process | Experienced in-house consultants who knew the standard |
| Missing handovers between those leaving and those arriving | Approval by whoever answers for the process, before starting |
| A liking for made-to-measure work | Support from the top, with a target |
| Different laws in each country | Regular removal of what nobody uses |
| A sector that changes fast, and a standard slow to keep up | |

Two findings run against the usual advice. Involving the departments is a well-known remedy during implementation, because it helps people accept the standard. After it, in that company, involvement **increased** requests: it was the departments themselves that asked [@gool2018, p. 115]. And the resistance that remained didn't come from fear or lack of information. It came from experienced people who liked the system and felt it was theirs [@gool2018, p. 114 and 115].

These are 11 interviews, in one company, and the authors warn that hardly any of the people interviewed could tell a code alteration from other kinds of customisation [@gool2018, p. 113]. That is a limit of the study and, at the same time, a portrait of the problem that opens this lesson.

## Four Brazilian firms, and a missing filter

In 2004 Verônica Vieira studied the implementation of integrated systems in four small and medium-sized Brazilian firms. All four made some customisation [@vieira2004, p. 146]. The stories differ.

At firm B, the consultancy and the cost weighed in: since the place was changing anyway, they preferred to keep the system's model and adjust the business. At C, the supplier was small and attentive, and the owner saw the risk in that. To please the customer, the software company made quick alterations, without analysis. He feared ending up with a patched-up system and wanted a filter on the inside [@vieira2004, p. 146]. At D, they tried to repeat the old system, 15 years old, made for the business. It didn't work. Some of the parameter setting was lost and redone [@vieira2004, p. 147].

Case C teaches the most, because it turns the usual advice round. People complain a lot about suppliers who don't deliver. A supplier who delivers **everything** is a risk that hardly appears on the lists. The filter has to belong to the company, because the other side earns by saying yes.

These are four cases from more than twenty years ago, before the cloud. They help you recognise situations, and not say how often they happen.

## What does each route cost? The best number is an opinion

You have seen presentations with a chart in which the cost climbs from configuration to altered code. Where do those numbers come from?

Parhizkar looked and recorded that research on the cost of each route was lacking. She then did what was possible: she invited 100 specialists from a group on a professional network, received 28 usable replies and kept 20, after discarding those that contradicted themselves. Each person compared the routes two at a time, saying which was more expensive [@parhizkar2016, p. 156 to 161]. The result is a scale of **perceived** cost. The author says clearly that it needs to be validated on real alterations and with more people [@parhizkar2016, p. 164].

Taiwo Oseni and colleagues reviewed the research on what happens to an ERP after implementation and found even the names in disarray: maintenance, enhancement and upgrade change their meaning with whoever is writing [@oseni2017, p. 1]. Without common names, adding studies together is hard.

The practical consequence is liberating: **your own two-line number is worth more than other people's chart**. Hours spent on alterations in the last upgrade, divided by the number of alterations. Sabiá has it: 18 days, three alterations.

## When changing the core is the right choice

A lesson about not knocking down walls owes you the list of the times you do.

- **The demand comes from outside, strikes deep and there is no point.** It is the box in which the organisations in Sia and Soh's study customised most [@sia2007]. At the oil company, one country's law began to require the local currency and the exchange rate printed on the invoice [@gool2018, p. 117]. If the release that brings this doesn't arrive in time, the law doesn't wait.
- **The alteration dies before the next upgrade.** The warehouse that closes in three months, with the date in writing.
- **The product won't be upgraded again.** In a frozen system, waiting to be replaced, the cost per upgrade is zero. The danger is that "frozen" lasts eight years.
- **It is a correction of the supplier's own defect**, with the ticket number and the promise that the next release brings it.

Outside these, the question goes back to whoever asks: *what do you lose by waiting for the attachment point?*

## When the standard does harm

And there is the opposite mistake, which hardly appears in suppliers' material. An ERP's standard was designed from somewhere. At the oil company, what weighed was different laws by country, different languages and a way of doing business that the package hadn't foreseen [@gool2018, p. 116 and 117].

The people who tend to lose from standardisation are those far from the table where it was decided: the branch, the night shift, the person who handles the rare case. The "no customisation" rule looks clean in the report, and the work the system doesn't do migrates to spreadsheets, paper and memory. The core is intact. The exception goes on existing, unrecorded and untested, on somebody's back.

Ana Maria Ponce defended a thesis on this at the Federal University of São Carlos, with cases of production scheduling in firms from different sectors. According to the abstract, the system didn't cover the variation in real work, and people regulated the activity with other tools [@ponce2012]. Notice the verb. They weren't cheating: they were keeping production moving.

At Sabiá, this has a name and a shift. The scene is fictional, like the others. Ticiana checks the night dispatch. In the clean-up of the core, one of the three old alterations came out, the one that printed the seal number on the picking sheet. In the survey, the question had been sent by message, at 10 in the morning, with a deadline of 6 in the evening. Her shift starts at 10 at night. The silence became "nobody uses it".

Since then, Ticiana has copied some 40 seal numbers by hand every night. She told her supervisor, who said to wait for the next project. When Marina passes through dispatch for another reason and sees the notebook, her first reaction is to defend the process: people were asked, a deadline was given. The second is better.

- "How long does this take?"
- "Half an hour. More when it rains and the paper gets wet."
- "And if a number comes out wrong?"
- "Then the pharmacy phones, and it's the night shift's fault."

Half an hour a night, over 250 nights, is 125 hours a year. The alteration cost 6 days per upgrade, or 48 hours. The clean-up had made a loss, and the report counted it as a gain.

There are two reasonable answers. **Switching the alteration back on** returns the half hour tomorrow and reopens the door the company took a year to close. **Building an extension that prints the seal number** takes five days, and until then Ticiana goes on copying. Marina chooses the second and does something about the first week: the day team starts printing the seal numbers before leaving. The price of the choice is visible, and the person who pays it for five more nights isn't the one who chose. That is why she goes to dispatch at 10 at night to explain, instead of sending a message.

What gets corrected in the method is small: **asking people only counts for those who were awake to answer**. Before switching off, look at the usage log by shift. After switching off, go back in ten days and look for paper.

**One step up.** A director would receive two numbers, "three alterations removed" and "18 days saved", and both would be right. Ticiana's notebook appears on no dashboard because nobody asked for it to appear. Whoever runs the place can change that with a standing request in every clean-up: *bring me one person whose life got worse, and what we are going to do for them*. If the answer is "nobody", the question hasn't reached the night shift yet.

Before celebrating a request turned down, ask where the work went.

# agora
## An afternoon to find out what you have

Before deciding on the next one, count the old ones. The query below uses five invented rows, from a haulage firm next door to Sabiá. The usage column comes from the system log, when there is one, or from a question to each department.

```sql rodar
create table change(name text, place text, owner text,
  uses_12m int, leaves_on date, test boolean);
insert into change values
 ('discount by route',  'core',       null,    0,   null, false),
 ('invoice wording',    'core',       'Nair', 310, '2027-06-30', true),
 ('cold label',         'core',       null,    96,  null, false),
 ('maximum weight',     'attachment', 'Nair', 4200, null, true),
 ('route map',          'alongside',  'Ivo', 900, null, false);
select name, place, case
    when uses_12m = 0 then 'switch off and watch'
    when owner is null then 'find who answers for it'
    when place = 'core' and leaves_on is null then 'set a leaving date'
    when not test then 'write the test'
    else 'keep' end as next_step
from change
order by place = 'core' desc, uses_12m, name;
```

The order of the rules is the important decision. What nobody has used in 12 months gets out of the way first, because writing a test or looking for an owner for something dead is wasted work. "Switch off and watch" comes before deleting: some routines run once a year, at year end, and twelve months of log may have missed the date. What is in use with nobody answering for it comes next. Only then do you discuss leaving dates and tests.

Keep the list with three more columns: hours spent in the last upgrade, what each one **reads** and the reason it was born.

## The exception on one page, filled in

| Field | Sabiá's example |
|---|---|
| What we want to happen | One state's invoice must carry new wording from 1 March |
| Who demands it | State law. Checked by Lívia with the accountants |
| Standard, option, point, alongside | Searched on 10 January. There is no point in the invoice printing |
| What will be altered, and what the section reads | One line of the printing routine. It reads the state and the invoice date |
| Cost now and per upgrade | 2 days; up to 6 days if the routine arrives altered |
| Who pays for the next ones | Finance, with Lívia's written acceptance |
| When it leaves | In the September release, where the supplier promised the wording. Ticket open |
| How we know it works | Three test invoices: from the state, from another state, and from the state with an earlier date |
| What happens if the date passes | Back to the architecture meeting. It doesn't renew itself |

The row that makes the most difference is the sixth. It punishes nobody. It puts the person who receives the benefit at the same table as the bill.

## How to remove an alteration without a fright

1. **Find out what it reads and what it writes.** If nobody knows, read the code with the longest-serving person beside you.
2. **Ask by shift and by time of year**, and check against the usage log. Year end, harvest and public holidays count.
3. **Write three tests of what it does today**, including the odd behaviour. Someone may depend on it.
4. **Offer the new way before closing the old one**, and let both live together for a full cycle.
5. **Switch off without deleting**, with the means to switch back on in minutes.
6. **Go back to where the work is done** after a few days, and look for notebooks, spreadsheets and notes stuck to the screen.

## What to agree with the consultancy

Íris's proposal was the natural answer to the contract that existed. Change the contract, and the proposal changes. Four lines usually fit without a fight:

| Agreed | Why it helps | What it costs |
|---|---|---|
| Every proposal says which option and which point were looked for | The cheap route appears before the expensive one | Another half hour per proposal, which somebody pays for |
| Core alterations only with the signature of whoever maintains them | Whoever redoes the work is heard | Urgency becomes a conversation |
| Delivery includes what the piece reads, what it writes and the tests | The next person doesn't start from zero | A higher price per delivery |
| There is some payment for **avoiding** code | The recommendation stops fighting the revenue | It is hard to measure, and can be overdone |

The last row is the most interesting and the most fragile. Paying for code avoided invites people to invent code that would be avoided. A fixed monthly sum for advice, separate from programming hours, solves part of the problem with less arithmetic.

## Exercises

::: exercicio 1. Which route is this?
Classify each piece as configuring, extending or changing the core, and say what it leans on:

a) a new report, made in house, that reads through a published interface;
b) a new report, made in house, that reads three internal tables;
c) a change to the wording of a message, in a text screen the supplier provides;
d) a trigger created in the ERP's database, which fills in a field when the shipment is saved.
:::

::: solucao
a) Extending: it leans on something published. b) By this lesson's definition, changing the core: nothing was altered, but the piece depends on something that can change without warning. c) Configuring. d) Changing the core. The trigger isn't in the supplier's program and it changes what that program writes, through a place it hadn't foreseen. It is also the hardest to find, because it doesn't appear on the list of programs.
:::

::: exercicio 2. The point where the answer changes
An extension costs 8 days now and 2 of testing per upgrade. Altering the core costs 3 now and 10 when the upgrade touches the section. From what chance $p$ can the extension pay off? If $p = 40\%$, after how many upgrades does it move ahead?
:::

::: solucao
It needs $p \times 10 > 2$, that is, $p > 20\%$. With 40%, $n^* = (8-3)/(4-2) = 2.5$: by the third upgrade the extension has already cost less. Checking: after three, core $3 + 3 \times 4 = 15$, extension $8 + 3 \times 2 = 14$. If you answered "it always pays off", reread the first part of the theorem.
:::

::: exercicio 3. What does it read?
An old alteration gives a 2% discount when `total > 1000`. The new release's notes say: "the total field now includes delivery". The automatic merge reported no conflict. Is the alteration still right? Which three test orders would show the answer?
:::

::: solucao
The text of the alteration is intact, and its meaning has changed: orders of 950 with delivery at 80 start to earn a discount. By the theorem on two changes, the supplier writes to `total` and the alteration reads `total`. The tests: products of 950 with delivery at 80 (shouldn't earn it), 1,001 with zero delivery (should) and 1,000 with zero delivery (shouldn't). The second and third protect the boundary; only the first catches the new defect.
:::

::: exercicio 4. The supplier's sentence
The supplier writes: "The solution is 100% configurable and free of customisation". Rewrite it as four questions they can answer with yes, no, a number or a document.
:::

::: solucao
Examples: "Show us on which screen our expiry rule is set up; which of you will do it in the demonstration?"; "How many made-to-measure pieces exist at the customer you are going to give us as a reference?"; "Where is the list of extension points, and with how much notice can one be withdrawn?"; "In that customer's last two upgrades, how many days did testing take?". A good question can receive a bad answer. "Is it possible to customise?" can't.
:::

::: exercicio 5. Choose the answer to failure
For each piece, decide whether, when it fails, the routine should go on or stop, and who in the company makes that decision: (a) the calculation of loyalty points on a sale; (b) the check that the driver is licensed for dangerous goods; (c) sending the customer a notification message; (d) the credit limit check.
:::

::: solucao
(a) Go on and recalculate later; decided by whoever runs the loyalty scheme. (b) Stop; decided by whoever answers for transport safety, and there is law on the subject. (c) Go on; the message joins a queue. (d) Here there is a double answer: stopping protects the cash, going on protects the sale. One way out in use is to go on up to a certain value and stop above it. Finance decides, with sales consulted, and the choice is written down. If you answered that the technical team decides in any of the four, go back to the section on line 3.
:::

## Qualifying question: the branch that ended up different

::: exercicio 6. The meat packer and the eleven alterations
A fictional chain of meat packers has one ERP and eleven alterations in the core. The board wants a "clean core within twelve months". The data:

- Seven alterations serve only the Northern unit, which accounts for 12% of revenue. It weighs on boats, with no network for up to two days.
- Three are the same as something the current version already contains.
- One works out the production staff's bonus and was written by Hélio, who retires in five months.
- The last upgrade took 40 days: 22 on the Northern alterations, 9 on the bonus one, 3 on the three repeated ones, 6 on general testing.
- The supplier promises an offline module "next year".
- The Northern manager, Dalva, found out about the plan from a slide.

Write a recommendation of up to one page: the order of attack, what stays, what has to be verified first and how the conversation with Dalva begins.
:::

::: solucao
There is no single answer. A good recommendation usually has these features.

**Order.** The three repeated ones leave first, even though they yield only 3 days: they carry low risk and show that the plan is moving. The bonus comes next, although it is only one, because the date that rules is Hélio's, and not that of the twelve months. It takes 9 days per upgrade and affects people's pay. What he knows has to be written down and tested while he is there, with his credit recorded.

**The North isn't an exception of taste.** Weighing without a network is a condition of the place. The demand is imposed from outside and touches the depths of the system, and it is the box in which changing the package is most frequent. Removing the seven within twelve months, trusting in a promised module, transfers the risk to 12% of revenue and to whoever weighs on the boat. One defensible way out is to move the weighing into an application alongside, which stores and sends when there is a network. Another is to keep the seven, with an owner and a declared cost, until the module is seen working on a boat.

**What to verify.** Whether the North's seven really are seven, or one need, built in seven pieces. How much of the 22 days is redoing and how much is testing. Whether any other unit uses the bonus one.

**The target.** "From eleven to zero in twelve months" rewards removing what is quick and hiding what is hard. "Upgrades in 15 days, with zero stoppage in the North" measures what matters. Removing the three and the bonus one, the next upgrade would fall from 40 to about 28 days, if the rest repeats itself.

**Dalva.** Before the document, a visit or a call. The first question is how people work when the network goes down, and not what she thinks of the plan. And an acknowledgement: she should have known before the slide.

**Marking, from 0 to 10.** Two points for an order justified by date and risk; two for treating the North as a real need; two for sums consistent with the 40 days; two for a target that can't be met by hiding work; two for a first conversation with Dalva that could change the plan. Take off two for using the supplier's promise as a date.
:::

## A small piece of research that is missing

**Question.** In Brazilian companies using the same ERP, how many hours per upgrade does each alteration consume, and how much of that depends on whether the upgrade touched the section?

**Method.** Four to six companies in the same sector. For each alteration: age, lines, whether it was touched in the last upgrade, hours of adjustment and hours of testing, taken from the ticket log and checked in interviews. Compare the touched with the untouched, within the same company.

**Threats.** Those who record hours carefully may also look after their code better, and the sample would be optimistic. Testing hours tend to be split equally among alterations, and that erases the difference you want to measure. Those who volunteer may be those who have already cleaned the core.

**What you would deliver.** The value of $p$, which none of the works read for this lesson provides.

# lembrar
## What is firm and what is still a guess

**Proven, with the assumptions written down:** the point from which extending costs fewer days, and the condition under which two changes don't get in each other's way. These are sums, and they hold if the inputs hold.

**Observed in a few cases:** that companies customise to solve misfits that were perceived, that many customisations have no link to strategy, and that what is demanded from outside and strikes deep is what most often leads to changing the package. These are careful studies, with three, four or five organisations each.

**A supplier's word:** how much an intact core saves. The mechanism is convincing. The independent measurement didn't turn up in this search.

**This lesson's recommendation:** the order of the four questions, the limit of about ten extensions, the exception with a date. They came from putting the pieces together, and should be replaced if your own recorded experience says otherwise.

How far we read: of the 28 works in this lesson, nine were read only as abstracts, among them almost all the classics on customisation, which are behind a paywall. From those, we use what the abstract says.

## A debate that remains open

::: debate Always standardise, or customise with a criterion?
**On one side**, the advice most often repeated since the 1990s: adapt the company to the package. In its favour are the upgrades, the Air Force's experience and the interest, legitimate and declared, of whoever maintains a product for thousands of customers.

**On the other**, the research that looked inside. Light found real benefit in alterations [@light2001]. Sia and Soh show that a certain type of demand usually ends in customisation [@sia2007]. Ross and colleagues, halfway between, defend the standard and recognise what it rips out [@ross2006, p. 27].

The two sides are talking about different things. The first thinks of the whole: a thousand reasonable exceptions make a system nobody upgrades. The second thinks of each one: this one, here, was necessary. This lesson's way out is to decide one at a time, with the bill for the whole in view. Those who look only at one approve them all. Those who look only at the whole turn down the one that would have saved the operation.
:::

## What nobody knows yet

::: aberto What fraction of alterations each upgrade touches
It is the $p$ in our sum. It decides the answer in days, and we didn't find it published. A supplier could work it out from its own data. The research proposed in the previous part tries from the outside.
:::

::: aberto Finding a change of meaning by machine
The Pernambuco team's tool found 9 of 28 conflicts, and the authors point to the limitations of the tools that generate tests [@dasilva2023, p. 2 and 38]. An ERP adds a difficulty: the rule depends on data and configuration, and not only on code. What would change this lesson is a tool that, reading your alteration, could say with little error what it reads and whether the new release has touched it.
:::

::: aberto Who gained when the door was locked
Microsoft's change of model is almost a natural experiment: the same product family, before and after. Comparing upgrade hours, partners' prices and the number of spreadsheets around the system would show whether the cost fell or moved elsewhere. The threat to validity is large, because the same period brought the move to the cloud.
:::

## When to revise what you learned here

Change your mind about extending if your list shows that the pieces at attachment points break as often as the alterations. It happens with suppliers who change points without warning.

Change your mind about the product if the legitimate exceptions keep growing. Twenty well-written exceptions, with owner and date, form a sentence: this package was made for another company. Then the conversation is the one in [aula:escolhererp].

## Take with you

- Approve the move, and not the word "customise".
- The price comes from what the piece **reads**, and not from where it lives.
- Whoever gains from the alteration signs the line for the next upgrades.
- The answer to failure belongs to whoever answers for the harm.
- Every exception is born with a date to die, and someone checks the date.
