# ideia
## It works, it is allowed and it is blocked are three different answers
The first pass separated "does it work?" from "may we?". A third question is missing, one that turns up uninvited at meetings and blurs the other two: **does anything stop us?** A route can work, not be allowed and still be open. That was Biel's copy for months. Another can be allowed and fail every night.

| Route in the case | Does it work? | Is it allowed, for this use? | Does anything stop it today? |
|---|---|---|---|
| ODP over RFC | yes, for three years | no | only once the suspension ends |
| In-house function, reading everything | yes, in six days | no, for data leaving in bulk | nothing |
| OData with changes only | yes | the written answer is missing | nothing |
| Replication flow | yes, in four weeks | yes, with the right licence | nothing |

The second row is the dangerous one. **Nothing stops it, so it looks allowed.** Whoever chooses a route by the last column finds out about the rule on the day it becomes a lock.

::: definicao Sustainable route, in this lesson
An extraction route is **sustainable** for a use when five things are written down: what the data leaves for; which rule allows it, with version and date; which changes it captures, deletions included; who notices if it fails in silence; and what happens to the work on the day it ends.
:::

The definition is ours. The last item usually brings silence to a meeting, and it is the reason Biel's co-operative had 30 days rather than a plan.

## Three ways of knowing what changed, since 1996
Copying everything every night is the natural start. The next step, carrying only what changed, has a difficulty: someone has to know what changed. Wilburt Labio and Hector Garcia-Molina, at Stanford, listed three ways out in 1996. Alter the source program so that it tells you. Read the system's log of operations. Or compare today's snapshot with yesterday's [@labio1996, p. 63].

They defended the third without enthusiasm. The first two are usually preferable, but touching the old program is risky, and reading the log needs an access that whoever runs the database is reluctant to give [@labio1996, p. 63]. Thirty years later, the scene repeats itself under other names:

| Way out in 1996 | What shows up today in SAP | Who has to agree |
|---|---|---|
| the source tells you | an event, or an extractor that records changes | the SAP team |
| read the log | capture by trigger or from the database log | SAP, database and contract |
| compare snapshots | a full load, compared outside | whoever pays for the volume |

The last column is ours. The problem was never only technical: **each way out asks a different person for permission.**

ODP, in the case, belongs to the first family. On the SAP side, the data providers write full loads and changes to a queue, the ODQ, short for *operational delta queue*, and the consumer reads from there [@mscdc]. The new rule does not touch the queue. It touches *who reads it from outside, and through which door*.

## The door is also a place of power
An API looks like a piece of engineering. For the owner of the platform, it is also the point where you decide who comes in. Ahmad Ghazawneh and Ola Henfridsson call this a **boundary resource**, and see two drives in its design: giving means to those who build from outside, and protecting the control of those inside [@ghazawneh2012].

Ben Eaton and colleagues followed 30 of these resources on the iPhone, through more than 4,600 texts published between 2007 and 2011. The conclusion goes against the image of an owner who rules alone. The rules were adjusted in a chain: the company closed something, someone complained or got round it, the press told the story, the company gave way in part and closed in another manner [@eaton2015].

The bridge to SAP is ours, and the parallel has limits: a phone app is not the system that issues a company's invoices. It helps in two ways. It teaches you to expect the rule **to change again**, for more or for less. And it is a reminder that customers, competitors, user groups and authorities are part of how it changes.

## What stays in the neighbouring lessons
Choosing the interface for an everyday integration is the subject of [aula:sapinterface]. Following pages and notices under a ceiling of calls belongs to [aula:sapodata]. Where the order and the posting live, to [aula:sapdados]. What it costs when an outside system creates documents, to [aula:licencaindireta]. The kinds of dependence on a supplier, to [aula:lockin]. Here there is a single question: **how to take a lot of data out, for a long time, without losing the permission or the changes.**

# imagine
The public archive gets the essential point right: the copying desk exists because quantity changes the effect on other people. Ten people reading one sheet each get in nobody's way. One person taking everything, sheet by sheet, stops the whole room.

The image misleads on one important point. In the archive, the collection belongs to the public, and the rule protects everyone. In SAP, the data belongs to the co-operative, and the rule is written by the supplier of the building, who also rents out photocopiers. They may have good reasons of security and gain from the rental, both at the same time. One does not disprove the other.

And it hides time. The archive's collection stands still. The co-operative's changes while the copier runs. Carrying the boxes is the visible part of the job; knowing which sheet was *withdrawn* yesterday is the part that fails.

# preveja
## "If the connector offers it, it must be allowed"
Whoever buys an extraction tool assumes that somebody has already checked the permission. It is a reasonable guess, and it fails in both directions.

SAP told a user group, in June 2026, that it **does not assess** whether other companies' products comply with the policy. The checking stays with the customer, together with the supplier of the tool [@asug2026]. On the other side, one manufacturer reports that its ODP connector shows as "not permitted" in SAP's self-assessment and that its OData one shows as "permitted", meaning that it goes on working after the fix [@matillion2026].

Stop at that second word. "Permitted", there, means that the lock does not reach it. The policy also forbids systematic or large-scale extraction outside the routes it names, whichever door is used [@sappolitica, section 2.2.2]. The connector may get past the lock while the use runs into the policy. The tool has no way of knowing your use.

There is also an open divergence among those who spread the news. A portal for SAP customers writes that extracting tables and views over RFC, outside ODP, remains usable and compliant [@sapinsider2026]. SAP's presentation says that custom functions are allowed and that no access, theirs included, may serve as a shortcut for data leaving in bulk [@sapapresenta, p. 9]. The two sentences fit together for a small use. In the case of 40 million lines a night, only one of them decides, and it is SAP's.

## "The rule changed out of nowhere"
That is how Biel feels. The timeline, put together from public documents, tells another story:

| Date | What happened | Who tells it |
|---|---|---|
| 2022 | note 3255746 says that use by third parties is unsupported and that the interface is for internal use | [@matillion2026] |
| February 2024 | the note now says that customers and third parties **may not** use it | [@matillion2026] |
| July 2024 | the note points to SAP Datasphere for taking data to third parties | [@matillion2026] |
| 27 April 2026 | the API policy comes out | [@sapapresenta, p. 7] |
| 9 June 2026 | the fix that blocks the calls comes out | [@asug2026] |
| 31 December 2026 | the temporary suspension ends | [@sapapresenta, p. 10] |

**There were four years between the first warning and the lock.** That does not make the rule a good one. It shows in which drawer the warning fell: in a technical note, behind a login, read by whoever looks after the server. The people who used the copy never knew. The lesson for architecture is small and cheap: every dependence on a supplier needs someone who reads the notes on *that* dependence twice a year, with that person's name written down.

The table has a weakness, and we should say so. The first three rows come from a maker of connectors, which has an interest in the matter. SAP's notes need a login, and we did not read them.

## Two dates for the same end
Search for "how long is the suspension valid" and you find a help page, from a maker of connectors, with the title "until the end of 2026". In the middle of its text, it says that the option is valid until 31 December **2027** [@theobald2026]. One of the two is wrong, on the same page.

Whoever needs one more year believes the second. That is why the method comes before the answer:

1. **Go to the source closest to the decision.** SAP's presentation says 31 December 2026. A user association that heard SAP repeats the date. The manufacturer quoted earlier attributes the same date to an SAP document of questions and answers.
2. **Ask whether the sources are independent.** Three pages that copied the same one count as one. Here, they all go back to SAP, which is enough for a rule that is *SAP's own*.
3. **Choose by the cost of being wrong.** If you act in 2026 and the deadline was 2027, you lost some slack. If you wait for 2027 and the deadline was 2026, the copy stops at the turn of the year.
4. **Confirm in the document that rules.** It is note 3731818, behind a login. Ask someone with access for a dated screenshot.

We read all this on 30 December 2026, the eve of the deadline. We looked for news of an extension and found none. Not finding one does not prove that none exists.

# rodar
## What 40 million lines weigh
"How much data leaves?" is the first question from whoever charges and from whoever authorises. The team used to answer "the orders table". Do the sum in bytes, with an assumption of 400 bytes per line, which you replace with your own measure:

| Way of copying | Per month | Calls per day, with 500 lines per page |
|---|---|---|
| everything, every night | 480 GB | 80,000 |
| changes only | 0.72 GB | 120 |
| initial load, once | 16 GB in the first month | 32,000 in total |

The column of bytes turns into money. In the SAP Datasphere documentation, taking data to a destination that is not SAP's needs blocks of an option called *premium outbound integration*, one block for each 20 GB. The official example has 300 GB in the initial load and 60 GB of changes a month: 18 blocks in the first month and 3 in each of the following ones [@sappremium]. With Aroeira's numbers, the copy of changes only fits in **1 block**. The full copy every night would ask for 24, every month.

The same page warns that the flow does not stop when the contracted amount runs out: it carries on, and carries on consuming [@sappremium]. For operations, that is good news. For whoever pays, it calls for an alert at 80% of the volume.

## What waiting for an answer is worth
The first pass left the choice open: start the flow now or wait until 10 December for the answer on OData. Many people decide by temperament. You can do better with a small sum.

Suppose each week of work costs £5,000. Starting now costs, in the first year, £20,000 of work and £132,000 of licence: £152,000. Waiting costs £15,000, if a yes comes by the 10th. If it does not, the team starts the flow on the 10th, it is ready on 7 January, and analytics spends 7 days without new data.

What chance of a yes already justifies waiting?

```python rodar
def threshold(month_loss, delay=7, flow=152, odata=15):
    loss = month_loss * delay / 30
    return loss / (flow - odata + loss)


print("loss per month   smallest chance of a yes")
for loss in [25, 100, 400, 1200]:
    print(f"{loss * 1000:9,}         {threshold(loss):4.0%}")
```

With the loss in the case, £25,000 a month, **a chance of 4% would be enough**. Waiting nine days costs almost nothing, because plan B still stands and slips by only one week. The hurry to start on the 1st is expensive and looks prudent.

Now go down the table. When a month without data costs £1.2 million, the chance has to exceed 67%. The right decision changes with a number the technical team rarely knows. The people who know what a blind month costs are in purchasing.

The sum has three assumptions you should attack. The loss grows evenly each day, and one large purchase on 3 January knocks that down. The flow can be contracted on 10 December with the same ease as on the 1st. And nobody will be dismissed if the copy stops for a week. The third explains a good part of real choices: **whoever answers for the stoppage is not whoever pays for the licence.** If the two bills land on different desks, the team will buy safety with the other desk's money.

## The weighted average chose the forbidden route
The map in the first pass gives scores to each route. The next temptation is to add them up. Include deadline and price, set weights, and the spreadsheet decides without a quarrel. The program does that with scores from 0 to 3 given by this lesson, in the order permission, changes, volume, deadline and price.

```python rodar
routes = {
    "ODP over RFC": (0, 3, 3, 3, 3),
    "OData": (1, 2, 1, 2, 3),
    "no copy": (3, 3, 3, 0, 0),
    "replication": (2, 3, 3, 2, 1),
    "in-house function": (0, 1, 2, 3, 3),
}


def average(scores, permission_weight):
    weights = (permission_weight, 1, 1, 1, 1)
    total = sum(n * p for n, p in zip(scores, weights))
    return total / sum(weights)


for weight in (1, 2, 4):
    order = sorted(routes, key=lambda r: -average(routes[r], weight))
    scores = [f"{r} {average(routes[r], weight):.1f}" for r in order[:3]]
    print(f"weight {weight}:", " | ".join(scores))

alive = [r for r in routes if routes[r][0] > 0]
print(
    "with a veto:",
    max(alive, key=lambda r: average(routes[r], 1)),
)
```

With equal weights, **the route that is not allowed wins**. ODP over RFC is excellent at everything that does not matter without permission. Doubling the weight solves it by luck, and with a weight of 4 the winner is already another one. Whoever chooses the weight chooses the route, and the spreadsheet hides that choice behind a decimal place.

The fault lies in treating permission as a merit. No low price pays for a forbidden use. Permission is a **knock-out**: first the routes with a zero leave, and only then do you compare the rest. Notice that "ask", OData's score of 1, does not knock it out. A doubt calls for an answer, and not for the bin. The full method is in [aula:escolhererp].

## What the route costs besides the licence
The supplier's proposal brings one number. The three-year sum has more lines, and they are the ones that change the comparison. The values are invented, in thousands of pounds:

| Item, over 3 years | Replication flow | OData, built in-house |
|---|---|---|
| licence | 396 | 0 |
| build | 20 | 15 |
| operate: 2 h a week against 8 h | 31 | 125 |
| weekly check | 16 | 16 |
| rework when the source changes, twice a year | 12 | 60 |
| **total** | **475** | **216** |

An hour is worth £100, and the year has 52 weeks. OData is still cheaper, but the advantage falls from 396 to 259. And 185 of its 216 are in hours of people who already have other work. If Biel's team has two people and one leaves, the cheap route comes to depend on a single person.

Put this table next to the proposal. Ask the team to disagree with the hours, and not with the total. The hours are where the information lives that the supplier does not have.

## Reading everything hides things too
There is a common consolation: "it is expensive, but at least by reading everything we lose nothing". You do lose something. The program compares two ways of telling the story of the same week, the queue of changes and the difference between Monday's snapshot and Wednesday's.

```python rodar
monday = {"10": 5, "20": 2, "30": 4}
queue = [
    ("20", 3),
    ("20", 2),
    ("30", None),
    ("40", 7),
    ("40", None),
    ("10", 6),
]

wednesday = dict(monday)
for row, jars in queue:
    if jars is None:
        wednesday.pop(row)
    else:
        wednesday[row] = jars

difference = {
    row: (monday.get(row), wednesday.get(row))
    for row in sorted(monday.keys() | wednesday.keys())
    if monday.get(row) != wednesday.get(row)
}
print("changes in the queue:     ", len(queue))
print("difference of the photos:", difference)
```

Six changes become two. Line 20 went to 3 and came back to 2: it vanishes. Line 40 was born and died between the snapshots: it never existed. Labio and Garcia-Molina already noted that no single list of changes explains the difference between two snapshots [@labio1996, p. 64].

For adding up stock, it makes no difference. For knowing *how many orders are cancelled on the same day*, the copy by snapshots answers zero, with confidence. Ask the people who use it: do you need the balance or the movement?

The snapshot has a virtue the queue lacks. It shows deletions without depending on anyone to record them: what is gone is gone. That is why the two complete each other. The queue carries day-to-day work, and a rare snapshot, of part of the table, checks the queue.

## Even with permission, extracting from an ERP is the expensive work
Those who study processes from ERP data have faced this for two decades. Alessandro Berti and colleagues, in Aachen, write that taking the data out is the first step in these projects and the most expensive one, because a single process spreads over many linked tables. Their open-source tool was shown on a teaching instance of SAP, and the test in companies was left for later [@berti2021, p. 1, 8 and 11].

A group from SAP itself gives an example of what is lost in the choice of table. Some keep only the current state and overwrite it. The time at which an order was rejected or changed price stays only in the change history [@hadian2026, p. 1]. Copying the orders table, whole and with permission, does not bring that answer.

In Brazil, Ederson Schwaickardt went down this path with Protheus, by TOTVS, in a dissertation on purchasing at PUC Goiás. He found activities outside the reference model and cases that did not follow the rule [@schwaickardt2019]. The supplier changes, and the question "in which table is this kept, and since when?" is the same.

The consequence for choosing a route: compare also **what each one delivers ready to use**. A view published for extraction already brings tables joined and names that somebody maintains. The raw table brings everything and leaves the meaning to you.

# linhas
## Line 1
**What closes is a door, and not ODP.** After the fix, the outside call over RFC is refused as coming from an unknown caller [@theobald2026]. SAP's own flows go on using ODP extractors as a source [@saplearnfluxo]. And reading ODP over OData was described by SAP, in June 2026, as a valid alternative, with no plan *at that time* to restrict it [@asug2026].

SAP offers a self-assessment tool, note 3439624, which looks for who uses the route. The presentation carries a caveat in small print: the report gives no conclusive proof that the use does *not* exist [@sapapresenta, p. 10]. A program that runs once a quarter may not appear. Put three lists together: the tool's, the one of technical users with access, and the one of reports that stopped updating in a rehearsal of the block, in a test environment.

**How a change gets into the queue.** Whoever sees only the copy imagines that SAP "sends what changed". Behind a view published for extraction there are two different mechanisms, and SAP's study material describes both [@saplearncds].

*By timestamp.* The view has a change field, and each run takes whatever has passed the point of the previous run. As there is a delay between taking the time and saving, there is a safety interval, of 30 minutes if nobody chooses another. The official example is direct: if you declare 10 seconds and saving takes 60, the record is lost. The lesson [aula:sapodata] shows this hole with a program.

In this mechanism, deletion has to be switched on separately. The system starts keeping all the keys it has already delivered and compares them with those that still exist. It is the snapshot comparison of 1996, for keys only. SAP limits the feature to fewer than 1 million records. **With 40 million order lines, it is out.**

*By trigger.* The database records the key of each line created, changed or deleted. Later, a scheduled job looks up in the view the full line for that key and puts it in the queue. In the case of a deletion, there is no line left to look up, and a record goes on with the key and a flag.

Three consequences come out of this second description. The last is our inference:

1. The deletion record comes thin by construction, and not by carelessness. Hence the story of the filter.
2. All the keys of the tables underneath have to appear in the view. Someone who "tidies" the view by removing a technical column breaks the capture.
3. As the line is looked up *afterwards*, two quick changes may arrive as one. If you need every step, test it: change the same line three times in ten seconds and count what arrives.

Ask the SAP team, for each view: **which of the two mechanisms does it use?** The answer decides whether deletions arrive, how much delay is normal and which column nobody may remove.

## Line 2
**The permission has a favourable sign, and the sign is not a contract.** For part of the cases, SAP's sentence about ODP over OData settles the doubt about the door. The volume and the use remain. The policy lists synchronising data among the documented uses of a published API [@sappolitica, section 1.1] and forbids systematic extraction outside the routes it names [@sappolitica, section 2.2.2]. Is a daily copy of 60,000 lines synchronisation or systematic extraction? The text gives no number.

The best question uses the policy's own words: "is this use *Documented Use* of such-and-such a service? If not, which named route covers it?".

## Line 3
**"No copy" means no copy of yours.** In SAP Business Data Cloud, the data products are written to an object store of SAP's own and, from there, shared through Delta Sharing [@sapbdc]. There is already a copy, outside the transactional system. The one that goes away is yours.

The protocol, which is open, shows the rest. Whoever queries receives temporary addresses of the files and downloads them, or receives a temporary credential to read the folder [@deltasharing]. **The data travels with every query.**

```svg alt="At the top, SAP sends data once a day to a copy owned by the company. At the bottom, SAP writes a copy in files, and each of the company's queries reads from there and keeps nothing" legenda="Count the copies in each half. At the bottom there is still one, which is SAP's, and the yellow arrows repeat with every query."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">With a replication flow</text><rect x="16" y="40" width="104" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="71" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SAP</text><rect x="276" y="40" width="108" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="330" y="62" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">your copy</text><text x="330" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">stays yours</text><path d="M122 66H266" stroke="#a9b7c6" stroke-width="2.5"/><path d="M274 66l-10 -6v12z" fill="#a9b7c6"/><text x="198" y="56" font-size="15" text-anchor="middle" fill="#e6edf3">once a day</text><path d="M16 114H384" stroke="#33414f" stroke-width="2"/><text x="20" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">With sharing</text><rect x="16" y="154" width="104" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="185" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">SAP</text><rect x="150" y="154" width="104" height="52" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="202" y="176" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">SAP's copy</text><text x="202" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">in files</text><rect x="296" y="154" width="88" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="340" y="176" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">query</text><text x="340" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">none kept</text><path d="M122 180H141" stroke="#a9b7c6" stroke-width="2.5"/><path d="M149 180l-10 -6v12z" fill="#a9b7c6"/><path d="M256 166H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 166l-9 -5v10z" fill="#facc15"/><path d="M256 180H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 180l-9 -5v10z" fill="#facc15"/><path d="M256 194H285" stroke="#facc15" stroke-width="2.5"/><path d="M293 194l-9 -5v10z" fill="#facc15"/><text x="200" y="234" font-size="15" text-anchor="middle" fill="#facc15">The data travels with every query.</text></svg>
```

That changes three sums. Traffic: a query that scans the whole table, twenty times a day, moves more bytes than one copy a night. History: with no copy, you see the version the owner keeps, and March's report may not be repeatable in June. And dependence: if access is suspended, nothing is left on your side, not even yesterday's data. In return, nobody has to repair a copy at 3 in the morning, and the owner still decides who reads. For many companies, the exchange is worth it.

## Line 4
**The replication flow has a right way to be operated.** Four points in the documentation deserve a place in the plan:

- By default, it looks for changes every 60 minutes, and the longest interval is 24 hours [@sapfluxo].
- Before the source system stops, the flow has to be paused or stopped [@sapfluxo]. Someone on the SAP team has to tell whoever operates the flow, every time.
- While paused, it stops copying, and the source goes on recording the changes, which are carried on its return [@saplearnfluxo]. Recording takes up space in SAP. Agree how long a pause is acceptable.
- If the source has no key, you have to name columns that form one. The wrong columns produce inconsistent data [@sapecc].

The last item looks like a detail. It is the decision that says what counts as "the same line", and the people who know the answer are in the orders department, and not in data.

**The initial load is the day of greatest risk for everyone else.** It is 40 million lines read from a system that is busy selling. SAP's material says that the load can be divided into simultaneous parts, up to 16 parallel jobs [@saplearnfluxo]. More in parallel finishes sooner and weighs more. The people who choose the number are not in the data team. They are the ones who answer the telephone when the shop goes slow.

Aroeira's plan fits in four lines: load on a Saturday night, away from any closing; start with 2 jobs and double every half hour, if the shop's response time does not rise; Otávio with the authority to pause without asking permission; and the first check on Sunday, before anyone uses the copy.

## Line 5
**What the policy allows in custom code.** The text mentions, as an example of authorised use, custom ABAP interfaces in private cloud and in your own installation [@sappolitica, section 1.2]. In the same policy, custom code appears on the list of things that may not serve to get round the controls [@sappolitica, section 3]. The key is in the verb. Writing is allowed. *Getting round* is not.

The test we use: describe the function without saying how it was made. "It hands over every order line, every night, to another supplier's system." If the sentence, on its own, already describes large-scale extraction, the name of the function changes nothing.

## Line 6
**A supplier's deadline has three days, and not one.** The day the lock takes effect. The day your replacement has to be *checked*, and not only switched on. And the last day on which you can still choose something else. At Aroeira, with 4 weeks of building and 2 to spare for checking, the third day was 19 November. The meeting was on 1 December. Write all three on the calendar as soon as you learn the first.

## And if the reader is a program that decides on its own?
The same section that deals with bulk extraction deals with something else: the use of APIs by artificial intelligence systems that plan and make calls by themselves. That too is accepted only through the routes named [@sappolitica, section 2.2.2]. The justification given is traffic: bots that read in bursts and press on interfaces that were not made for it [@sapapresenta, p. 4].

This reaches the copy by an unexpected path. Someone connects an assistant to SAP "only to answer questions". It answers well, gains users and, in order to answer better, starts reading the orders table. Nobody decided to do an extraction, and there is one. The copy this lesson helps to build is the alternative: the assistant asks the data lake, which can take it, and not the system that issues the invoices.

## Four expressions in the policy that you will have to interpret
A short rule leaves doubts, and that is not a fault only SAP has. The danger is each team settling the doubt in silence, in its own favour.

| Expression in the text | What is not said | What to ask |
|---|---|---|
| *systematic and/or large-scale* | from how many lines, how often | "does 60,000 lines a day, once a day, count?" |
| *SAP-endorsed architectures* | where the list is and when it changes | "which document lists the routes, in which version?" |
| *service-specific pathways* | whether a published OData service is already one | "is this service, for this volume, one of them?" |
| *reasonable enforcement* | prior warning, time limit, who is told | "before suspending, whom do you contact?" |

The expressions come from sections 2.2.2 and 3 [@sappolitica]. The last row is worth more than it seems. The presentation speaks of putting dialogue first, before restricting [@sapapresenta, p. 7 and 26]. Find out *which address* in your company receives that contact. In many, it belongs to someone who has already left.

# quebre
## Empty is not equal to warehouse, and it is not different from it either
The first pass showed deletions that vanished in the filter. The mechanism fits in one query. The queue brings four changes, and the deletion of line 20 has only the key.

```sql rodar
create table queue (line text, operation text, plant text, jars integer);
insert into queue values
  ('10', 'change', 'warehouse', 6),
  ('20', 'delete', null,        null),
  ('30', 'change', 'shop',      4),
  ('40', 'create', 'warehouse', 7);
select line, operation, plant = 'warehouse' as passes
from queue order by line;
```

The result for line 20 is not false: it is **empty**. In SQL, comparing with a missing value gives neither true nor false, and the filter lets through only what is true. Changing the filter to "plant different from shop" does not help, for the same reason.

Now look at line 30. It was in the warehouse and was transferred to the shop. The filter refuses it, and rightly so: it no longer belongs to the warehouse. And the copy is left with the old version, *still in the warehouse*, for good. **No deletion took place, and the copy went wrong in the same way.** SAP's material warns about deletions [@saplearnfluxo]. The case of the transfer is our inference, from the logic of the filter. Test it in your own tool before you trust it, or distrust it.

The OData standard, when the service offers changes with a filter, settles both cases in writing: an item that no longer meets the criterion has to come as removed [@odata401, section 11.3.1]. It is a good question for any route: *what do you send me when a line leaves my selection?*

The acceptance test then gains four lines, and not three: one created, one changed, one deleted and **one that moves to another group**.

## The count matches and three lines are wrong
Aroeira started comparing counts every Friday. It is much better than nothing and has a blind spot: one line too many and one too few cancel out.

The program sets up that case. At the source, one line was deleted, another was born and a third changed value. The counts are equal. Instead of comparing 4,000 lines, it adds up a fingerprint of each line, compares the totals and, where they differ, cuts the range in half and asks again.

```python rodar
from hashlib import sha256


def fingerprint(rows):
    total = 0
    for key, value in rows.items():
        text = f"{key}|{value}".encode()
        total += int.from_bytes(sha256(text).digest()[:8])
    return len(rows), total % 2**64


def span(rows, a, b):
    return {k: v for k, v in rows.items() if a <= k < b}


def search(source, copied, a, b):
    global questions
    questions += 1
    if fingerprint(span(source, a, b)) == fingerprint(span(copied, a, b)):
        return []
    if b - a == 1:
        return [a]
    middle = (a + b) // 2
    return [
        *search(source, copied, a, middle),
        *search(source, copied, middle, b),
    ]


def table():
    return {k: 1 + k % 9 for k in range(4000)}


copied = table()
source = dict(copied)
del source[1234]
source[4000] = 3
source[2500] += 1

questions = 0
print("rows:", len(source), len(copied))
print("different:", search(source, copied, 0, 4096))
print("questions:", questions)
```

Three differences found with 67 questions. Each question is a small query, made *inside* each side, and only the total travels. That matters twice in this lesson: it puts less load on SAP, and **the check does not become another bulk extraction**.

Two cautions. The sum of fingerprints may coincide by chance; with 64 bits, the chance is negligible for honest error, and it is no protection against fraud. And both sides have to write the line in the same way: a weight of `4.0` on one side and `4` on the other reports a difference where there is none. The theory of this check, with what each design lets through, is in [aula:reconciliar].

```svg alt="Tree: the range from 0 to 4095 differs and splits in two; one part is equal and the others lead to rows 1234, 2500 and 4000" legenda="Go down only along the dashed borders. The green range is equal, and nobody needs to look inside it. The middle levels are left out."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Where the sum differs, cut in half</text><rect x="120" y="42" width="160" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200.0" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">0 to 4,095</text><path d="M170 78L104 100M230 78L296 100" stroke="#4b5b6e" stroke-width="2.5"/><rect x="26" y="102" width="156" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="104.0" y="125" font-size="15" text-anchor="middle" fill="#e6edf3">0 to 2,047</text><rect x="218" y="102" width="156" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="296.0" y="125" font-size="15" text-anchor="middle" fill="#e6edf3">2,048 to 4,095</text><path d="M80 138L56 160M130 138L150 160M270 138L250 160M320 138L342 160" stroke="#4b5b6e" stroke-width="2.5"/><rect x="10" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="54.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">equal</text><rect x="106" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="150.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">1,234</text><rect x="206" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="250.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">2,500</text><rect x="302" y="162" width="88" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="346.0" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">4,000</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15">67 small questions</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#facc15">instead of moving 4,000 rows</text></svg>
```

## Gone from the table: was it deleted or archived?
An order from five years ago may leave the table for two reasons. Someone deleted it, or the company moved the old ones somewhere else, so that the system would not grow without end. SAP warns that, to the extraction, archiving may look like a deletion, and points out that you usually do not want that in an analytics store [@saplearncds].

If the copy treats everything as a deletion, on the night of the archiving analytics loses five years of history. If it ignores deletions, Tuesday's duplicate order stays for good. In capture by timestamp, there is an option for this: ignore deletions of records older than a number of days [@saplearncds]. It is a trade. An old order that was *really* deleted, by court order or at a person's request, will be ignored too.

So the technical rule needs a rule for people. Every deletion that has to take effect in the copy, whatever the age of the record, is notified in writing to whoever looks after it. There are few in a year. The reason belongs to the business, and the technical operation does not carry it. That separation is the author's practice.

## The rule is in dispute, and each side tells part of it
The policy is not a fact of nature. Companies and authorities are arguing about whether it is fair, and whoever designs a copy to last five years needs to know that.

Celonis, which sells process analysis and competes with an SAP product, has been suing SAP in California since March 2025. It alleges that the company uses its system to make it hard for customers to share their own data with third parties [@cio2026]. SAP denies it. The judge dismissed some of the claims and let others go ahead. In December 2026, the trial was expected in September 2027, with the timetable still under review [@sapinsidercaso].

In Germany, the competition authority closed a preliminary investigation on 30 July 2026 without opening proceedings. It said that there are enough extraction options today, that those permitted before are still available and that it will go on watching the market [@cio2026]. SAP read the decision as confirmation that its policy does not restrict extraction [@sapnota]. Celonis replied that the decision rests on a premise SAP has not been willing to confirm: that extraction for programs like its own will remain possible under the new policy [@cio2026].

| Who speaks | What they state | What they gain from it |
|---|---|---|
| SAP | it protects the system; it closes no doors | it sells the routes it names |
| Celonis | the data is the customer's, and access is being closed | it depends on that access to sell |
| makers of connectors | there are permitted routes besides SAP's | they sell those routes |
| German authority | there are enough options today | it sells nothing; and it judged only competition |

**Having an interest is not lying.** It tells you which question to ask each one. And the authority answered whether there was a sign of market abuse. It did not answer whether *your* route is cheap, stable or permitted by your contract.

For the design, the dispute asks one thing: do not stake five years on the outcome. If the rules loosen, excellent. If they tighten, the copy needs a way out.

## What the law guarantees, and what it does not say
The policy states that it does not reduce what the law requires about exporting, porting and changing supplier [@sappolitica, section 4]. In the European Union, the Data Act obliges contracts for data processing services to provide for a change of provider or a return in-house: a transition of up to 30 days, notice of no more than two months and at least 30 days to retrieve the data [@dataact25].

Notice the scope. The definition speaks of a service over a network, with shared and elastic resources [@dataact25]. A licence installed in the company itself, like Aroeira's, does not seem to fit there. And the rule deals with **leaving**, and not with copying data every night while you stay. Both readings are ours. The decision belongs to a qualified person, with the contract in hand. We did not look here for Brazilian decisions on the subject, and the lesson states nothing about them.

The practical use fits in one sentence for the next negotiation: ask for the right to export *during* the contract, with format, frequency and volume, because the law takes better care of the farewell.

## Another profession has already seen the door close
Social media researchers lived through the hard version of this lesson. For years, they studied hate speech and disinformation with data taken from the APIs of Facebook and Twitter. After the Cambridge Analytica scandal, the companies restricted access. Axel Bruns examined the episode and raised a suspicion: that the scandal also served to keep critical eyes away. The routes offered in its place, according to him, do not replace what there was [@bruns2019].

It is one side's reading, in a case of a different nature: there the data belonged to millions of people, and not to a customer company. Two things carry over to your project. The legitimate reason and the interest may come in the same parcel. And whoever had a single way of collecting data stopped, however good their question was.

## A lot of data leaves, and people's data leaves with it
An order line may carry who bought, where they live and how much they owe. "Copying the table" takes that along, to a place with other access rules and more readers. The most permitted route still has to answer what each field left for.

In the author's practice, **a field comes in by name**. The list says what goes, and not what stays out. When someone creates a new field in SAP, it does not appear in the data lake until a person asks for it, says what for and classifies it. The price is one more request per field. The gain is not discovering, in an audit, that comments about customers' lives came in through a notes column created in March.

There is an advantage for whoever negotiates. "We take nine fields, for this decision" is a question that gets an answer. "We take the table" alarms whoever authorises, and with reason. The law and the roles are in [aula:lgpd].

## Sign by the 31st
The tenth of December. SAP has already confirmed that the flow will do. Selma, who looks after the co-operative's account on the supplier's side, telephones with good news: a 20% discount if the contract is for three years and is signed by the 31st.

Heloísa, the director, breathes out. She wants to close the subject. Evaristo, from the consultancy that built the old route, has another idea: "don't sign anything. I'll make you a function of your own, with another name, and run it at different times. All my customers do". Biel looks at the table. He was the one who said, for three years, that everything was green.

Rute asks for ten minutes and writes down what she heard, one sentence per line:

- "All my customers do."
- "The data is ours, so we are not taking anything from anyone."
- "The rule is only there to sell their product."
- "If there's trouble, we switch it off on the spot."

None of them is absurd, and the second and third even have a grain of truth. But none answers whether it is *allowed*. Mikko Siponen and Anthony Vance studied why people break information security rules and found that the justifications they give themselves carry important weight, in a field that used to explain everything by punishment [@siponen2010]. The study speaks of employees and internal policies; applying it to a contract between companies is our extension. It suggests that threatening Evaristo with a fine would help little. Changing the sentence helps more: "shall we write to SAP exactly that, that we will run it under another name at different times, and ask whether we may?". Evaristo laughs and puts the idea away. A route you would not describe to the supplier has already been answered.

And it is fair to hear what Evaristo did not say. Maintaining the old route is a contract of his. If the function ends, part of the revenue ends, and in March someone will ask who built it. Nair offers him the checking of the new flow, which needs someone who knows the table. The price of the offer is real: he charges more than the in-house team.

### The discount fits in a sum
It is £11,000 a month with no commitment. With a 20% discount, £8,800, tied in for three years. Rute asks Selma for a third form: three years with a 10% discount and the right to leave after twelve months.

```python rodar
def three_years(monthly, leave_chance, can_leave):
    year = 12 * monthly
    if not can_leave:
        return 3 * year
    return year + (1 - leave_chance) * 2 * year


print("leave after 1 yr   tied    with exit   yearly")
for chance in [0, 0.10, 0.17, 0.30, 0.50]:
    tied = three_years(8.8, chance, False)
    way_out = three_years(9.9, chance, True)
    yearly = three_years(11, chance, True)
    print(f"{chance:10.0%}       {tied:6.1f}     {way_out:6.1f}    {yearly:6.1f}")
```

The values are in thousands of pounds, over three years. Tied in, the co-operative pays 316.8 whatever happens. With the exit, it pays more if it stays and less if it leaves. **The two draw level when the chance of leaving after a year is 17%.** Against the yearly contract, the tied one loses only if that chance exceeds 30%.

```svg alt="Three cost lines by chance of leaving: the tied contract is flat at 316.8; the one with an exit falls from 356.4 to 237.6; the yearly one falls from 396 to 264" legenda="Find your chance at the bottom and go up to the lowest line. The yellow dots mark where each contract starts to beat the tied one."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">Cost over 3 years, in thousands</text><path d="M52 36V218.5H372" fill="none" stroke="#4b5b6e" stroke-width="2"/><text x="46" y="150.0" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><text x="46" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52 44L362 183" stroke="#a9b7c6" stroke-width="3.5" stroke-dasharray="3 5"/><path d="M52 127L362 127" stroke="#fb8b8b" stroke-width="3.5"/><path d="M52 86L362 211" stroke="#34d399" stroke-width="3.5" stroke-dasharray="10 5"/><circle cx="156" cy="127" r="6" fill="#facc15"/><circle cx="238" cy="127" r="6" fill="#facc15"/><text x="151.54000000000002" y="151.35999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">17%</text><text x="244.0" y="113.35999999999999" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">30%</text><text x="52" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="207.0" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><text x="362.0" y="238.5" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="210" y="260.5" font-size="15" text-anchor="middle" fill="#a9b7c6">chance of leaving after 1 year</text><rect x="52" y="275.5" width="20" height="8" rx="3" fill="#fb8b8b"/><text x="82" y="284.5" font-size="15" text-anchor="start" fill="#e6edf3">tied in, 20% discount</text><rect x="52" y="299.5" width="20" height="8" rx="3" fill="#34d399"/><text x="82" y="308.5" font-size="15" text-anchor="start" fill="#e6edf3">with an exit, 10% discount</text><rect x="52" y="323.5" width="20" height="8" rx="3" fill="#a9b7c6"/><text x="82" y="332.5" font-size="15" text-anchor="start" fill="#e6edf3">yearly, no discount</text></svg>
```

Is there a 17% chance of wanting to leave? The answer on OData is pending, and a yes would make the flow unnecessary. The co-operative is studying another platform. The rule has gained at least three new texts since 2024. Nair thinks there is. Heloísa has a serious objection: an exit is also an invitation to reopen the discussion every January, and the team is already tired. Both are right, and her choice, for the exit, came with a condition: it is reopened only if one of the three facts happens.

### Tell or hide the deadline?
"Don't tell her that our copy stops on the 31st," asks Heloísa. "She'll squeeze us." It is the advice almost anyone would give.

Francesca Gino and Don Moore tested that advice with 320 students who negotiated, in pairs, the sale of a used car. Some of them had a shorter final deadline, and half of those were told to reveal it. Those who revealed it had fewer impasses, 23% against 37%, and took a larger share of the gain when there was a deal, 54% against 43% [@gino2008, p. 82 and 89]. The explanation: when the clock runs out for one, it runs out for both, and the other side gives way sooner if it knows.

It is a laboratory result, with differences at the edge of statistical significance (p of 0.08 and 0.09), among students and in a conversation lasting minutes. And the authors make a distinction that decides our case: revealing the **final deadline** helps; revealing the **cost of each day of waiting** usually weakens whoever tells [@gino2008, p. 91].

Rute follows the distinction. She tells Selma: "our current route ends on the 31st; with no agreement by the 22nd, we take the monthly contract and talk in February". She does not say that a month without data costs £25,000. Nor does she lie: if Selma asks, she answers that she would rather not say.

Selma is no villain. Her discount is genuine and really does expire, because the authorisation is renewed every quarter. Her target also falls due on the 31st, and Rute knows that the clock runs on both sides. What Selma can*not* give is a guarantee that the policy will not change. When Rute asks for one, she answers frankly: "that is not within my authority". The honest answer goes into the minutes, next to the price.

### Who was not in the room
Dalva looks after purchasing at a neighbouring co-operative, much smaller. For two years, Biel has sent her part of the copy every morning, as a favour. The new flow uses a standard view, and two fields that Dalva reads are not in it. Nobody told her, because she does not appear in any drawing.

It is the typical price of standardising: what served those with no voice disappears first. Biel is the one who remembers her, and this is his best moment in the story. He has three ways out. Include the two fields in the flow, with the adjustment charged to the project. Tell Dalva that the favour ends on 29 December, with almost three weeks for her to make arrangements. Or say nothing and wait for the call. The team includes one field, which others use too, and refuses the second, with notice in writing. And the favour becomes an agreement: what leaves, for whom, on what basis. There is customers' data in there, and it does not leave as a favour.

**One step up.** A principal keeps three papers from this story: the question to SAP, with the answer; the sum for the contract, with the chance written down; and the list of who uses the copy. Whoever directs reads something else. For three years, Heloísa received a green dashboard and praised it. She rewarded the absence of failure, and nobody on the team thought it worth taking a doubt about *permission* to a meeting that asked only about *failure*. The missing question cost one line on each quarter's agenda: "which outside rules does this operation depend on, and who has read them?".

::: exercicio Answer Evaristo
Write the message Nair sends Evaristo the next day. It has to refuse the disguised function, without humiliating him, and open or close the door to the new work. Up to six sentences.
:::
::: solucao
One version: "Evaristo, thank you for looking for a quick way out. We are not going to build the function, because it delivers the same volume under another name, and the policy forbids getting round it, and not only the old route. If you see a different reading of the text, send me the section, and I will include it in the question to SAP. We need someone who knows the table to check the new flow in January, for ten days. If you are interested, send me your price by Friday. The decision on that is Rute's, with three quotes."

**Marking, from 0 to 5.** A clear refusal, with the reason in the use and not in the person (2). Leaves open the chance that he is right, with a request for proof (1). Tells the truth about the new work, without promising it (1). Shows who decides (1). Threatening loses a mark, and so does pretending that the idea "was left for later".
:::

# agora
## The route sheet, filled in
One page per route settles most meetings. This is Aroeira's, on 10 December.

| Field | What is written |
|---|---|
| Use | purchasing decides how many jars to order; yesterday's data will do |
| Route | replication flow, published view of order lines |
| Rule | policy v.4.2026a, section 2.2.2; SAP's answer of 7 December, on file |
| Volume | 40 million in the load; 60,000 a day; 1 outbound block a month |
| Changes | creates, changes, deletes; **change of plant: tested, needs the cut made in the copy** |
| Who notices failure | check by ranges, every Friday, with Biel; alert if it passes 24 hours |
| Who reads | analytics, purchasing and Dalva, with one field fewer |
| When the rule is read again | 31 March and 30 September, with Otávio |
| If it ends | load by file, once a week, rehearsed in February |

The last two rows are the ones the old route lacked. Notice that the one in the middle records a finding, and not a wish: the test of the line that moves to another group failed in the filter, and the cut was moved to the copy.

## Four signatures, and what each one means
"It's approved" is an empty sentence until you say *by whom* and *for what*. An extraction route gathers four approvals, and none covers the others'.

| Who signs | What they state | What they do **not** state |
|---|---|---|
| contracts | the use, with this volume and destination, is permitted, with the supplier's answer attached | that the route works |
| SAP team | the system can take the load, and the capture was tested | that the use is permitted |
| owner of the data | these fields may leave, for this decision | that they arrive correct |
| data team | the copy is checked, and someone notices when it fails | that the price is worth it |

The old route had one signature, the last, and everyone behaved as though there were four. When one person signs for another "to save time", the risk does not go away. It changes owner without the new owner knowing.

The arrangement costs time. At Aroeira, it was six more days. For a small copy, of a single field, with no personal data, bring the four together in a fifteen-minute conversation, with the answers written down. What you do not give up are the four *questions*.

## Changing routes without leaving a gap
The old route ends, the new one begins. Between the two lives a kind of loss that neither of them reports. Biel was going to do it this way: switch off the old one on Friday, load everything on Saturday and turn on the changes on Sunday. Whatever changed on Saturday, after the load had passed that line, is left out.

The right order is the same one that [aula:sapodata] proves for a smaller case. **First turn on the capture of changes; then do the load; last, apply the changes you kept.** Whoever uses a single product, with initial load and changes, expects it to take care of this, and tests it. Whoever uses two, one for the load and another for the changes, has to take care of it alone.

```svg alt="At the top, old route, load and changes in sequence, with an interval in which nobody records. At the bottom, the capture of changes starts before the load and carries on, and the old route stops only later" legenda="Time runs from left to right. Check whether the green band already exists when the blue one begins."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">With a gap</text><rect x="20" y="38" width="112" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="76" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">old route</text><rect x="140" y="38" width="104" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="192" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">load</text><rect x="270" y="38" width="112" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">changes</text><path d="M192 78V100M258 78V100" stroke="#fb8b8b" stroke-width="2"/><path d="M192 90H258" stroke="#fb8b8b" stroke-width="3"/><text x="225" y="118" font-size="15" text-anchor="middle" fill="#fb8b8b">nobody records</text><path d="M20 136H382" stroke="#33414f" stroke-width="2"/><text x="20" y="162" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">No gap</text><rect x="20" y="174" width="232" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="136" y="196" font-size="15" text-anchor="middle" fill="#e6edf3">old route</text><rect x="90" y="214" width="292" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="236" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">changes recorded</text><rect x="130" y="254" width="104" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">load</text><rect x="242" y="254" width="140" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="312" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">apply, compare</text></svg>
```

In the week when the two routes live side by side, three agreements prevent confusion:

1. **Only one feeds the dashboards.** The other writes to a separate place. Two sources into the same destination give duplicate lines.
2. **Compare the two with each other and with the source.** If the new one differs from the old one, the wrong one may be the old one. At Aroeira, it was 212 lines, and the wrong ones were in the three-year-old copy.
3. **Set the date for switching off.** An old route kept "to be safe" becomes a dependence again. Switching off is a task, with a name on it.

The second item has a human side. Discovering that the old number was wrong casts doubt on three years of purchases. Biel wanted to "adjust the new one to match the old". Nair answered with a request: publish the difference, with its cause, before somebody else found it. How to give that news is in [aula:conflitonumero].

## Rehearse the lock before it comes
A block with a date is a rare gift: you can rehearse it. In a test environment, install the fix, or remove the technical user's permission, and leave it for a whole day. Then ask:

- which copies stopped, and how long did anyone take to notice?
- which program stopped and was *not* on the list?
- who called to complain, and from which department?

The third question finds the Dalvas. No tool knows who receives a file by e-mail every morning.

The rehearsal produces the sentence that changes the meeting with the directors: "yesterday, in a test, the purchase of jars was without data from 6:00, and nobody noticed until 15:00".

## Four signs to watch after the celebration
| Sign | Question it answers | When to call someone |
|---|---|---|
| age of the newest line in the copy | is it moving? | over 26 hours, on a 24-hour cycle |
| deletions per day | are they still arriving? | **zero for three days running** |
| differences in Friday's check | is it right? | any with no written cause |
| outbound volume in the month | does the contract cover it? | 80% of the block |

The second is the one usually missing. A flow broken only for deletions stays green, quick and cheap. Silence is the only symptom, and it shows only to someone who counts. The limits belong to the case; take yours from your own history.

## Exercises, from recognition to the exam panel
::: exercicio Three questions, three answers
A team says: "our extraction by spreadsheet is cleared, because the access was never blocked and it has run for two years". Separate what the sentence proves, what it does not prove and the question that is missing.
:::
::: solucao
It proves that it works and that nothing stops it today. It does not prove that the use is allowed. What is missing: which rule allows this use, with this volume, in which version, and who read it.

**Marking, from 0 to 3.** Separates working from being allowed (1). Sees that the absence of a block is a third fact (1). The question brings use, volume and version (1).
:::

::: exercicio The bill that changes desks
Another company faces the same choice as Aroeira. There, a month without new data costs £300,000, and the flow costs £152,000 in the first year, starting now or in nine days. Waiting and receiving a yes costs £15,000. Waiting and not receiving one costs the flow plus 7 days in the dark. What is the smallest chance of a yes that justifies waiting? The team thinks the chance is 30%. What do you recommend?
:::
::: solucao
Seven days in the dark cost $300 \times 7/30 = 70$ thousand. Waiting pays when $15p + (152 + 70)(1 - p) < 152$, that is, $p > 70/207 = 34\%$.

With 30%, the sum says start now, by a little. A difference of 4 points in a guess decides nothing. It is worth more to change the problem: telephone SAP and ask for a partial answer within three days, or bring January's purchase forward to December, which brings down the loss of the seven days. With the loss halved, the threshold falls to 20%, and waiting starts to pay.

**Marking, from 0 to 5.** Correct sum (2). Recognises that 30% is a guess and that the margin is narrow (1). Proposes acting on the loss or on the answer (1). Says with whom to check the £300,000 (1).
:::

::: exercicio The test the supplier did not run
A supplier hands in an acceptance report: "10 lines created, 10 changed and 10 deleted, all reflected in the copy". The flow filters by plant, and the plant is not part of the key. Which two tests are missing, and what result do you expect from each?
:::
::: solucao
First, delete lines **with the filter on**: if the ten deletions arrived, either the filter was off, or the tool treats deletions separately. Ask for the configuration used. Second, transfer a line from one plant to another: what you expect, with a simple filter, is that the old version stays in the copy.

If both pass, excellent: the tool does more than the documentation promises, and that has to be in writing, because an update can undo it.

**Marking, from 0 to 4.** Notices that the report does not say whether the filter was on (1). Proposes the change of group (1). Predicts the results with the reason (1). Asks for a record of what is not documented (1).
:::

## Qualifying question
::: exercicio Five years of copying
A company with SAP in its own installation is going to take data to another supplier's data lake for five years. There are three proposals on the table:

- **A.** Replication through a product of the ERP supplier. £11,000 a month. A written answer that the use is permitted.
- **B.** A third-party connector, over OData. £4,000 a month. The manufacturer says it is "compatible with the policy"; SAP has not commented on the volume.
- **C.** Sharing with no copy of your own. £18,000 a month. It also serves six other departments, which have not decided yet.

A director asks: "why not B, if it is the cheapest and nobody has forbidden it?". Write the recommendation in up to one page, with what would change your mind.
:::
::: solucao
**What the director gets right.** B costs £420,000 less than A over five years. Nobody has forbidden it. And there is a public sign that reading over OData is an accepted route, with the caveat "at this time".

**What B lacks.** The manufacturer's sentence does not stand for SAP's, which has said it does not assess third-party products. The volume is the doubt, and the policy gives no number. So the saving of £420,000 is bought with a risk nobody has measured.

**Measure it.** If B is suspended midway, the company pays for a hurried change and spends a period without data. Say £60,000 of work and two months at £25,000: £110,000. Even with a chance of 100%, that is less than the saving. **On money, B wins.** Whoever recommends A out of fear has to say which loss is not in that sum: the suspension of *all* access through APIs, for example, which would stop the shop as well. The policy speaks of suspending or terminating access [@sappolitica, section 3]. That is the question to put to SAP and to the legal team.

**A recommendation you can defend.** Ask in writing about B, with volume, destination and the name of the connector, and with a 30-day limit. Meanwhile, contract B by the month, and not by the year, with access separate from the shop's, so that a suspension does not reach it. Keep A designed and without a contract. Leave C for when two of the six departments confirm: with three departments sharing equally, each pays £6,000.

**What would change the answer.** A no from SAP on B leads to A. So does a yes with a volume limit below what is needed. If the access cannot be separated from the shop's, A now.

**A from the start can also be defended**, if the company shows that the loss from the shop stopping, times a modest chance, exceeds £420,000. What cannot be defended is B with no question asked, or A "because it is safer", with no number.

**Marking, from 0 to 10.** Recognises the director's argument and does the five-year sum (2). Separates the manufacturer's voice from SAP's (2). Finds the loss missing from the sum (2). A reversible decision, with a time limit (2). Clear triggers for change (2).
:::

## A research plan that fits in one semester
**Question.** When an ERP supplier changes the rule on extraction, by which path does the news reach the people who use the copy, and how long does it take?

**Method.** Interviews in ten organisations, with three people in each: whoever operates the system, whoever looks after the copy and whoever uses the data. Each one says, separately, when they learned of the change of 2024 and that of 2026. The dates are checked against messages and minutes, when the organisation allows it.

**Data.** Dates, roles and channels. No name, no contract value.

**Threat to validity.** Memory shortens time, and those who were late have a reason to round. Hence the minutes. Organisations willing to talk about the subject are probably the ones that came out best. Say so in the title of the work, and not in a footnote.

# lembrar
## What is firm, and as of which date
**Written by SAP and read on 30 December 2026.** Policy v.4.2026a forbids systematic or large-scale extraction outside the routes it names. ODP over RFC, for use by customers and partners, was classified as not permitted and was the only item on the list in mid-2026. The suspension of the lock ended on 31 December 2026.

**Told by third parties.** The history of the note since 2022 and the approval of ODP over OData. The second comes from a user association reporting an SAP talk. The technical notes need a login, and SAP's document of questions and answers refused our reading.

**Ours.** The values, the sums, the definition of a sustainable route, the case of the line that moves to another group and all the people in the story.

**How far we read.** Of the 29 works in this lesson, 4 were read only in the abstract. We did not find, in this search, an independent study comparing extraction routes from SAP on cost, delay or failures. What exists is documentation by those who sell one of them.

**If you are reading this in 2027**, the first task is to open the policy and the guidance on ODP again. The lesson teaches the question. The answer has an expiry date.

## Where specialists disagree
::: debate A rule of protection or a rule of the market?
SAP describes the policy as a defence of the system against automatic traffic that has grown a great deal and against new security risks [@sapapresenta, p. 4 to 7]. Competitors describe it as a fence around the customer's data. The German authority saw, for now, no signs of abuse, and went on watching. An analyst quoted in the same report points out that an option may exist and still be expensive, limited and hard to use [@cio2026].

Both descriptions can be true at once. A rule protects the system *and* favours whoever sells the alternative. To decide on a route, you do not need to settle the debate. You need to know that it goes on, and to put the exit in the contract.
:::

::: debate Copy or share?
Those who defend sharing point to the end of mismatched copies and to control in one place. Those who defend the copy point to independence, stored history and a predictable cost of querying. Our reading: share what many read a little, copy what few read a lot or need to repeat two years from now.
:::

## What is not yet known
::: aberto How much is "large-scale"?
The text does not say, and perhaps it should not: a fixed number would invite people to stop a little below it. What is missing is a study linking volume, time of day and effect on the source system. One way to begin is to measure, in a test environment, the response time of an ordinary transaction while an extraction grows in steps. The result would not say what SAP allows. It would say from which point the argument of protection has support in that system's numbers.
:::

::: aberto Proving that the copy lost nothing
When there are only queries, with no log of changes, it is already known what can be guaranteed in some models [@andreakis2026b]. Suppliers' queues sit in the middle: they keep changes, but the reader does not see how they were produced. Which minimum check, cheap and made from outside, would be enough to trust a queue you cannot open? It is a question for research and for the contract.
:::

## For Monday morning
1. List the copies that leave SAP. Next to each one, write the rule that allows it and who has read it. The blanks are your work.
2. Ask the SAP team for the result of the ODP self-assessment and for the list of technical users with access.
3. Ask each department whether it needs the balance or the movement.
4. In a copy with a filter, move one line to another group and see what happens tomorrow.
5. Find out who reads your copy, and who reads from those who read it.
6. Put two readings of the rule a year in the diary, with a name.
7. Write what happens if the route ends in 30 days. One sentence is already more than almost any team has.

**What would change our advice.** If SAP publishes numeric limits per route, the written question becomes a look at a table. If a court or an authority guarantees extraction by third parties, the routes off the list come back to the table. And if the company is going to leave SAP within a year, build no route at all: ask for the full export and spend the effort on checking it.
