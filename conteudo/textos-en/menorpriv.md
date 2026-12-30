# ideia
## The sentence was born to contain accidents
In August 1973, Jerome Saltzer prepared a paper about Multics, a system in which many people shared the same computer. He listed seven principles that had guided the design. The sixth said that every program and every **privileged user** should operate with the least amount of privilege needed to finish the job [@saltzer1974, p. 2 of the manuscript]. The paper came out in 1974.

A year later, Saltzer and Michael Schroeder rewrote the list, now with eight principles. The sentence changed by one word: "privileged" was dropped. The duty now applied to **every user** [@saltzer1975].

The reasons the two texts give surprise anyone who learned the principle as a defence against intruders. There are three:

- **Limit the damage from an accident or an error.** This comes first, and it comes with the word "primarily".
- **Reduce the conversations between privileged programs.** With fewer possible combinations, there are fewer unintended misuses.
- **Reduce what has to be investigated.** If a privilege was misused, only the programs that held it need to be audited.

The third reason is the least remembered and the most useful from day to day. If five programs can delete the report, a deleted report opens five investigations. If one can, it opens one.

The authors add a caveat that the market has forgotten. The principles are not absolute rules. They serve as **warnings**: a violation is a symptom of possible trouble, and asks for a careful look at the design [@saltzer1975]. Whoever writes "least privilege" into a policy as if it were a law of physics is being stricter than its authors.

## Four sets and the one number that matters
The lesson compared what was granted with what was used. To go further, you need a third set, which nobody sees in full.

::: definicao Excess and shortfall
For a program and a task, let $G$ be the set of permissions **granted**, $N$ the set **needed** for the task, and $U_w$ the set **used** during an observation window $w$.

- The **excess** is $G \setminus N$: what is granted and not needed.
- The **shortfall** is $N \setminus G$: what is needed and not granted.
- The policy is **least privilege** for the task when both are empty, that is, when $G = N$.
:::

What you can measure is $G \setminus U_w$, granted and not used. What you want is $G \setminus N$. The two differ in two pieces, and each one causes its own kind of damage:

- **Needed and not used yet**, $N \setminus U_w$. This is reading the inventory, which happens only in January. Anyone who deletes by the log breaks this.
- **Used and not needed**, $U_w \setminus N$. This is the program that reads the whole register when it needed a count, or the use made by whoever stole the credential. Anyone who copies the log into the policy makes this permanent.

```svg alt="Three overlapping circles: granted, needed and used. The January stocktake sits in granted and needed, outside used. The extra reading sits in granted and used, outside needed" legenda="The log shows the dashed blue circle. The policy should follow the green one. The two yellow dots are the mistakes of anyone who confuses one with the other."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><circle cx="150" cy="118" r="92" fill="#fb8b8b" fill-opacity=".10" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="238" cy="96" r="66" fill="#34d399" fill-opacity=".12" stroke="#34d399" stroke-width="2.5"/><circle cx="204" cy="164" r="62" fill="#6aaeff" fill-opacity=".12" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="112" y="96" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">granted</text><text x="300" y="56" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">needed</text><text x="306" y="222" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">used</text><circle cx="212" cy="80" r="9" fill="#facc15"/><path d="M212 71V15H246" stroke="#facc15" stroke-width="2" fill="none"/><text x="252" y="20" font-size="15" text-anchor="start" fill="#facc15">January stocktake</text><circle cx="172" cy="184" r="9" fill="#facc15"/><path d="M172 193V246H146" stroke="#facc15" stroke-width="2" fill="none"/><text x="140" y="251" font-size="15" text-anchor="end" fill="#facc15">reads too much</text><circle cx="216" cy="130" r="6" fill="#e6edf3"/><text x="112" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">excess</text></svg>
```

Notice that $N$ depends on the **task**. There is no such thing as "the minimum permission for the report program". There is a minimum for building the daily report, and another for the daily report plus the stocktake. When the task changes, the minimum changes. That is why a review done once goes stale.

## The exact minimum is a yardstick, and not a place you arrive at
It would be good to have a tool that read a program and returned $N$. Fred Schneider examined this idea in 2003 and concluded that it runs into a limit of principle. To know the minimum you must know what the program **ought** to do, and prove that it does it, and that cannot be decided in general [@schneider2003, p. 210]. The plainest version of the argument fits here.

::: teorema No tool is always right
There is no procedure that takes any program and any permission and always answers, correctly, whether the program ever uses that permission.
:::

::: demonstracao
Suppose there is one, and call it $D$. Take any program $M$. Build $P$: first it runs $M$ to the end; then it uses permission $a$ once, and $a$ appears nowhere else. $P$ uses $a$ if, and only if, $M$ finishes. So $D(P, a)$ would tell us whether $M$ finishes, for every $M$. That is the halting problem, which Turing showed has no solution. So $D$ does not exist.
:::

The theorem does not rule out good tools. It rules out tools that are right in **every** case. The ones that exist pick a side: some read the code and approximate from above, others watch the program run and approximate from below. The section "Watch it run" compares the two.

Schneider draws an elegant reading from this. Some ideas are useful even though they cannot be built. The best possible policy for swapping memory pages requires knowing the future, and even so it serves as a yardstick for the real ones. Least privilege may be another of these ideas, valuable above all as a benchmark for what is actually done [@schneider2003, p. 212].

That changes the conversation in the team. The question "are we at least privilege?" has no good answer. The question "is today's policy closer to the minimum than last quarter's, and what did it cost?" does.

## What the sentence leaves out: grain and time
"The least amount of privilege" leaves two questions unanswered: how big is the unit, and how long does it last. Schneider sees the strength of the principle in that omission, and recalls that Roger Needham, in 1972, was already writing about permissions that change as the work moves on [@schneider2003, p. 209]. For anyone who has to cut, the omission becomes a menu. There are four directions to cut in, and the list of permissions shows only the first.

| direction | the broad permission | the same task, with less |
|---|---|---|
| **action** | everything about loans | read loans |
| **object** | read every table | read the loans table, without the borrower's phone |
| **time** | always | from 5 to 6 a.m., or from 4 to 6 January |
| **condition** | from any machine | only from the report server |

The directions multiply. A program that reads one table instead of twenty, for one hour a day instead of twenty-four, offers a thief $\frac{1}{20} \times \frac{1}{24}$ of what it offered before, or one part in 480. The sum is rough, because the tables are not worth the same and a patient thief waits for the right hour. It shows that it pays to look for the **cheap** direction. Sometimes a team argues for weeks about removing an action the program may use, when limiting the hour or the origin of the request would bring the same gain in one afternoon.

## Counting permissions misleads
Two permissions do not weigh the same. Reading the list of books and **changing permissions** count as one line each, and the second is worth all the others. What matters is how far you can get.

::: definicao Reach
The **reach** of a role is the set of everything that can be done starting from it, including by assuming other roles and by changing its own permissions.
:::

The program works out the reach of two roles that look the same on paper.

```python rodar
grants = {
    "report": {"read:loans", "write:report"},
    "dashboard": {"read:loans", "assume:maintenance"},
    "maintenance": {"delete:report", "change:permissions"},
}
everything = set().union(*grants.values()) | {"read:readers"}


def reach(role):
    roles, powers = {role}, set()
    while True:
        new = set().union(*(grants[r] for r in roles))
        if "change:permissions" in new:
            return everything
        for power in new:
            if power.startswith("assume:"):
                roles = roles | {power.split(":")[1]}
        if new == powers:
            return powers
        powers = new


for role in ["report", "dashboard"]:
    print(f"{role}: {len(grants[role])} on the list, {len(reach(role))} within reach")
```

Both lists have size two. The dashboard, however, can assume the maintenance role, and maintenance can change permissions. It reaches everything. A table with the number of permissions per program would put the two on the same row.

The literature calls this privilege escalation. A study of 789 published applications that run on AWS found permissions of this kind in 93 of them, and only 19 needed them [@yeboah2026, p. 10]. Start cleaning there. **One** permission that changes permissions, once removed, is worth more than a hundred unused reads.

## What stays with the neighbouring lessons
How to write the rule, test it and decide who sees what is in [aula:politicaacesso]. How the cloud decides whether a request passes belongs to [aula:awsiam], and roles against attributes to [aula:rbac]. The permission of an assistant that chooses its own actions is in [aula:menorprivagente]. Separating the identity that reads from the one that writes, and asking for a second person, is the next lesson, [aula:leiturapadrao]. This one answers a single question: the broad permission **already exists**, the work depends on it, and you have to shrink it.

# imagine
## A metal key does not say how many times it opened the door
**Where it is right.** The size of the ring is the size of the problem when it falls out of a pocket. The theatre manager does not have to distrust the choir to hand over only two keys. She thinks about what happens if the ring is lost, and rings are lost by honest people too.

**Where it misleads.** Whoever returns the key no longer has the key. A credential is information: whoever copied it still has it, and the owner misses nothing. That is why a permission with an end date is worth more than a promise to give it back. Another difference is good news: a metal door does not note who went through. The system can, and that note is what makes the lesson's comparison possible.

**What it hides.** In the theatre, someone chose which keys to hand over. In most systems, nobody chose the broad permission: it came from a copied example, from first-day haste or from the tool's default. So narrowing it is not correcting a person who decided badly. It is making, for the first time, a decision that was skipped.

# preveja
## "Nobody used it in 90 days" says less than it seems
Faced with ninety days without use, intuition concludes that the chance of use is almost zero. Medicine knows this mistake well, because it shows up when a new drug is given to a group and nobody falls ill. James Hanley and Abby Lippman-Hand showed, in 1983, how to read a result of "zero cases" [@hanley1983]. The sum became known as the rule of three.

::: teorema The rule of three
Watch $n$ independent days, each with the same chance $p$ of use, and see no use at all. The rates $p$ for which that silence would have at least a 5% chance of happening are those up to about $3/n$.
:::

::: demonstracao
The chance of $n$ days without use is $(1-p)^n$. It is at least $0.05$ when $n \ln(1-p) \ge \ln 0.05 \approx -3$. For small $p$, $\ln(1-p) \approx -p$, which leaves $p \le 3/n$.
:::

With 90 days, $3/90 \approx 3.3\%$ a day. Ninety days of silence are compatible with a permission used, on average, **once a month**. With 30 days, they are compatible with one used every ten days. A week's silence says almost nothing.

And the sum is still optimistic, because it assumes that all days are alike. The stocktake is not a draw that may fall on any day: it happens in January. A yearly task with a fixed date escapes a 90-day window for 275 of the 365 possible starting days, or three times in four.

```svg alt="Timeline from January to January. A blue band covers October to December, with daily dots for the report. The stocktake, in January, falls outside the band" legenda="The 90-day window closes on the eve of the stocktake. Everything it shows is true, and the conclusion drawn from it is wrong."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><rect x="276" y="54" width="76" height="64" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="27" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M27 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="55.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">F</text><path d="M55.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="84" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><path d="M84 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="112.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><path d="M112.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="141" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">M</text><path d="M141 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="169.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M169.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="198" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M198 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="226.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><path d="M226.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="255" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">S</text><path d="M255 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="283.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><path d="M283.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="312" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">N</text><path d="M312 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="340.5" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">D</text><path d="M340.5 124v8" stroke="#a9b7c6" stroke-width="2"/><text x="369" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">J</text><path d="M369 124v8" stroke="#a9b7c6" stroke-width="2"/><path d="M14 124H386" stroke="#a9b7c6" stroke-width="2.5"/><text x="270" y="40" font-size="15" text-anchor="end" fill="#6aaeff">90 days watched</text><path d="M274 36H314V52" stroke="#6aaeff" stroke-width="2" fill="none"/><circle cx="369" cy="110" r="9" fill="#facc15"/><path d="M369 158V184" stroke="#facc15" stroke-width="2"/><text x="386" y="202" font-size="15" text-anchor="end" fill="#facc15">stocktake: outside the window</text><circle cx="282" cy="100" r="2.6" fill="#34d399"/><circle cx="290" cy="100" r="2.6" fill="#34d399"/><circle cx="298" cy="100" r="2.6" fill="#34d399"/><circle cx="306" cy="100" r="2.6" fill="#34d399"/><circle cx="314" cy="100" r="2.6" fill="#34d399"/><circle cx="322" cy="100" r="2.6" fill="#34d399"/><circle cx="330" cy="100" r="2.6" fill="#34d399"/><circle cx="338" cy="100" r="2.6" fill="#34d399"/><circle cx="346" cy="100" r="2.6" fill="#34d399"/><text x="14" y="88" font-size="15" text-anchor="start" fill="#34d399">report, every day</text><path d="M136 84H262" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/></svg>
```

## Two mistakes, and only one of them makes a noise
Whoever reviews permissions can go wrong in two ways. They can remove what was needed. They can keep what was not.

The first mistake shows up in minutes: the program stops, someone calls, and everybody knows who removed it. The second does not show up. The extra permission sits quietly for years, and on the day it serves an intruder nobody remembers who kept it. Thomas Baumer and colleagues describe this asymmetry clearly: the wrong removal is noticed soon and falls on one person; the wrong approval stays invisible, and the responsibility is shared with everyone who approved before [@baumer2024, p. 248].

Now predict what a sensible person does, short of time and judged by what stops working. They keep it. Not out of carelessness, but because the organisation charges for one mistake and forgives the other. Any plan for narrowing access that depends on individual courage starts at a loss. We come back to this in "Break it on purpose", with numbers.

## Knowing does not lead to doing
One optimistic prediction remains: people who understand the risk will prefer the account with less power. Sara Motiee, Kirstie Hawkey and Konstantin Beznosov watched 45 people use their own Windows computers. All 45 worked every day with the administrator account. Almost all of them (91%) could not say what advantage the ordinary account has [@motiee2010, p. 1].

The study has limits. The sample is small, most of it was students, and the system belongs to another time. One detail is still of interest: 62% had already used an ordinary account and did not want it, because of the things it prevented. For these people, the experience of least privilege was the experience of running into closed doors.

The lesson is one of design. Saltzer had already written, in the seventh principle of the 1973 list, that people ignore or bypass protection for the sake of convenience, and that it therefore has to be natural to use [@saltzer1974, p. 2 of the manuscript]. The sixth principle without the seventh produces 45 administrators in 45 people.

# rodar
## What was found when granted and used were compared
The lesson's question has already been asked at scale, by researchers, in three very different places: phones, publishing pipelines and functions in the cloud.

| study | what it compared | size | result |
|---|---|---|---|
| Android [@felt2011, p. 8 of the PDF] | permissions the app requests against those the code requires | 795 apps with a full analysis | 32.7% asked for extra; about 30% after allowing for the tool's own mistakes |
| GitHub [@koishybayev2022, p. 2755] | workflows that declare their permissions against those left on the default, which was read and write | 447,000 workflows in 213,000 repositories | 0.2% declared them; the rest could write |
| AWS [@yeboah2026, p. 10] | permissions in the policy against those the code requires | 789 applications, 1,293 functions | 47.7% with excess; median of 9 granted for 1 needed |

Read the table slowly, because the three rows tell different stories.

**On Android, the excess was small.** Among apps with something extra, 56% had **one** extra permission, and 94% had four or fewer. Adrienne Felt and colleagues concluded that the authors were trying to get it right and failing through confusion: incomplete documentation, an example copied from a forum, a test permission nobody removed [@felt2011, p. 8, 10 of the PDF].

**On GitHub, the excess was the default.** Anyone who wrote nothing received write access to the repository. Almost nobody wrote anything. The authors count this as excess in 99.8% of cases. The number calls for care: they did not check how many of those workflows really had to write, for example to publish a release. What was proved is that 99.8% **had not decided**.

**In the cloud, the excess is uneven.** Half the applications have no detected surplus. The other half do, and a few have thousands.

## The excess grows by itself
One question about the table is missing: is the excess a snapshot of the beginning, or does it grow over time? Vincent Taylor and Ivan Martinovic photographed the Android app store for twenty months, up to June 2016. Every three months, on average, **13.2%** of apps gained at least one new sensitive permission, and 7.9% lost one. Most did not change [@taylor2016, p. 9].

The sum of the two flows is slow growth, almost invisible to anyone looking at a single app. The study does not say how many of the new permissions were needed. It says that gain and loss do not balance. That makes sense: there is an immediate reason to gain, because without it the new feature does not work. There is no reason at all to lose, because with it everything goes on working.

If you still wonder why the review has to be periodic, this is why. It is not because people were wrong to grant. It is because the tap that fills is wider than the drain.

## How to read "99.65% of permissions are unnecessary"
The AWS study has a line ready for a slide: 99.65% of the permissions could go. The sum is right. There are 538,390 granted and 1,896 needed, adding up every application [@yeboah2026, p. 10]. And the line misleads.

The total is dominated by those who used the asterisk, the sign that grants every action of a service at once. The 184 applications with an asterisk have, on average, 2,878 permissions. The 605 without it have 15 [@yeboah2026, p. 10]. Pick the application **in the middle** of the queue and you find 9 granted and 1 needed: a surplus of 89%, and not 99.65%. Both sums are true. The first describes the ecosystem, and the second describes your neighbour.

There are three more reasons to read calmly:

- **Who is in the sample.** These are public projects, with at least ten stars, built with one specific tool. Closed company systems may be better or worse. The study does not know.
- **What "needed" means.** It is what the code analysis found. A call made through a third-party library escapes it, as the authors themselves warn [@yeboah2026, p. 12]. That inflates the excess.
- **The numbers do not agree with each other.** The introduction speaks of an average of 418.75 permissions per application, and the results of 683.37. The text says that 93 applications with privilege escalation are 18.8% of the total, but 93 out of 789 is 11.8%. This is a manuscript that has not reached its final version. Here we use the totals and medians in the results section, which match the arithmetic.

You will also come across vendor reports with lines such as "identities use 1% of what they are given". They may be right. We do not use them because they open neither the data nor the method, and because whoever publishes them sells the repair.

What is left, adding it all up? Excess is **common** wherever someone has measured. Its size depends less on the skill of the programmer and more on two choices made by the platform: the default for those who do not decide, and how little effort it takes to ask for everything with a single sign.

## Measure it on your own machine
You can repeat the experiment with no cloud at all. SQLite, the database that already comes with Python, calls a function of yours for every table and column a command touches, and obeys the answer. The documentation suggests this feature for running commands from untrusted sources, and recommends starting by denying everything [@sqliteauth]. Here it does two jobs: first it **records**, then it **blocks**.

```python rodar
import sqlite3

READ = sqlite3.SQLITE_READ
db = sqlite3.connect(":memory:")
db.executescript("""
    create table loan (day text, book int);
    create table reader (id int, name text, phone text);
    create table inventory (book int, shelf text);
    insert into loan values ('Mon', 1), ('Mon', 2);
""")


def report(month):
    db.execute("select day, count(*) from loan group by day").fetchall()
    if month == 1:
        db.execute("select book from inventory").fetchall()


used = set()


def record(action, table, column, base, trigger):
    if action == READ and column:
        used.add((table, column))
    return sqlite3.SQLITE_OK


db.set_authorizer(record)
for month in [10, 11, 12]:
    report(month)
print("Used in three months:", sorted(used))


def enforce(action, table, column, base, trigger):
    if action == READ and column and (table, column) not in used:
        print("  blocked:", table, column)
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


db.set_authorizer(enforce)
for month in [12, 1]:
    print("Month", month)
    try:
        report(month)
        print("  report ready")
    except sqlite3.DatabaseError as error:
        print("  stopped:", error)
```

The program watched October, November and December, built the policy from what it saw and started applying it. December worked. January stopped at the inventory. In some thirty lines, you have seen the gain and the flaw of every tool that generates policy from use. The readers' phone numbers were protected without anyone thinking about them. And the stocktake broke.

Notice the grain. The policy was born with table **and column**, because that is what was recorded. The log decides how fine the cut can be: whoever records "accessed the database" can only allow or forbid the whole database.

## Have I watched for long enough?
The practical question comes next: when do you stop watching? Statistics has a beautiful result for this, from the line that Irving Good published in 1953 for another problem: estimating what is still unseen when you draw animals from a population with many species [@good1953]. Swap species for permission.

::: teorema What has not been seen is estimated by what was seen only once
Uses arrive one at a time, each drawn independently among kinds of permission with fixed chances $p_1, p_2, \dots$ that nobody knows. The chance that use number $n+1$ is of a kind **never seen before** equals the expected number of kinds seen exactly once in $n+1$ uses, divided by $n+1$.
:::

::: demonstracao
Use $n+1$ is of kind $j$, and $j$ is new, with chance $p_j (1-p_j)^n$. Adding up, the chance of something new is $\sum_j p_j (1-p_j)^n$. The expected number of kinds seen only once in $n+1$ uses is $\sum_j (n+1)\, p_j (1-p_j)^n$, because the single use can sit in any of the $n+1$ positions. One sum is the other times $n+1$.
:::

In practice: count how many permissions appeared exactly once and divide by the total number of uses. If you get 2 in 100, expect a surprise every fifty uses. It looks like a perfect stopping rule. See what it does with the library.

```python rodar
from collections import Counter


def log(days):
    lines = []
    for day in range(1, days + 1):
        lines += ["read:loans"] * 6 + ["write:report"]
        if day % 7 == 0:
            lines.append("read:fines")
        if day % 30 == 0:
            lines.append("write:closing")
        if day % 365 == 0:
            lines.append("read:inventory")
    return lines


for days in [7, 30, 90, 364, 400]:
    seen = Counter(log(days))
    total = sum(seen.values())
    singles = sum(1 for n in seen.values() if n == 1)
    print(
        f"{days:3} days: {len(seen)} permissions seen, new use per 100: {100 * singles / total:.2f}"
    )
```

At 90 days, the rule says **zero**. At 364 days, it still says zero. On day 365 the inventory reading arrives. The theorem is right. What failed was the assumption: the uses are not drawn at random, they have a **calendar**. The yearly task is not rare, it is punctual.

This is the exact version of the lesson's advice. The statistics of the log answer well about what happens by chance, such as the permission used only when a file arrives corrupted. About what has a date, they know nothing, and a person with a diary in hand knows everything. That is why there are two steps, and neither replaces the other.

A study with real data shows that statistics help as far as chance goes. Matthew Sanders and Chuan Yue took 4.7 million events from a company that sold software and used 77 AWS services with an "allow all" policy. They generated policies from windows of 7 to 60 days and tested them on the following period. Longer windows let through more legitimate work and also more excess, and the difference between them was small [@sanders2019, p. 10-11 of the PDF]. That company produced a great many repeated events. The library, with one stocktake a year, is another world.

## What waiting costs
The two sides still have to be put together. Each day of watching leaves the broad permission exposed. Each day fewer raises the chance of cutting something needed. A short sum puts both in the same currency.

Call $\rho$ the daily cost of living with the excess: the chance of a leak per day times the damage that exists only because of the extra permission. Call $B$ the cost of a stoppage. A needed permission, used on average $r$ times a day, is still unseen after $T$ days with chance $e^{-rT}$, if the uses fall at random. The cost of waiting $T$ days is

$$ C(T) = \rho\,T + B\,e^{-rT} $$

::: teorema When waiting is worth it
The best $T$ is $\frac{1}{r}\ln\frac{rB}{\rho}$ if $rB > \rho$. If $rB \le \rho$, the best choice is not to wait at all.
:::

::: demonstracao
The derivative is $C'(T) = \rho - rB\,e^{-rT}$, and it grows with $T$, so $C$ has at most one minimum. It is zero when $e^{rT} = rB/\rho$, which gives the $T$ in the statement, positive only if $rB > \rho$. When $rB \le \rho$, the derivative already starts at zero or above at $T=0$, and the cost only rises.
:::

The program does the sum for four permissions at once, with invented values: a stoppage costs 1,000, and the excess costs 2, 20 or 3,000 a day.

```python rodar
from math import exp

USES = {"daily": 1, "weekly": 1 / 7, "monthly": 1 / 30, "yearly": 1 / 365}
STOPPAGE = 1000


def cost(days, daily_risk):
    breaks = sum(STOPPAGE * exp(-r * days) for r in USES.values())
    return daily_risk * days + breaks


for name, risk in [("calm", 2), ("sensitive", 20), ("suspected", 3000)]:
    best = min(range(366), key=lambda d: cost(d, risk))
    print(
        f"{name:10} wait {best:3} days;"
        f" cost {cost(best, risk):5.0f},"
        f" at 90 days {cost(90, risk):6.0f}"
    )
```

Three situations, three answers. In the calm system, it pays to wait even longer than 90 days. In the system that holds sensitive data, the right wait drops to less than a month, and insisting on 90 costs almost 40% more. When a leak is suspected, the answer is **zero**: cut now and give back what is missed. The lesson's decision section said this in words. The formula shows where the turning point is.

It also shows what to do with the yearly permission. With $r = 1/365$ and $B = 1{,}000$, the turning point is at $rB \approx 2.7$ a day. If the excess costs more than that, no wait pays off for it: it is cheaper to **ask** someone. Asking costs one message and is worth a year of logs.

The numbers are invented, and the assumption of chance fails for anything with a date, as we have seen. Use the formula to put systems in order, and not to defend "26 days" in a meeting.

# linhas
## Six steps, and the work goes on through every one
The lesson's program splits one list into three. In real life, the list arrives in a mess, people depend on it and nobody wants to be the author of the stoppage. The path below is ours. It was put together so that, at any point, you can stop without leaving anything broken.

1. **Find out whose it is.** For each credential, write down the program, the person who answers for it and the last time the permission changed. A credential with no owner is the first finding, and usually the worst.
2. **Order by reach.** First what changes permissions, then what deletes, then what reads sensitive data in bulk. The rest can wait.
3. **Watch and ask at the same time.** The log runs by itself. The question to the owner goes out on the first day, and not on the ninetieth.
4. **Deny on paper.** Work out what the new rule would decide, without applying it, and note the differences.
5. **Remove from one program at a time**, at a quiet hour, with the owner warned and the way back rehearsed.
6. **Put the date of the next review** beside what stayed, with the reason.

Step 3 deserves a well-made question. "Do you still need this?" invites a "yes", because that answer costs nothing and a "no" might. Prefer questions with content: "On what day of the year does this run?", "What stops if I remove it on Tuesday at ten?", "Who notices first?". Whoever can answer has a rare use. Whoever cannot has told you that nobody knows.

## Deny on paper before denying for real
The fourth step protects the work the most, and many people skip it. The new rule runs beside the old one. The old one decides. The new one only gives an opinion, and the opinion is written down.

```python rodar
current = {"read:loans", "read:readers", "write:report", "delete:report", "read:inventory"}
new = {"read:loans", "write:report"}
differences = []


def allowed(action, day):
    if action in current and action not in new:
        differences.append((day, action))
    return action in current


requests = [
    (1, "read:loans"),
    (1, "write:report"),
    (2, "read:loans"),
    (9, "read:readers"),
    (9, "read:salaries"),
]
for day, action in requests:
    print(day, action, "passes" if allowed(action, day) else "denied")
print("The new rule would have blocked:", differences)
```

The request on day 9 passed, because the old rule still applies. And it left a message: under the new rule, it would have been blocked. Now there is a concrete question for someone, with a day and a time, before anything stops. The request for salaries was denied by both and does not go on the list: there is no difference to investigate there, only an attempt.

```svg alt="A request goes to two rules. The old one decides and lets it pass. The new one gets a copy, only takes notes, and the differences go to a list" legenda="Follow the two arrows leaving the request. Only the top one changes what happens. The bottom one produces the list that someone reads before the switch."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="10" y="92" width="88" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="54" y="121" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">request</text><rect x="148" y="28" width="116" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="206" y="50" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">old rule</text><text x="206" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">decides</text><rect x="148" y="152" width="116" height="52" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="206" y="174" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">new rule</text><text x="206" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">only notes</text><path d="M80 90L138.0 60.1" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M146 56L135.5 55.2L140.5 65.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M80 90L146 56"/></circle><path d="M80 142L138.0 171.9" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M146 176L140.5 167.0L135.5 176.8z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M80 142L146 176"/></circle><rect x="306" y="32" width="84" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="348" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">passes</text><path d="M266 54L295.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M304 54L295.0 48.5L295.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 54L304 54"/></circle><rect x="306" y="152" width="84" height="52" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="348" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">list of</text><text x="348" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">differences</text><path d="M266 178L295.0 178.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M304 178L295.0 172.5L295.0 183.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 178L304 178"/></circle><text x="200" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">someone reads the list before the switch</text></svg>
```

The same idea serves for replacing a whole system, and [aula:sombra] gives it more room. For permissions there is an advantage: comparing two yes-or-no answers is cheap, and there is no side effect to isolate.

**When to finish.** Switch when the list of differences has been empty for a full cycle of the work, or when every line in it has an answer. "Full cycle" means that month-end has gone by, if there is a month-end. If there is a yearly stocktake, it comes in through the conversation, because nobody will wait a year.

**When you cannot.** Some platforms only know how to deny or allow. The substitute is weaker: remove it in a test environment that receives the same requests, or remove it for one hour at an agreed time, with someone ready to give it back.

## Medicine has already studied how to take things away
Another profession has the same problem, with more research and more to lose. Older people build up medicines prescribed by different doctors over the years, and many no longer make sense. Removing one is frightening: nobody knows why it is there, and whoever stops it answers for what happens. The field calls the work **deprescribing**.

Emily Reeve and colleagues reviewed the published methods and proposed five steps: list everything the person takes, find what may not be serving, decide with them what can stop, plan the withdrawal and follow up afterwards, with a record [@reeve2014]. The resemblance to our six steps was not arranged. Three details from there improve what we do here.

- **One at a time.** If two leave together and something gets worse, you cannot tell which it was. The same holds for permissions, and it is the reason for "one program at a time", which haste tends to knock over.
- **What left comes back.** The authors cite studies in which a sizeable share of the withdrawn medicines reappears within months, often because someone new did not know about the decision. Write **why** the permission left, in the place where the next person will ask for it.
- **The person takes part from the start.** They know of uses that no chart records.

Does it work? Here the comparison becomes more interesting, because there is measurement. Amy Page and colleagues gathered 132 papers, with 34,000 participants. In studies without random assignment, withdrawing medicines appeared alongside a huge fall in mortality. In studies with random assignment, the fall could not be told apart from chance. Split by type, programmes designed **for each person** reduced mortality, with an odds ratio of 0.62 and an interval from 0.43 to 0.88. General education campaigns changed nothing: 1.21, from 0.86 to 1.69 [@page2016].

Two lessons, with the caveat that a credential is not a body and that the transfer is ours. The first: be wary of anyone who shows that "the teams that cut permissions had fewer incidents". Careful teams may do both. The second: a talk about least privilege for the whole company is the general campaign. Sitting down with the owner of **one** program, with its list in your hand, is what stands a chance.

## What the log does not tell you
Every tool has its blind spots, and the documentation usually states them in small print. The AWS version is worth a careful read, because the pattern repeats in the others. The items below are from the pages read on 29 December 2026.

- **The long-window reader sees little detail.** "Last accessed" information covers at least 400 days, for services. For actions, it covers the administrative ones, and not those that read and write the data [@awslast2026].
- **The policy generator sees up to 90 days.** It does not identify actions on the data, such as reading a stored file [@awsgera2026]. If the program reads files, the draft comes out without the main line.
- **An attempt counts as access.** Both features include **denied** requests [@awslast2026; @awsgera2026]. This is the failure the lesson showed in "Break it on purpose".
- **Handing a role to another service does not appear.** That action, one of the most dangerous on the platform, is not recorded and does not enter the generated policy [@awsgera2026]. The log's silence about it means nothing.

Turn the list into four questions for any tool: how far back do you see? In how much detail? Do you separate what passed from what was blocked? Which actions do you knowingly not see? The fourth is the one the salesperson does not bring ready.

## Two sources of evidence, each blind on one side
Besides watching the program run, you can read the code. The two approaches fail in opposite directions, and so they complete each other.

| | read the code | watch the use |
|---|---|---|
| sees | the path that exists and has never run | what really happened |
| misses | calls hidden in libraries | what has not happened yet |
| tends to | list too much, and sometimes too little | list too little |
| needs | access to the code, in the right language | time and a complete log |
| January task | shows up, if it is in the code | vanishes |

When the AWS study cut the policy of five applications on the basis of the code and set them running, only one function, in 31, broke because of the cut. The cause was a call made by a third-party library [@yeboah2026, p. 12]. The result is encouraging and small: five applications, chosen by the authors, in which each function does one thing. In the real AWS environment, a third of the functions could not even be compared, because of problems the authors put down to the set-up.

There is a Brazilian warning for anyone who trusts observation too much. Francisco Costa, in a thesis at the University of Brasília, assessed a technique with the same logic as our program: test an app, note which sensitive resources it uses and block the rest. The aim there was a different one, to recognise malicious versions of a known app. In the small data sets of earlier studies, the index that combines hits and misses was 0.90. In a larger and more varied set, it fell to **0.54** [@costa2025, p. 75-76]. The larger set had 4,076 pairs of apps. Two families of malicious programs accounted for a good share of the failures, and the author suggests that they download content over the network, something that watching sensitive calls could not tell apart. The reading we take away is ours: limiting a program to what it has already done does not protect against misuse of what it **could already** do.

## Splitting the program is worth more than tightening the policy
Sometimes the broad permission is needed, and what is wrong is the size of whatever receives it. In 2003, Niels Provos, Markus Friedl and Peter Honeyman showed this with a program that almost every server in the world uses, OpenSSH. It needs full power for a few moments, to switch users after the password. It ran **entirely** with that power.

They cut the program into two processes. One, small, keeps the privilege and answers a few requests. The other, large, talks to the network and can do almost nothing. They changed 2% of the existing lines and wrote about three thousand new ones [@provos2003, p. 8 of the PDF]. Counting the libraries, two thirds of the code came to run without privilege [@provos2003, p. 9 of the PDF]. The estimate that two thirds of future errors stop being serious depends on assuming that errors are evenly spread, and the authors call it a back-of-the-envelope sum. The shape of the gain is what matters: the part exposed to the network was no longer the dangerous part.

The same cut appears today at another scale. In the AWS study, 88.6% of applications gave **a single policy** to all their functions. The few with one policy per function had, on average, 23 permissions; those with a single policy, 739 [@yeboah2026, p. 8, 10]. This is no proof of cause, because those who separate policies may already have been more careful. It is a cheap place to look.

In the library, the report and the stocktake are two tasks with one owner and one credential. Splitting them into two programs solves the January case better than any window: the stocktake's credential stays off for eleven months, and the report's never sees the inventory.

## After cutting, resist joining everything up again
A well-made cut leaves a problem as a present: instead of one wide policy, there are dozens of small ones. Someone will propose grouping them. The proposal is reasonable, because anyone who keeps ninety lists by hand makes mistakes. The danger is that grouping brings back, quietly, the excess you have only now removed.

It pays to measure before deciding. For each grouping, count the roles and the **extras**: permissions a program receives only because a colleague in the group needs them.

```python rodar
needs = {
    "report": {"loans", "summary"},
    "dashboard": {"loans", "readers"},
    "billing": {"loans", "readers", "fines"},
    "stocktake": {"inventory"},
}


def excess(groups):
    total = 0
    for group in groups:
        role = set().union(*(needs[p] for p in group))
        total += sum(len(role - needs[p]) for p in group)
    return total


options = {
    "one role per program": [["report"], ["dashboard"], ["billing"], ["stocktake"]],
    "dashboard with billing": [["report"], ["dashboard", "billing"], ["stocktake"]],
    "one role for all": [list(needs)],
}
for name, groups in options.items():
    print(f"{name:23} {len(groups)} roles, {excess(groups)} extra")
```

From the first arrangement to the second, one role goes and one extra appears. From the second to the third, two roles go and eleven appear. The bend in the curve is in the middle. The decision also asks **which** extra it is: letting the dashboard read fines is different from letting the stocktake read readers.

Finding the smallest number of roles that covers everyone with no extras looks like a job for a machine. It is a hard problem in the technical sense: Jaideep Vaidya, Vijayalakshmi Atluri and Qi Guo showed that it is NP-complete, and defined versions that tolerate a little surplus in exchange for fewer roles [@vaidya2007]. Tools that propose roles use approximations. Treat the proposal as a draft, look at the extras and give each role a name a human being would recognise. A role that can only be called "group 17" usually joins things that have nothing to do with each other. When roles are enough and when they are not is the question of [aula:rbac].

## The default decides for those who do not decide
In 2022, almost every GitHub workflow could write to the repository because that was the default [@koishybayev2022, p. 2755]. On 2 February 2023, the company switched it: new accounts and repositories started with read-only permission. The notice carries the caveat that matters to this lesson: the change **does not affect** those that already existed [@github2023].

Think about what the two sentences say together. Changing the default is the cheapest measure there is, and it covers everything born afterwards. The old stock stays as it was, with the broad permission, until someone goes there. This lesson's work is the work on the stock. Changing the default belongs to the platform team, and it should come **first**, so that the stock stops growing while you clean. Whoever starts with the cleaning is mopping the floor with the tap open.

## The guest list, and the field that was born yesterday
The default also decides about what does not exist yet. At Folha Viva, each branch's report receives a copy of the readers table. Whoever set it up, years ago, wrote "all columns". In March, the registration team created a new column, with an emergency telephone number for readers who are minors. The next morning, it was in the branch reports. Nobody asked for it, nobody approved it, and nobody did anything against the rules.

There are two ways to describe what may pass. A list of what **stays out** has to guess the future: it stops what somebody has already imagined. A list of what **comes in** does not. The new field waits outside until somebody calls it by name. It is the same reasoning as at a party. The door works from the guest list, because a list of people to turn away would never be complete.

The PostgreSQL documentation shows the difference in a real product. When a table is replicated without a column list, every column created later is sent on its own. That is why a list naming all of today's columns is not the same as having no list [@pgcolunas]. Both copy the same thing today. Tomorrow, they do not.

The same page carries a warning against overconfidence: do not rely on this feature for security, because a malicious receiver can obtain columns that were not published [@pgcolunas]. The column list prevents accidents. Against someone acting on purpose, read permission has to be limited at the source.

Adélia, from security, proposed the list by name for the 14 branches. Breno, who makes the reports, answered: "I will turn into a beggar. Every column, a favour". Read the sentence twice. It contains a true sum: under such a list, he would have made eleven requests in the past year. It also contains something he did not say in full: today he decides alone what to show a branch, and he would start to depend on someone else's answer.

Breno and Adélia have the same manager, and neither is in charge of the other. These were the paths.

- **Keep "all" and send a notice for each new column.** It preserves Breno's autonomy and depends on somebody remembering the notice, in the busiest week.
- **A list by name, with every request approved by Adélia.** It closes the door and creates a queue with a single person in it.
- **A list by name, with two bands.** A column without personal data: Breno adds it himself and records the reason. A column with personal data: the owner of the register answers within two working days.

They kept the third. Of the previous year's eleven requests, eight would fall into the first band. What was lost was speed in the other three, plus the work, which nobody wanted, of classifying the 38 existing columns. Adélia gave way on a point that cost her something: she stopped seeing everything beforehand. She now sees it afterwards, in a monthly list.

Silence needs some care. If no request arrives in three months, is the list perfect, or have people given up asking? Francis Flynn and his co-author showed, in six studies, that people who need help underestimate the chance of hearing yes, and pay little attention to how much it costs the other person to say no [@flynn2008]. We read the abstract. The requests were direct ones between people, and the step to an access form is ours. The practical consequence is to publish the rate: "of the last 20 requests, 17 were accepted, in a day and a half on average". People who see that will ask. People who do not will copy a colleague's spreadsheet.

::: exercicio Three lines of a request
Write the template for a column request, with at most three lines to fill in, and the answer to this request from Breno: "I need the reader's neighbourhood, for the map of the branches".
:::

::: solucao
**Template.** Column, by name. Which question it answers and who reads the answer. Personal data: yes, no or do not know.

**Answer.** "Breno, neighbourhood is personal data, because it is tied to the register. For the map, would a count of readers per neighbourhood do? If so, I will add the count today, with neighbourhoods of fewer than ten readers grouped under 'other'. If you need each reader's row, tell me what for, and I will answer by Thursday."

**Criteria.** Does the template fit into three lines? Does it accept "do not know"? Does the answer offer a path on the same day? Does it give a date for the other one? A template with twelve fields teaches people to go round the rule.
:::

A principal changes the default once, for every report, and measures how long requests wait alongside the number of columns stopped. A director looks at who waits: if only the small branches do, the rule is equal on paper and unequal in use.

## What the standard asks for, item by item
The NIST catalogue of controls deals with the subject in AC-6. The main text fits in a sentence: allow only the accesses needed for the assigned tasks, for people and for the processes that act for them. The enhancements are more useful than the sentence [@nist80053, p. 36-38].

| enhancement | what it asks for | where this lesson meets it |
|---|---|---|
| AC-6(2) | those with power use an ordinary account for the rest | [aula:leiturapadrao] |
| AC-6(4) | separate processing domains | split the program |
| AC-6(7) | review privileges at a defined frequency and remove | the periodic review |
| AC-6(8) | a program does not run with more power than its caller | indirect reach |
| AC-6(9) | log the use of privileged functions | the evidence of use |

Notice that the standard leaves the frequency blank, for the organisation to fill in. Whoever writes "yearly" because the neighbour wrote it has missed a chance to think. The next section proposes a criterion.

In Brazil, institutions authorised by the Central Bank have had an explicit rule since December 2025. Access controls must include, at the least, the **periodic and timely review** of permissions, especially those of outsourced staff. The same resolution asks for tools to deal with unusual events in production and gives, as an example, attempts at privileged access at night and on non-working days [@cmn4893, art. 3]. "Timely" is the word to underline. A yearly review done on schedule does not cover the person who changed department in February. This summary does not replace a reading of the rule by whoever answers for compliance.

## How often to review
A permission stops being needed on some day or other. Until the next review, it is surplus. If reviews happen every $T$ days, the surplus lasts $T/2$ on average. With a yearly review, that is six months for each forgotten permission.

There are two ways to cut that number. The first is to review more often, and it costs attention, which runs out. The second is to tie the removal to the **event** that made it unnecessary: the person changed department, the contract ended, the program was switched off. The surplus then lasts hours, and the periodic review keeps the job of catching what slipped through.

A rule of thumb, which is ours and not a standard's: what changes permissions or reaches sensitive data, every three months; what writes, every six; what reads ordinary data, once a year; and what has an end date needs no review, because it ends by itself. The more permissions are born with a date to end, the less is left to review. It is the idea in the lesson's challenge, seen from a distance.

# quebre
## A front-door server that could reach seven hundred stores
In March 2019, someone from outside copied about 30 gigabytes of card applications from the American bank Capital One. About 106 million people in the United States and Canada were affected. The bank found out in July, from an e-mail someone sent to its disclosure channel [@neto2021, p. 51, 54, 56].

Nelson Novaes Neto and colleagues, partly researchers and partly staff of a Brazilian bank, rebuilt the case from public documents. The path, in broad lines: an internet-facing server, which acted as a protective filter, was tricked into fetching its own credential and handing it over. With it, one could list the account's file stores and copy the contents. The complaint speaks of more than 700 stores within that credential's reach [@neto2021, p. 58].

Stop at that number. A protective filter examines requests that come in from the street. Why would it need to read seven hundred stores of customer data? The public documents do not answer, and there may have been a reason. What the authors conclude is that several controls were missing, and managing permissions with least privilege is among them [@neto2021, p. 61, 65].

Two cautions before turning the case into a slogan.

**The permission was not the only cause.** There was the flaw that gave up the credential, the lack of an alert during the copy and the four-month delay. The American regulator imposed an 80 million dollar penalty and based the decision on something else: the lack of an effective risk assessment process **before** moving operations to the cloud, and the delay in putting it right [@occ2020]. The broad permission was a symptom of that.

**The short version goes round wrong.** One of the studies we use sums up the case as "a compromised function" [@yeboah2026, p. 8]. The case study describes a server. When you tell this story, go to the longer account.

What would least privilege have changed? The flaw in the filter would still exist. The credential would still be stolen. The person would list the stores and see **none**, or the few the filter needed. This is Saltzer's argument in its pure state: it does not prevent the accident, it shrinks what comes after.

## The review that approves everything
A company reviews permissions every year. Forty managers receive spreadsheets, tick and return them. The auditor sees forty signed spreadsheets. What changed?

Thomas Baumer and colleagues brought together two numbers that are uncomfortable side by side. Ten specialists in access management estimated that, in medium and large companies, about **22.8%** of authorisations are excessive. And an earlier study, which they cite and we have not opened, found reviews in a real company that removed **1.2%** [@baumer2024, p. 239].

Do the sum with a thousand permissions. There would be 228 to remove. The review takes out 12. If all 12 are right and no new excess is born, it would take nineteen rounds to reach the end. With a yearly review, nineteen years. The new excess is born well before that.

The two numbers come from different places, and the first is the opinion of ten people. The distance between them is so large that a conclusion survives even with room for error.

The group went further and ran an experiment. One hundred and two students at a German university each reviewed 160 invented authorisations, **half** of them excessive. The screen came in three forms: with nothing ticked, with everything ticked to approve, or with everything ticked to remove. What they found:

- **People approve too much even without pressure.** They approved 56%, when the right figure was 50% [@baumer2024, p. 247].
- **The review helps and does not solve.** The share of excess in what remained fell from 50% to 21.6% [@baumer2024, p. 247].
- **Ticking "remove" by default changes the number and not the quality.** People removed more, including what was needed. Overall accuracy did not change in a way that can be told apart from chance [@baumer2024, p. 247].
- **Haste costs.** Those who finished within six minutes got 77% right, against 91% for the whole group. There were only six of them [@baumer2024, p. 249].

In real life the proportion is different, there is a relationship between reviewer and reviewed, and nobody knows the right answer. The authors say so, and expect worse results outside the laboratory.

What can we use? Asking for more effort does not help. Change what the person sees and what they are held to:

1. **Show the last use beside each line.** The question stops being "do you trust this person?" and becomes "why keep what has not been used since March?".
2. **Send fewer lines.** Only what reaches something sensitive, what has never been used and what changed since last time.
3. **Ask for a reason to keep**, and not to remove. It is the reverse of what almost every screen does.
4. **Count correct removals**, and not spreadsheets returned. Plant a few permissions you know to be wrong and see how many come back ticked. Say that you do this.
5. **Protect whoever removed.** If a ten-minute stoppage becomes a public telling-off, the next review will approve everything, and rightly so.

## Cutting by the average and leaving the bottleneck
A fictional team has a dashboard with the number of permissions per program. In three months, the number falls from 12,000 to 2,500. There is a celebration. In the fourth month, a supplier is broken into, and the credential the team gave it can change permissions. The whole cut is undone in a minute.

The mistake is that of the indicator that replaces the goal, the subject of [aula:goodhart]. Here it has a form of its own: the permissions that are least trouble to remove are the most harmless ones, because nobody defends them. The dangerous ones have an owner, urgency and history. A target based on counting pushes the team towards the first kind.

Change the measure. Instead of "how many permissions exist", ask **"how many credentials, on their own, can reach the worst thing that could happen?"**. Write the worst thing in one line, for example "delete the loans and the backups". Count the credentials that get there, directly or indirectly. That number is usually small, frightens more than the big one and falls slowly. When it changes, something has really changed.

## The emergency door that became a corridor
Every cut in permissions needs a way out for the day the rule is wrong. The way out has an old name, from the fire alarm behind the glass. What happens to it after four years of use?

Ana Ferreira and colleagues had the logs of a hospital in Porto. Portuguese law restricts genetic reports to a defined group of professionals. Until April 2009, the system did nothing about it: of 1,001 accesses to these reports, 842, or **84%**, came from people outside the group. In May a screen arrived that warned, quoted the law, asked for a reason and let people go ahead [@ferreira2013, p. 48-49].

```svg alt="Two bars. Of 5,608 attempts from outside the group, 55 per cent went ahead and 45 per cent gave up. Among those who went ahead, 40 per cent chose urgent, 27 per cent said they were in the group and 33 per cent wrote their own words" legenda="From May 2009 to December 2012, only for people outside the authorised group. The bottom bar breaks down the 3,071 who went ahead. Data from Ferreira and colleagues."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">5,608 attempts from outside the group</text><rect x="14" y="38" width="204.6" height="48" rx="4" fill="#3a3312" stroke="#facc15" stroke-width="2"/><rect x="218.6" y="38" width="167.4" height="48" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="116.3" y="60" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">55%</text><text x="116.3" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">went ahead</text><text x="302.3" y="60" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">45%</text><text x="302.3" y="79" font-size="15" text-anchor="middle" fill="#e6edf3">gave up</text><path d="M14 90L14 134M218.6 90L386 134" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="6 5"/><text x="14" y="128" font-size="15" text-anchor="start" fill="#e6edf3">  </text><rect x="14" y="138" width="148.8" height="48" rx="4" fill="#3b1d22" stroke="#fb8b8b" stroke-width="2"/><text x="88.4" y="160" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">40%</text><text x="88.4" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">urgent</text><rect x="162.8" y="138" width="100.44" height="48" rx="4" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="213.02" y="160" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">27%</text><text x="213.02" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">in the group</text><rect x="263.24" y="138" width="122.76" height="48" rx="4" fill="#2c1f40" stroke="#c084fc" stroke-width="2"/><text x="324.62" y="160" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">33%</text><text x="324.62" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">own words</text><text x="200" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">reason chosen by those who went ahead</text></svg>
```

Read both sides. Almost half of the attempts, 45%, **stopped** at a warning. These were accesses that used to happen with nobody watching. And more than half went ahead: 3,071 times in under four years. The most common reason was the ready-made option "I have urgency" [@ferreira2013, p. 49].

The three professionals who broke the glass most often each chose **always the same answer**, over the four years [@ferreira2013, p. 50-51]. One of them ticked "I belong to the group", and perhaps really should have. Among the free-text answers, half said "I am the patient's doctor and I requested the test" [@ferreira2013, p. 49]. That does not describe an emergency. It describes ordinary work, with the rule written another way.

The authors accuse nobody, and they are right: the log does not say which accesses were improper. What it says is that the policy needed review, and that nobody had reviewed it. The emergency exit worked as a **gauge of the rule**, and the gauge was not connected to anyone.

The team at Google writes the same thing as a practice: when a specific task needs the emergency door, it is a sign that a normal route is missing. They suggest reviewing its uses at the team's weekly meeting, with people who understand the context [@barrett2020]. And they ask for the mechanism to be tested regularly, by those who will need it. The lesson [aula:politicaacesso] tells of another hospital, with another ending.

## An emergency access that defends itself
Five properties come out of the two accounts. The program shows all five at work, with the clock passed in from outside, so that the output is always the same.

```python rodar
class Emergency:
    def __init__(self, minutes):
        self.limit, self.opened, self.log = minutes, None, []

    def open(self, who, reason, now):
        self.opened = (who, now + self.limit)
        self.log.append([now, who, reason, "to review"])
        return f"ALARM: {who} opened the emergency access"

    def allowed(self, who, now):
        if self.opened is None:
            return False
        owner, end = self.opened
        return who == owner and now < end

    def review(self, number, by, conclusion):
        if by == self.log[number][1]:
            return "refused: another person must review"
        self.log[number][3] = f"{conclusion} ({by})"
        return "reviewed"


glass = Emergency(minutes=60)
print("before:", glass.allowed("Rute", 0))
print(glass.open("Rute", "stocktake stuck, ticket 812", 5))
print("in time:", glass.allowed("Rute", 30))
print("someone else:", glass.allowed("Caio", 30))
print("expired:", glass.allowed("Rute", 65))
print(glass.review(0, "Rute", "all fine"))
print(glass.review(0, "Davi", "create a January permission"))
print(glass.log[0])
```

- **Closed by default.** Before it is opened, the answer is no.
- **Opens without asking leave, and makes a noise.** Someone in an emergency does not wait for approval. The alarm replaces the approval.
- **Holds for one person.** Caio does not get to use the door Rute opened.
- **Closes by itself.** At 60 minutes it is over, even if nobody remembers.
- **Another person reviews, and the review ends in a decision.** The conclusion there is not "all fine". It is "create a January permission".

The last line is the one the hospitals teach. If the review can only conclude "justified" or "unjustified", the door becomes a corridor. Give it a third outcome: **the rule is wrong**.

One hard choice was left out of the code. If there is a use nobody has reviewed, should the door open again? Locking it protects against abuse and may shut someone out at the worst moment. This lesson chooses to open and to make more noise. For data that cannot be unseen, the opposite choice is defensible.

Two things the example does not show. The emergency credential has to work when the identity system **is down**, because that is one of the days it will be used. And it has to be rehearsed, on a set date. A key stored three years ago, which nobody has tested, is a hope.

## The most dangerous credential has a name: Dalva
The measure that swaps "how many permissions?" for "how many credentials reach the worst?" arrived at Folha Viva. Adélia, from security, wrote the worst in one line, "delete the loans and the backups", and counted who can do that without asking anyone for help. There were six: Dalva's account, that of the director, Quitéria, a support account used by several people, a supplier's, and those of two programs.

She started with Dalva, who uses hers every day. She sent a short message: "In line with security policy, your administrator access will be removed on Friday".

Dalva built the loans system eleven years ago. She read it twice and walked over to Adélia's desk. "Eleven years. I have never lost a book. What did I do?"

### The question deserved an answer
She did nothing, and that is the part the message hid. The principle was never about trust. Saltzer was thinking of accidents, and of how much has to be investigated afterwards. If someone steals Dalva's password, the thief does not inherit her care. The thief inherits her reach.

Dalva has a practical reason too. In the last year she was called nine times between 10 p.m. and 6 a.m., and she solved almost everything in ten minutes because she did not have to wake anyone. Whoever takes the access away without mentioning this is handing those nights to someone who does not yet know how.

And there is what she did not say in full. In that building, administrator access had become a kind of rank. To lose it by message, first on a list of six, sounds like a demotion.

Jennifer Marr and Stefan Thau studied what happens to the performance of people who fall in standing. Among professional baseball players, those who had high status and lost it went on to play worse; those who had little did not. A group experiment repeated the pattern. In another, high-status people recovered their quality after reaffirming what they valued in themselves [@marr2014]. We read the abstract. Access to a system is not an athlete's ranking, and the step across is ours. It suggests one precaution: the loss may cost most work precisely in those who know most, and **recognising what the person is, with facts, is part of the cut**.

### An exception for those who deserve it?
That was Quitéria's first idea: "Leave Dalva's. The other five go". It seems fair and it settles the week. In exchange, the exception teaches that access measures esteem, and everyone who loses theirs will know what they are worth to the organisation.

Adélia changes the order. The first access to go is the **director's**, which she had not used for 400 days. Quitéria says so at the general meeting, in two sentences. On the same day the supplier's goes, and so does the support account. The two programs are divided the following week. Dalva comes last, and designs her own part.

The result is the emergency door of the previous section, with her hand in it. Day to day, an ordinary account. When she needs it, she opens the larger access herself, for one hour, without waiting for anyone. Opening it alerts Adélia, and somebody reads the reason on the next working day. Dalva writes the steps of those nine nights and teaches Edilson, who can now open it too.

**What it cost.** Four more minutes on each night call: at nine a year, 36 minutes. That is little. The rest weighed more. Dalva's work is now read by someone who understands the system less than she does, she spoke little in meetings that month, and she told Adélia that the first message still hurt. The credentials that could reach the worst at any moment went from six to **zero**.

::: exercicio The message to Dalva
Rewrite "In line with security policy, your administrator access will be removed on Friday". It has to fit in six lines. Then say in what order you would deal with the six credentials, and why.
:::
::: solucao
"Dalva, may I come by at 2? Six accounts can delete the loans and the backups today, and yours is one of them. If any one of them is stolen, we lose everything, and that does not depend on how careful its user is. The first to go is Quitéria's, on Monday. Yours changes last, with a way for you to open it yourself at night. I would like to design that with you, because only you know what happened in this year's nine calls."

Order: those with power who do not use it, then the outside and shared accounts, then the programs, and lastly whoever depends on the access to do their work.

**Marking, from 0 to 5.** Explains the risk by the credential, and not by the person (1). Shows that the rule reaches the leadership first (1). Settles the nights before cutting (1). Asks for something only she knows (1). The conversation happens before the date, and not after it (1).
:::

**One step up.** A principal always starts the list with the leadership, and puts the last use beside each credential: unused power at the top of the house is the cheapest cut and the one that teaches most. Those who run the organisation ask where the idea that access is rank came from. Quitéria asked for hers in her first week, "in case I need it". She never did. Everyone saw her ask.

## Who pays for the closed door
Sara Sinclair interviewed and observed 52 people in four organisations from the financial, software and health sectors. The conclusion of her doctorate is dry: the practice of access control is, at best, dysfunctional, because the models assume a world that does not exist [@sinclair2013]. Of this work we read the abstract.

Cutting permissions has costs that seldom appear in the spreadsheet of whoever proposes it.

**The wait falls on those with the least voice.** The director who loses an access calls and gets it back. The outsourced worker on the night shift opens a ticket and loses the night. Measure response time by group, and not only the average.

**The shortfall turns into a workaround.** Whoever cannot work with their own account borrows someone else's. The result is worse than the starting point: the access is still there, and now the log lies about who did it.

**Evidence of use is also a record of people.** What shows that a program read a table shows that a person worked at 11 p.m., and at what pace. Say what the log is for, limit who reads it and delete it on time. Using it later to judge performance destroys the trust the review depends on. The lesson [aula:dadospessoastime] deals with this.

**Cutting can be used against someone.** Taking access away from a person in conflict with their manager, in the name of security, is a known abuse of any control. The antidote is the criterion: the list comes from use and reach, it applies to everyone, and whoever loses access is given the reason and a way back.

## When not to use this recipe
- **When a leak is suspected.** Cut first. Ninety days of watching, in that case, means watching the intruder.
- **When the permission can be replaced by something else.** A program that no longer has a purpose does not need less privilege. It needs to be switched off.
- **In a system about to be retired.** If it dies in two months, cut only what changes permissions and spend the effort on the exit.
- **Where a shortfall kills.** In health care, transport and energy, wrongly denying can be worse than wrongly allowing. Start with what writes and what changes, and leave urgent reading with a generous and well-read emergency door.
- **In a team of two, with the whole method.** Six steps for three credentials is theatre. Ask the question, remove what nobody defends and put a date on the rest.

# agora
## Ninety minutes on Monday
**Twenty minutes: choose one credential.** Only one, the one with the widest reach you know. Note the program, the person who answers for it and what it can do. If nobody knows who answers, stop here: you have found this week's work.

**Thirty minutes: build three columns.** Granted, used in the last 90 days, and stated reason. Fill in the first two from the log. Leave the third blank.

**Twenty minutes: ask the questions.** Send the owner only the unused lines, each with a question that has a date in it: "on what day of the year does this run?". Give a deadline and say what happens without an answer.

**Twenty minutes: write the way back.** The exact command that gives the permission back, who can run it and how long it takes. Run it once, now, in a test environment. With no rehearsed way back, there is no removal.

The removal itself is for another day. Whoever tries to do it all on Monday usually ends up giving it all back on Tuesday.

## A permission's record, filled in
This is the shortest document that will hold up in an audit. One line per permission that stays. The example is from the lesson's fictional network.

| field | example |
|---|---|
| who receives it | the stocktake program |
| what | read `inventory`, column `book` |
| what for | yearly count of the collection |
| who answers | Rute, collection coordinator |
| evidence of use | ran on 4, 5 and 6 January |
| valid until | 6 January, with renewal requested in December |
| if missing | the stocktake stops; nobody in the public notices |
| how to give back | ticket with the name of the permission; ten minutes |
| next review | December |

The field that changes the most decisions is "if missing". It forces you to say who suffers and how much. Permissions for which nobody can fill in that field are the strongest candidates to leave.

## The message that prevents half the arguments
The message that announces the cut sets the tone of the next three months. "For security reasons, we are removing unnecessary access" tells people little and sounds like an accusation. A better version says five things, in this order.

1. **What will change, and when.** "On Tuesday the 12th, at 10 a.m., the report program will no longer be able to delete files."
2. **Why this one.** "It has deleted nothing for a year. If the credential leaks, today it can delete everything."
3. **What does not change.** "The daily report stays the same."
4. **What to do if something stops.** "Call this number. Giving it back takes ten minutes and needs no written justification."
5. **What we want to know.** "If it deletes something on some date in the year, tell us by Friday."

The fourth item is what buys patience. Giving back **first** and asking afterwards costs little: the permission already existed yesterday. Demanding a form from someone whose service is down teaches everyone to answer "I need it" to the next question. And count the returns out loud. A team that has never given anything back has probably cut little, or is not listening.

## Exercises
::: exercicio 1. Excess, shortfall and what the log shows
A program has been granted permissions A, B, C, D and E. The task needs A, B, C and F. Over 90 days, the log shows use of A, B and D. Give the excess, the shortfall, what a policy copied from the log would break and what it would keep without need.
:::

::: solucao
Excess: $G \setminus N = \{D, E\}$. Shortfall: $N \setminus G = \{F\}$, and the program must already be failing somewhere because of it. The policy copied from the log would be $\{A, B, D\}$. It would break C, which is needed and was not used in the window. It would keep D, which was used without being needed. Only E comes out right. One hit, one noisy mistake and one silent mistake.
:::

::: exercicio 2. What the silence is worth
A permission has not been used in 180 days. If uses fall at random, what frequency is still compatible with that silence, at the 5% criterion? And if the permission serves each quarter's closing, what is the chance of 180 days of silence?
:::

::: solucao
By the rule of three, up to $3/180 \approx 1.7\%$ a day, or about one use every 60 days.

In the second case, the question changes. Any window of 180 days in a row contains at least one quarter-end, so the silence would be **impossible** if the closing really used the permission. Here the log proves something: it does not serve the closing. The calendar, which got in the way with the stocktake, helps this time. The lesson is to choose a window longer than the longest known cycle.
:::

::: exercicio 3. The order of the cleaning
You have time to deal with two of these four permissions of the same program. (a) Read 40 tables of public statistics, unused for a year. (b) Assume the administration role, used once in 90 days. (c) Delete backup files, unused. (d) Read the register with phone numbers, used every day. Which, and why?
:::

::: solucao
First (b): by reach, it is worth all the others, and the single use deserves a conversation. What was done that day? It almost always fits in a smaller permission. Then (c): whoever deletes the backups turns an incident into a permanent loss, and there is no use to protect.

Permission (a) improves the indicator the most, with 40 fewer lines, and hardly changes the risk. It is the trap for those who count permissions. Permission (d) is needed as **reading the register**, and the phone number perhaps is not. Note it for the next round: cut by column.
:::

::: exercicio 4. Prove that splitting does not make it worse
A program with permissions $G$ is split into two, with $G_1$ and $G_2$, such that $G_1 \cup G_2 = G$. An intruder takes one of the two. Show that they never reach more than they would have before. State a condition without which the proof fails.
:::

::: solucao
Reach is **monotone**: with fewer permissions to start from, you do not get to anything that was out of reach before, because every path that uses only elements of $G_1$ also exists in $G$. Since $G_1 \subseteq G$, the reach of $G_1$ is contained in that of $G$. The same holds for $G_2$.

The hidden condition is that the split creates no **new permissions**. The two programs have to talk, and the channel between them is a permission that did not exist. If $G_1$ can ask $G_2$ for anything at all, the intruder reaches everything by asking. In OpenSSH, the process with privilege answers only a short list of requests, according to the stage the connection is at. That list is what holds the proof up.
:::

::: exercicio 5. Redo the headline's arithmetic
Three applications have, granted and needed: 9 and 1; 4 and 4; 5,000 and 3. Work out the percentage of unnecessary permissions adding everything up, and the median of the percentages. Write the honest sentence for the board.
:::

::: solucao
Added up: 5,013 granted and 8 needed, 99.8% unnecessary. Per application: 88.9%, 0% and 99.9%. The median is 88.9%.

An honest sentence: "of our three applications, one is at the minimum, one has eight permissions too many, and one asks for almost everything there is; that is where we will start". It has the same data as the headline and says what to do.
:::

::: exercicio 6. The cost of waiting
The excess costs 10 a day and a stoppage costs 500. A needed permission is used on average once a week, at random. How long should you wait? And if it is used once a year?
:::

::: solucao
Weekly: $r = 1/7$, $rB = 500/7 \approx 71.4$, greater than 10. So $T = 7 \ln(7.14) \approx 13.8$, about two weeks.

Yearly: $rB = 500/365 \approx 1.37$, less than 10. It is not worth waiting for: ask the owner. The formula does not say to cut without asking. It says that the log is an expensive way to get this piece of information.
:::

::: exercicio 7. The review screen
A tool shows the manager: the person's name, the technical name of the permission, and two buttons, with "approve all" at the top. Point out three problems and redraw the line. What measure would show that the new screen is better?
:::

::: solucao
Problems: the technical name does not say what can be done; the last use is missing; "approve all" turns the review into one click. New line: "Caio **can delete** the reports of every branch. Last use: never. Received in March 2023, for the migration, which is over. [Remove in 7 days] [Keep, because...]".

The measure is **not** the number of removals. Baumer's experiment shows that you can raise removals without improving accuracy. Plant permissions you know to be wrong and others you know to be right, and compare the two rates before and after.
:::

## A qualifying case: four reports that do not fit together
The fictional network Clínicas do Vale has 14 clinics, 600 people and 90 programs. An audit asked for "compliance with least privilege within 60 days". You are given four documents.

1. **Analysis tool.** "96% of granted permissions were not used in 90 days." Five programs hold 80% of them.
2. **On-call team.** In the quarter, there were 41 uses of the emergency access. In 29 of them, the reason was "integration down", from the same laboratory tests program.
3. **Nursing coordination.** A cut made last year removed the reading of allergies from the night shift for three hours. Nobody was hurt. Trust in security ended.
4. **Supplier of the tests system.** The contract requires its program to run with administrator power. "Without that, we do not give support."

The audit wants a date. The board wants a number.

**Task.** In up to three pages: what the 96% proves; the order of attack; what to do about the on-call team, nursing and the supplier; what to tell the audit; and which three measures to follow. Also say what you are **not** going to do.

::: solucao
**The 96%.** It proves that there is a great deal of excess in total, and that it lives in five programs. It does not prove that 96% can go: 90 days do not see a yearly task, and the number does not separate reading from changing. The useful sentence is "five programs; let us start with them".

**The order.** By reach: what changes permissions, in the five. Then what deletes. Clinical reading comes last, with denial on paper for a full cycle. It is also defensible to start with the tests program, because it appears in two documents.

**The on-call team.** Twenty-nine out of 41, or 71%, with the same reason. That is not an emergency, it is a missing permission or a defect. Fix it first: it is quick, it improves someone's life and it gives the emergency door its meaning back.

**Nursing.** This account brings the most important piece of information in the set. A shortfall, there, can injure. Acknowledge last year's mistake in writing, bring the coordination into choosing the order and promise a way back within minutes, at any hour, **demonstrated** before the first removal.

**The supplier.** Ask for the list of what the program does and the justification of each item. While the answer is on its way, limit in the other directions: machine of origin, hours, a log of everything. Take the clause to the renewal. Refusing the contract tomorrow would be courage with other people's risk. Accepting in silence will not do either: the deviation goes into the risk register, with an owner and a date.

**The audit.** Do not promise "compliance". Promise, within 60 days, the five programs without the power to change permissions, the emergency door under weekly review and a dated plan for the rest.

**Three measures.** How many programs can reach the changing of permissions; the share of emergency uses that became a rule or a repair within 30 days; the time to give back a permission removed by mistake, on the worst shift.

**What not to do.** Do not publish the percentage of permissions removed as a target. The team would hit it by removing harmless reads.

**Marking criteria.** Separating what the number proves from what it suggests (20%). Ordering by reach and by who suffers from a shortfall (25%). Treating the emergency as a symptom (15%). Dealing with the supplier without bluster and without surrender (20%). Answering the audit with a commitment that can be verified (10%). Saying what was left out and what would change the recommendation (10%).
:::

## A research project that fits in one term
**Question.** Do questions with a date ("on what day of the year does this run?") reveal more rare uses than the common question ("do you still need this?")?

**Method.** Choose an organisation with at least a hundred permissions unused in the last quarter. For each permission, draw which of the two questions the owner receives. Compare the share of answers that point to a specific future use. Follow one cycle of the work and see which uses took place.

**Data.** The answers, the usage log and the permissions given back after removal.

**Threats to validity.** The same owner may receive both forms and compare them; draw by owner, and not by permission, if there are few. A detailed answer may be made up, and only the follow-up tells. One organisation does not represent the others.

**Ethics.** The answers must not be used to judge whoever gave them. Say so in the invitation, and keep to it.

# lembrar
## What is firm and what is a bet
**Firm.** Saltzer's argument: less privilege shrinks the damage and the investigation. Excess is common wherever someone has measured. The tool's default decides for almost everyone. The usage log does not see a task with a date.

**Likely.** Splitting programs pays better than tightening the policy of one large program. Showing the last use improves the review. Both ideas have support from observation and from cases, with no controlled test that we have found.

**A bet.** The time limits: 90 days, three months, a year. None of them came from a measurement. Treat them as a starting point and correct them with what turns up.

## Before, after or by asking
::: debate Who should say what is needed?
**The code.** Those who work with analysis before publication hold that waiting for use is too late: the broad permission has already been live. Yeboah-Duako and Datta make this argument against tools that look only at what has already been installed [@yeboah2026, p. 2].

**The log.** Sanders and Yue treat the matter as a balance between two errors, measure both and show that mining the log does well on both sides in their data [@sanders2019]. Ka Lok Wu's group follows the same line with a method that tightens an existing rule without denying anything the log shows as legitimate [@wu2026, p. 1].

**The person.** Those who study reviews show that a person decides badly when deciding alone, tired and without information [@baumer2024].

**When each one is right.** The code, for what is yet to be born. The log, for what already runs and repeats. The person, for what has a date, for what is serious and for what neither of the two explains. The lesson defends all three, in this order, and is wary of anyone who sells only one.
:::

## Open problems
::: aberto How much of the excess turns into damage?
The studies count permissions that are left over. We did not find, in this search, one that links the size of the excess to the harm of real incidents. The AWS study classifies permissions by possible type of attack and says clearly that this is an approximation [@yeboah2026, p. 9].

**How to investigate.** Take public accounts of incidents that describe the credential used, and estimate what it reached and what it would have reached at the minimum. **Threat:** only the big incident gets published, and the excess will always look guilty.
:::

::: aberto How do you limit a program whose work changes with every request?
The principle assumes that the task is known. Schneider already pointed out the difficulty of knowing what an extension ought to do [@schneider2003, p. 210-211]. An assistant that chooses its own actions takes this to the extreme. The lesson [aula:menorprivagente] starts there.

**How to investigate.** Compare a fixed permission per program with a permission granted per request, and measure interrupted work and improper actions. **Threat:** laboratory tasks have a clear end, and real ones do not.
:::

::: aberto Does a person review better with a machine's help, or only faster?
In Baumer's experiment, the screen with everything ticked to approve saved about a quarter of the time and did not harm accuracy. Half of the authorisations, however, were excessive, and that does not look like real life [@baumer2024, p. 247-248].

**How to investigate.** Repeat it with 5% and 20% excess, with professionals and with suggestions that are sometimes wrong. **Threat:** whoever knows they are in an experiment reviews with more care.
:::

## What would make this lesson change its advice
If a study showed that organisations with less excess suffer the **same** damage per incident, the effort should go to detection and recovery. If wrong removals turned out to be frequent and serious in health or energy, the order of the work would change: first the quick way back, then the cut. And if platforms came to deny by default in the old stock as well, half of this lesson would become history.

## To take away
- Compare granted, used and **needed**. The third appears only in conversation.
- Start with what changes permissions. Counting lines misleads.
- Cut in the cheap direction: action, object, time or condition.
- Change the default before cleaning the stock.
- Deny on paper for a full cycle.
- The log answers about chance. For the calendar, ask.
- Repeated use of the emergency door is a request for a new rule.
- Rehearse the way back before the way out.
- When a leak is suspected, reverse everything: cut first.
