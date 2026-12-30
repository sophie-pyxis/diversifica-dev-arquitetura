# ideia
## "Who is in charge" is four powers, and they change hands on different days
The first pass gave a good rule: one customer, one owner, one routing table. The word "owner" still hides a mixture. When somebody asks who is in charge of Bia's address, they may be asking four things.

1. **Who may write?** Which system accepts the change when it arrives?
2. **Who is believed?** If two systems show different values, which one counts, with no argument?
3. **Who may correct?** Who fixes a wrong value, at whose request and on what evidence?
4. **Who keeps the history?** Where is the proof that the value in March was that one?

In a single system the four answers coincide, and nobody notices that there are four. Migration pulls them apart. At Banco Alameda, the new system may take Bia's writes on day 61, be believed by the regulator's report only at month end, accept corrections from customer service the week after, and never receive the statements from ten years ago, which stay in the old one.

::: definicao Being in charge of an item, in this lesson
For an item of data $d$, a group of records $g$ and an instant $t$, **being in charge** is the answer to four questions: which system writes $d$ in $g$, which one is believed when they differ, who corrects, and where the history lives. A system is the **source of truth** for $d$ in $g$, at instant $t$, when the first two answers both point to it.
:::

The definition is ours. It has one consequence that prevents quarrels: the question "which system is the source of truth?" is incomplete. It does not say for which item, for whom and when. The same system may be in charge of the balance, copy the address and have lost the credit limit last week.

Kleppmann gives the most used definition. The system of record holds the authoritative version and, if another disagrees, the right value is, by definition, the one it holds. The rest are derived and can be rebuilt from the origin. The role comes from the use, not from the product: no database is born a source [@kleppmann2017, p. 386]. The definition joins writing and being believed, which works in a stable system. Migration separates the two, and that is why this lesson counts them apart.

```svg alt="Four horizontal bars, one per power. Writing moves from old to new on day 61; being believed, on day 75; correcting, on day 82; the old history stays in the old system to the end" legenda="Read each bar from left to right. Grey is the old system, green is the new one. The days are invented. Between the first change and the last there are weeks when the question 'who is in charge?' has more than one right answer."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Write</text><rect x="14" y="34" width="99.2" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="113.2" y="34" width="272.8" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="113.2" y="26" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">day 61</text><text x="22" y="49" font-size="15" text-anchor="start" fill="#94a3b8">old</text><text x="378" y="49" font-size="15" text-anchor="end" fill="#34d399">new</text><text x="14" y="84" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Be believed</text><rect x="14" y="92" width="186.0" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="200.0" y="92" width="186.0" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">day 75</text><text x="22" y="107" font-size="15" text-anchor="start" fill="#94a3b8">old</text><text x="378" y="107" font-size="15" text-anchor="end" fill="#34d399">new</text><text x="14" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Correct</text><rect x="14" y="150" width="229.4" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><rect x="243.4" y="150" width="142.6" height="20" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="243.4" y="142" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">day 82</text><text x="22" y="165" font-size="15" text-anchor="start" fill="#94a3b8">old</text><text x="378" y="165" font-size="15" text-anchor="end" fill="#34d399">new</text><text x="14" y="200" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Keep the history</text><rect x="14" y="208" width="372" height="20" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="2"/><text x="22" y="223" font-size="15" text-anchor="start" fill="#94a3b8">old</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M14 44H386"/></circle><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">each power changes side on its own day</text></svg>
```

The gap between the bars is where migrations get confused. The new system already writes, and the report still adds up the old one. Customer service fixes the address in the system it has always used, and the correction disappears the next night, covered by the copy. Nothing broke. Each person obeyed a different answer to a question that nobody had split.

## Before changing the owner, find out whether the old system really was the owner
The system that has sat at the centre of the company for thirty years looks like the origin of everything. Often it is an old middleman. Ian Cartwright, Rob Horn and James Lewis describe how this happens. One day somebody integrates a system with the mainframe. After that, fetching the data from the mainframe is more convenient than repeating the integration, and the originating system is forgotten [@cartwright2022]. Their advice is to look for the origin **beyond** the legacy system before copying what it offers.

The same authors make an observation worth a day's work: the flow that leaves the legacy system and goes back to the source systems tends to be the least understood and least documented part of the whole integration [@cartwright2022]. People who draw the migration look at what comes in. What goes out is remembered when it stops.

Three questions help to tell origin from passage:

- **Where did the person type it?** Data is born in a gesture: somebody fills in, signs, measures. The system of that gesture is the candidate for origin.
- **If the two disagree tomorrow, whom does the team ring?** The answer says who is believed, whatever the diagram shows.
- **If this system were wiped and reloaded tonight, what would be lost?** Whatever the load brings back is a copy. Whatever does not come back was born there.

The third question reveals the most, because it swaps an opinion for a test. The old system at Banco Alameda receives the address from the general register, and only the note "call after 6 pm" is born in it. Migrating the address from the old system would be copying a copy. Migrating the note is another story: if nobody moves it, it dies with the system.

## Two equal numbers may be one number
Banco Alameda gives each customer a **relationship score**. The new system needs it, and the first idea was to read it from the general customer register: "that is where the official one is". Somebody checked. The 3,200 scores in the register matched those in the Credit team's spreadsheet, with no difference at all. The team celebrated the quality of the data.

Lia, from the project, asked a question that delayed the celebration: **who wrote that number there?** The answer took two days. Every Monday, a job reads the spreadsheet and writes the score to the register. The two sides matched because one was a copy of the other. The check had compared the spreadsheet with itself.

The usual question is "which system has the data?". It shows places. The one that comes first shows the origin: **who wrote it, and from what?** If the answer is "a process of ours", the field is not a source; it is an output. Three tests help when nobody remembers.

1. **The user behind the write.** The database log says which account changed the field. A person or a program?
2. **The repeated error.** Two systems that hold the same right value may each have got there alone. Two that hold the same rare mistake probably did not. That is the central idea of the method Xin Luna Dong, Laure Berti-Equille and Divesh Srivastava created to find out which sources copy from others: a shared false value points to copying far more than a shared true one [@dong2009, p. 1 of the PDF].
3. **The nudge.** In a rehearsal environment, change the value on one side and wait one cycle. If the other follows, you have found which way the arrow points.

People do not ask these questions by instinct. In four experiments, Sami Yousif, Rosie Aboody and Frank Keil saw people trust a conclusion backed by several independent sources and one repeated from a single source to the same degree, even right after saying that the first deserved more belief [@yousif2019]. We read the abstract. The study is about opinions and news, and the step to databases is ours.

Three paths remained. Read from the register, which was quick and only renamed the dependency. Read from the spreadsheet, which was honest and tied the new system to a file about to disappear. Or **find the data that makes up the score and redo the calculation**. Lia recommended the third, at a cost of five weeks.

The new calculation matched for 3,061 customers. The other 139 showed what the perfect match had been hiding: in 120, the spreadsheet used the previous month's income; in 19, nobody could explain it. The numbers are invented, and the proportion is not a rule.

Now notice who receives that list. Celso has kept the spreadsheet for nine years. The first sentence he would hear, if nobody took care, would be "we found 139 of your mistakes". What he defends is reasonable: the spreadsheet exists because, in 2019, the promised system never arrived, and the Credit team could not stop. The director has a reason too: he has already announced the date. And Lia has hers, which she had better admit: her recommendation looks stronger if the spreadsheet looks bad.

She took the list to Celso before taking it to anyone else. "These 139 do not match my calculation. It may be my calculation. Will you look at them with me?" Of the 19 unexplained cases, he solved 11 in one afternoon: they were customers who had renegotiated debt, and the rule lived in his head. In those, it was the new calculation that was wrong.

That choice has a real cost. The director heard about the list three days later than he would have liked, and complained. Lia had told him that it existed and when it would arrive, without the content. Telling the person who decides that there is a problem is a duty. Delivering an accusation before hearing the other side is not.

::: exercicio Four lines for the director
The director writes: "If the register and the spreadsheet match in 100% of cases, why spend five weeks?". Answer in up to four lines, without naming Celso as the cause.
:::

::: solucao
"They match because one is a copy of the other: every Monday, a job writes the spreadsheet into the register. Reading either of them leaves the new system dependent on a file we are going to switch off. Redoing the calculation costs five weeks now and avoids a second migration. Within three days I will tell you how many cases differ and why."

**Criteria.** Does it explain the match in a sentence that someone outside technology understands? Does it say what is lost by choosing the short path? Does it give a date? Does it speak of the file, and not of the person who keeps it? An answer that says "the spreadsheet is unreliable" is wrong on the facts: in 11 cases, it was the one that knew.
:::

One step up, a principal distrusts the word "official" in any meeting and asks for one more column in the data map: "written by". A director notices something else. For nine years, a credit decision depended on one person and one file, and nobody above that person knew.

## The idea is half a century old, and the first version had no owner
The question of who writes to copies of the same data is as old as networks. In January 1975, Paul Johnson and Robert Thomas published a technical note on the database that identified who could log in to the ARPANET. There was a copy at every place that served logins. In their design, each process has complete control over its own copy [@johnson1975, p. 2]. Nobody is in charge. To decide between two changes, each entry carries the time and the identity of whoever changed it, and the most recent wins [@johnson1975, p. 5 and 6].

The note is honest about its reach. The method serves to **assign** a value, such as changing a password. The authors separate that case from a general database, in which a change depends on the previous value, and warn that there all the problems of coordination return [@johnson1975, p. 3]. Depositing 20 is a change that depends on the previous value. The 1975 note was already saying that its design was not for accounts.

The other family appears in the same decade and chooses an owner. In 1979, Michael Stonebraker published the algorithms of the distributed version of INGRES, with mechanisms for updating several copies and for carrying on when some of the machines are down [@stonebraker1979]. We read only the abstract of that paper, so this lesson does not describe the details.

In 1996, Jim Gray, Pat Helland, Patrick O'Neil and Dennis Shasha named the two families and set them side by side. In the **group** scheme, any copy may be changed. In the **master** scheme, each object has an owner, only the owner changes the primary copy, and anybody else who wants a change asks the owner [@gray1996, p. 174]. They explain it with a joint account: three records of the same balance, two chequebooks and the bank's ledger. The arrangement works because the bank's ledger is the one that counts, and the bank refuses whatever overdraws the account [@gray1996, p. 173].

Notice a detail in the text: different objects may have different owners [@gray1996, p. 178]. It is the same idea as the routing table of the first pass, one owner per customer. Migration adds a difficulty. The owner of each object **changes once**, and the change is the dangerous moment.

## The land registry solved this before the computer
There is an institution that lives by answering who is in charge. In Brazil, ownership of a property passes from one living person to another when the deed is registered at the land registry. Until the title is registered, the seller continues to be regarded as the owner [@codigocivil, art. 1,245]. A signed contract, a handed-over key and paid money do not change that.

The registry is a source of truth in the strongest sense: the record does not describe the ownership, it **transfers** it. And the law took care of four things that migration projects tend to forget.

| The registry's rule | What it settles | In a migration |
|---|---|---|
| Each property has its own registry entry [@lei6015, art. 176] | One item, one place | One line in the map of who is in charge, per item and group |
| The registration counts from the moment the title was noted in the filing log [@codigocivil, art. 1,246] | Order of arrival | An order number in the request, and not each machine's clock |
| If the register does not express the truth, the person concerned may ask for it to be rectified or annulled [@codigocivil, art. 1,247] | Error in the source | A path for correction, with evidence |
| The judge may freeze the entry when new registrations could cause harm that is hard to repair [@lei6015, art. 214, § 3] | Doubt about who is in charge | Stop writing while you decide |

The last row teaches the most. Once the entry is frozen, the registrar performs no further act on it without a judge's authorisation. Whoever arrives with a title may have it noted in the filing log, and the priority is kept until the matter is settled [@lei6015, art. 214, § 4]. In system terms: **close the writing, keep queueing the requests and decide calmly**. It is the handover that the "Line by line" part will prove, written into law for land.

There is a second kind of source, weaker and more common. Brazil's National Register of Social Information (CNIS) keeps the employment records and earnings that the social security institute uses to work out pensions. The register **reports** the work; it does not create it. Someone who worked and does not appear there worked all the same. That is why the law gives the person the right to ask, at any time, for information to be included, removed or rectified, with documents [@lei8213, art. 29-A].

Call the first a **source that constitutes** and the second a **source that reports**. The distinction, which is ours, decides how to treat a disagreement:

- In a source that constitutes, what is written stands until it is undone. Banco Alameda's balance is like that: the confirmed entry is the person's money.
- In a source that reports, the world has the last word. Bia's address is where she lives, and no database changes that.

A project that treats an address like a balance turns away a correction from the person who knows the answer. One that treats a balance like an address accepts a "fix" where it should demand an entry in the ledger.

## Six neighbouring names
| Name | What it answers | Where it gets confused with source of truth |
|---|---|---|
| Source of truth | Who writes and is believed, now | It is the subject of this lesson |
| Master data, or golden record | Which is the best version, assembled from several | It may be assembled from copies and be in charge of none |
| Reference register | Which source the government is obliged to use | It defines who is believed, and may bring several sources together |
| Replica | Where to read closer or faster | It has the value, and never the charge |
| Change log | What changed, in what order | It proves the history; it does not decide who could change |
| Backup | How things were yesterday | Restoring brings back the value and does not give back the charge |

The third row is recent Brazilian law. The Digital Government Act defines reference registers as complete and accurate information, coming from one or more sources, centralised or not [@lei14129, art. 4]. Decree 13,201, of 9 December 2026, made their use mandatory for federal bodies, has them accessed through interoperability and requires whoever is responsible to offer a channel for people to ask for correction [@decreto13201, art. 33 and 39]. The same decree repealed the previous one, from 2019 [@decreto13201, art. 54]. The legislator's choice matches this lesson: say who is believed, read from there instead of copying, and leave a door open for error.

The second row has research behind it too. In interviews inside companies, Panagiotis Lepeniotis heard how each post defined master data. For the technology directors, it was the tool that maintains the golden record. For the finance directors, a clean version of the customers. For the master data director, a single version of the truth, and that person had products in mind [@lepeniotis2020, p. 159]. One expression, three subjects. It is not a good starting point for deciding who writes.

# imagine
## Where the library card is right, where it misleads and what it hides
**Where it is right.** The card is a single object. It cannot be in both buildings, and so neither can the right to lend. When the physical world prevents copying, it prevents two owners for free. A computer copies everything without effort, and exclusivity has to be built.

**Where it misleads.** The story looks instantaneous: the card leaves A and arrives at B. In between there is a trolley in the street. While the card is on it, **neither** building can lend the book. Whoever comes to the desk in that half hour hears "come back in a while". Every handover has that trolley. What you choose is the length of the half hour, and not whether it exists.

**What it hides.** The list at the door looks like the authority. It is not. If the list says that Ana's card is in A and the drawer in A is empty, nobody lends anything, however wrong the list is. The list helps people go to the right building. What prevents the error is the drawer. That distinction, between the **hint** and the **lock**, will later settle a problem that the first pass left open: what happens when the routing table goes down.

# preveja
## Two owners seem to work, until both hands move in the same interval
The most common prediction is that, if the two systems copy each other quickly, it does not matter who writes. The idea is worth testing on your own machine, with the smallest example possible. The balance is 100. In the same interval between two copies, the old system receives a deposit of 20 and the new one, a deposit of 30. Then the synchronisation does what almost every tool does by default: the most recent write covers the other.

```python rodar
base = 100
old = base + 20
new = base + 30
last_to_write = new
print("In the old:", old, "| in the new:", new)
print("After synchronising:", last_to_write)
print("It should be:", base + 20 + 30)

for a, b, story in [
    (120, 120, "two deposits of 20"),
    (120, 120, "no deposit, the balance was already 120"),
]:
    print("The copies show", a, "and", b, "|", story)
```

Twenty vanished, with no error message, and the two copies now agree. The second part of the program shows why no clever tool repairs this by looking at the balances. The two stories, "there were two deposits of 20" and "there was no deposit at all", reach the synchronisation with the same numbers, 120 and 120. The right answer is 140 in one and 120 in the other. **A program that receives the same input cannot return two answers.** The missing information, who did what, was thrown away when each side kept only the result.

Sending the operations instead of the balances settles this case and opens others: the account that must not go below zero, the echo of a change that returns to whoever made it, the same number given to two customers. The complete proof, the kinds of conflict and how often they occur are the subject of [aula:bidirecional]. What stays here is the conclusion this lesson uses: as long as you can have one owner, have one.

## When two sides writing is acceptable
The rule has honest exceptions. The conditions below are ours, and the neighbouring lesson discusses them with the care they deserve.

| Situation | Why it works | What still needs attention |
|---|---|---|
| Each side writes different fields or customers | It is two one-way flows, and not one two-way flow | The map saying who writes what has to be checked |
| The operations give the same result in any order | Joining loses nothing; see [aula:crdt] | Limits, such as "never below zero", still have no guarantee |
| One person uses both sides, one at a time | The interval between writes is longer than the copy | A phone with no signal breaks the assumption |
| Conflict is rare, visible and cheap, and somebody settles it | The person knows what they meant | It holds only if there is somebody with the time and a name |

The first row explains many cases in which someone says "we have synchronised both ways for years and never had a problem". Almost always there is one owner per field that nobody wrote down. The arrangement works through an invisible agreement, and breaks on the day a new screen writes the other side's field.

Ford, Richards, Sadalage and Dehghani start from a short rule: the service that writes to a table owns it. They warn that it jams when several write [@ford2022, p. 250]. One of the ways out they describe serves well here: one side becomes the delegate, the only one that writes, and the other asks it to. The choice can follow the subject, who looks after that data most, or the operation, who needs more performance and availability [@ford2022, p. 258]. While old and new live side by side, and this is the lesson's point, the two criteria may point in opposite directions: the new system understands the subject better, and the old one still carries the load. Write down which one won, and until when.

The PostgreSQL 19 documentation shows what the product does when there is no owner. If a row was changed on both sides, the incoming change is applied regardless, and the conflict appears in the log only when the recording of transaction times is switched on [@pgconflitos, section 29.8]. The loss in the example is the documented behaviour.

## Three predictions that tend to fail
**"Our system already has one owner per table."** Vinicius Nogueira and colleagues asked 53 practitioners who use microservices, 41 of them in Brazil. In 18 cases, or 34%, more than one service managed the same tables [@nogueira2024, p. 4 and 8]. The sample came from invitations among acquaintances, and does not represent the country. It shows that divided charge exists in teams that chose a style created to avoid it.

**"Who owns the data is a technical matter."** Riikka Vilminko-Heikkinen and Samuli Pekkola followed two master data projects in a municipality for 32 months. The abstract reports that data ownership stood out, had features of its own in relation to roles and responsibilities, and affected how the project proceeded [@vilminko2019]. Who answers for the address is a question about people before it is one about databases.

**"Defining the owner delays the project."** It does. Stefan Strobl tells the story of a university whose new system ended up split into two technologies, with a team on each, for reasons more political than technical. The master records were isolated on one side, with well-defined borders, and for the first time in the institution's history data ownership was enforced by the technology [@strobl2019, p. 76]. The gain came from a wall that nobody had planned. Your project can plan it.

::: exemplo A prediction to make before going on
Choose an item that appears on more than one screen in your company: a telephone number, a price, a limit. Write on a piece of paper which system is in charge of it. Ask three people from different areas, separately. If two answers come back, you have found one of the lines this lesson teaches you to fill in. The disagreement is not their mistake: until today, nobody had needed to answer.
:::

# rodar
## The calendar of who is in charge, phase by phase
The figure with the four phases, in the next part of the lesson, says who writes. To run a migration you need the rest of the row: who is believed, which way the copy runs, what happens to those who get it wrong and what has to be proved before leaving. The table is ours and serves one item and one group of customers. Another item may be on another row on the same day.

| Phase | Who writes | Who is believed | Direction of the copy | To leave the phase |
|---|---|---|---|---|
| 1. Shadow | Old | Old, always | Old to new | Differences explained, and not only counted |
| 2. Reading from the new | Old | Old, when they differ | Old to new | Copy delay measured and accepted by those who use the screen |
| 3. Handover | Nobody, for a moment | Old, up to the last record | What was missing, down to zero | Queue empty and checked |
| 4. Writing to the new | New | New | New to old | Copy back checked, also by those who read in the old |
| 5. No way back | New | New | None | Old history kept or discarded on purpose |

Three remarks on the rows.

**Phase 2 is the most misunderstood.** The new system already answers the screens, and many people conclude that it is already in charge. It is not. If the screen shows 100 and the old system has 130, the right value is 130. The difference between answering and being believed has to be written down, because customer service will be looking at the screen.

It is also the comfortable phase. Kleppmann praises the gradual switch between two views derived from the same origin, because each step can be undone without harm [@kleppmann2017, p. 497]. The slack comes from the origin standing still. In phase 3 it is the origin that moves, and the praise no longer applies.

**Phase 3 exists even when nobody plans it.** If the plan does not mention it, it happens in the worst way: a few seconds in which both write. The "Line by line" part proves why nobody writing is better.

**The arrow in phase 4 points backwards.** The old system becomes the copy. It still feeds reports, forgotten screens and other systems that nobody migrated. The first pass stopped here, at "the old one copies". The real case in "Break it on purpose" shows what happens when that arrow back is only half tested.

How to take the traffic through these phases is the subject of [aula:sombra], [aula:strangler] and [aula:corte]. When the arrow of phase 4 ceases to exist, so does the way back, and the decision to cut it also lives in [aula:corte].

## A map of who is in charge that the computer can check
A table in a document ages in silence. The same table in a database can be questioned. The program below keeps, for each item, which system is in charge on which days, and looks for the two possible errors: the day with **two** owners and the day with **none**.

```sql rodar
with charge(item, system, from_day, to_day) as (
  values
    ('balance',   'old', 1, 60),
    ('balance',   'new', 61, 999),
    ('address', 'old', 1, 60),
    ('address', 'new', 46, 999),
    ('limit',    'old', 1, 60),
    ('limit',    'new', 64, 999)
), days as (
  select item, day, count(system) as owners
  from (select distinct item from charge)
  cross join range(1, 91) as t(day)
  left join charge using (item)
  where day between from_day and to_day
  group by all
), gaps as (
  select d.item, t.day, coalesce(owners, 0) as owners
  from (select distinct item from charge) d
  cross join range(1, 91) as t(day)
  left join days on days.item = d.item and days.day = t.day
)
select item, owners, min(day) as from_day, max(day) as to_day
from gaps
where owners <> 1
group by item, owners
order by item;
```

The balance does not appear, because on all ninety days it has exactly one owner. The address has two owners for fifteen days: the records team switched the new system on at day 46, and nobody switched the old one off until day 60. The limit spends three days with no owner, from 61 to 63. In this case somebody will find out by telephone, when a request for an increase is refused by both sides.

The two errors differ in gravity. The day with no owner stops the service and draws attention. The day with two owners draws no attention at all and spoils the data. **If you are going to err, err on the side of nobody.** A team that runs this query every morning, with the real map, swaps a surprise for a warning. The same principle of turning a rule into a test is in [aula:fitness].

## What is the smallest piece that can change owner
The first pass separated the customers one by one. That works as long as each operation touches a single customer. The joint account of Ana and Bia already breaks it: if Ana migrates and Bia stays, a withdrawal from that account has two owners.

You can find the possible pieces without guessing. Draw one dot per customer and join with a line the customers that some operation changes together. A **component** is a set of dots connected with one another, directly or indirectly, and with no connection to the others.

::: teorema The pieces that can migrate on their own
Suppose that each write operation needs a single owner. The customers can be split into waves, migrated in **any order**, without any operation touching two owners, if and only if each wave is a union of whole components.
:::

::: demonstracao
If each wave is a union of components, take any operation. The customers it changes are joined to one another, hence in the same component, hence in the same wave. They change owner together, and the operation never meets two.

In the other direction, suppose that some wave contains part of a component and leaves another part out. Since the component is connected, there is a line between a customer $x$ inside and a customer $y$ outside. That line came from an operation that changes both. Migrate this wave first. After it, $x$ belongs to the new system and $y$ to the old one, and the operation meets two owners. So the condition is necessary.
:::

```python rodar
def pieces(customers, together):
    group = {c: {c} for c in customers}
    for operation in together:
        union = set().union(*(group[c] for c in operation))
        for c in union:
            group[c] = union
    return sorted({tuple(sorted(g)) for g in group.values()})


customers = ["ana", "bia", "caio", "davi", "eva", "fabio"]
joint_accounts = [("ana", "bia"), ("bia", "caio")]
family_limit = [("davi", "eva")]
branch_total = [tuple(customers)]

cases = {
    "only joint accounts": joint_accounts,
    "plus the family limit": joint_accounts + family_limit,
    "plus the branch total": joint_accounts + family_limit + branch_total,
}
for name, operations in cases.items():
    print(name)
    for p in pieces(customers, operations):
        print("   ", " + ".join(p))
```

Read the three blocks. With only joint accounts, Ana, Bia and Caio form one block, although Ana and Caio have no account together: Bia links them. The family limit joins Davi and Eva. The last rule looks the most innocent. "Keep the branch total always right" is an operation that changes a number common to everyone, and **a single shared number turns the whole branch into one piece**.

```svg alt="Six customers as dots. Ana, Bia and Caio joined in one block; Davi and Eva in another; Fabio alone. A dashed line, branch total, surrounds them all" legenda="The solid lines are operations that change two customers together. Without the dashed line there are three blocks, which can migrate in any order. With it, there is only one block."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="14" y="44" width="372" height="196" rx="16" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 6"/><text x="200" y="32" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">branch total: joins everyone</text><path d="M70 90L150 140" stroke="#6aaeff" stroke-width="4"/><path d="M150 140L70 190" stroke="#6aaeff" stroke-width="4"/><path d="M245 90L245 190" stroke="#34d399" stroke-width="4"/><circle cx="70" cy="90" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="95" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ana</text><circle cx="150" cy="140" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="150" y="145" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bia</text><circle cx="70" cy="190" r="27" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="195" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Caio</text><circle cx="245" cy="90" r="27" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="245" y="95" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Davi</text><circle cx="245" cy="190" r="27" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="245" y="195" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Eva</text><circle cx="340" cy="140" r="27" fill="#17202c" stroke="#c084fc" stroke-width="3"/><text x="340" y="145" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Fabio</text><text x="110" y="266" font-size="15" text-anchor="middle" fill="#6aaeff">block 1</text><text x="245" y="266" font-size="15" text-anchor="middle" fill="#34d399">block 2</text><text x="340" y="266" font-size="15" text-anchor="middle" fill="#c084fc">block 3</text></svg>
```

That is why so many plans to migrate "customer by customer" discover, late, that everything has to move at once. The defect is not in the customers. It is in a counter, a group limit, a sequential number. There are three ways out, and each one trades something:

1. **Migrate the whole block together.** Honest and clear to explain. The wave is larger, and so is the damage if it goes wrong.
2. **Cut the line.** The branch total is worked out from time to time, instead of being maintained at every deposit. It trades immediate exactness for freedom. Ask those who use the total whether it needs to be right every second; it almost always needs to be right at 6 pm.
3. **Coordinate the two owners.** An operation that crosses over, with compensation if the second half fails. It is the design in [aula:saga], and it asks for code, tests and a visible intermediate state.

The theorem assumes that you know all the operations. A report that updates a table at midnight is an operation too. Look for the lines of the drawing in the database's change log, and not in the team's memory: group what each transaction changed in a month and let the program say who is tied to whom. What happens only at year end does not appear in a month of log; for that, people's memory is still the best source.

::: limite What "in the same wave" does not settle
The theorem is about who **writes**. A query that adds up a customer in the new system and one in the old is still possible, with two clocks and two partial answers. It is the subject of [aula:comporapi], and the analytical view with two origins, of [aula:doislagos].
:::

## Where to read from, in each phase
The challenge in the first pass compared the customer's last event with the copy's last event. It is worth generalising in one sentence: **read from the copy when it already contains everything the person knows they did**. The sentence has a known limit. It protects each person against their own past, and not against what somebody else has done a moment ago on the same account. If the decision depends on the newest value from everyone, such as authorising a withdrawal, read from the owner. Copy delays, their causes and their measures are in [aula:replica].

A practical rule separates the screens into two lists. In the first, those that **show**: statement, history, details. They may read from the copy, with the time of the data visible. In the second, those that **decide**: withdrawal, limit, block. They read from the owner, even if it takes a little longer. Teams that mix the two lists tend to get it right in testing, when the copy is up to date, and wrong on payday Friday.

# linhas
## The handover, step by step
The figure of the phases shows the change as a line between two colours. Enlarged, it has five steps, and their order is what protects the money.

1. **Warm up.** The new system already has a copy and follows the old one with little delay.
2. **Close.** The old system stops accepting writes for that group. From here on, nobody writes.
3. **Drain.** What the old system accepted before closing finishes arriving at the new one.
4. **Check.** Somebody, or some program, compares the last order number and the total on both sides.
5. **Open.** The new system starts accepting writes, with a higher version. The address in the route changes.

```svg alt="Timeline with two bars. The old system writes until the close point. Then comes a stretch in which nobody writes, with drain and check. At the open point, the new system starts writing" legenda="The yellow stretch is the trolley with the library card. It cannot be zero. The bars never overlap, and that is what the theorem guarantees."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="150" y="40" width="110" height="132" rx="4" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="14" y="74" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">old</text><rect x="76" y="58" width="74" height="26" rx="4" fill="#475569" stroke="#94a3b8" stroke-width="2"/><text x="113" y="76" font-size="15" text-anchor="middle" fill="#e6edf3">writes</text><text x="14" y="144" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">new</text><rect x="260" y="128" width="126" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="323" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">writes</text><text x="205" y="76" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">nobody</text><text x="205" y="95" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">writes</text><text x="205" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">drain</text><text x="205" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">check</text><text x="150" y="30" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">close</text><text x="260" y="30" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">open</text><path d="M14 194H386" stroke="#64748b" stroke-width="2"/><path d="M378 188L388 194L378 200" fill="none" stroke="#64748b" stroke-width="2"/><text x="14" y="216" font-size="15" text-anchor="start" fill="#a9b7c6">time</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M76 194H386"/></circle><text x="386" y="216" font-size="15" text-anchor="end" fill="#a9b7c6">the bars never overlap</text></svg>
```

The classic mistake is to open before closing, "so that nobody waits". The other is to close without draining. Both come from a good intention, that of not troubling the customer.

## Why closing first is safe
::: teorema Safe handover
Suppose that:

- **(H1)** each side checks, **in the same indivisible step in which it writes**, whether it has permission for that group;
- **(H2)** closing removes the old side's permission, also in one indivisible step;
- **(H3)** the new side receives permission only after it contains everything the old one accepted.

Then, at any instant, at most one side accepts writes, and every accepted write is in the new system when it opens.
:::

::: demonstracao
Let $f$ be the instant of closing and $a$ that of opening. By H3, $f < a$: before closing, the old side may still accept something the new one does not have, and the condition would not be met.

*At most one.* The old side accepts only at instants when it has permission, by H1, and it has none after $f$, by H2. The new side accepts only after $a$. Since $f < a$, the two periods do not touch.

*Nothing is lost.* Let $e$ be a write accepted by the old side. By H1, checking and writing happened in the same step, and that step came before $f$. So $e$ belongs to the set "everything the old side accepted", which is already fixed at instant $f$. By H3, that set is in the new system at $a$.
:::

The proof is short because the hard hypothesis sits in one word of H1, **indivisible**. If the old side checks the permission, pauses and writes later, the closing may fall in the pause. The request went through the door while it was open, and writes with the room already locked and photographed.

A refused write needs care too. Whoever was refused fetches the route again and repeats the request, now to the right owner. So that the repeat does not deposit twice, the request carries an identifier, and the new system keeps those it has already served. That is the subject of [aula:idem].

## Test every possible order, instead of trusting the proof
The program below is a toy checker. On one side, a channel that deposits 20. On the other, the change of owner. Each advances one step at a time, and the program tries **all** the orders of up to twelve steps. It compares four designs and counts in how many orders the deposit vanishes.

```python rodar
def channel(s, checks, split):
    target, version = s["owner"], s["version"]
    yield
    while True:
        while target is None:
            target, version = s["owner"], s["version"]
            yield
        accepted = not checks or version == s["version"]
        if split:
            yield
        if accepted:
            s[target] += 20
            return
        target = None
        yield


def move(s, closes):
    if closes:
        s["owner"], s["version"] = None, s["version"] + 1
        yield
    s["new"] = s["old"]
    yield
    s["owner"], s["version"] = "new", s["version"] + 1


def replay(order, closes, checks, split):
    s = {"owner": "old", "version": 1, "old": 100, "new": 0}
    queue = {
        "c": channel(s, checks, split),
        "m": move(s, closes),
    }
    for who in order:
        try:
            next(queue[who])
        except StopIteration:
            del queue[who]
    return s, sorted(queue)


def explore(*design):
    right = lost = 0
    pending = [""]
    while pending:
        order = pending.pop()
        s, alive = replay(order, *design)
        if len(order) > 12:
            continue
        if not alive:
            right += s["new"] == 120
            lost += s["new"] != 120
        pending += [order + v for v in alive]
    return right, lost


designs = {
    "copy and switch, no closing": (False, False, False),
    "close, copy and switch": (True, False, False),
    "close, and check before": (True, True, True),
    "close, and check on writing": (True, True, False),
}
for name, d in designs.items():
    right, lost = explore(*d)
    print(f"{name}: {lost} of {right + lost} lose")
```

Compare the lines two by two.

- **Copy and switch, without closing.** It loses in 4 of the 6 orders. The deposit lands in the old system after the copy, or the channel writes to the address that no longer counts.
- **Close, copy and switch.** It loses in 2 of 40. Much better, and not solved: the channel read the route before the closing and wrote after the copy. It is the "remembered route" defect of the first pass.
- **Check before writing, in two steps.** It loses in 2 of 53. The check exists, and the pause between checking and writing lets the same error through. This is the design that gets "approved" in review, because the line with the check is there.
- **Check on writing, in a single step.** None of the 65 orders loses.

The numbers count orders, and not chances. Two in 53 does not mean 4% of the deposits. On an ordinary day the pause lasts thousandths of a second, and almost nothing falls into it. Handover day is the day when the load is high, the team repeats commands and memory collection decides to stop the program for a few seconds. Martin Kleppmann describes this same failure in locks with a deadline: the program gets permission, pauses for longer than it lasts and writes when it no longer may. His repair is for the destination to refuse requests with a number lower than the last one seen [@kleppmann2016]. The full study of that lock, with its traps, is in [aula:lockdist].

The checker has clear limits. One channel, one deposit, no machine going down, and memory shared by both sides. It refutes designs; it does not approve systems.

## The route is a hint; the permission is the lock
The architecture decision in the first pass had a price: the routing table must always be available, and becomes a single point of failure. The theorem allows that price to come down, because none of the hypotheses mentions the routing table. H1 and H2 speak about each **side**.

Keep the permission next to the data, in each system's own database: one row per group, with "I accept writes" and the version. The write checks that row in the same transaction. Closing is a change to that row, in the same database. The central routing table then serves one purpose, to take the request to the likely place.

| If the routing table... | With the permission only in it | With the permission next to the data |
|---|---|---|
| is down | Nobody knows whether they may write; everything stops | Channels use the last route they know, and the wrong side refuses |
| is out of date in a channel | The deposit lands on the wrong side | The wrong side refuses, and the channel fetches the new route |
| was changed by mistake | Both sides obey the mistake | Requests are refused until somebody corrects it |

The third row deserves attention. In the design on the right, a wrong route produces refusal, which is noisy and gets fixed. In the one on the left, it produces a write in the wrong place, which is silent. It is the card and the list at the door: the drawer decides.

The design asks for **both** sides to know how to refuse. In the old system, that is sometimes the most expensive part. A thirty-year-old program with dozens of places that write has nowhere to hang the check. The alternatives, from strongest to weakest: a trigger in the database that refuses writes to a closed group; taking away from the old system's user the permission to change that table; switching off the channels and nightly jobs that write there. The last one depends on somebody remembering them all. In practice, combine two and leave an alarm for any write to the old system after the closing. The expected value of that alarm is zero, and a single ring pays for the work.

## How long nobody writes
The yellow stretch in the figure has a length you can work out. Let $D$ be the volume to copy, in records, $\mu$ the speed of the copy and $\lambda$ the speed at which new changes arrive, both in records per second.

The naive way is to close, copy everything and open. The pause is $D/\mu$. The careful way is to copy with the old system open, then copy what changed while you were copying, then what changed during that second copy, and only then close.

::: teorema The pause shrinks by a constant factor
If $\rho = \lambda/\mu < 1$, after $k$ rounds of copying with the old system open, closing costs a pause of $\rho^k D/\mu$, and the rounds took $\dfrac{D}{\mu}\cdot\dfrac{1-\rho^k}{1-\rho}$ in all. If $\rho \ge 1$, no number of rounds shortens the pause.
:::

::: demonstracao
The first round copies $D$ and takes $D/\mu$. In that time $\lambda D/\mu = \rho D$ changes arrive. The second round copies $\rho D$, takes $\rho D/\mu$ and leaves $\rho^2 D$. By induction, after $k$ rounds $\rho^k D$ remain. With the old system closed, nothing more arrives, and copying the rest takes $\rho^k D/\mu$. The total time of the rounds is the sum $\frac{D}{\mu}(1 + \rho + \dots + \rho^{k-1})$, a geometric sum. If $\rho \ge 1$, the remainder does not go down from one round to the next.
:::

An example with invented numbers: 36 million records, copying at 2,000 per second, 200 changes per second. Here $\rho = 0.1$. Closing and copying everything would give a pause of 18,000 seconds, **five hours**. Five rounds before closing leave 360 records, and the pause falls to **0.18 seconds**. The rounds take a little over five and a half hours, with the service running.

A team at the University of California, Santa Barbara measured this exchange while moving a database from one machine to another. Repeated copying cut the unavailable time by three to five times and the failed operations by up to ten times, compared with stopping and copying [@das2010, p. 11]. It is the authors' own prototype, in which both machines shared the disk: only what was in memory travelled. A legacy migration takes everything and also translates formats on the way. Your $\mu$ is that of the translation, which tends to be much lower than that of the network.

The calculation teaches what to measure beforehand: $\lambda$ and $\mu$ **at the time of the handover**. If the copy barely keeps up with the changes at 3 pm, the theorem warns that no amount of patience solves it at 3 pm. Change the time, speed up the copy or make the group smaller.

To the pause you still have to add the time to check and the time to open. With 0.18 seconds of draining, checking becomes the largest part. Checking an order number and a total per group fits into seconds; checking row by row does not, and has to happen earlier, with the old system open. The comparison techniques belong to [aula:reconciliar] and [aula:migrarbanco].

## If everything goes down in the middle, who is in charge?
The same team defined what a safe handover is when things fail: at each instant, at most one side is the owner, and the data is never orphaned for ever. The decisive instant is the writing of the decision in the log of the origin. If the origin wrote "I have handed over", the destination is the owner, even if both machines go down next. If it did not, the origin remains the owner. And if the origin goes down before telling anyone, the destination has to **wait** for it [@das2010, p. 6].

That wait is uncomfortable, and the temptation is a shortcut: "if the old system does not answer in five minutes, the new one takes over". The shortcut trades unavailability for the risk of two owners, because the destination cannot tell an origin that died from one that is slow. In a planned migration, with people awake, there is a better way out. Somebody checks in the old system's log whether the closing was written and whether the queue reached zero, and opens the new one by hand. The decision that the machine cannot safely take alone, a person takes with a telephone call.

| It went down after... | Who is in charge | What to do |
|---|---|---|
| warming up | Old | Nothing has changed; resume the copy where it stopped |
| closing | Nobody | Reopening the old system is safe, because the new one accepted nothing |
| draining and checking | Nobody | You may open the new or reopen the old; choose and write it down |
| opening | New | Reopening the old one now means bringing back what the new one wrote |

The second and third rows are good news. Up to the opening, giving up costs minutes. The fourth is where the subject of [aula:corte] begins.

## Pix makes a handover for every key that changes bank
This design runs in Brazil, at the scale of a country. Pix is the central bank's instant payment system, and a Pix key is a nickname for an account, such as a telephone number. When a person takes a key from one bank to another, the central bank's directory conducts a handover. The manual calls the bank that has the key the **donor** and the one that will receive it the **claimant**. Compare the steps with those in the figure [@dictmanual, p. 25 and 30].

| In the Pix directory | In this lesson's handover |
|---|---|
| The request is opened, and the donor tells the person | Warm up: everything ready, nothing changed |
| The key is blocked for changes and stays active for queries | Close: nobody writes, everybody reads |
| The donor confirms and removes the key from its own database | The old side gives up its permission |
| The directory blocks the key until the claimant confirms | The trolley in the street |
| The claimant completes, and the directory swaps the details | Open: the new side is in charge |

Two choices in the manual deserve to be copied.

**Reading goes on during the closing.** Blocking writes does not oblige you to turn the lights off. Whoever queries receives the old value, which is still right, because nothing has changed.

**Silence has a written outcome.** The person has up to seven days to answer. In portability, if they do not answer, the donor **must cancel**: the key stays where it was [@dictmanual, p. 30]. In another procedure, the ownership claim, in which somebody says that the key is theirs and it is registered to another person, the rule is the opposite. Silence from whoever holds the key leads the donor to **confirm** the handover, with seven more days in which it can still be contested [@dictmanual, p. 33]. Two defaults for two risks. Someone asking to move what is already theirs loses little if nothing happens. Someone who inherited a mobile number would be left without the key for ever if the previous owner never replied.

Take the question to your plan: **if nobody confirms the handover by 5 am, who is in charge at 5.01?** In a migration, the sensible answer tends to be "the old system". Write it down, and write down who carries it out.

The directory also says what to do afterwards. Each bank keeps its own database and compares it with the central one at intervals of at most 36 hours [@dictmanual, p. 129]. If there is a difference, the bank's is the one corrected. The way to compare millions of keys with a single number is in [aula:eventos].

## Who names what is born during the migration
The handover theorem speaks of records that already exist. During the migration, others are born. A customer opens an account on a Tuesday in wave 2. They are not on the map yet. Who is in charge of them, and who gives them a number?

The question looks smaller and produces one of the most expensive defects to undo. If both systems create customers, both may give number 48,201 to different people. From then on, every copy mixes the two. Here the last write does not win: it merges.

There are three arrangements, from the simplest to the freest.

1. **Only one names.** Every new customer is born in the new system, from day one, and is copied to the old. It is the choice that makes the old system stop growing. The price is that the new one has to know how to open an account before it knows anything else.
2. **Separate ranges.** The old system uses numbers up to 49,999,999, and the new one, from 50,000,000. Two ranges with no number in common do not collide, without any conversation between the sides. Check whether some program assumes eight digits, or reads the first digit as the branch code.
3. **An identifier with no centre.** Each side draws a number so long that a collision is unlikely. The old system seldom has anywhere to keep it, and ends up needing a lookup table.

The counter can go back in time too. In an incident at GitHub, a copy that was behind took over and handed out keys already used [@kleppmann2017, p. 157-158]; [aula:outbox] tells the story. At the handover, take the counter along and open the new system above the last number the old one gave out.

The lookup table is itself an item of data, with an owner, and tends to outlive the project. Reports from five years ago use the old number, and so do letters already printed. Decide who keeps it before you need it.

One rule sums up the section: **being born and changing are two permissions**. The map of who is in charge needs a line for each.

## The data that goes back to the old system must be understood by those who are there
In phase 4 the copy runs from the new system to the old. Cartwright, Horn and Lewis call **legacy mimic** the part that makes the new system behave, towards the old one, as it expects [@cartwright2022b]. It has two tasks that are seldom remembered.

**Do not return the echo.** If the forward copy is still on, the change that the new system sends to the old is seen there as a new change and comes back. The PostgreSQL documentation offers a filter by origin, in which the subscription asks only for changes that did not come from another copy. The same text warns that the initial load does not distinguish the origin of what was already in the table, and that checking this is up to whoever operates it [@pgsub, origin parameter and notes]. The safest way is plainer: switch off the forward copy before switching on the copy back. One direction at a time makes no echo.

**Preserve the meaning, and not only the value.** The old system has code 3 for "blocked on suspicion", and the new one has only "blocked". Copied back, the block arrives without its reason, and the old screen offers the agent the unblock button. No counting test finds this, because the number of rows matches. The one who finds it is a person who uses the old screen, looking at a case that was born in the new system. When a translation loses information, and what to keep so as not to lose it, is the theorem of the way back in [aula:reversivel].

# quebre
## The copy back that nobody read to the end: veterans' hospitals in the United States
The error in the first pass, the remembered route, has a larger and more dangerous relative. The US Department of Veterans Affairs is replacing the electronic health record of its hospitals, one group at a time. The first ones already use the new system. Most are still on the old. Patients move between the two. It is phase 4 of the calendar: for those treated on the new system, the new one is in charge, and the old receives a copy.

The copy goes through a national repository. Each medicine has a unique code. When a hospital on the new system prescribes, the code goes to the repository. When a doctor in a hospital on the old system prescribes for the same person, the program fetches the codes there and checks for allergies and dangerous mixtures [@vaoig2024, p. iv].

A programming error in the new system swapped the code of medicines sent out by the central mail pharmacy. The repository received a code that was well formed and wrong. The check on the other side went on working, with the wrong data. The defect was noticed by staff at a hospital on the **old** system, on 31 March 2023, and the program was fixed on 7 April [@vaoig2024, p. v and vi]. The wrong codes went back to October 2020. The report notes that the environment allowed the problems to go undetected for more than two years [@vaoig2024, p. vii].

```svg alt="Three boxes in sequence: hospital on the new system, national repository, hospital on the old system. The test covered the first arrow. The wrong code passes through both and reaches the old system's check" legenda="The blue bracket shows the stretch that the test plan covered. The error was born in it and could only be seen in the last box. Drawing by the lesson, from the 2024 report."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="14" y="14" width="262" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="38" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Hospital on the new system</text><text x="26" y="60" font-size="15" text-anchor="start" fill="#e6edf3">prescribes a medicine</text><rect x="14" y="122" width="262" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="146" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">National repository</text><text x="26" y="168" font-size="15" text-anchor="start" fill="#e6edf3">keeps the medicine code</text><rect x="14" y="230" width="262" height="58" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="26" y="254" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">Hospital on the old system</text><text x="26" y="276" font-size="15" text-anchor="start" fill="#e6edf3">checks allergies and mixtures</text><path d="M145 72V116M138 108L145 118L152 108" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="160" y="102" font-size="15" text-anchor="start" fill="#fb8b8b">wrong code</text><path d="M145 180V224M138 216L145 226L152 216" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="160" y="210" font-size="15" text-anchor="start" fill="#fb8b8b">wrong code</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M145 72V230"/></circle><path d="M286 20H298V174H286" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="306" y="90" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">the test</text><text x="306" y="110" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">covered</text><text x="306" y="130" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">this much</text><path d="M286 186H298V282H286" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="306" y="232" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">nobody</text><text x="306" y="252" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">tested</text></svg>
```

Three parts of the report are worth more than the defect.

**The test stopped halfway.** The plan checked the transmission from the new system to the repository. It did not check whether the data was right **when read by those who use the old system** [@vaoig2024, p. vii]. The test looked at the arrow and did not look at the reading. It is the difference between "the copy arrived" and "the copy is fit for use".

**Fixing the program did not fix the past.** The correction held from then on. The wrong data of about 120,000 patients stayed in the repository. In November 2023 the responsible council withdrew the request to have it sent again and accepted waiting for the prescriptions to expire, in April 2024 [@vaoig2024, p. vi]. It was a decision about who is in charge, taken by omission: for a year, the source the old system believed would be wrong, and those deciding all knew it.

**The one who knew the truth was the patient.** The report describes a person admitted to a hospital on the old system. The latest prescription for a medicine in continuous use, written a month earlier on the new system, did not appear in the record there, and the medicine was left out. On the fifth day, the person told the nursing staff that they needed it, heard that it was not on the list and went to look for the prescription on their own phone [@vaoig2024, p. 38 and 39]. The record had become the authority, and the person, an allegation.

The temporary solution was to ask staff for manual checks in several stages. The inspectorate considered that this extra vigilance cannot be sustained [@vaoig2024, p. viii]. It is a familiar bill: when the copy fails, the cost appears in the work of those who did not choose the migration.

::: limite What this case allows us to conclude
The document comes from an inspectorate, which looks for failures. About 250,000 patients were considered at risk because nobody could say which had been affected; the number does **not** count people harmed [@vaoig2024, p. vi and vii]. The case shows that a copy back can go wrong quietly for years. It does not measure how often that happens in other migrations.
:::

The lesson fits into one question for your plan: **which test starts with a write in the new system and ends on the screen a person uses in the old one?**

## Two books for the same property
The land registry is careful about who is in charge and still fails. Lucas Koelln and Marcia Mocelin studied court decisions on properties with **two** registry entries. Among the decisions they gathered is one that applies the criterion in the law: the older registration stands, because the order in the filing log gives the preference [@koelln2019, p. 9].

The case teaches two things. The first is that the tie-breaking rule existed **before** the quarrel, written into law. In a migration, the equivalent rule tends to be invented in the small hours when the differences appear, by whoever is on call. The second is that the automatic criterion does not end the injustice. The person who bought last, paid and registered also believed the book. "The first one wins" settles the register and leaves a person without a home. Every tie-breaking rule has somebody on the other side. The paper is by two authors, in a university yearbook, with decisions they chose: it serves as an example, and not as a statistic.

## When the source of truth becomes an argument from authority
Calling a system a source of **truth** has a side effect. The name suggests that what is in it is true. What the expression guarantees is more modest: between two systems that disagree, this one decides. It may decide wrongly.

The difference weighs on those with less power. The British Post Office prosecuted sub-postmasters on the strength of an accounting system whose defects were acknowledged years later, and the story is told in [aula:conflitonumero]. The pattern repeats on a smaller scale every day: the person says they have moved, that they paid, that they did not make that purchase, and hears "it is not in the system".

Brazilian law treats this as a right, and not as a courtesy. The person may ask for incomplete, inaccurate or out-of-date data to be corrected. Once corrected, the organisation responsible must tell, **immediately**, those with whom it shared the data, so that they repeat the procedure, unless that is impossible or takes disproportionate effort [@lgpd, art. 18, III and § 6]. Read it as an architect: the law requires the correction to follow the map of the copies. Whoever does not know where the data went cannot comply. In the middle of a migration, a correction made on the side that lost charge has to reach the one that gained it, or be refused on the spot with the right path.

::: debate Is it worth having a single source of truth for the whole company?
**For.** A single source ends the argument. Reports match, correction happens in one place, and the audit has somewhere to look. It is the promise of master data projects.

**Against.** In 1995 Marshall Van Alstyne, Erik Brynjolfsson and Stuart Madnick published a paper whose title asks why not have one big database, and proposed principles of data ownership [@vanalstyne1995]. The text did not open for this lesson, so we cite it only as the place where the subject was put this way. The argument that follows is ours: whoever looks after the data has to gain something from looking after it. Centralising takes the data away from those who use it and hands it to those who do not feel the error.

**Where each side is right.** One source **per item** is almost always worth it. One source **for all items** swaps many small quarrels for a single queue. The useful question is not how many sources exist, but whether each line of the map has a name on it.
:::

## Five ways to have one owner on paper and two in practice
These defects pass review because the diagram is right. The list comes from the common experience of the trade and from this lesson's reasoning; we did not find, in this search, a study that counts how often each one occurs.

1. **The small-hours job.** The channels were diverted, and a nightly program goes on adjusting balances in the old system. It does not go through the facade, because it never did.
2. **The hand-made correction.** Somebody in support has direct access to the database and fixes cases on the side they know. It is the person who helps customers most, and nobody told them that the owner has changed.
3. **The field that came along.** The new system is in charge of the balance. The same screen also writes the telephone number, which still belongs to the old one.
4. **The restore.** The old system went down, was restored from yesterday's backup and came back with yesterday's permission to write. The permission is part of the data and travels in time with it. After restoring, check the permission row before opening the network.
5. **The spreadsheet.** One area keeps the "right" list outside both systems and loads it every Friday. It is the true source of truth, and the project discovers it when the load covers a week of work in the new system.

The fourth item tends to surprise. The permissions table goes back to its earlier state, with the old version, and the side that had handed over wakes up believing it is still in charge. The alarm for "writes to the old system after closing" catches the case, if it has been switched on again.

Ford and co-authors point to a sixth, which is often left off the drawing: the synchronisation itself. A routine that squares the databases at night has to write to everyone's tables, shares ownership with each service and repeats business rules that live in them [@ford2022, p. 270-271]. Put the copying tool on the map, with what it may change in each phase.

## When a map of who is in charge is too much
Not everything deserves this lesson. An internal room diary, with twelve users, can be copied on a Sunday with the system closed. The pause is three hours, nobody needs to get in, and the whole handover is "stop, copy, open". The calendar of phases exists to buy the chance of not stopping. If stopping is cheap, stop.

The map also gets in the way when it becomes a catalogue. A team can spend six months listing the owner of four thousand fields before moving the first one. Make the map for the piece that is going to migrate, with the fields that somebody **writes**. Those that are only read can wait.

# agora
## The charge sheet, filled in
One page per item that migrates. The model uses the addresses of Banco Alameda's customers, and everything in it is fictional.

| Field | Entry |
|---|---|
| Item and group | Correspondence address, wave 3 customers |
| Does it constitute or report? | It reports: the customer has the last word |
| Where the person types it | App and counter; the old system only receives |
| Who writes today | General register |
| Who else writes | The 2 am job, which standardises the postcode; support, by direct access |
| Who starts writing, and when | New system, on 4 May, at 5 am |
| Who refuses | A trigger in the old system, per group; the new one checks the version on writing |
| If the two disagree | The higher order number stands; the difference goes to Lia's queue |
| Direction of the copy | Until 4 May, old to new; afterwards, new to old |
| End-to-end test | Change it in the new system and read it on the card screen, which still uses the old |
| Who corrects, at whose request | Customer service, with proof; the customer receives the confirmation |
| Alarm | Any write to the old system after 5 am on 4 May |
| End of the copy back | When the card screen migrates; Davi is responsible |

Three fields do the heavy work. **"Who else writes"** finds the small-hours job before it finds you. **"End-to-end test"** is what was missing in the case of the hospitals. **"If the two disagree"** writes the rule before the quarrel.

## A conversation with someone who will no longer be in charge
Taking charge away from a system is taking work and recognition away from somebody. The person who has looked after the register for fifteen years is going to hear that, from May, it only receives a copy. If the conversation goes badly, the person keeps a spreadsheet, and the spreadsheet is the fifth item in the list of hidden owners. The dialogue is fictional.

**Lia, from the project:** From 4 May the address will be written in the new system. I wanted to agree this with you before writing the plan.

**Davi, from the register:** I have seen three projects say that. In June the letters come back, and I am the one who answers the phone.

**Lia:** What made the letters come back?

**Davi:** The postcode. People type anything. I have a routine that tidies it up overnight.

**Lia:** That routine is in none of our documents. If it runs after the 4th, it will write on the wrong side. If it does not run, the letters come back.

**Davi:** Then it has to come along.

**Lia:** It does. Will you write its rules with me? And be the person who says whether the address is good in the new system, with the right to postpone the wave?

The conversation yielded a line of the map that nobody had, "who else writes", and a criterion for moving on. Notice what Lia offered: not a consolation, but a power. Of the four questions at the start of the lesson, the writing moved, and the **correction** stayed with the person who knows how to correct.

Three precautions for your version:

- Ask about the repairs the person makes **on the side**. They are the knowledge that the new system lacks.
- Give the date and say what happens to their work afterwards. Silence about that is read as an answer.
- If their job is going to end, that is another conversation, with management present. Do not hide it inside a technical plan.

## Exercises
::: exercicio 1. Does it constitute or report?
Classify each item and say what changes in how an error is treated. (a) The mark of a test in a school record. (b) The number of people in a vaccination queue. (c) The booking of a seat on a coach. (d) The name a person wants to be called by.
:::

::: solucao
(a) It constitutes, for the school's purposes: it stands until it is corrected by a procedure, with a record of who changed it. (b) It reports: count again. (c) It constitutes: the booking exists because it was recorded, and two bookings of the same seat are a real conflict, with one person standing. (d) It reports, and the person is the source. Demanding a "supporting document" here confuses the two kinds.

The answer to (a) is open to discussion. The marked test paper is the fact, and the record reports it. What makes it a source that constitutes is the school's rule, which gives effect to what is recorded. A good answer is one that notices this.
:::

::: exercicio 2. Find the missing owner
A map says: the old system writes the limit until day 30, and the new one, from day 31. The new system's team asked for two more days, and its line was changed to "from day 33". Nobody touched the other. (a) What happens on days 31 and 32? (b) What rule would prevent the error? (c) Is "the old one writes until the new one takes over" good enough?
:::

::: solucao
(a) Nobody writes. (b) A change of owner is **one** line, with a single day, and not two lines with two days. Whoever postpones it postpones both ends at once. (c) The sentence is good as an intention and poor as a mechanism: it does not say who closes. If the new one takes over before the old one closes, there are two owners. Write "the old one closes; then the new one takes over".
:::

::: exercicio 3. The pause
There are 12 million records. The copy reads 1,500 per second. Changes arrive at 300 per second. (a) How long is the pause if you close and copy everything? (b) And after four rounds? (c) On the 5th of the month, 1,800 per second arrive. What changes?
:::

::: solucao
(a) $12{,}000{,}000/1{,}500 = 8{,}000$ s, or 2 h 13 min. (b) $\rho = 0.2$; $12{,}000{,}000 \times 0.2^4 = 19{,}200$ records remain, and the pause is $12.8$ s. (c) $\rho = 1.2$: the queue grows, and the copy never catches up. There is no handover on the 5th. The way out is another day, a faster copy or a smaller group.
:::

::: exercicio 4. Blocks
Six shops share stock in pairs: 1 and 2, 2 and 3, 4 and 5. Shop 6 is independent. (a) What are the blocks? (b) The board wants to migrate only shop 2 as a pilot. What do you say? (c) A national voucher is limited to 10,000 uses, counted in one row of the database. What does it do to the blocks?
:::

::: solucao
(a) {1, 2, 3}, {4, 5} and {6}. (b) Shop 2 shares stock with 1 and 3. Migrating it alone creates operations with two owners. The natural pilot is shop 6, or {4, 5} if shared stock has to be tested. (c) It joins them all, because every use changes the same row. One way out is to split the limit: 5,000 uses in each system, during the migration. The price is that one side may run out before the other, and somebody has to accept that in writing.
:::

::: exercicio 5. Proof: without checking on writing, there is no guarantee
Suppose that the old system checks the permission in one step and writes in another, and that the pause between the two may have any length. Show that, for every waiting time $T$ between closing and copying, there is an order of events in which an accepted write is lost.
:::

::: solucao
Fix $T$. Build the order: at instant 0, the old system checks the permission for $e$ and finds "I accept". Then comes the closing. The old system pauses for a length of $T + c + 1$, where $c$ is the time of the copy. The change waits $T$, copies in $c$ and opens the new system. After that, the old system comes out of the pause and writes $e$, which it confirms to whoever asked.

The write was accepted and is not in the new system, because the copy finished earlier. Since the pause may have any length, the construction holds for every $T$. Waiting "long enough" lowers the chance and gives no guarantee. With checking and writing in the same step, the construction fails: either the whole step comes before the closing, and the copy takes it, or it comes after, and is refused.
:::

## A qualifying case: the divided record of Rede Ipê
Rede Ipê, fictional, has 31 low-cost clinics. Twelve already use the new health record. A person may be seen at any of them. You are given four papers.

1. **From technology.** "The two records update each other every 10 minutes, in both directions. The last write wins. In 60 days, we had zero synchronisation errors in the log."
2. **From the pharmacy.** "In 40 files chosen at random, of people seen on both systems in the same week, 3 had an allergy list different from the paper that the nursing staff keep."
3. **From the board.** "The agreement pays per migrated clinic. Nineteen are left. Each month of delay costs 80,000 reais."
4. **From a community health worker.** "Dona Célia has moved house. I corrected the address three times. Every week the old one comes back."

The board asks whether it can migrate the remaining 19 next month. Write the answer in one page: who is in charge of what, what to do first, what to tell the board and what you do not know.

::: solucao
**The short answer: not with this arrangement, and yes after giving each item an owner.** Paper 1 measures the synchronisation by itself. "Zero errors in the log" means that every copy finished, and not that the content is right. It is the test that stops halfway.

**Paper 2 is the most important and the weakest as a number.** 3 in 40 is 7.5%. With a sample that size, the approximate 95% interval runs from about 3% to 20% (Wilson's method). Nobody knows whether the rate is 3% or 20%, and both are unacceptable for allergies. A strong answer asks for a larger sample **and** acts before it.

**Paper 4 is the diagnosis.** The address comes back every week. Ten minutes of delay do not explain that. There is a third writer, probably a weekly load. The health worker found, without knowing it, the fifth item in the list of hidden owners. It is worth ringing her today.

**One owner per item.** Allergies: during the migration, the union is in charge. Both sides may add, nobody deletes without confirming with the person, and the screen shows both origins. It is a case in which two writers are acceptable, because adding works in any order and the error that remains is warning too much. Address: the side where the person was last seen is in charge, with the person as the source. Active prescription: one owner per person, the clinic of reference.

**The money.** 80,000 a month is real and has to be put beside the possible harm, without adding one to the other. Offer the board a calendar: three weeks for the map and the end-to-end test with three items (allergies, prescriptions, address), then waves of four clinics. The delay costs one to two months, said out loud.

**What is not known.** How many people are seen on both systems; who runs the weekly load; whether any of the three disagreements led to a wrong prescription. The last question requires reviewing records and telling the people, if need be.

**Defensible answers that differ.** Stop the two-way synchronisation the same day and work with paper for a week. Or migrate at once, to end the coexistence, with manual allergy checks. The second is defensible only if it says who checks, for how many hours a day, and how long they can keep it up.

**Marking criteria (10 points).** Separates "synchronised" from "is right": 2. Treats the sample with uncertainty and acts all the same: 2. Identifies the third writer: 2. Gives different owners to different items, with a reason: 2. Tells the board the cost: 1. Remembers to tell the people affected: 1. Anyone who proposes synchronising faster loses 3 points.
:::

## An hour to begin, on Monday
1. Choose **one** item from the next wave. Only one, and one that somebody writes every day.
2. Look in the database log for all the users and programs that changed the table in the last thirty days.
3. Show the list to those who serve the public. Ask who is missing.
4. Fill in the sheet as far as "If the two disagree". If you get stuck there, you have found this week's meeting.
5. Do the end-to-end test once, by hand: write on one side and read on the oldest screen of the other.

Step 2 tends to yield more names than the team expects. That is an expectation of this lesson: write down your number before you look.

## A small and feasible study
**Question.** Do people in an organisation agree on which system is in charge of an item, and does disagreement announce divergence between the systems?

**Method.** Choose 20 items that exist in two systems. Ask five people from different areas, separately, to say which one is in charge of each. Measure the agreement. Then, for each item, draw 100 records at random and count how many differ between the systems.

**Analysis.** Rank the items by the people's disagreement and by the divergence of the records, and compare the two rankings with a rank coefficient.

**Threats.** Twenty items are few, and the result is exploratory. Heavily used items may have more agreement **and** more divergence, because they change more: note the number of changes too. People who answer knowing about the study may go and check first.

**What you could conclude.** If the rankings are similar, a ten-minute interview becomes worth having as a cheap alarm. If they are not, people's disagreement is a communication problem, and the map of who is in charge has to come from the database log, and not from conversation.

# lembrar
## What is firm and what is a choice
**Proved, within the hypotheses.** Closing, draining and opening, with the check in the same step as the write, guarantees one owner at a time and loses no write. The pause shrinks by a constant factor as long as the copy is faster than the changes. The pieces that migrate on their own are the components of the drawing of operations.

**Measured.** In a prototype, repeated copying cut unavailability by three to five times. In a survey of 53 practitioners, a third had more than one service managing the same tables. Neither measures legacy migration.

**Documented in one case.** A copy back can go wrong for more than two years when the test stops before the reader.

**Choices of this lesson.** Splitting charge into four powers, telling a source that constitutes from a source that reports and keeping the permission next to the data. They are tools for thinking. Use them if they help.

## What is still under discussion
**An owner per system or per area?** This lesson spoke of systems, because migration changes systems. Data architecture distributed by domains speaks of business areas, with a system at the service of each. The two answers clash when one area uses both sides during the migration. The municipality study shows ownership changing over 32 months [@vilminko2019]; we did not find, in this search, one that follows ownership **during** a change of system. *How to investigate:* follow three items through a whole migration, with monthly interviews and the database log side by side. *Threat:* three items from a single organisation do not represent others.

**Can an automatic agreement do without the closing?** Recent distributed databases move pieces between machines without interrupting transactions. Remus, published in 2022, reports migration with no interruption and little effect on performance, through dual execution in a single direction [@kang2022]. The abstract speaks of a database whose two ends are the same product. It remains to be seen how much of this survives when one end is a mainframe with another format. *How to investigate:* measure the minimum pause as a function of the complexity of the translation. *Threat:* a laboratory translator is simpler than a real one.

**How long should the copy back live?** It protects the way back and the forgotten readers, and costs vigilance. The calculation of how long it is worth keeping a way back open is in [aula:reversivel], and that of the whole coexistence, in [aula:dualrun]. Neither includes the risk of the copy itself spreading errors, as in the case of the hospitals. That term is still to be measured.

## What would make this lesson change its advice
- If a study of several migrations showed that two-way synchronisation, with conflict detection, loses less data than a change of owner carried out by ordinary teams, the order of preference would be reversed. The proof says what is possible, and not what people manage to do.
- If the cost of making the old system refuse writes were, in most cases, higher than that of the whole migration, the advice "permission next to the data" would be handsome and useless.
- If the law comes to require correction within a fixed time in every copy, the map of who is in charge stops being good practice and becomes an obligation.

## If you keep four sentences
1. "Who is in charge?" has an answer only with three complements: of which item, for whom and until when.
2. First the old system closes, then the new one opens; in between, nobody writes, and that is protection.
3. The route is a hint; what prevents the error is the side that knows how to refuse.
4. The copy is right only when somebody has read it on the screen where it is used.
