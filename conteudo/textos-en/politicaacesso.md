# ideia
## A policy answers questions, and the sentence is only a way of writing it down
Put the paper aside and look at what it does. Someone arrives with a request: who they are, what they want to see, what they want to do with it, at what moment. The policy returns one of two answers, yes or no. Rute's sentence is a short way of storing hundreds of those answers.

::: definicao Access policy, in this lesson
A function that receives a request and returns yes or no. The request has four parts: the **role** of the person asking, the **field** requested, the **action** (see, change, delete, export) and the **moment**. The **purpose** travels with the rule as its justification: it explains why the answer is what it is and helps to judge whether it is still a good one, but the system cannot observe it.
:::

The definition belongs to this lesson, and its last sentence matters most. The practice's system knows that Caíque is in reception and that he asked for a phone number. It does not know whether Caíque is about to confirm an appointment or ring an ex-girlfriend. The distance between the purpose as written and the purpose as practised is the subject of [aula:lgpd]. Here the consequence is practical: role, field, action and date are tested beforehand; purpose is checked afterwards, by reading the record and talking to people.

Think too about what the definition leaves out. "Customer data is confidential" is a value, not a policy, because no request gets an answer from it. The same goes for "Handle data with care". Here is a good examination for any twenty-page document: pick a real request from yesterday and see whether two people, reading the text separately, reach the same answer.

## Three layers that all get called "the policy"
NIST, the standards institute of the United States, separates two things that meetings mix up. The **natural language policy** is the requirement written for people: it says who may see what and in which circumstances. It can be ambiguous, and it cannot always be enforced directly by a machine. Someone has to translate it into a policy that the mechanism carries out [@nist162, p. 12].

Bauer and colleagues listened to thirteen people who managed access to files or doors in five organisations and found the same split, this time between human beings. Some people formulate the **intended** policy, and others turn it into the **implemented** policy. In most cases they are not the same person. The one who decides knows what the rule should be and can barely see how it stands. The one who implements can touch everything and often does not know why [@bauer2009, p. 901-902].

Put the two observations together and three layers appear, each with its own way of failing:

| Layer | At the practice | Who looks after it | How it fails |
|---|---|---|---|
| What is wanted | "Nobody pries into anybody's life" | Rute and the team | Nobody writes it, or they write a value that gives no answer |
| What was written | The three rules on the sheet | Rute | The sentence says more, or less, than was wanted |
| What the system does | The permissions ticked on the screen | Whoever configures the program | The screen was changed and the sheet was not, or the reverse |

The test in the first pass compares the second layer with the third. Reading aloud, with Caíque listening, compares the first with the second. They are two different examinations, and neither replaces the other. A policy can pass every test and be wrong, because the tests were written from a sentence that did not say what was wanted.

## Where the phrase "role sees field" came from
The idea of giving permission to the role, and not to the person, was formulated for companies and civil bodies in the early 1990s. David Ferraiolo and Richard Kuhn, of NIST, argued that the military model of the day answered the wrong question. It cared about keeping secret information from flowing down to people with lower clearance. A hospital or a bank cares about something else: who may perform which operation on which information [@ferraiolo1992].

Their proposal fits into three rules. A person acts only through a role. They can use only a role for which they were authorised. And the role does only what was authorised for it [@ferraiolo1992]. The convenience is plain anywhere with staff turnover: when Olívia leaves, Rute removes one name from one role, instead of hunting for scattered permissions.

Sandhu and colleagues gave the idea the form that became the reference and recorded the fact that makes it economical. The permissions of a role change slowly. The people inside it change fast [@sandhu1996]. So it is worth thinking hard about the rule and making the change of names cheap.

Notice what the role hides. It assumes that everyone in reception does the same thing. When that assumption breaks, two paths open, and both have a price. The first is to create more roles: morning reception, reception that takes payments, reception in training. The second is to add conditions to the role, such as the time of day or a link with the case. Gustavo Motta took the second path in his thesis at the University of São Paulo. His model combines the role with information from the moment of access, and it was in routine use at the city's Heart Institute by about 2,000 people [@motta2004].

## Why silence means no
Rule 3 at the practice has a pedigree. In 1975 Jerome Saltzer and Michael Schroeder, of MIT, gathered eight principles for protecting information in computers. One of them says to decide by permission and not by exclusion: the normal state is to have no access, and the system lists the conditions under which it is granted. They credit the suggestion to E. Glaser, in 1965 [@saltzer1975].

Their argument is about what happens when someone **makes a mistake**, which is why it has aged well. In a system that lists permissions, an oversight denies something to a person entitled to it, and that person complains. In a system that lists prohibitions, an oversight releases something to a person who should not have it, and normal use reveals nothing [@saltzer1975]. The same slip produces a visible nuisance in one case and an invisible exposure in the other.

That observation can be turned into something stronger. Let $N$ be the set of accesses the work needs and $P$ the set the policy permits. What is lacking is $N \setminus P$, whatever is in $N$ and not in $P$. What is in excess is $P \setminus N$.

```svg alt="Two overlapping circles. On the left, what the work needs and the rule does not grant: a complaint. In the middle, work gets done. On the right, what the rule grants without need: silence" legenda="Lack has someone to complain about it. Excess has nobody, so it grows unnoticed."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="150" cy="130" r="92" fill="#6aaeff" fill-opacity=".16" stroke="#6aaeff" stroke-width="2.5"/><circle cx="250" cy="130" r="92" fill="#facc15" fill-opacity=".12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 5"/><text x="100" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">needed</text><text x="300" y="26" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">granted</text><text x="200" y="126" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">work</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#34d399">gets done</text><text x="104" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">lack</text><text x="104" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">complaint</text><text x="297" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">excess</text><text x="297" y="146" font-size="15" text-anchor="middle" fill="#fb8b8b">silence</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Only a refusal test finds the excess.</text></svg>
```

::: teorema Correcting only on complaint never reduces the excess
Suppose the policy is changed only when someone gets a no and complains, and that the change adds the access requested. If $N$ does not change, the excess $P \setminus N$ never shrinks.
:::

::: demonstracao
Each change replaces $P$ with $P \cup \{a\}$, where $a$ is the access requested. An access that was in $P$ and outside $N$ is still in $P \cup \{a\}$ and still outside $N$. So every element of the old excess belongs to the new excess. If $a$ was not needed, the excess even grows. Repeating the step, the excess never gets smaller.
:::

The proof is one line long, and its conclusion changes a routine. An organisation that settles access through support tickets, with excellent service and happy people, walks in one direction only. To come back, it needs something that does not begin with a complaint: a test of refusal, an end date, a review. The three things on Rute's sheet exist for that reason.

If $N$ shrinks, because someone changed jobs, it is worse: the excess grows without anyone having touched the policy.

## Rule or standard: an old argument in law
Rute could have written a single sentence: "each person sees what they need for their work". It looks shorter and fairer. Why is it not better?

Law has long argued about this under other names. A **rule** fixes the content beforehand: 80 kilometres an hour. A **standard** leaves the content for later: "a speed compatible with safety". Louis Kaplow analysed the choice as a matter of cost. Rules are usually more expensive to write. Standards are usually more expensive to use, because each person has to interpret them before acting and whoever judges has to interpret them again. When finding out the answer before acting is cheaper, behaviour tends to follow what was written [@kaplow1992].

From this comes a decision criterion that suits the practice. Whatever happens many times a day deserves a rule: the cost of writing it once is spread over hundreds of requests. Whatever happens once a year, and never in the same way, deserves a standard with the name of the person who decides: "requests that are not on the list go to Rute, who replies in writing". A good policy has both parts. One made only of rules has to guess the future. One made only of standards forces Caíque to be a judge at eight in the morning.

The computer pushes towards the rule, because only the rule can be applied without a person in the middle. That push is useful and carries a risk: turning into a hard rule a situation that called for judgement, for no better reason than that a rule is what fits on the screen.

## Five neighbours that answer a different question
- **Identification** asks whether the person asking really is Caíque. The policy assumes that this answer has already arrived correct. A shared password defeats the policy without touching it.
- **Authorisation in the application** is the piece of program that asks the question before each operation. The technical care is in [aula:autorizar].
- **The record** says what happened. It prevents nothing, and without it there is no way to check the purpose.
- **Delegated authority** says who may accept a risk or approve an exception. It is in [aula:alcada].
- **The data owner** says who answers for the rule. It is in [aula:donos], and the separation between approving, carrying out and checking is in [aula:donosdados3].

# imagine
## The pass gets the format right and misleads about three things
The theatre pass gets the main point right. The information that decides is written on it, the person at the door does not need to know the holder, and the date makes access end by itself. It also gets the amount of text right: nobody reads twenty pages in the wings.

It misleads, first, about **copying**. Someone who walks onto the stage and leaves does not take the stage away in a pocket. Someone who sees a list of phone numbers can photograph it. With data, granting access for a day and handing over a copy for ever can be the same gesture. That is why the action is part of the rule: "see on screen, one at a time" and "export the list" are different permissions, even when the field is the same.

It misleads, next, about the **door**. The theatre has one. Data usually has several: the system screen, the monthly report, the backup, the spreadsheet somebody downloaded, the message with a photo of the record. Saltzer and Schroeder ask that every access to every object be checked [@saltzer1975]. The policy on the sheet holds where someone put it into practice. Before celebrating the tests, list the doors and write next to each whether it goes through them.

And it misleads about **adding up**. In the theatre, access to the corridor does not reveal what is in the dressing room. With data, two innocent permissions can reveal a third thing. Reception sees the diary, and the diary says "follow-up after chemotherapy". Nobody gave reception the animal's history, and it read it in the title of the appointment. A rule written field by field cannot see this. Whoever writes it has to ask what can be discovered by putting the permitted fields together.

The theatre also hides one person: the one being seen. On stage, the audience pays to look and the artist agrees. The cat's owner does not know who opened their record. An access policy is written by whoever keeps the data, for whoever uses the data, about someone who is not in the room.

# preveja
## Caíque's slip has distinguished relatives
Caíque read the no as a fault. It was not carelessness: a refusal tends to look like a failure to someone trying to work. The slip returns, in other forms, in studies with experienced people.

**We predict that prohibitions have to be written down.** Philip Inglesant, Angela Sasse and colleagues studied people who manage scientific computing resources and needed to say who could use what. Earlier studies by the same team had already shown a common stumble: someone used to allowing and forbidding explicitly does not know what to do with a system in which everything unwritten is already denied. The result is policies with unnecessary parts, or policies that leave out a group that should get in [@inglesant2008, p. 79]. At the practice, this shows up as the urge to write "reception does not see the tax number". The sentence changes no answer. It is useful as a test and not as a rule.

**We predict that one big word says the same as several small ones.** In the same study, seventeen people without security training wrote policies in controlled sentences, in the style of "Owners can read from Name". Fifteen reached a correct policy for the simple scenario within 45 minutes and ten attempts. One recurring mistake was to declare the whole database as the thing being protected, when the policy was about the fields inside it. The authors note the risk: with a category that is too broad, a person may give away more authority than they intend [@inglesant2008, p. 84-85]. It is the same swap that, in the section "Break it on purpose", turned "phone number" into "everything about the owner".

**We predict the effect of each rule read by itself.** When several rules cross, the list does not show the result. Robert Reeder and colleagues compared the permissions screen in Windows XP, organised as a list of rules, with a grid that showed the final effect for each person and file. With 36 participants, the grid was far superior across a broad range of tasks [@reeder2008]. The table you will meet in "Watch it unfold" uses that lesson: rules are written as sentences and checked as a grid.

**We predict that whoever grants access knows what they are granting.** Pooya Jaferian and colleagues interviewed twelve security professionals in large organisations. One of them described what happens when a manager receives the list of permissions of someone joining the team: the manager does not understand the codes, and so guesses at what seems to make sense or replies that everything is needed [@jaferian2014, p. 303]. The request was approved, and nobody decided anything.

**We predict that whoever gets round the rule means harm.** Ross Koppel and colleagues observed and listened to hundreds of healthcare workers and found dozens of ways of getting round access control. Their conclusion is that these were not intruders but people trying to do their work in spite of the barriers [@koppel2015]. If you predict malice, you tighten the rule. If you predict work, you ask what the rule is preventing.

::: limite What these studies allow us to say
These are small groups or particular situations: 17 and 36 participants in a laboratory, 12 and 13 people interviewed, hospitals observed at close quarters. They show that the slips exist and what they look like. They do not measure how often they would happen in a Brazilian practice with six people.
:::

# rodar
## Rute's sheet became a table of twenty boxes
To know what the three tests prove, you have to see everything anyone could ask. Put four roles in the columns (reception, vet, trainee, accounts) and five fields in the rows (phone, tax number, address, history, charge). That makes $4 \times 5 = 20$ possible questions, for the action of seeing alone and for today alone. The three rules answer them all: yes in two boxes and no in eighteen.

```svg alt="Table of five fields by four roles. Only reception with phone and vet with history say yes. Three boxes have a yellow border: reception with phone, reception with history and trainee with phone" legenda="Each box is a question someone can ask the system. The yellow border marks those with a test. The vet's yes has no test."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="137" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">reception</text><text x="209" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">vet</text><text x="281" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">trainee</text><text x="353" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">accounts</text><text x="96" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">phone</text><rect x="104" y="36" width="66" height="36" rx="5" fill="#0f2a21" stroke="#facc15" stroke-width="3"/><text x="137" y="60" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">yes</text><rect x="176" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="248" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="281" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="320" y="36" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="96" y="102" font-size="15" text-anchor="end" fill="#a9b7c6">tax no.</text><rect x="104" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="176" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="248" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="320" y="78" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="102" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="96" y="144" font-size="15" text-anchor="end" fill="#a9b7c6">address</text><rect x="104" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="176" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="248" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="320" y="120" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="144" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="96" y="186" font-size="15" text-anchor="end" fill="#a9b7c6">history</text><rect x="104" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="137" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="176" y="162" width="66" height="36" rx="5" fill="#0f2a21" stroke="#33415a" stroke-width="1"/><text x="209" y="186" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">yes</text><rect x="248" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="320" y="162" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="96" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">charge</text><rect x="104" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="137" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="176" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="209" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="248" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="281" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="320" y="204" width="66" height="36" rx="5" fill="#17202c" stroke="#33415a" stroke-width="1"/><text x="353" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="104" y="254" width="20" height="16" rx="3" fill="none" stroke="#facc15" stroke-width="3"/><text x="133" y="268" font-size="15" text-anchor="start" fill="#facc15">tested on Rute's sheet: 3 of 20</text></svg>
```

The table has a distinguished relative. It is the access matrix that operating systems research has used since the 1970s, with people or programs on one side and objects on the other [@hru1976]. And it shows at once two things that the sheet did not. Rule 2, the vet's, has no test at all. And of the eighteen noes, only two were checked.

## What three tests let through
One way to measure the strength of a test is to damage on purpose the thing it examines and see whether it notices. This is called mutation testing. The program below creates every policy that differs from Rute's sheet in a single box, twenty in all, and counts how many pass the tests unnoticed.

```python rodar
roles = ["reception", "vet", "trainee", "accounts"]
fields = ["phone", "tax number", "address", "history", "charge"]
rule = {("reception", "phone"), ("vet", "history")}
cells = [(r, f) for r in roles for f in fields]
three = [("reception", "phone"), ("reception", "history"), ("trainee", "phone")]


def passes(policy, tests):
    return all((t in policy) == (t in rule) for t in tests)


def measure(name, tests):
    wide = narrow = 0
    for cell in cells:
        wrong = rule ^ {cell}
        if passes(wrong, tests):
            wide += cell not in rule
            narrow += cell in rule
    print(f"{name}: {len(tests)} tests, missing", f"{wide} wide and {narrow} narrow")


measure("Rute's sheet", three)
measure("With rule 2", three + [("vet", "history")])
measure("Whole table", cells)
wide_rule = rule | {("reception", "tax number"), ("reception", "address")}
print("Does everything about the owner pass?", passes(wide_rule, three))
print("Policies that pass the sheet:", 2 ** (len(cells) - len(three)))
```

With the three tests, 17 of the 20 wrong policies get through: 16 wide ones, which show something extra, and 1 narrow one, which takes the history away from the vet. A fourth test, the vet's yes, closes the narrow one. No added test of the yes kind would close the 16 wide ones, because their mistake lies in the boxes nobody asked about.

The second-to-last line is the most serious. The policy "everything about the owner", the one from the section "Break it on purpose", passes the three tests on the original sheet. It falls only to the tax number test, which was added later. The first pass repaired the mistake it already knew about.

::: teorema How many policies a set of tests cannot tell apart
Take a table with $n$ yes-or-no boxes and a set of $k$ tests, each on a different box. There are exactly $2^{\,n-k}$ policies that give the expected answers to the $k$ tests.
:::

::: demonstracao
A policy is a choice of yes or no for each of the $n$ boxes. Passing the tests fixes the answer in $k$ boxes. The other $n-k$ remain free, with two choices each, and the choices are independent. The total is $2^{\,n-k}$. A single policy remains only when $k = n$.
:::

For the practice, $2^{17} = 131,072$ different policies would pass the three tests. One of them is the one Rute wrote.

The practical conclusion is less dramatic than the number. The whole table has twenty boxes, and the expected answer for each is already decided by the rule. In a practice, everything can be tested in half an hour. NIST describes this idea for larger systems: test every combination of the attributes **on which the decision depends**, and only those, which covers all the positive cases and all the negative ones without walking through the entire universe [@nist192, p. 37]. If the rule does not look at the cat's age, the cat's age stays out of the test.

## Adding a rule only widens, and that is good news
One property of Rute's sheet goes unnoticed. All its rules are permissions, and the rest is denied. In that format, the order of the rules does not matter.

::: teorema In a list made only of permissions, order is irrelevant and adding never restricts
If each rule $r_i$ releases a set of requests $S_i$ and everything else is denied, the policy releases $S_1 \cup S_2 \cup \dots \cup S_m$. Changing the order of the rules does not change the result, and adding a rule never turns a yes into a no.
:::

::: demonstracao
A request gets a yes when at least one rule releases it, that is, when it belongs to the union. The union does not depend on order. Since $A \subseteq A \cup B$, joining the set of a new rule keeps every request that was already released.
:::

Two consequences follow for reviewing a change. If Helena adds a rule, it is enough to examine what it newly releases: nothing that worked has stopped working. If Helena wants to **reduce** an access, adding a sentence will not help. A sentence that already exists has to be altered.

The picture changes when the sheet mixes permissions and prohibitions. "Reception sees the owner's data" and "reception does not see the tax number" disagree about the tax number, and someone has to say which wins. In some systems the first rule on the list wins, in others the last, and in others the prohibition always prevails. The Cedar language, created at Amazon, chose the third way, and its authors proved with a proof assistant that a satisfied prohibition always prevails and that, without an explicit permission, the request is denied [@cedar2024, p. 12]. In that design, order does not matter either. In a "first one wins" system, swapping two lines changes the policy, and nobody who reads the sentences notices.

For a sheet read by people, this lesson's recommendation is more modest: write only permissions, with small fields. Keep the prohibitions for the list of tests. If a prohibition has to stand above everything ("nobody exports the whole database"), put it in a separate place, at the top, and keep such prohibitions few enough to count on your fingers.

## Time is a column too
The table of twenty boxes is a photograph of today. June and July are different tables: on 30 June the trainee sees the phone number; on 1 July they do not. Each end date cuts the calendar into two pieces, and mistakes live at the join. Does "until 30 June" include the 30th? Until what time? In whose time zone? One test on the day and one on the day after cost little and settle the doubt, because they oblige someone to choose the answer.

There remains the access that nobody ends. Imagine a fictional network with several practices, in which two people change jobs or leave each month, and each leaves three permissions behind. That is six new leftovers a month. The network carries out a review from time to time.

```python rodar
def leftovers(gap, hit_rate, months=240):
    alive, total, count = 0.0, 0.0, 0
    for month in range(1, months + 1):
        alive += 6
        if month > 120:
            total += alive
            count += 1
        if month % gap == 0:
            alive *= 1 - hit_rate
    return total / count, alive


for hit_rate in (1.0, 0.7):
    print(f"The review catches {hit_rate:.0%} of the leftovers")
    for gap in (12, 3, 1):
        mean, rest = leftovers(gap, hit_rate)
        print(f"  interval {gap:2}: average {mean:5.1f},", f"{rest:4.1f} remain after the review")
```

```svg alt="Saw-tooth chart over 24 months. With a yearly review, leftovers rise to 72 and drop to zero. With a review every three months, they rise to 18" legenda="The height is the number of forgotten permissions in each month, with six new ones a month and a review that catches everything. Numbers invented for the lesson."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M50 24V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 160.4H376" stroke="#33415a" stroke-width="1" stroke-dasharray="4 5"/><text x="42" y="165.4" font-size="15" text-anchor="end" fill="#a9b7c6">18</text><path d="M50 41.6H376" stroke="#33415a" stroke-width="1" stroke-dasharray="4 5"/><text x="42" y="46.599999999999994" font-size="15" text-anchor="end" fill="#a9b7c6">72</text><path d="M50.0 200.0L50.0 186.8L63.5 186.8L63.5 173.6L77.0 173.6L77.0 160.4L90.5 160.4L90.5 147.2L104.0 147.2L104.0 134.0L117.5 134.0L117.5 120.8L131.0 120.8L131.0 107.6L144.5 107.6L144.5 94.4L158.0 94.4L158.0 81.2L171.5 81.2L171.5 68.0L185.0 68.0L185.0 54.8L198.5 54.8L198.5 41.6L212.0 41.6L212.0 200.0L212.0 186.8L225.5 186.8L225.5 173.6L239.0 173.6L239.0 160.4L252.5 160.4L252.5 147.2L266.0 147.2L266.0 134.0L279.5 134.0L279.5 120.8L293.0 120.8L293.0 107.6L306.5 107.6L306.5 94.4L320.0 94.4L320.0 81.2L333.5 81.2L333.5 68.0L347.0 68.0L347.0 54.8L360.5 54.8L360.5 41.6L374.0 41.6L374.0 200.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M50.0 200.0L50.0 186.8L63.5 186.8L63.5 173.6L77.0 173.6L77.0 160.4L90.5 160.4L90.5 200.0L90.5 186.8L104.0 186.8L104.0 173.6L117.5 173.6L117.5 160.4L131.0 160.4L131.0 200.0L131.0 186.8L144.5 186.8L144.5 173.6L158.0 173.6L158.0 160.4L171.5 160.4L171.5 200.0L171.5 186.8L185.0 186.8L185.0 173.6L198.5 173.6L198.5 160.4L212.0 160.4L212.0 200.0L212.0 186.8L225.5 186.8L225.5 173.6L239.0 173.6L239.0 160.4L252.5 160.4L252.5 200.0L252.5 186.8L266.0 186.8L266.0 173.6L279.5 173.6L279.5 160.4L293.0 160.4L293.0 200.0L293.0 186.8L306.5 186.8L306.5 173.6L320.0 173.6L320.0 160.4L333.5 160.4L333.5 200.0L333.5 186.8L347.0 186.8L347.0 173.6L360.5 173.6L360.5 160.4L374.0 160.4L374.0 200.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="6 3"/><text x="120" y="58" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">yearly review</text><text x="212" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">month 12</text><text x="366" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#34d399">dashed: review every 3 months</text></svg>
```

With a perfect yearly review, the network lives with 39 forgotten permissions on average. With one every three months, 12. The sum behind it is short: if $s$ leftovers come in each month and the review comes every $T$ months, the leftovers grow from $s$ to $sT$ and return to zero, with an average of $s(T+1)/2$ when counted at the end of each month. It is the same logic as the stock in [aula:little].

The second half of the output changes one assumption. The review stops being perfect and catches 70% of the leftovers. The figure was chosen to sit near what Jaferian and colleagues measured on one of the commercial screens they tested: between 69% and 72% of people correctly revoked each access inherited from a previous job [@jaferian2014, p. 310]. That was a laboratory, with people recruited over the internet in place of managers. Use it as an order of magnitude. At that rate, the yearly average rises to about 70, and part of the leftovers survives every review: 31 permissions are still open **straight after** the meeting in which everyone signed that all was well.

::: demonstracao
Why is there a fixed remainder? Call $R$ what remains after the review. Before the next one, another $sT$ come in. The review removes the fraction $q$ of the total and leaves $(1-q)(R + sT)$. In a steady state, that value is $R$ itself. Solving $R = (1-q)(R+sT)$ gives $R = sT(1-q)/q$. With $s=6$, $T=12$ and $q=0.7$, $R = 72 \times 0.3 / 0.7 \approx 30.9$. Lowering $T$ and raising $q$ both reduce $R$; only $q=1$ brings it to zero.
:::

Compare this with the rule Rute wrote for the trainee, with a date. It depends on no review: access ends by itself. The end date trades a job that someone has to remember for a nuisance that someone will feel if the date is wrong. It is the same trade as silence meaning no, now applied to time.

## When to let people in and check afterwards
An emergency knocks over any table. It is Saturday, the vet on duty is a locum, the dog is having a seizure and the history belongs to another branch. Denying by default, here, can kill.

In 1999 Dean Povey proposed looking at the problem the other way round. In a scheme he called optimistic, access is granted and enforcement comes later. The conditions he sets are part of the idea: the person has to know that they are going beyond the limit and confirm it; the system has to know who they are; everything is recorded with the reason; and going beyond the limit has to be rare. The author himself says where this does not fit, as in financial systems with a high risk of fraud, and where it may, as with clinical information in an emergency [@povey1999, p. 40-41].

A simple sum organises the choice. Call $B$ the harm of denying a legitimate request, $L$ the harm of granting an abusive one, and $q$ the chance that the request is abusive. Granting costs $qL$ on average. Denying costs $(1-q)B$. Granting is worthwhile when
$$ q L < (1-q) B \quad\Longleftrightarrow\quad q < \frac{B}{B+L}. $$

On an ordinary afternoon, denying Caíque the history costs one phone call. Say $B=1$ and $L=20$, on an invented scale: granting is worthwhile only if the chance of abuse is below 1 in 21, and nobody has made that estimate, so the no is prudent. In Saturday's seizure, $B$ jumps to 200, and the threshold becomes $200/220$, close to 91%: almost any doubt is settled by letting the person in.

The model has a defect that has to be said aloud. Whoever writes the policy chooses $B$ and $L$, and whoever suffers $L$ is not at the table. The record read the next day exists to give back part of that voice. Daniel dos Santos, in a dissertation at the Federal University of Santa Catarina, proposed automating risk-based decisions in the cloud, including the handling of exceptional requests, and recorded the main criticism of this family: the risk figure is a judgement, heavily influenced by whoever makes the assessment [@santos2013, p. 45]. The formula helps people talk about the exception. It does not turn opinion into measurement.

# linhas
## The anatomy of the sentence: seven parts and an owner
The sentence in the first pass had a role, a field and a purpose. The accounts challenge added the date. Once the rule is put to use, other parts turn up that the short sentence left unsaid.

| Part | Question | At the practice | What happens if it is missing |
|---|---|---|---|
| Role | Who? | Reception | The rule becomes a list of names and ages with the first departure |
| Action | Do what? | See, one owner at a time | "Access" comes to include changing, deleting and exporting |
| Field | What? | The phone number | Someone writes "the data" and hands over the tax number too |
| Scope | Which records? | Owners with an appointment booked | They see the number of everyone who ever came in |
| Purpose | What for? | To confirm an appointment | Nobody can judge whether the rule still makes sense |
| End date | Until when? | As long as the job lasts; temporary help has a date | Access outlives its reason |
| Exception | What if it does not fit? | Rute decides and notes it | The exception happens anyway, with no note |
| Owner | Who answers for it? | Rute | Nobody can change the rule, and everyone gets round it |

Not every rule needs all eight lines written into the sentence. The scope may be "all of them", and that is a decision too. The test of quality is different: for each line, someone can say what the choice was.

The **scope** deserves attention, because the role-and-field format does not express it. Gerson Soares, in the dissertation he wrote at the Federal University of Santa Maria, gives the example of the on-call shift: whoever is on duty in the emergency department should see the patients being treated in the emergency department, and not those admitted to other units, unless they are also that patient's doctor [@soares2007, p. 42]. Role and field are the same in both cases. What changes is the link with the case, the place and the time. When the practice's sentence asks for "the animals treated today", the simple sheet has reached the limit that the first pass announced.

## From the words in the sentence to the tests, without inventing
Writing tests seems to call for imagination. There is a procedure that makes much of it unnecessary. Take the yes case and change one part at a time.

```svg alt="A green box in the centre with the allowed case and four red boxes around it, each changing one part: other role, other field, other action and other date, all answered no" legenda="Change one part of the sentence at a time and ask again. Each neighbour should get a no."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="125" y="96" width="150" height="66" rx="10" fill="#0f2a21" stroke="#34d399" stroke-width="3"/><text x="200" y="124" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the yes case</text><text x="200" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">reception, phone</text><rect x="14" y="14" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">other role</text><text x="84" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">the trainee: no</text><rect x="246" y="14" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="316" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">other field</text><text x="316" y="58" font-size="15" text-anchor="middle" fill="#e6edf3">tax number: no</text><rect x="14" y="192" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="215" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">other action</text><text x="84" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">delete: no</text><rect x="246" y="192" width="140" height="56" rx="10" fill="#7f1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="316" y="215" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">other date</text><text x="316" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">1 July: no</text><path d="M150 96L110 72" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 96L290 72" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 162L110 190" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 162L290 190" stroke="#94a3b8" stroke-width="2.5"/></svg>
```

For the reception rule, the procedure gives five questions:

1. Reception asks to **see** the **phone number**, today. Expected: yes.
2. The **trainee** asks to see the phone number, today. Expected: no.
3. Reception asks to see the **tax number**, today. Expected: no.
4. Reception asks to **delete** the phone number, today. Expected: no.
5. The person who left reception **yesterday** asks to see the phone number. Expected: no.

::: teorema The neighbours catch every widening that reaches them
Take a rule that releases exactly one combination of role, field, action and period. Suppose a wrong version still releases that combination and also releases everything obtained by replacing one of the parts, in one dimension, with the value chosen in that dimension's neighbour. Then at least one of the four refusal tests fails.
:::

::: demonstracao
The neighbour in the widened dimension is, by construction, the original combination with that part replaced by the chosen value. The wrong version releases that combination. The test expected a no and got a yes, so it failed.
:::

The proof nearly repeats the statement, and that reveals the weak point. The test catches the widening **if it reaches the value you chose**. Testing the tax number does not catch the version that releases the address. So the choice of neighbour matters more than the number of them: choose the most sensitive field next door, the most similar role, the least reversible action and the date closest to the end. If the table is small, forget the choice and test every box.

## The example alongside writes half the rule
In the study by Inglesant and colleagues, the screen had a ready-made example on the right, with a few sentences. An early version of the example showed that the action of printing took a page number. One of the people in the study copied the structure and wrote the fields of the register as if they were details of the action of writing. The policy made no sense to the system. The team removed that single line from the example, and nobody else made the mistake [@inglesant2008, p. 84].

Whoever hands out a policy template is writing other people's policies. If your template says "the team accesses customer data", that is what will come back filled in, from ten departments. If it has a sentence with a small field, a purpose and a refusal test, a collection of sentences like that comes back. Spend on the example the care you would spend on training, and revise it when the same mistake appears twice.

## Tie the list of names to whoever already knows who has left
The rule talks about the role. Somewhere, though, there is the list of who is in each role, and that is the part that ages. Rute is not the best person to know, on the day, that someone has resigned at another branch. Whoever runs the payroll is.

At the university studied by Bauer and colleagues, the swipe-card system received its data from the registrar's office. People who joined gained the common access rights, and people who left lost them, with no request from anyone. The person responsible for one of the departments stopped worrying about the routine and looked after only the access particular to that place [@bauer2009, p. 903]. The lesson holds without technology: at the practice, accounts tells Rute on the same day when someone is hired, changes jobs or leaves, and the notice is on the checklist for hiring and for leaving.

The gain shows up in the leftovers formula. A better hit rate improves what is taken out. Notice on the day reduces $s$, what comes in. And reducing what comes in improves the average, the peak and the remainder all at once.

## What research has measured about testing policies
Evan Martin and Tao Xie did on a larger scale what our program did with Rute's sheet. They took eleven policies written in XACML, a standardised language for access rules, and planted defects in them automatically. Then they measured how many defects three sets of tests found [@martin2007, p. 673-674].

The central result is uncomfortable for anyone fond of coverage. With tests that touched almost all the rules, 98.6% of them on average, the share of defects found was 59%. With fifty randomly drawn requests, 47%. With a smaller selection of those requests, touching the same rules, 38% [@martin2007, p. 674]. Touching a rule is not the same as checking what it forbids. In one of the policies, the random requests set off no rule at all and, naturally, found nothing.

::: limite The size of this evidence
There are eleven policies, five of them examples taken from another work, and the defects were created by a program and not by distracted people. Some of the planted defects may not even change the policy, which pulls the percentages down. The authors themselves list representativeness as the main threat. The direction of the result is what matters: covering the rules is necessary and not sufficient.
:::

NIST gives names to the two sides of the problem. **Leakage** is when someone reaches what the requirement forbids. **Blocking** is when a legitimate access is denied, or when the policy cannot decide [@nist192, p. 8-9]. The yes test looks for blocking. The no test looks for leakage. Whoever has only the first is measuring whether work gets done.

It is also worth knowing what formal proof adds. The team that built Cedar wrote a mathematical model of the language and proved properties of it. The proofs revealed four defects. In parallel, a generator of millions of cases compared the model with the real program and, together with other tests, found 21 more [@disselkoen2024, p. 1-2]. Proving and testing found different things. The practice does not need a proof, and the lesson still serves it: reading the sentence with care and testing the system are two examinations.

## The same sheet, written for a machine
When the rule leaves the paper, it usually goes into a policy language. The passage below is in Rego, the language of Open Policy Agent. It is for reading and is not run on this page.

```rego
package practice

default allowed := false

allowed if {
    input.role == "reception"
    input.action == "see"
    input.field == "phone"
}

test_reception_sees_phone if {
    allowed with input as {
        "role": "reception", "action": "see", "field": "phone"
    }
}

test_reception_does_not_see_tax_number if {
    not allowed with input as {
        "role": "reception", "action": "see", "field": "tax_number"
    }
}
```

Read the second statement: it is the practice's rule 3, the one about silence. And look at the names of the tests, one expecting a yes and the other a no. The project's documentation has both kinds in its first example and warns of a trap: if a typing mistake means that no test is run, the command ends in success, unless you ask otherwise with a specific option [@opa]. "Zero failures" may mean "zero tests". Always look at the count.

If the person writing does not program, the sheet in plain language is still the original, and the passage above is its translation. Comparing the two is a job for one person on each side of the table. The technical path for storing and reviewing rules like these is in [aula:politica].

## When whoever receives the key can copy it
The table of twenty boxes assumes that only Rute changes the boxes. Suppose the practice allows something else: whoever has access may pass it on, "to speed things up". The question "can the trainee see the tax number?" no longer has its answer in the table. You also have to ask who could give that access to the trainee, who could give that person the power to give it, and so on.

Michael Harrison, Walter Ruzzo and Jeffrey Ullman studied this situation in 1976 and reached a result that surprised the authors themselves. In a fairly natural model, with commands that create people and objects and transfer rights, there **is no** general method that takes any policy and answers whether a given right may end up in the hands of someone who did not have it. They also showed the other side: in restricted systems, where each command performs a single elementary operation, the method exists [@hru1976].

Read the result with care. It does not say that knowing your own policy is impossible. It says that no program will settle the question for every imaginable policy. The way out is on the designer's side: choose a policy so restricted that the question can once more be answered by eye. For the practice, that is one sentence: "whoever sees does not grant; only Rute grants". With it, the table is the whole truth again, and the twenty tests count again.

The same reasoning explains why groups inside groups are dangerous. Each level of nesting is a quiet form of passing on: whoever manages the inner group decides who enters the outer one.

## What Brazilian law asks for, in its own words
The Lei Geral de Proteção de Dados (LGPD), Brazil's general data protection law, contains no template for an access policy. The updated text, read on 28 December 2026, has five points that the sheet helps to meet [@lgpd]:

- Article 6, item III, limits processing to the minimum necessary for the purpose. It is the basis of "one field at a time".
- Article 6, item VII, speaks of technical and administrative measures to protect data from unauthorised access. Article 46 turns this into a duty of whoever processes the data, and its paragraph 2 says that the measures apply from the design stage of the product or service.
- Article 6, item X, asks for **proof** of effective measures. Here the tests gain legal value: a sheet with a date, a test and a result is proof; "we are careful" is not.
- Article 47 extends the duty to anyone who takes part in the processing, even after it ends. Leaving the practice does not end the obligation of secrecy.
- Article 50 describes the governance programme and asks that it be suited to the structure, scale and volume of operations and updated with regular assessments. The law expects the sheet to change.

For small organisations, the Brazilian authority wrote a proportionate version. Resolução CD/ANPD nº 2, of 2022, lets small-scale processors adopt a **simplified information security policy**, with the essential requirements for protecting personal data from unauthorised access, taking cost, structure and volume into account. Having such a policy counts in the organisation's favour when it has to show what it did [@anpd2022, art. 13]. Whether the practice qualifies as small-scale depends on criteria in the resolution itself, and there are exclusions. That check is for a qualified person.

One question is particular to our case: is the cat's history personal data? The cat holds no rights under the law. The history, however, is tied to an identified person and can speak about them: that they travelled, that they stopped paying, that they brought in an injured animal on a certain night. This lesson's reading, which comes from no ruling, is to give the whole record the care due to personal data for as long as the owner's name is on it.

In the public sector, Brazil's Supreme Court was more concrete. When it ruled in 2022 on how federal bodies share data, it made access to the national citizens' register subject to strict mechanisms: only bodies that prove a real need get in, for legitimate, specific and explicit purposes, and an electronic system must record each access so that abuse can be held to account [@stf2022]. Role, field, purpose, everything else denied, and a record. The court arrived, for a whole country, at Rute's sheet.

# quebre
## The hospital that could not say who had looked
In the early 1990s, a Finnish nurse worked in the same public hospital where she was a patient. She was living with HIV. In 1992 she began to suspect that colleagues knew of the diagnosis. At the time, hospital staff had free access to the patient register, with diagnoses and the doctors responsible. After her complaint, access was restricted to the clinic treating each person [@finlandia2008, p. 2].

She asked to know who had opened her record. The hospital replied that it was impossible: the system kept only the five most recent consultations, identified the unit and not the person, and deleted even that when the file went back to the archive. In the national courts, she lost. There was no firm evidence that anyone had consulted the record without authorisation, and she was ordered to pay the other side's costs.

In 2008 the European Court of Human Rights turned the question round. To demand the proof from her was to overlook that the lack of proof came from the hospital's own failings. Had there been a restriction to those treating her, **or** a record of who opened the file, she would have been in a less disadvantaged position. Having a route to claim compensation afterwards was not sufficient. Practical protection was needed, to prevent improper access from happening in the first place. The court found, unanimously, a violation of the right to private life [@finlandia2008].

The case teaches three things to anyone writing a sheet like Rute's. The harm needed no intruder. The open default was enough. The record is not a technical luxury, because without it the person harmed has no voice. And the greatest risk lay where the first pass hardly looks: the patient was also a **colleague**. In a small town, in a hospital, in a school, the people who work there are served there. Always ask who, on the team, knows the people in the register.

## More accounts than doctors
In 2018, the Portuguese data protection authority fined a public hospital. According to a law firm's account, the inspection found 985 accounts with doctor-level access for a staff of 296 doctors, and concluded that there were no internal rules for creating and removing accounts according to the level of access. The fine announced was 400,000 euros. The hospital argued that the profiles and the rules came from a system imposed by another government body, and that the tools did not make it possible to know who had accessed what [@garrigues2018].

The text dates from November 2018 and warns that the decision could still be contested. We were unable to open the official document with the outcome. So use the case for what it shows about the mechanism, and do not quote the amount as final.

The mechanism is that of the second sum in the section "Watch it unfold". The difference is 689 accounts. The most likely explanation, and here the lesson is supposing, is that nobody created them in one day. Each had a reason when it was born: an on-call shift, a period of cover, a program that worked only with the larger profile. What was missing was whatever ends things. And the hospital's defence deserves to be taken seriously, because it is common: whoever answers for the rule does not always control the tool. When that happens, write the limitation on the sheet, with a date and with the request made to whoever does control it. A limitation that is known and pursued is different from one discovered in an inspection.

## Thirty-eight terabytes in one link
In June 2023, a Microsoft research team published image recognition models and included a link for downloading them. The link gave access to the entire storage account. Thirty-eight terabytes were exposed, with passwords, keys, backups of two computers and more than 30,000 internal messages from hundreds of people. Anyone with the address could also alter the files, according to the summary of the case by Jayasundara and colleagues [@sok2023, p. 1].

Redo the seven-part table for that link. Role: anyone. Field: everything. Action: everything. Purpose: to download a model. The real request had one line, and the permission had them all. The test someone probably ran, "does the download work?", passed. The missing test was the neighbour's: "does the same link open the folder next door?". A company with a great deal of money and many specialists made exactly the mistake of the reception that sees everything about the owner.

## The exception that became the normal route
Lillian Røstad and Ole Edsberg examined the access record of a hospital that let people go beyond the limit when necessary, by giving a reason. The idea was good, and it is Povey's. What they found was use so frequent and widespread that it could no longer be called an exception. The record grew too large to be audited, and many reasons were generic or came ready-made from a list [@rostad2006].

Notice the sequence. A rule that is too narrow pushes work into the exception. The exception becomes routine. The routine fills the record. The full record is not read. In the end, the hospital has the open access it had before, plus one click and a feeling of control.

The authors took a useful step: the informative reasons, where they existed, showed what was missing from the rule [@rostad2006]. A repeated exception is a request for a new rule. It is worth agreeing on a trigger: the third exception for the same reason obliges a review of the policy that week. At the practice, that would be the third Friday on which Caíque prints the sheet of phone numbers.

## The rule nobody can follow at three in the morning
An Australian hospital adopted a fast login: the person taps their card and is in. In the emergency department, the time to get in was still long for the pace of the place. The team invented workarounds, the workarounds made the system log people out in the middle of a task, and the experience got worse. The authors listened to seventeen professionals and recommend observing the work before choosing the technology [@baysari2026].

In China, a study published in December 2026 listened to 32 people from 13 hospitals. Nursing interns used the accounts of those supervising them, and the record kept the name of the user and not the content of what was done [@zhang2026]. The system stated, with complete confidence, that an experienced person had done something they had not. It is Olívia's case on a larger scale. When the policy forgets a role that exists, the role turns up under someone else's name.

These cases have the same shape. The rule was written by people who were not on the shift. Rute was right to read the sheet to Caíque. She had not read it to Olívia or Helena, and the first week showed it.

## Warning works, and the evidence carries an asterisk
A large academic medical centre monitored improper access to patient records from January to July 2018. Of the 444 employees flagged, 219 received an email that same night saying that the access had been noticed and was a violation. The other 225 received nothing during the study. In the first group, 4 people accessed records improperly again, or 2%; in the second, 90 did, or 40% [@jiang2022].

The effect is enormous, and three cautions apply. One of the three authors ran the company that does this kind of monitoring, and the article declares it. The study took place in a single medical centre. And the title calls it nonrandomised, although the method says that the warnings were drawn at random; the reader does not learn what prevented the stronger name. Even so, the qualitative reading is convincing: almost every repetition concerned the **same patient** as the first access [@jiang2022]. Curiosity about someone they knew, and not theft of data.

There is an ethical detail in the design. For seven months, 90 people went on opening other people's records, and the hospital's system was recording it. On the other side of the control group there were patients, and the article does not say whether anyone told them.

For the practice, the lesson costs little. Once a week, Rute opens ten accesses drawn at random and asks, without accusing: "what were you sorting out here?". A record that someone reads changes behaviour. A record that nobody reads is an archive.

## The policy that lives in someone's head
Among the people Bauer and colleagues interviewed was a central network administrator who settled requests over the phone, from memory. During the interview itself he took a call, understood that one employee was covering for another in a different department, decided that a temporary exception was in order and told someone to do it. He himself remarked that the most complete documentation in the organisation was his memory [@bauer2009, p. 902].

It is admirable competence, and a risk with three faces. If he is away, the policy vanishes, as in [aula:pessoachave]. While he is there, nobody can contest a decision, because there is no text to compare it with. And the exception, settled in one minute, has no end marked: the administrator himself said he disliked exceptions because it is hard to remember that they exist [@bauer2009, p. 903].

Another person in the same study ran into the opposite problem, that of the card that ages. To know who had the key to a room, he consulted index cards. When the lock was changed, the card was not updated, and it went on asserting an access that no longer existed [@bauer2009, p. 904]. Memory without text and text without updates fail in different ways and end in the same sentence: "I think that's how it is". A repeated test solves both, because it asks the system, and not the memory or the card.

## Inside the list, long before outside it
Smetters and Good analysed more than ten years of sharing permissions in a research organisation. Among the groups created by the people themselves, they found three whose only member was the group that stands for **everyone**, including those without an account. All three were set as closed, which suggests that someone believed they were restricting [@smetters2009, p. 6]. Whoever reads the group's name sees a door. Whoever opens the group sees the street.

In the same collection, only 5.2% of nearly 50,000 objects had permissions of their own; the others inherited those of the folder where they were born [@smetters2009, p. 9]. That explains why an organisation's real policy lives in a few old decisions. If you have one hour to examine access, spend it on the top folders and on the contents of the groups, and not on the files.

## Who pays for a well-written rule
A correct policy also hands out inconvenience, and it does not fall equally on everyone.

It falls on whoever arrived recently. The trainee, the temp, the contractor: these are the roles nobody remembered to write, and the default denies. The no arrives with an implied message that the person is a suspect. Write the rules for passing roles **before** they arrive.

It falls on whoever works outside the hours of the approver. If Rute leaves at six in the evening, the policy has two versions: one with a possible exception and one without. Name who decides at night.

It falls on whoever has the sheet used against them. An access record made to protect owners can turn into Caíque's time clock. The purpose of the record should be written down too: it serves to investigate improper access, it is kept for so long, it is read by these people. Whoever polices other people's personal data owes the team the same courtesy.

And it can fall on whoever needs the information. "I can't tell you, it's data protection" is a sentence that sometimes protects someone and sometimes hides laziness. A well-written rule settles this, because it also says what **may** be done. If the owner asks for their own record, the law gives them access to the data [@lgpd, art. 18]. A sheet made only of noes is incomplete.

## When the simple sheet is not enough
Stop and look for another design in four situations. When the same person must not hold two permissions at once, such as registering a supplier and paying it: that is separation of duties, a constraint **between** roles [@sandhu1996]. When most of the rules depend on the link with the case. When the roles go beyond a few dozen, and the grid no longer fits on the wall. And when the one who wants to get in is a capable adversary: then the sheet is still necessary, and the work belongs to a security specialist.

# agora
## The completed sheet, on one page
Copy it, change the names and read it aloud. The practice is fictional, and the time limits are examples.

| Item | Rule 1, completed |
|---|---|
| Sentence | Reception sees the phone number of an owner with an appointment booked, to confirm the appointment |
| Owner | Rute, manager |
| Actions included | See on screen, one record at a time |
| Outside the rule | Exporting, printing the whole list, changing |
| End date | While the person is in reception; temporary help carries a date |
| Who is in the role today | Caíque |
| Exception | Rute replies the same day; at night, the vet on duty decides and makes a note |
| Yes tests | Reception asks for the number of someone with an appointment |
| No tests | Trainee asks for the number; reception asks for the tax number; reception asks to delete; former employee asks for the number |
| Last run | Date, who tested, how many passed out of how many |
| Doors through which the data leaves | Screen, monthly report, backup |
| Next review | First Monday of March, June, September and December |

The line about doors is usually the most revealing. If the monthly report carries the tax number and is emailed to reception, rule 1 has already been defeated, and no test on the screen will show it.

## Forty minutes on Monday
1. Choose **one** piece of data that would harm someone if the wrong person saw it.
2. Ask those who use it: "what do you do with this, and at what moment?". Note verbs, not job titles.
3. Write one sentence per role, with small fields. Close with "whatever is not written is denied".
4. Read it aloud to one person from each role, including the last to arrive. Ask what would stop them from working tomorrow.
5. Draw up the grid of roles by fields and fill in the expected answer in every box.
6. Ask someone to try the noes for real, with that role's account. If the account does not exist, you have found the first defect.
7. Put the review in the calendar before leaving the room.

If resistance appears at the fourth step, it is information. "I'll need the tax number for the insurance" may be a field that was missing, a process that has changed or an old habit. The rule changes in the first case, the process is discussed in the second, and the habit is explained in the third.

## How to say no without giving offence
These are model phrases, to adapt to your own manner and your team.

- Instead of "you don't have permission": "the sheet has no rule for trainees. Tell me what you are going to do, and I'll see whether we should write one".
- Instead of "it's the policy": "does the phone number get the call done? Then the tax number stays out, because that protects the owner and protects you if anyone ever asks who saw it".
- To someone senior: "I can open it now, with a date to close it on Friday. I'll write the reason; will you sign it?".
- To someone who has lost an access: "you changed jobs, and the old access went with it. If a task stayed with you, tell me which".

## Exercises
::: exercicio 1. The sentence that gives no answer
Rewrite as a rule, with a role, a field and a purpose: "Customers' financial data must be accessed only by authorised persons".
:::

::: solucao
The original sentence answers no request, because "authorised" points to a list that is not there. One possible version: "Accounts sees the amount and date of the charges, to close the month". If another person needs them, another sentence is written. The sign that it is good: you can answer yes or no to "can reception see the amount of the charge?".
:::

::: exercicio 2. Counting the boxes
A school has 6 roles, 8 fields and 3 actions. How many questions does the table have? If the team ran 12 tests, on different boxes, how many policies would pass them? Is it worth testing everything?
:::

::: solucao
There are $6 \times 8 \times 3 = 144$ boxes. With 12 tests, 132 boxes stay free, and $2^{132}$ policies pass. The number is alarming and does not help you decide. What helps: 144 simple questions fit into an afternoon if someone prepares them, and into seconds if the policy is in a system that accepts tests. If there is no free afternoon, start with the sensitive fields: with 2 of them, there are $6 \times 2 \times 3 = 36$ boxes.
:::

::: exercicio 3. Does order matter?
An old system applies the first rule that matches the request. The list is: (a) the team sees the record; (b) reception does not see the tax number; (c) the rest is denied. The tax number is part of the record, and reception is part of the team. Does reception see the tax number? Repair it in two ways.
:::

::: solucao
It does. The request matches (a), which comes first, and rule (b) is never consulted for reception. Repair 1: put (b) before (a). It works, and security now depends on the position of one line. Repair 2: replace (a) with permissions for small fields and delete (b). The list is then made only of permissions, and order stops mattering. The second is more work today and harder to break tomorrow. In either case, add the test "reception asks for the tax number, expected no".
:::

::: exercicio 4. Joining innocent permissions
Trainees may see the diary (time, animal's name, type of appointment). Reception may see the phone number by animal's name. Olívia is given both roles for a week. What new information appears that neither rule foresaw? What do you change?
:::

::: solucao
She can link a phone number to a type of appointment: she knows how to reach someone whose animal is having cancer treatment or is booked for euthanasia. The rules were approved separately, and nobody approved the combination. Possible changes: replace the type of appointment with "follow-up" or "first visit" in the diary trainees see; or, for that week, give Olívia a rule of her own instead of adding roles together. Add this question to the review: "does anyone hold two roles today, and what can be discovered by joining them?".
:::

::: exercicio 5. How many leftovers the review leaves
An organisation accumulates 10 forgotten permissions a month and reviews every 6 months. The review catches 80%. How many remain straight after the review, in a steady state? Which reduces more: moving to a review every 3 months or raising the hit rate to 90%?
:::

::: solucao
By the formula $R = sT(1-q)/q$: with $T=6$ and $q=0.8$, $R = 60 \times 0.2/0.8 = 15$. Reviewing every 3 months, $R = 30 \times 0.25 = 7.5$. Raising the hit rate to 90%, $R = 60 \times 0.1/0.9 \approx 6.7$. The two nearly tie on what remains. There is one difference: reviewing more often also lowers the peak before the review, from 75 to 37.5, while the better hit rate takes it to 66.7. And a third option changes what comes in: if half of the permissions are born with an end date, $s$ falls to 5 with no meeting at all.
:::

## A qualifying case: the night, the record and the complaint
The Araucária Network, which is fictional, has 9 veterinary practices. All the data below is invented.

- The policy has 11 roles and 14 rules, and its 40 tests pass every week. Thirty-eight expect a yes, and two expect a no.
- The record shows 2,300 uses of the "emergency entrance" in the last quarter, out of 61,000 accesses. The most common reason, in 70% of them, is the ready-made option "treatment".
- Two thirds of the emergencies happen between 8 p.m. and 6 a.m. At night, one vet covers three branches, and the policy releases only the history of the branch to which the person is assigned.
- An owner complains that an employee told a neighbour that he was in debt. The record shows that she opened his file four times, with the reason "treatment". The animal had no appointment. She says she lent her account to someone.
- The board proposes to abolish the emergency entrance and raise the tests to 200. The on-call coordinator says that, without it, animals will be treated blind.

**Task.** Write a recommendation of up to two pages. Say what the 40 tests prove, what to do with the emergency entrance, how to handle the complaint and which three numbers you would follow.

::: solucao One defensible answer, and where another would be accepted
**The tests.** They prove that the expected work gets done. With 2 refusal tests, they say almost nothing about what the policy releases in excess. Two hundred tests of the same kind would not change that. A good answer asks for the grid with the expected results and for neighbour tests on the sensitive fields, of which the charge is one.

**The emergency.** These are $2,300 / 61,000 \approx 3.8\%$ of accesses, and about 1,530 of them at night. The pattern points to a missing rule: whoever covers three branches needs access to all three during the shift. Once that rule is written, with a start and an end time, the exception tends to shrink and can be read again. Closing the emergency entrance before that trades a privacy risk for a clinical one. It is also defensible to keep the entrance as it is for another month to measure it better, provided that reading of the record starts now.

**The complaint.** There are four accesses with no matching appointment and one lent account. The record proves that the **account** opened the file; it does not prove that the person did. The answer should preserve the record, hear the employee, call in those who look after personal data and employment relations, assess with legal support what to tell the owner and the authority, and avoid a conclusion before the inquiry. It should note that the company failed too: it accepted "treatment" as the reason for a file with no treatment, and it tolerated the lending of accounts. Punishing only the person leaves the door as it was.

**The numbers.** Good candidates: the share of emergencies whose reason lets you understand the case; the time between asking for a rule and getting an answer; sensitive boxes in the grid with no refusal test. A weak one: the total number of tests, because it rises without improving anything.

**Marking criteria.** (1) Distinguishes yes tests from no tests. (2) Uses the time of day to explain the exception. (3) Does not treat the record as proof of who did it. (4) Recognises the tension between privacy and care, without pretending it has gone. (5) Gives each action an owner and a date. (6) Says what is not known. Marks are lost by anyone who solves everything with more strictness, or everything with more trust.
:::

## A research project that fits into a semester
**Question.** Does reading the policy as a grid, instead of as a list of sentences, help people without technical training to find excess permissions?

**Method.** Random allocation between two groups, with the same fictional policy of 4 roles and 6 fields and six planted defects, four wide and two narrow. One group receives the list, the other the grid. Each person has fifteen minutes to mark what is wrong, with a sheet describing the work of each role.

**Data.** Defects found, false alarms, time. The main comparison is that of wide defects found. Register the plan before collecting.

**Threats to validity.** Participants who are students and not managers. An invented policy, without the history that makes someone defend an old access. The attention effect: people who know there is a mistake look harder than they would on a Tuesday. And the grid may help with 24 boxes and hinder with 2,400. The study by Reeder and colleagues is the natural starting point [@reeder2008], and Jaferian's shows how to measure accuracy task by task [@jaferian2014].

# lembrar
## What is firm and what is a bet
**Proved**, within the stated assumptions: a list made only of permissions does not depend on order; correcting only on complaint does not reduce the excess; $k$ tests leave $2^{n-k}$ policies indistinguishable; in models where rights are freely passed on, no general method decides whether a right will leak.

**Measured**, with the limits given: covering the rules finds part of the planted defects; seeing the effect as a grid helps; people reviewing access get a sizeable share wrong; a warning soon after improper access reduced repetition in one hospital.

**Well-founded opinion**: writing short sentences, with small fields, read by those who do the work. In this search we did not find a study comparing organisations with a short, tested policy and organisations with a long document, measuring incidents. This lesson's recommendation combines the studies above with argument. Treat it as such.

## Prevent beforehand or hold to account afterwards
Two schools talk to each other very little. The first inherits Saltzer and Schroeder: deny by default, give the least privilege, check every access. The second inherits Povey: accept that no rule foresees the world, let people through with a record, and hold them to account.

The debate becomes clearer when you look at the harm. If the abuse can be undone, like a change that is reversed, accounting for it afterwards is cheap. If it cannot, like a diagnosis told to a neighbour, the record arrives too late. The European Court, in the Finnish case, asked for both things in different places in its reasoning: protection that prevents the access, and a record so that the person can defend herself [@finlandia2008]. The combination this lesson defends follows that line: deny by default whatever cannot be undone, have an emergency exit with a name and a reason, and read the record every week.

Those who disagree have good arguments on both sides. In an emergency department, the first school kills. In a register of victims of violence, the second one does.

## Can a machine write the rule?
This is the question that has grown most in the last three years. Jayasundara and colleagues reviewed 49 works on turning requirements in everyday language into enforceable policies. They concluded that graphical tools still lead to human error and that automatic generators, up to then, were not reliable without supervision [@sok2023, p. 1-2].

More recent results are better and call for attentive reading. On a synthetic test bench, language models translated vague requests for network access, of the "I need access to our GitLab" kind, with accuracy of up to 96.9% on a small network; some fell below 20% when the network grew, and filtering the context took the best result to 98.7% [@wessner2026, p. 1-2]. Another group examined 228 public software projects and found that between 40.6% and 55.7% of the policies written there did not even pass the validation tool of their own language. Their system generates the policy and, with a second model, the tests it must satisfy [@mostofa2026]. It is Rute's sheet, with the rule and the test written by different authors.

Notice what the numbers measure. An accuracy of 98.7% means about 13 mistranslated requests in a thousand, with no notice of which. The design by Wessner and colleagues takes this seriously: translation is separated from enforcement, and the change goes through whoever answers for the service [@wessner2026, p. 2]. For the practice, a prudent recommendation: use the machine to propose sentences and, above all, to suggest the refusal tests you forgot. Approval still belongs to Rute, because she is the one who answers for it.

Another line of work makes use of the record. Wu and colleagues look for what the rule releases and nobody used, and suggest a tightening [@wu2026, p. 2]. The idea is attractive and carries a trap for small places: the access that went unused for six months may be the emergency one. Lack of use is a question, not an answer.

## Open problems
::: aberto How do you find out that a permission is excessive if nobody can say what is necessary?
Wu and colleagues state that a precise description of the excess is often unavailable in practice, and start from the record as a substitute [@wu2026, p. 2]. **Investigate**: in one organisation, compare three lists of what each role needs, the manager's, that of the people who do the work, and that of the record. **Threat**: the record shows what the current rule allowed, and not what would be missed.
:::

::: aberto A rule generated by a model: who notices the mistake?
The studies measure accuracy against a known answer. We still need to know whether the person who approves notices a rule that is too wide when it comes well written. **Investigate**: an experiment in which people approve correct rules and rules with one widening, with and without a list of neighbours alongside. **Threat**: in a laboratory, nobody has another forty approvals in the queue. This problem is framed by the lesson from the recommendation of human supervision in [@sok2023].
:::

::: aberto What fits on one sheet?
Role and field fail when the decision depends on the link with the case. Models with context solve this on paper and in the system, as in the works of Motta and of Soares, and make the policy harder to read. **Investigate**: beyond how many conditions does a person without technical training stop predicting the right answer? **Data**: accuracy in answering requests, varying the number of conditions from zero to five. **Threat**: familiarity with the work may compensate for complexity.
:::

## What would make this lesson change its advice
A study with several small organisations in which denial by default increased the number of parallel copies to the point of exposing more data than before. It is a serious hypothesis, consistent with what Koppel observed. If it were confirmed, the advice would begin with the question about the work and only then move to the rule. The advice would also change if policies generated by machine proved more reliable than those written by people, measured in real places.

## When not to use it
Do not write a policy for data that anyone may see without harm, such as opening hours. Each rule spends attention, and a sheet full of harmless rules hides the one that matters. The criterion for choosing the few pieces of data that deserve care is in [aula:govminima].

## For Monday, in four questions
1. Which real request from yesterday does our policy not know how to answer?
2. How many of our tests expect a no?
3. Who has left or changed jobs in the last three months, and what can they still open?
4. When did someone last read the record, and what changed because of it?
