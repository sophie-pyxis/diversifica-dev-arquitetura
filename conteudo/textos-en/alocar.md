# ideia
## "Whose is it?" rolls three questions into one, and they have different answers
In a cost meeting the question sounds like a single one. Watch what happens with four ordinary costs at the Thrush group. The cases are made up.

| Cost | Who caused it? | Who controls it? | Who benefits? |
|---|---|---|---|
| booking machine, on day and night | booking | booking | patients and reception |
| backup of patient records, kept for years | an obligation on the group | platform, which chooses where to keep it | the whole group |
| outgoing traffic for scan images | doctors who open the images outside the network | records, which sets the file size | the doctor's practice |
| forgotten test, created on a night shift | one person, in March | whoever has the password | nobody |

In the first row the three answers nearly match. That is why allocation looks like a record-keeping task. In the other three they come apart, and the same charge changes owner according to the question someone had in mind.

The Brazilian standard for costs in the public sector names this difference. It calls **controllable cost** the cost whose consumption a manager can influence, and non-controllable the cost that cannot be assigned to a manager at that level [@nbctsp34]. The FinOps Foundation speaks of dividing the bill among those *responsible* for each part [@fofalocacao], without saying whether responsible means the one who caused it, controls it or gained from it.

::: definicao Allocation, for this lesson
A rule $a$ that takes each charge $i$, of amount $v_i$, to exactly one destination: an owner on the list $D$ or the special destination $\bot$, read as "no owner". The rule is good when it has four properties:
1. **It closes.** The sum of the destinations, "no owner" included, equals the total charged.
2. **It repeats.** The same data and the same version of the rule give the same result to anyone.
3. **It explains.** Each row says which rule decided it.
4. **It declares the question.** The report says whether owner means cause, control or benefit.
:::

The definition belongs to this lesson. The fourth property is the one most often missing from reports. Without it, two people argue about a number when they disagree about a word.

For FinOps the most useful question is usually **control**: who can change this cost tomorrow? It is the one this lesson uses unless it says otherwise. For setting prices, the question is cause. For splitting a cost that serves everyone, it is benefit, and that conversation is in [aula:showback].

## Direct and indirect describe the measurement, not the thing
A **direct cost** is identified and assigned objectively to a cost object. An **indirect cost** cannot be, and needs a criterion to get there. A **cost object** is whatever you want to know the cost of: a system, a scan, a patient, an area [@nbctsp34].

The consequence goes unnoticed. The same charge changes its nature when the object changes. The 500 in the booking account is direct if the object is the booking system. If the object is each appointment booked, it becomes indirect: no line on the bill says how much it cost to book Mrs Celeste's appointment. The standard says so when it records that the choice of objects affects how costs are assigned, and that the classifications also depend on what it costs to collect the data [@nbctsp34].

A design rule follows. **Before creating tags, write the list of objects somebody will in fact look up.** Each new object turns part of what was direct into something that needs measuring. Asking for cost by system, by environment, by project and by customer at once means asking for four measurements, and the fourth rarely has a reader.

```svg alt="A charge of 500 in the booking account. A solid arrow goes to the object booking system, direct. A dashed arrow passes through a measure and reaches the object one appointment, indirect" legenda="The charge is the same. Follow the two arrows. What changes from one side to the other is the question: for the system, the account answers; for one appointment, a measure is needed on the way."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="98" width="112" height="70" rx="10" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="72" y="128" font-size="20" text-anchor="middle" fill="#facc15" font-weight="700">500</text><text x="72" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">booking acct</text><rect x="260" y="24" width="126" height="64" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="323" y="51" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">the system</text><text x="323" y="74" font-size="15" text-anchor="middle" fill="#34d399">direct cost</text><rect x="260" y="180" width="126" height="64" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="323" y="207" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1 appointment</text><text x="323" y="230" font-size="15" text-anchor="middle" fill="#6aaeff">indirect cost</text><path d="M128 118L252 62" stroke="#34d399" stroke-width="3" fill="none"/><path d="M247 57l12 2-7 10z" fill="#34d399"/><path d="M128 148L252 206" stroke="#6aaeff" stroke-width="3" fill="none" stroke-dasharray="7 5"/><path d="M252 199l8 11-13 1z" fill="#6aaeff"/><rect x="146" y="160" width="96" height="28" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="194" y="180" font-size="15" text-anchor="middle" fill="#e6edf3">measure?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M128 118L252 62"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M128 148L252 206"/></circle></svg>
```

## The order of the rules was already written in an accounting standard
The lesson proposes account first, tag next, and a name for whatever is left. NBC TSP 34, approved by Brazil's Federal Accounting Council in 2021, requires costs to be assigned in a very similar order of priority, whenever that is possible and economically viable. It is in item 54. Put the two side by side:

| Priority in the standard | The equivalent in the cloud | What supports the answer |
|---|---|---|
| assign direct costs | the system's own account | a boundary that does not depend on memory |
| the same | a valid tag on a resource with a single owner | someone wrote it and the list checked it |
| allocate indirect costs by driver, an indicator with a cause and effect relation | hours, reads or gigabytes measured per consumer | a measure of use |
| allocate what remains by a reasonable and consistent basis | an agreed proportion | an agreement |
| waive allocation when it is arbitrary and does not inform | a "no owner" row or a central budget | the honesty to stop |

The middle column is this lesson's reading: the standard is about public bodies, not about cloud. The last row deserves attention. Item 57 says that allocating indirect costs **must be waived** when it is arbitrary and the result does not meet the qualities required of the information [@nbctsp34]. An accounting standard tells you to stop dividing. Anyone who is told that "one hundred per cent allocated" is the natural goal of an organised company can point to that item.

The standard draws another distinction that FinOps tends to lose. Item 22 separates **cost** from **loss**, which is abnormal and unpredictable consumption, and keeps loss out of the cost objects. The test forgotten in March is closer to a loss than to a cost of booking or of records. Pushing it onto one of them makes a service look dearer than it is, for something it never consumed.

It has applied to public sector bodies in Brazil since 1 January 2024. In a company it serves as a reference for method, not as an obligation. It was read on 28 December 2026, in the text published by the National Treasury; check for revisions before using it in a public body.

## An engineer quarrelled with the average in 1910, before you did
Giving each cost a place of its own is an idea more than a century old. Alexander Hamilton Church published a book in 1910 against the habit of pouring all of a factory's overheads into one pot and spreading them as a percentage on wages [@church1910].

His argument starts with an artisan working alone. While he pays rent for the workshop and buys power from a company, he knows three separate costs: time, rent and power. One day he installs an engine of his own. Now he buys gas, oil and repairs. Custom tells him to add everything up and divide it by wages. Church proposes something else: that the artisan treat himself as two people, one who produces and one who supplies power, and that the first keep buying from the second by the unit used [@church1910, p. 25-27]. The cost becomes comparable with what it was before.

This is what a company does when it creates an internal platform. The team that runs the database becomes the power company. The systems buy from it per query, and stop receiving "8% of total infrastructure".

Church took the idea to the whole factory, divided into **production centres**: a machine, a bench, a patch of floor. Each had its own rate. He also noticed what was left over. When a machine stands idle, its cost belongs to no job. He sent that amount to a **supplementary rate**, read separately, and wrote that a high rate represents wasted opportunity, a danger signal [@church1910, p. 185]. Distributing it over the jobs would be possible, he said, and would serve no purpose [@church1910, p. 154].

| Church's factory, 1910 | Cloud, today |
|---|---|
| one pot of overheads over wages | total bill over headcount or revenue |
| production centre with its own rate | account or service with its own cost |
| power supplied by one part of the factory to another | internal platform that measures consumption |
| supplementary rate for idle machines | "no owner" and "idle" rows |

Marta's "no owner" row is a cousin of the supplementary rate. Both measure a problem, and both lose their function when someone spreads them.

Why did the idea not win at the time? A dissertation from the Federal University of Santa Catarina explains, drawing on Johnson and Kaplan, that systems able to follow costs by product line, such as Church's, disappeared after 1910, because working out the resources of each product in complex factories was too expensive for the technology available [@gasparetto1999, p. 11]. The activity-based costing of the 1980s picked up the thread when computers made the sums cheap. Cloud made them cheaper again: the bill already arrives with millions of rows. **The bottleneck left the calculation and moved to the agreement on names.**

## Neighbours that allocation is mistaken for
**Showing and charging.** Allocating says whose it is. Showing ([aula:showback]) takes the number to the person. Charging moves money between budgets. You can allocate well and charge nobody.

**Unit cost.** Allocation gets as far as the system or the team. Dividing by the number of appointments booked is the next step, in [aula:unitario].

**Data format.** A common billing format puts tags in the same column for every supplier. It does not invent the missing tag. That is in [aula:focus].

**Inventory.** Knowing that a machine exists, who patches it and when it retires serves security and operations. The inventory owner and the cost owner are usually the same, and one register is worth keeping. When they differ, the difference is information.

**Responsibility for data.** Whoever answers for the definition of "active patient" may not be the one who pays for the database it lives in. That role is in [aula:donos].

# imagine
## Where the fridge helps
A shelf of your own gets the main point right: the best label is the one nobody has to write. The place already answers. It is the difference between an owner **by position** and an owner **by declaration**.

It is also right about when the problem appears. Nobody discusses the nameless pot on the day it goes in. The discussion comes on Friday, with the smell. An untagged resource also bothers people only at month end, when its creator has already forgotten.

## What it hides
**The pot charges rent.** Forgotten food takes up space and stops there. A forgotten resource costs money every day, and the amount grows in silence.

**The fridge has one door.** Everyone walks past it and sees the pots. In the cloud, resources are created by programs, in the small hours, in regions nobody has opened.

**A pot does not change owner.** Systems do. Booking can pass from one team to another on the 16th, and the month ends up with two owners. The section "Line by line" deals with this.

**No housemate is judged by what they keep.** In a company, the name written on the resource can become an argument against a person. That is why the label carries the name of a team.

# preveja
## Whoever guesses 42% is counting tags
The answer 42% comes from looking only at the tag column: 300 plus 120, out of 1,000. Whoever gets there assumed that label and owner are the same thing. Whoever answers 92% corrected "Record" in their head. They are the two most common prediction errors on this subject, and they point in opposite directions: one ignores what the account already knows, the other adds what nobody confirmed.

The second is more dangerous, because it looks like competence.

## Coverage and correctness are two measures, and only one appears on the dashboard
Coverage answers "how much of the spending has an owner". It does not answer "how much has the right owner". Call coverage $c$, and call $e$ the share of covered spending that went to the wrong owner. What is in fact right is

$$ s = c\,(1 - e) $$

Compare two made-up companies:

| | Coverage $c$ | Error in what is covered $e$ | Truly right $s$ |
|---|---|---|---|
| Company A, which accepts any name | 95% | 15% | 80.75% |
| Company B, with a closed list | 85% | 2% | 83.3% |

Company A shows a better dashboard and knows less. The trouble is that $c$ comes out of the system by itself and $e$ has to be checked. What is not measured tends to be treated as zero.

You can measure $e$ without checking everything. Draw charges with a probability proportional to their amount, and ask whoever runs each one: "is this yours?". Every pound has the same chance of being drawn, so the share of "no" answers estimates the share of *money* wrongly assigned, not the share of rows.

::: demonstracao Why drawing by amount measures money
Let $V$ be the total covered and $w_i = 1$ if charge $i$ has the wrong owner, 0 if not. Drawing charge $i$ with probability $v_i/V$, the chance of getting a wrong one is $\sum_i (v_i/V)\,w_i$, which is the definition of $e$. The average of the answers in independent draws therefore has expected value $e$.
:::

And how many questions are needed? If 60 draws find no error at all, it is still possible, with 95% confidence, for the error to be close to 5%. The sum is $1 - 0.05^{1/60} = 4.9\%$. One afternoon of conversation per quarter gives a limit the dashboard never will.

## Two people rarely choose the same word
Why do "records", "Record" and "record" appear in the same month? The usual explanation is carelessness. An old result points elsewhere.

In 1987, Furnas and colleagues asked people for spontaneous names for objects in five areas related to computers. In every case, the chance of two people favouring the same term was **below 20%**. Their simulations showed that adopting one designer's favourite word leads to failure rates of 80% to 90% in many common situations [@furnas1987].

Do the sum for five teams. They form ten pairs. At 20% per pair, expect two pairs in agreement at most. Divergence is the normal behaviour of people who name things alone. Asking for "more care" does not change that number.

The study's way out is to accept many nicknames for each thing. The table of nicknames in the section "Break it on purpose" is that. The setting changes one piece, though. Furnas wanted the person to *find* a command, and a wrong nickname cost one attempt. Here a wrong nickname charges 120 to the wrong area. So the table accepts **confirmed** nicknames, and the list of official names stays closed.

Golder and Huberman, of HP Labs, studied free tags on a bookmarking site and listed three difficulties: the word with several meanings, the several names for one meaning, and the level of detail, where one person writes "cat" and another "siamese" [@golder2005, p. 2-3]. All three show up on the bill:

| Difficulty | At the Thrush group | What solves it |
|---|---|---|
| several meanings | "portal": the patient's or the doctor's? | a name with one written meaning on the list |
| several names | records, Record, files | table of confirmed nicknames |
| level of detail | "records" and "records-xray" | one key per level: area in one, service in another |

The third is the least noticed. Mixing levels in the same tag produces totals that do not add up, because part of "records" is hidden in "records-xray".

The same study has a result in favour of free tags. For each address tagged, the proportions between words became stable over time [@golder2005, p. 1]. In other words, the crowd converges on a stable *mixture*. For finding a bookmark, a mixture will do. For closing an account, one value is needed.

## Prediction errors that keep coming back
**Assuming the remainder is small because it is few resources.** The challenge in this lesson shows 10% of the resources with 70% of the money.

**Assuming the remainder looks like the rest.** It is the assumption hidden in every split, and the section "Line by line" works out its price.

**Assuming that tagging is a project.** Projects end. Teams are renamed and systems change hands. If 2% of the correct labels go wrong each month, a made-up number, one year later $0.98^{12} = 78\%$ are left.

# rodar
## The whole rule fits in one query, and the query is the minutes of the meeting
The meeting settled four charges out loud. Next month there will be forty thousand. The rule has to be written so that a machine repeats it and Marta can read it. Below is the case with two more rows: a records test that ran *inside* the booking account, for 60, and a booking report that ran in the shared account, for 140. Everything is made up.

The program is in SQL, the language for querying tables. If you have never read it, look at one line only: the one with `coalesce`. It means "take the first value that exists, in this order".

```sql rodar
CREATE TABLE charges (id INT, account TEXT, tag TEXT, amount INT);
INSERT INTO charges VALUES
  (1, 'booking', NULL, 500), (2, 'shared', 'records', 300),
  (3, 'shared', 'Record', 120), (4, 'shared', NULL, 80),
  (5, 'booking', 'records', 60), (6, 'shared', 'booking', 140);
CREATE TABLE accounts (account TEXT, owner TEXT);
INSERT INTO accounts VALUES ('booking', 'booking');
CREATE TABLE names (text TEXT, owner TEXT, checked_by TEXT);
INSERT INTO names VALUES ('booking', 'booking', 'official list'),
  ('records', 'records', 'official list');

CREATE VIEW allocated AS
SELECT c.id, c.amount, k.owner AS by_account, n.owner AS by_tag,
       coalesce(k.owner, n.owner, 'no owner') AS owner,
       CASE WHEN k.owner IS NOT NULL THEN 'account'
            WHEN n.owner IS NOT NULL THEN 'tag'
            ELSE 'none' END AS rule
FROM charges c
LEFT JOIN accounts k ON k.account = c.account
LEFT JOIN names n ON n.text = c.tag;

SELECT owner, rule, count(*) AS rows, sum(amount) AS amount
FROM allocated GROUP BY owner, rule ORDER BY owner, rule;
```

Check the four properties in the definition. **It closes:** the four rows add up to 1,200. **It repeats:** nothing depends on the time or on who ran it. **It explains:** the `rule` column says why each amount is there. **It declares:** the report still has to say that "owner" here means whoever controls.

Two details avoid the most expensive mistakes. The `LEFT JOIN` keeps the charge that found no match. With a plain `JOIN`, the 200 with no owner would vanish and the report would add up to 1,000, with no warning. And the `checked_by` column makes someone sign for each accepted name.

A third trap does not show up here and does in real life: a repeated name in the `names` table. The charge would match both rows and be counted twice. That is why the sum of what was allocated has to be compared with the sum of the bill **every time**, by a program. It is one line, and it catches both mistakes.

## The order matters only where the rules disagree
The test for 60 has two answers: the account says booking, the tag says records. Suppose Enzo has already confirmed the nickname "Record", and run both orders.

```sql rodar
CREATE TABLE allocated (id INT, amount INT, by_account TEXT,
                        by_tag TEXT);
INSERT INTO allocated VALUES
  (1, 500, 'booking', NULL), (2, 300, NULL, 'records'),
  (3, 120, NULL, 'records'), (4, 80, NULL, NULL),
  (5, 60, 'booking', 'records'), (6, 140, NULL, 'booking');

SELECT 'account first' AS "order",
  sum(amount) FILTER (coalesce(by_account, by_tag) = 'booking')
    AS booking,
  sum(amount) FILTER (coalesce(by_account, by_tag) = 'records')
    AS records,
  sum(amount) FILTER (coalesce(by_account, by_tag) IS NULL)
    AS no_owner, sum(amount) AS total
FROM allocated
UNION ALL
SELECT 'tag first',
  sum(amount) FILTER (coalesce(by_tag, by_account) = 'booking'),
  sum(amount) FILTER (coalesce(by_tag, by_account) = 'records'),
  sum(amount) FILTER (coalesce(by_tag, by_account) IS NULL),
  sum(amount)
FROM allocated
ORDER BY "order";
```

The difference between the two rows is 60, exactly the amount of the charge in conflict. This is general.

::: teorema The cost of swapping the order
Let $A$ and $B$ be two partial rules, which answer with an owner or with nothing. The allocations "A, otherwise B" and "B, otherwise A" differ only on the charges where both answer and disagree. The money that changes owner is the sum of the amounts of those charges.
:::

::: demonstracao
Take one charge. If no rule answers, both orders give "no owner". If only one answers, both orders give its answer. If both answer the same, both orders give that owner. What is left is the case where both answer and disagree, and there each order picks its own. Add up the amounts in that last case.
:::

The practical use: **before arguing about which rule comes first, list the conflicts**. If they add up to 60 out of 1,200, the argument is worth 5% and may not deserve a meeting. If they add up to a third, there are systems living in the wrong account, and changing the order would hide the fact. The list of conflicts is a better report than the choice.

Notice that neither order is right by nature. Account first answers "who controls" well, because whoever runs the account can switch the test off. Tag first answers "who caused it" better.

## When one resource serves several, three formulas give three answers
So far each charge had a single owner. Many companies put dozens of programs inside the same machines. The bill charges for the machine, and the machine's tag says "platform". To go further you have to measure inside.

A machine costs 100 a month and has 10 units of capacity. Booking **reserved** 4 and used 2. Records reserved 2 and used 3. The numbers are made up.

| Formula | Booking | Records | Idle |
|---|---|---|---|
| split everything by use, 2 to 3 | 40 | 60 | 0 |
| split everything by reservation, 4 to 2 | 66.7 | 33.3 | 0 |
| the greater of reservation and use, with the rest apart | 40 | 30 | 30 |

The third row follows the OpenCost specification, maintained by Kubernetes practitioners. For processor and memory, it assigns to each workload the **greater** of what was requested and what was used, and defines idle cost as the difference between the cost of the machine and that of the workloads [@opencost].

It makes sense. Whoever reserves stops others from using, so they pay for the reservation. Whoever uses more than they asked for pays for the use. And the 30 left over stays visible, like Church's supplementary rate.

```svg alt="Three bars of 100. By use, booking 40 and records 60. By reservation, booking 67 and records 33. By the greater of the two, booking 40, records 30 and idle 30" legenda="The same machine, in the same month. Compare the dashed part: it exists only in the third bar. The first two add up to 100 and hide that nearly a third stood idle."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M20 230H384" stroke="#64748b" stroke-width="2"/><rect x="36" y="150" width="84" height="80" fill="#6aaeff"/><rect x="36" y="30" width="84" height="120" fill="#34d399"/><rect x="158" y="96" width="84" height="134" fill="#6aaeff"/><rect x="158" y="30" width="84" height="66" fill="#34d399"/><rect x="280" y="150" width="84" height="80" fill="#6aaeff"/><rect x="280" y="90" width="84" height="60" fill="#34d399"/><rect x="280" y="30" width="84" height="60" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><g font-size="17" text-anchor="middle" font-weight="700" fill="#14181d"><text x="78" y="196">40</text><text x="78" y="96">60</text><text x="200" y="169">67</text><text x="200" y="69">33</text><text x="322" y="196">40</text><text x="322" y="126">30</text></g><text x="322" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">30</text><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="78" y="252">by use</text><text x="200" y="252">by reservation</text><text x="322" y="252">by the greater</text></g><rect x="24" y="268" width="13" height="13" fill="#6aaeff"/><text x="43" y="280" font-size="15" fill="#e6edf3">booking</text><rect x="142" y="268" width="13" height="13" fill="#34d399"/><text x="161" y="280" font-size="15" fill="#e6edf3">records</text><rect x="262" y="268" width="13" height="13" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="281" y="280" font-size="15" fill="#e6edf3">idle</text></svg>
```

Each formula also teaches a behaviour. By use, booking can reserve 9 units without paying for them. By reservation, records learns to ask for little and overrun. By the greater of the two, both have a reason to ask for what they use. **Choosing the formula means choosing the habit you want to see next month.** Who pays the idle 30 is another question, the one in [aula:showback].

## Improving one piece can make the total worse
Marta wants to fix the errors one at a time, from the least work to the most. Intuition promises that each fix brings the report closer to the truth. Intuition fails, and two made-up errors show it. The true cost is 600 for booking and 400 for records.

| Situation | Booking | Records | Error in booking |
|---|---|---|---|
| two errors: the test for 60 sits in booking, and a shared database put on records 50 that belongs to booking | 610 | 390 | 10 |
| only the database is fixed | 660 | 340 | 60 |
| the test is fixed too | 600 | 400 | 0 |

Halfway through, the report became six times worse. The two errors had opposite signs and were hiding each other.

::: teorema When a fix helps
Let $S = e_1 + \dots + e_n$ be the error in one owner's cost, with $S \neq 0$. Completely fixing cause $j$ reduces the size of the error if, and only if, $e_j$ has the same sign as $S$ and $|e_j| < 2|S|$.
:::

::: demonstracao
The new error is $S - e_j$. It is smaller in size when $(S-e_j)^2 < S^2$, that is, when $e_j\,(e_j - 2S) < 0$. The product is negative exactly when $e_j$ lies between 0 and $2S$, which is the condition in the statement.
:::

Here $S = 60 - 50 = 10$. The database error is $-50$, of the opposite sign: fixing it alone makes things worse.

Research in cost accounting found the phenomenon at scale. Labro and Vanhoucke simulated two-stage costing systems and reported that partial improvement *usually* raises accuracy, with exceptions when errors of different types offset each other [@labro2007]. In 2025, Meyer and Schmidt repeated a classic simulation study and added a more realistic cost structure, with four levels. In it, a single criterion for the whole factory beat systems with two to four cost pools. Refining little by little could reduce accuracy, and the system's designer ended up stuck in the middle [@meyer2025].

These are simulations of factories, not measurements in the cloud. There is a reason to simulate: in a real company the true cost is never seen in full, and without it the error cannot be measured [@schmidt2023]. The lesson that travels is about method: **record the direction of each known error**, and not only its existence. Two large errors of opposite signs are fixed together, in the same month end, with a notice.

# linhas
## Line 1: what the account boundary buys, and what it charges
"A system's own account decides first." The account wins for three reasons that support each other. It does not depend on someone remembering. It also covers what cannot be tagged. And it usually matches the boundary of permissions: whoever controls the account can switch off what is in it. Cost and control travel together.

The price comes later. Each account brings networks, access, limits and auditing to maintain. Creating a hundred accounts for a hundred systems moves the work from writing labels to managing boundaries. The deciding question is: **would this system need isolation even if nobody looked at the cost?** If yes, the allocation comes free. If not, the separate account is a very expensive tag.

## Line 2: the closed list needs a gatekeeper in the right place
"Accepted owners: booking and records." A list in a spreadsheet is an intention. It becomes a rule when something compares it with reality. There are three places to put the gatekeeper:

| Where it is checked | What happens to the wrong name | What gets through |
|---|---|---|
| when the resource is created | it is refused | whatever is created outside the official path |
| in a daily sweep | someone gets a notice | a day of cost, and ignored notices |
| at month end | it becomes "no owner" | a month of cost and the creator's memory |

The earlier, the cheaper and the more annoying. Blocking a creation at three in the morning, during an incident, is the kind of rule that makes a team invent any accepted value. Leave an emergency exit with a deadline: the value "temporary" is accepted and expires in seven days. How to write that rule in code is in [aula:custocodigo].

Does blocking work? Medicine tested the question in patient record systems, with alerts that stop a prescription until someone corrects or authorises it. A systematic review from 2018 gathered 32 studies. The process improved in 88% of those that measured it, and blocking beat a plain warning in three of four direct comparisons. Eleven studies reported unwanted effects, among them **going around the blocked path** and delays to care. The reports of good experience mentioned heavy involvement of the users and continuous adjustment [@powers2018]. The reading for tags is by analogy: block few things, measure the detours and let the teams correct the rule.

Read your tool's manual before trusting it. AWS tag policies, for example, can prevent an operation that uses a non-compliant value on chosen resource types. The same page warns that **untagged resources are not evaluated** by that policy [@awspolitica]. It stops "Record" and lets the empty one through. Whoever reads only the title thinks they bought both protections. Requiring the tag to exist takes another control. This was read on 28 December 2026.

## Lines 4 and 5: who wins when the tag comes from two places
"Tag records" looks like a fact. In large clouds it is the *result* of a contest. The machine may have one label, its group another, and the subscription a third. Someone has to choose a single value. The FOCUS specification calls this a **finalised** tag, and leaves the method for each supplier to document [@focustags].

Azure offers tag inheritance: what is on the subscription or the group flows down to the usage record. By default the resource's own tag beats the inherited one, and an option reverses that [@azureheranca]. These are two policies with opposite effects:

| Who wins | Good when | Risk |
|---|---|---|
| the resource | teams look after their own labels | an old label copied from another project beats the right register |
| the group or the subscription | the central register is more reliable | a resource lent to another area becomes invisible |

The second is "account first" under another name. Choosing here and choosing in the query of the previous section is the same decision. Take it once, in one place. If the cloud and the query use different orders, the conflicts disappear before anyone can list them.

## The label has a date, and the past changes when nobody gives notice
The Thrush group's decision says that a forgotten tag does not go back in time. Two manuals show how far that holds.

On AWS, a tag has to be **activated** before it appears in cost reports. You can ask for a backfill of up to twelve months. The page explains its reach with an example: if the resource received the tag in June and it was activated in November, the request recovers from June onwards. The earlier months stay without a value, because the tag did not exist on the resource [@awsretroativo]. What was written and not switched on is recovered. What was not written does not come back.

On Azure, inheritance applies to the whole current month. Switched on on 20 October, it updates the records from the 1st **with the tags that existed on the 20th** [@azureheranca]. Think of the portal that changed team on the 16th. The system rewrites the first fortnight with the new owner.

This forces a choice between two truths:

| Report | Question it answers | The portal, with 100 before and 100 after the change |
|---|---|---|
| as it was | who was responsible on that day? | 100 for the old team, 100 for the new one |
| as it is | how much does what each team has today cost? | 200 for the new team |

Both are useful. The first closes with the budget already charged. The second lets you compare the trend after a reorganisation. The mistake is swapping one for the other without saying so. A team that inherits three systems seems to have tripled its spending in the first reading, and seems to have spent a lot since January in the second.

In practice, keep each row of the owners table with a **start date and an end date**, and never delete a row. With that, both readings come out of the same table. And a closed month stays closed: corrections go into the open month, with the explanation next to them.

## Line 6: what is known about what is not known
"Shared account, no tag: 80." The greatest temptation is to split the remainder in proportion to the rest. What that choice assumes can be worked out.

::: teorema The error in splitting the remainder
Let $U$ be the amount with no owner. The split gives owner $k$ the share $p_k$. The true share, unknown, is $q_k$. The error in the cost of $k$ is $U(p_k - q_k)$. The split is right for everyone if, and only if, $p = q$: the remainder has the same make-up as what has already been identified.
:::

::: demonstracao
The report gives $k$ the amount $x_k + U p_k$. The true one is $x_k + U q_k$. The difference is $U(p_k - q_k)$, which is zero for every $k$ exactly when $p_k = q_k$ for every $k$.
:::

On Marta's sheet, $U = 200$ and splitting by spending uses $p = 62.5\%$ for booking. If the whole remainder belongs to records, booking pays 125 that is not its own. The assumption $p = q$ is weakest where it is used most. The remainder is not a random sample of the spending: it gathers what was created in a hurry, by new teams, in tests. Those are the people who do **not** show up well in the rest.

There is an honest alternative that requires no discovery at all. Show the range.

| | With an owner | Could reach |
|---|---|---|
| booking | 500 | 700 |
| records | 300 | 500 |

Each row says: "spent at least this, and at most that". The width of the range is the same for everyone, $U$. When it changes no decision, stop investigating. The exact test for the question "who spends most" is proved in [aula:crawl].

```svg alt="Two horizontal bars. Booking runs from 500 to 700, records from 300 to 500. The solid part has an owner and the dashed part is the remainder of 200. A yellow mark shows the split, 625 and 375" legenda="The solid part is certain. The dashed part is possible. The yellow mark shows where the split puts each area: a point chosen inside the doubt, presented as if it were a measurement."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M88 40V190M168 40V190M248 40V190M328 40V190"/></g><text x="80" y="82" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">booking</text><text x="80" y="152" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">records</text><rect x="88" y="58" width="200" height="36" fill="#6aaeff"/><rect x="288" y="58" width="80" height="36" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><rect x="88" y="128" width="120" height="36" fill="#34d399"/><rect x="208" y="128" width="80" height="36" fill="#17202c" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M338 50V102M238 120V172" stroke="#facc15" stroke-width="4"/><text x="188" y="82" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">500</text><text x="148" y="152" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><text x="338" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">625</text><text x="238" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">375</text><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="88" y="210">0</text><text x="168" y="210">200</text><text x="248" y="210">400</text><text x="328" y="210">600</text></g><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">dashed: the 200 with no owner</text></svg>
```

## The assumption behind the split was tested on 97,000 cases, outside computing
The question "does the remainder look like the rest?" has already been answered with data, on a far more serious subject. Every country records the cause of each death, and some reach the register as ill defined. To compare regions, something has to be done with them. The custom was Marta's: split them in proportion to the known causes.

In Brazil, in 2010, there were 97,314 deaths with an ill-defined cause, 8.6% of the total. The Ministry of Health did more than split them. Teams went to medical records and to families and investigated 30.3% of them. Two thirds of those investigated were given a cause. França and colleagues compared the make-up of that group with the rest [@franca2014]:

| Cause | Among those defined from the start | Among the ill defined later clarified | Ratio |
|---|---|---|---|
| tumours | 17.0% | 9.3% | 0.5 |
| external, such as accident and violence | 13.6% | 9.3% | 0.7 |
| circulatory | 30.6% | 42.4% | 1.4 |
| mental disorders | 1.1% | 6.4% | 5.8 |

The make-ups are not alike. Splitting by the known proportion led to 12,549 deaths from mental disorders. With the *investigated* proportion, the estimate rises to 17,655. The usual split took weight away from exactly what the register already saw poorly.

The reason travels to the cloud as a hypothesis, not as proof. What stays unlabelled stays that way for a reason, and the reason is concentrated in some groups.

The study also teaches a better method than the two Marta discussed. **Investigate a sample of the remainder and use the make-up of the sample to estimate the rest.** If Marta draws ten of the charges with no owner, finds the owner of seven and six turn out to be records, she has a reason to say that the remainder leans towards records. The caveat is the authors' own: it is assumed that the cases not clarified resemble the clarified ones. Those that resist the search may be of another kind. Write "estimated by sample" next to the number, and do not charge anyone by it.

## The cost that has an owner is not the cost that leaves with the owner
One wrong reading of the sheet is missing, perhaps the most expensive. Records appears with 300. The board concludes: "if we close records, we save 300".

Go back to the machine of 100 that serves booking and records. By the formula of the greater amount, records receives 30. If records leaves and the machine has to stay on for booking, the saving is zero. Call an owner's **avoidable cost** the difference between the bill with them and the bill without them.

::: teorema The sum of avoidable costs loses the common part
Suppose that keeping a non-empty group of owners $S$ costs $C(S) = F + \sum_{k \in S} c_k$, where $F$ is a common cost, which exists while anyone is there. With two or more owners, the avoidable cost of each is $c_k$, and their sum is the total minus $F$.
:::

::: demonstracao
With $N$ the set of all owners and at least two of them, removing $k$ leaves a non-empty group. The difference is $C(N) - C(N \setminus \{k\}) = c_k$, because $F$ remains. Adding up, $\sum_k c_k = C(N) - F$.
:::

If $F$ is greater than zero, **no allocation that closes can also be the saving from each one**. Someone receives a piece of $F$ that would not disappear when they left. The model is reduced on purpose. In real life the common part shrinks in steps: when the third consumer leaves, a machine may be switched off.

Keep two columns for decisions to close or migrate: "allocated cost" and "cost that is gone in 90 days". The second also depends on commitments already signed. The subject continues in [aula:compromisso] and in [aula:cortar].

## How much finding the owner of a charge is worth
Looking for the owner costs people's time. Does the charge of 80 deserve an afternoon? Let $v$ be the amount per month, $p$ the chance of finding the owner, $b$ the share of the cost they cut on seeing that they are responsible, $h$ the months the resource would still live and $c$ the cost of the search. Searching is worth it when

$$ p\,b\,h\,v \;\ge\; c \qquad\Longrightarrow\qquad v \;\ge\; \frac{c}{p\,b\,h} $$

With made-up numbers, $c = 300$, $p = 60\%$, $b = 15\%$ and $h = 12$, the minimum is 278 per month. The charge of 80 does not pay for an *individual* search. It pays for the cheap step: switch it off for a week, with notice, and see who complains. It also pays to join a search in bulk, in which one question settles thirty rows.

The formula explains why 100% is an expensive target. The last part of the remainder is made of small charges, with a low $p$. They cost more to identify than they give back.

# quebre
## Coverage of 100% is the target that takes least work to fake
The group's report reached 100% by removing the list. There are at least four routes to the same number, and none requires knowing whose spending it is:

1. accept any text as an owner;
2. create an owner called "general" or "platform" and send the remainder there;
3. split the remainder before measuring coverage;
4. take out of the denominator whatever cannot be tagged.

The fourth is the most elegant. "One hundred per cent of what can be tagged" is a true sentence that may cover half the money. When a target has routes cheaper than the work it stands for, people find them without bad faith, the subject of [aula:goodhart].

A cheap defence: always publish three numbers together. Coverage **by rule**, separating account, tag and split. The error measured by drawing charges. The amount of the "no owner" row, in money. Faking all three at once takes more work than tagging.

And be wary of the benchmark. In the FinOps Foundation's public repository, the allocation page links at least 80% of spending allocated to the entry level [@fofalocacao]. The maturity page of the same repository, discussed in [aula:crawl], gives 50% as a sample for that level. Two official pages, two numbers for the same step. They are conversations between practitioners, not measurements.

## Seven per cent of nameless space: a case from 1992
What happens when the remainder vanishes inside the division? There is an audited case, with amounts, in an unexpected place: universities.

In the United States, the government pays for research and also pays part of the university's overheads, such as buildings, power and administration. To know how much, an allocation is needed. The criterion for buildings is the area used for federal research. In 1992, the audit office of the US Congress examined four prestigious universities and gathered audits of others. The total of improper, questionable or wrongly allocated charges was estimated at about 400 million dollars [@gao1992, p. 16].

One of the four made mistakes when coding its rooms: 7% of the campus space was marked "unassigned". The next calculation ignored that category and distributed 100% of the costs over the remaining 93%. The government paid 680,000 dollars too much [@gao1992, p. 18-19].

Notice that nobody decided to split it. The remainder was spread **by omission**, when the spreadsheet divided by the wrong total. The arithmetic is that of the theorem in the previous section: dividing by 93% raises everyone's bill by $1/0.93 = 1.075$, or 7.5%, in proportion to what they already had. A program of Marta's that filters out the empty rows before working out percentages does the same thing.

The report brings two more lessons that apply without adaptation.

**The scandal and the money were in different places.** Among the items was the depreciation of a luxury yacht, the kind of example everybody remembers. The auditors observed that errors of method, less striking, were potentially far more expensive: at the four universities, about 27 of the 29 million dollars identified came from improper allocation [@gao1992, p. 16-18]. In a cost meeting, the odd resource takes half an hour, and the rule that splits the network between areas passes without discussion.

**The vague rule was used in favour of whoever applied it.** The standard said a room should be assigned to its "predominant" use and did not define the word. One university took predominant to mean two thirds of the time or more [@gao1992, p. 18]. Another used a sample chosen by judgement, of ten buildings, to divide the energy of the whole campus [@gao1992, p. 19]. When allocation moves money, each ambiguity is settled by the one who gains from it.

The remedy the auditors discussed holds for companies too. More detailed rules and more oversight would reduce the abuses and *increase the administrative cost*. One of the universities included 8 million dollars in that year's proposal to improve its accounting. Among the alternatives analysed was a flat rate, the same for everyone: less fair case by case, and much cheaper to run [@gao1992, p. 5]. Perfect allocation has a price, and sometimes the price is higher than the error it corrects.

## Two lists from the same agency, and neither complete
Before asking whose each system is, you need to know which ones exist. In January 2024, the inspectorate that oversees the US tax authority published an audit of the agency's cloud contracts. The procurement area received a list of 67 applications and located the contracts of 24. With help from other areas and nearly three months of searching, they got to 65. The **value** of the contract could be determined for 37, little more than half [@tigta2024, p. 2-5].

The cause has the shape of a tagging problem. The purchasing system had no field that said "this is cloud, and it belongs to this application". People searched for words in the description. The procurement office suggested the cheap fix: write the contract number in the inventory of applications, at the time of purchase [@tigta2024, p. 4]. It is the common key between two registers.

There was an official front door for cloud applications. Of the 34 that had to go through it, none completed all the steps [@tigta2024, p. 8]. The auditors record that the path was routinely bypassed, and that no formal policy made it mandatory. A door without consequences is a suggestion.

And there was a second list, from another area, with 70 applications. The two had 54 in common. Thirteen appeared only on the first and 16 only on the second [@tigta2024, p. 11]. Together they make 83.

How many were missing from *both*? People who count fish in a lake solve this with two catches. If the lists were independent, the second would find, among the applications on the first, the same fraction that it finds of the total: $54/67 = 70/N$. Hence $N = 67 \times 70/54 \approx 87$. The estimate is that about four applications are on no list at all. The sum belongs to this lesson, not to the audit. The assumption of independence is fragile: large applications tend to be on both lists, and that makes the sum *underestimate* what is missing.

The trick is useful on Monday. Ask two areas, separately, for the list of systems that use cloud. Count the ones in common. If the overlap is small, your problem is not the tag yet.

## When the go-between delivers the bill already added up
Not every gap is a missing label. In 2023, the audit office of the US Congress tried to find out how much the Department of Defense paid to take data out of the cloud. The tools existed, one per contract, and none answered for the whole. The Army had an estimate, described by its own officials as a best guess. The Air Force received the amounts from a third party that added everything together, its own administration included, into one overall cost [@gao2023dados, p. 14].

Allocation ends where the bill aggregates. If a reseller or a contractor delivers a total, no internal tag recovers the detail. **The right to receive the original rows is a contract clause**, and it is negotiated before signing. How to ask for it is in [aula:clausulas].

## More accurate cost did not turn into higher profit
The sales argument for allocation is that seeing better leads to deciding better. The most studied relative of that promise is activity-based costing, and the evidence is lukewarm.

Ittner, Lanen and Larcker analysed factories in a snapshot at one moment. Extensive use of the method came with higher quality and improvements in cycle time, and through them with cost reductions. On average, **there was no significant association with return on assets** [@ittner2002]. The study is about correlation: it does not separate the effect of the method from the kind of factory that adopts it.

This does not condemn allocation. It is an instrument, and an instrument does not act. The chain has three links: knowing whose it is, that person being able to change it, that person wanting to change it. Allocation delivers the first. What has been measured about the other two is in [aula:finops].

## Twenty-four years between the law and the report
Brazil's Fiscal Responsibility Law, of May 2000, requires public administration to keep a cost system that allows management to be assessed (article 50, paragraph 3) [@lrf2000]. The text was read in its original publication, on 28 December 2026. A dissertation at the Federal University of Ceará went to see, in 2024, what the states had done. Of the 27 states, counting the Federal District, 24 replied.

| Declared situation | States, out of 24 |
|---|---|
| under study, not implemented | 16 |
| implemented, still being improved | 6 |
| other answers | 2 |

The lack of a dedicated team was named as a difficulty by 79.2%, and a small team by 70.8% [@silva2024, p. 73-82]. The author records that some answers conflict with other sources, and that the sample does not allow generalisation.

What gets in the way is familiar to anyone who has tried to allocate a cloud: structures with no standard, systems that do not talk to each other and nobody with time set aside. A law, a standard and a manual did not replace a person with the task in their diary. In a company, the tagging policy approved by the board meets the same fate when "everyone" looks after it.

Another dissertation, from the University of Brasília, adds an uncomfortable fact about federal bodies that did work out their costs: fewer than half of the answers considered the information relevant and useful for supporting decisions [@souza2022, p. 9]. A number produced with no decision waiting for it goes into the archive.

## Ten years of a cost system: the Central Bank of Brazil
One Brazilian case went further and shows the next step. The Central Bank of Brazil introduced an activity-based costing system. Every month, each employee recorded the percentage of time spent on each activity. A dissertation from the Federal University of Minas Gerais, in 2012, interviewed the bank's managers about its use [@faria2012].

**Where it worked.** The system showed the same activity being done in different places, and management concentrated it in some regional offices [@faria2012, p. 88]. Allocation answered a question someone had.

**Where it got stuck.** The list of cost objects aged. One interviewee said it had been out of date for years and that, almost ten years later, people were thinking about changing it. Activities changed in the units and stayed the same in the system [@faria2012, p. 90]. Another summed up the lack of interest: to the user it does not matter what water, telephones or technology cost, because they are not the one paying [@faria2012, p. 91]. The author concludes that the system met part of the needs and, without more use by managers, risked becoming a bureaucratic routine [@faria2012, p. 117].

These are few interviews, in one institution, and she points out that limit herself. Notice also an effect the account presents as a success: a paid senior post was removed from one regional office because the system showed that the activity was not being done there [@faria2012, p. 88]. For the people recording the hours, the cost form also became an instrument about their own jobs. Data collected for one purpose and used for another changes what people write in it.

The lesson for the owners table is practical. **It has an expiry date.** Book a review every six months, with the question "which names on this list has nobody looked up?", and close, with an end date, those that have no reader.

## Charging someone for what they do not control
The classic principle of responsibility accounting is that nobody should answer for what they do not control. It is Lúcia's objection: "I pay for a mistake that is not mine". It seems beyond dispute, and there is an experiment against the absolute version.

::: debate For the principle
Charging for what the person cannot change creates frustration and teaches them to contest the bill instead of reducing the cost. If booking receives 125 of somebody else's remainder, the rational thing for it to do is argue about how the split is made.
:::

::: debate Against the absolute version
In a decision-making experiment, Zureich also paid participants for factors outside their control, such as the performance of peers. Decisions improved, although the economic incentive was weaker. The explanation tested: a person pays attention only to what seems to relate to their own goal [@zureich2023].
:::

Both sides fit in one rule, which is this lesson's proposal. **Show** booking what it affects without controlling, such as the traffic its requests cause on other people's network. **Assess** booking only on what it controls. Wide information teaches; wide charging breeds resentment. Remember that the experiment used laboratory decisions, not a year's budget.

## Who loses
**Whoever inherits the legacy.** The team that takes over an old system appears as a big spender in the first month. Without the date of the change in writing, the story is told against them.

**Whoever keeps what belongs to everyone.** Platform, security and data become "the largest cost in the company" because the other teams do not appear as consumers.

**Whoever was tagged by name.** Many clouds record who created each resource. Using that field as the owner is quick and breaks in three places. The person leaves, and the cost has no owner. The person who created it was on call, and receives the bill for someone else's decision. And the data starts to say how much each person "spends", which nobody agreed to measure. The AWS documentation recommends keeping sensitive information out of tags [@awsetiquetas]. The owner is a team and a service. The creator field is for one question, asked politely: "do you know what this is?". The legal limits are in [aula:dadospessoastime].

**Whoever pays for the hard rule.** Blocking an untagged resource protects the report and can hold up an urgent repair. The emergency exit with a deadline exists because of that person.

## What the evidence supports today
| Claim | What exists | Confidence |
|---|---|---|
| the remainder has a different make-up from the rest | 97,000 death records, with investigation | high in the case, medium by analogy |
| people name the same thing in different ways | a study of five areas, repeated in web tags | high |
| improving part of the allocation can worsen the result | costing simulations, with a replication | medium, by analogy |
| spreading the remainder by omission distorts amounts | an audit with amounts | high for the case |
| blocking the mistake at the source works better than warning | review of 32 studies in patient records | medium, by analogy |
| when allocation moves money, the vague rule is exploited | audits in dozens of universities | medium to high |
| more accurate cost raises profit | correlation with no average effect on returns | low |
| going past 80% coverage improves decisions in the cloud | we found no study with a comparison in this search | none |

# agora
## An allocation policy that fits on one page
Take this, filled in, to the next meeting. The example is from the Thrush group, with made-up numbers.

| Field | Filled in | Why it is here |
|---|---|---|
| "owner" means | the team able to switch the resource off | without this, each person reads a different question |
| cost objects | system and environment, and nothing else for now | each new object needs measuring |
| order of the rules | account, tag, measurement, no owner | it changes only what is in conflict |
| list of owners | 14 names; changes on request, answer in 2 days | a slow gatekeeper gets bypassed |
| nicknames | accepted when someone on the team confirms, with a date | corrects without guessing |
| change of owner | start and end date; a closed month does not change | both readings come out of the same table |
| untagged resource | refused at creation; "temporary" lasts 7 days | protects whoever is on call |
| remainder | its own row, with a person and a date | the remainder is a measure |
| check | 60 charges drawn by amount, every quarter | measures correctness, not coverage |
| stopping rule | charges below 278 a month get no individual search | the last piece costs more than it returns |

**When not to use it.** A company with two systems and one person who knows both is fine with a list on paper. If the contract prevents any change until the end of the year, allocating now helps you negotiate, not save. And if nobody can name the decision waiting for the number, start with the decision.

## Five questions that find the owner faster than the dashboard
1. "If I switch this off on Tuesday at ten, who calls me?"
2. "Who gets the alert when this goes down?"
3. "Which repository holds the file that created this resource?"
4. "What other resource talks to it?"
5. "Who was on call the day it was created, and what was happening that day?"

The first two look for whoever controls it. The third and fourth look for the system. The fifth looks for the story, and works only with people who are not afraid of the answer.

## Four weeks from a standing start
| Week | What to do | How to know it is done |
|---|---|---|
| 1 | Write the question and the cost objects. List the accounts and give an owner to those that have only one. | coverage by account is published |
| 2 | Sort the spending with no owner from largest to smallest. Ask about the first twenty rows. | each has an owner, a switch-off date or the words "not found" |
| 3 | Build the table of nicknames with whoever runs the systems. Run both orders and list the conflicts. | someone has signed for each nickname |
| 4 | Turn on refusal at creation in one test account, with the seven-day exit. Draw 60 charges. | there is a first error figure |

The order has a reason. The first two weeks give results without asking engineering for anything beyond a conversation. Refusal at creation, which annoys people, arrives when there is already a useful report to show in return.

## Exercises, from basic to qualifying
::: exercicio 1. Direct for whom?
A database of 900 a month sits in the records system's account. Say whether the cost is direct or indirect for: (a) the records system; (b) X-ray records, one of four types; (c) the whole group. What would it take to make (b) direct?
:::
::: solucao
(a) Direct: the account identifies it. (b) Indirect: the bill does not separate by type. (c) Direct: everything belongs to the group.
Making (b) direct would take one database per type, with its own account or tag. It is usually a bad idea: you spend on separation what you would gain in clarity. Measuring reads by type and using them as a driver costs less and answers well.
:::

::: exercicio 2. The price of the split
Booking has 600 and records 200 with an owner. The remainder is 200. (a) How much does splitting by spending give each area? (b) Later it turns out that 150 of the remainder belonged to records. What was the error? (c) Write the honest range for each area.
:::
::: solucao
(a) $p = 600/800 = 75\%$. Booking receives 150 and records 50. The report says 750 and 250.
(b) The truth is 650 and 350. Booking paid 100 too much and records 100 too little. By the formula: $U(p-q) = 200\,(0.75 - 0.25) = 100$.
(c) Booking from 600 to 800, records from 200 to 400. Notice that the ranges do not overlap: booking spends more in any scenario. For the question "who spends most", the remainder did not even need investigating.
:::

::: exercicio 3. How much of what is covered is right?
Coverage is 92%. You draw 40 charges by amount, and 3 have the wrong owner. Estimate the share of total spending with the right owner. What care does the sample need?
:::
::: solucao
The estimated error is $3/40 = 7.5\%$. The right share is $0.92 \times 0.925 = 85.1\%$.
Forty draws give a wide estimate. Assuming independent draws, the deviation is $\sqrt{0.075 \times 0.925/40} = 4.2$ points. The real error may be near 2% or go past 15%. Another care: people may answer "it is mine" to end the conversation. Ask them to show where the resource is used.
:::

::: exercicio 4. Which fix first?
The error in a team's cost is the sum of three causes: $+90$, $+10$ and $-70$. (a) What is the error today? (b) Which single fix helps? (c) Which pair of fixes should go together?
:::
::: solucao
(a) $S = 30$. (b) By the theorem, a cause helps if it has the sign of $S$ and a size below 60. Only $+10$ qualifies: the error goes to 20. Fixing $+90$ leads to $-60$, and fixing $-70$ leads to $+100$.
(c) $+90$ and $-70$ together leave the error at 10. Alone, each makes the report worse. The other pairs leave $-70$ and $+90$. If all three causes can go, the error is over.
:::

::: exercicio 5. The split with the smallest worst case
There are $n$ owners and a remainder $U$ of unknown make-up. You want shares $p_1, \dots, p_n$ that make the largest possible error, over all owners and all make-ups, as small as it can be. Find $p$ and the error. Then say why not to use the result.
:::
::: solucao
The error of owner $k$ is $U\,|p_k - q_k|$, with $q_k$ between 0 and 1. The worst case is $U\max(p_k, 1-p_k)$. If $n \ge 2$, some $p_k$ is at most $1/n$, and for it $1 - p_k \ge 1 - 1/n$. So no choice guarantees less than $U(1-1/n)$. The equal split, $p_k = 1/n$, reaches that value, because $1 - 1/n \ge 1/n$. So it is optimal in the worst case.
With two owners, the guarantee is to be wrong by at most half the remainder. With five, 80%. It is a guarantee too weak to charge anyone by, and the best there is. The useful conclusion is that **no formula replaces the missing information**. Showing $U$ tells the truth with zero error.
:::

::: exercicio 6. Qualifying exam: the Jatobá tour operator
Fictional data, in conflict on purpose. The bill is 800,000 a month. The dashboard shows 94% coverage. The product director says the number is excellent. The reservations team says it receives "other people's things". You find that 31% of the spending is covered by the value "platform", that a draw of 50 charges found 9 with the wrong owner, and that the company reorganised its teams two months ago without recording dates. Finance wants to start *charging* the areas next quarter. The platform team has three people. Write the recommendation on one page.
:::
::: solucao
**What the numbers say.** Of the 94%, 31 points are the label "platform", which may be a true owner or a dumping ground. That leaves 63% linked to product teams. The error found in the draw is $9/50 = 18\%$ of what is covered, so the share with the right owner is near $0.94 \times 0.82 = 77\%$, with a wide margin. The draw does not say whether the errors are in "platform" or in the teams; ask that first. The undated reorganisation explains some of the errors and makes any comparison with last year misleading.

**Defensible answer A: show now, charge later.** Publish one quarter of reports without moving money, with the right to contest within ten days. Open up "platform" into consumers, starting with the three largest items. Rebuild the owners table with dates. Charge only when the error in the draw falls below an agreed limit, such as 5%. In favour: charging with an 18% error turns each team into an auditor of the method. Against: finance waits, and some teams respond only when money is involved.

**Defensible answer B: charge now for what is direct.** Move into the budgets whatever sits in a separate account, where the error is smallest, and keep the rest in a central budget. In favour: it creates interest without injustice. Against: it rewards whoever lives in the shared account, who still does not pay.

**What decides.** How much of the spending is in separate accounts. If it is more than half, B can go ahead alone. If it is a fifth, B charges few people and A is better.

| Criterion | Points |
|---|---|
| separates coverage from correctness and redoes the sum | 2 |
| treats "platform" as a question, not as an owner | 2 |
| links the errors to the reorganisation and asks for dates | 2 |
| distinguishes showing from charging | 1 |
| proposes an error limit with a check | 1 |
| considers that there are three people | 1 |
| says what would change their mind | 1 |

Points are lost for proposing to reach 100% before anything else.
:::

## A research project that fits in one semester
**Question.** Does refusing resources without a valid tag at creation raise the share of spending with the *right* owner, or only the coverage?

**Method.** Choose accounts within one company and draw the week in which blocking is turned on in each. Measure before and after, using the accounts still waiting as the comparison.

**Data.** Two measures per week: coverage, which comes from the system, and correctness, by drawing charges by amount, checked by someone who does not know whether blocking is already on. Also count the use of the value "temporary" and of values repeated too often.

**What to expect.** If coverage rises and correctness falls, the rule taught people to write any accepted name. That result would be useful and publishable.

**Threats to validity.** Teams move resources between accounts to escape the blocking. The check may teach by itself. One company does not represent the others.

**Ethics.** Record teams, never people. Agree that the result does not enter performance reviews.

# lembrar
## The debate: allocate everything, or stop at what is direct?
::: debate For allocating everything
A cost with no owner has nobody to reduce it. Price, margin and comparison between units need the whole cost. NBC TSP 34 itself recommends full costing when comparing the final cost of different bodies, so as not to underestimate what each one consumes (item 42).
:::

::: debate For stopping earlier
Beyond a certain point, each extra pound is distributed by convention. The same standard waives arbitrary allocation (item 57) and recommends direct costing in the early stages (item 37). Whoever receives a conventional number argues about the convention, and the spending stays the same.
:::

This lesson's position: the answer depends on the decision. To **change usage**, stop at what someone controls and leave the remainder in view. To **compare or set prices**, allocate everything and write the method next to it. These are two reports. The expensive mistake is using the second to charge for the first.

## What is still not known
::: aberto How much error is there in cloud allocations?
**Why it is open.** The audits we read show bodies without complete data on their own cloud spending [@gao2023dados, p. 14-15]. Coverage is published. Correctness we did not find measured in any company in this search.
**How to investigate.** Drawing by amount in several companies, with the same question and the same proof of use.
**Threat.** Those who take part already trust their own house.
**What would change the conclusion.** An error below 2% in almost all of them would make half the precautions in this lesson useless.
:::

::: aberto Does refining little by little make things worse in the cloud too?
**Why it is open.** Meyer and Schmidt showed the effect in simulated factories, with a specific cost structure, and other studies of the same kind treat the link between design and error as dependent on the environment [@meyer2025; @balakrishnan2011].
**How to investigate.** Repeat the simulation with cloud costs: a few huge charges, many small ones, part divided between consumers.
**Threat.** The result depends on the distribution chosen. Use real bills with identities removed.
**What would change the conclusion.** If refining always helps with cloud data, following the order from largest to smallest is enough.
:::

::: aberto Whose is the spending an AI agent decided to make?
**Why it is open.** A paper from November 2026, not yet peer reviewed, argues that a tag identifies a team or a workload, not the transaction that triggered the call, and that the bill does not contain the missing data [@acharya2026, p. 3-4].
**How to investigate.** Record the chain of calls with an identifier of the original request and compare three possible owners: who asked, who programmed, who operates.
**Threat.** The record of the chain may hold personal data about whoever asked.
**What would change the conclusion.** If the three owners coincide in almost all the spending, today's tag is enough.
:::

## Four ideas to take away
**Owner of what?** Cause, control and benefit are three questions. Write down which one the report answers.

**Coverage is not correctness.** One comes from the dashboard, the other from asking. Ask with a draw by amount.

**The remainder is a measure.** Spread out, it becomes an error in somebody's bill. In view, it says how much is still unknown.

**Fix errors of opposite signs together.** Note the direction of each error, and give notice when a number is going to get worse before it gets better.
