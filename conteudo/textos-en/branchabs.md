# ideia
## The branch left Git and moved into the code
The name confuses almost everyone. *Branch by abstraction* makes people look for a branch in Git, and the technique exists so that you do not need one.

Paul Hammant put the technique on paper in 2007, saying that it was already old and that the name came from a colleague, Stacy Curl. His example is the replacement of a database access library used by thousands of classes. The usual reaction would be: "that will break the project for weeks, open a separate branch". His proposal is to make the separation **in the code**, with everything going into the main branch at each step [@hammant2007].

The sequence has six steps. Each ends with the system working and a commit on main [@hammant2007]:

1. Create an abstraction over the part that will change.
2. Make all the code that used the part directly go through the abstraction.
3. Write the second implementation, with tests of its own.
4. Move the uses to the new one.
5. Delete the old one.
6. Remove the abstraction, if it turned out ugly.

The first pass gathered all this into four stages. Notice step 6, which often vanishes from explanations: **the abstraction can be scaffolding too.** If `delivery_price` only existed to hide two engines and now there is one, perhaps it no longer has a reason to exist.

::: definicao Replacement by abstraction, in this lesson
Let $P$ be a part of the system used by clients $C_1, \dots, C_n$. A **replacement by abstraction** is a sequence of small changes on the main branch in which (a) every $C_i$ comes to use $P$ only through an interface $A$; (b) a second implementation of $A$ lives alongside the first for a limited time; (c) the system can be released after **each** change; and (d) one of the two implementations is deleted at the end.
:::

Condition (c) separates the technique from "refactoring with care". Condition (d) separates it from "having two ways of doing it". One of the two is missing in almost every case that goes wrong.

```svg alt="Five columns: create, move, coexist, switch, delete. The old exists in the first four and the new in the last three; the flag, only in coexist and switch" legenda="Filled: the code exists. Dashed: it does not. The yellow band is the time when you pay twice. Stopping inside it is the most common way for the method to fail."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="55" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Create</text><rect x="24" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="24" y="92" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><text x="127" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Move</text><rect x="96" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="96" y="92" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><text x="199" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Coexist</text><rect x="168" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="168" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="271" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Switch</text><rect x="240" y="42" width="62" height="40" fill="#94a3b8" opacity=".8"/><rect x="240" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="343" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Delete</text><rect x="312" y="42" width="62" height="40" fill="none" stroke="#64748b" stroke-dasharray="5 4"/><rect x="312" y="92" width="62" height="40" fill="#34d399" opacity=".85"/><text x="55" y="67" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">old</text><text x="343" y="117" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">new</text><path d="M168 146H302" stroke="#facc15" stroke-width="4"/><text x="235" y="168" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">flag is live</text><text x="200" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">you can release at the end of each column</text></svg>
```

## The flag is another idea, and the two meet
The first pass used the abstraction and the flag together. They solve different problems, and you can use one without the other.

Jez Humble, who applied the technique to the tool he was working on, separates them like this: the abstraction serves to **change the inside**, little by little; the flag serves to **hide from users** something that is not ready. The choice between the two implementations can stay fixed in the code, decided when the program is assembled, with no flag at all [@humble2011, section on the relationship to other patterns]. A team can replace one class a day, out of thirty, without switching anything on or off in production.

The flag comes in when you want to decide **after releasing**: per channel, per customer, going back in seconds. It is one more freedom, with one more cost, and the rest of the lesson measures that cost.

Pete Hodgson suggests looking at two questions: how long the flag lives and how often the decision changes. Four families follow [@hodgson2017, section on categories]:

| Family | What for | Expected life | At Correio do Campo |
|---|---|---|---|
| Release | Taking unfinished code live, switched off | Days or weeks | The new delivery formula |
| Experiment | Comparing two ways with real people | The time to gather data | Two texts on the "calculate" button |
| Operations | Easing load or switching off a part in trouble | Short, or long if it is an emergency brake | Stopping the notice e-mail on a peak day |
| Permission | Giving a function to some customers | Years | Home collection for contract customers |

The table avoids a common mistake: treating them all with the same rule. Demanding a leaving date from a permission flag makes no sense, because it is part of the product. Leaving a release flag without a date is the start of the debt. In this lesson, "flag" with no qualifier means a release flag.

## Three places for the "if"
Hammant presented the technique as the fourth option on a list. The other three were separating with version control, separating with instructions the compiler reads (`#ifdef`, in C) and scattering `if` through the code [@hammant2007]. The list helps you see what is being chosen: **at what moment the decision between old and new is taken.**

| Where the choice sits | When it is decided | To change your mind | What others see |
|---|---|---|---|
| Branch in Git | At the merge | Undo the merge and release | Nothing, until the end |
| Compiler instruction | At the build | Build again and release | The code, without it running |
| Abstraction, assembled at the start | When the program starts | Restart with another setting | The code, tested every day |
| Abstraction with a flag | At each request | Change one value | The code, running for some |

From top to bottom, the decision becomes later and cheaper to change. The price moves too: on the first line it sits at the merge; on the last, in the number of states the system can have in production. Delaying a decision has value when there is still something to learn, and [aula:opcoes] does that sum. If you already know that the new part will stay and no request needs to go back in seconds, stop at the third line. Many flags exist because nobody asked that question.

## Truly integrating is a habit, and not a server
Correio do Campo's constraint is "the team releases every day". That assumes **continuous integration**, and the term is used for two things.

One is the tool that runs the tests on each push, the subject of [aula:ci]. The other is the habit: each person joins their own work to main at least once a day, in small pieces. The guide from the DORA research programme treats the second as part of the definition, and sums up what it found in the 2016 and 2017 data: teams with better delivery had three active branches or fewer, merged at least once a day and did not stop to freeze the code [@dora, section on how to implement it].

You can have the tool without the habit. Researchers at UFPA and IFPE, in Brazil, and at the University of Otago examined 1,270 open projects that used a continuous integration service. About 60% had few commits a day, below the average of 2.36. In 85% there was at least one break that took more than four days to repair. They called this **continuous integration theatre** [@felidre2019, p. 1 and 2]. The cut-off of 2.36 is the average of the projects themselves, so saying that many fall below it is less dramatic than it sounds. The four-day figure is the troubling one.

Replacement by abstraction is what makes the habit possible when the change is large. Without it, "merge every day" sounds like advice for people who only make one-day changes.

## Two ways to slice: by who uses it or by what it does
The first pass sliced by channel: site first, counter later. Fowler recalls that this is not always possible. Sometimes the swap has to happen at once for every client, and sometimes it is the part itself that divides into smaller functions, replaced one by one [@fowler2014].

**Slicing by who uses it** suits a part that does one thing, like working out delivery prices. Each client moves whole to the new side. The new part has to be complete before the first.

**Slicing by what the part does** suits a part that does twenty things. Humble's team replaced its database library this way: one repository class at a time, each looking after one kind of data, with the rest of the system unaware of which library stood behind it. Every new query was born in the new library [@humble2011, section on moving from iBatis to Hibernate]. No client saw the new one complete, because it only became complete at the end.

The second form has a trap of its own. The slices need to be independent. If saving an order uses two classes, one from each side, the two libraries may not be able to take part in the same transaction. Before you choose the slice, ask: *what has to happen together?* Whatever has to, changes together.

## What the code needs to have first
Humble makes an honest reservation. If the code is a tangle, even creating the abstraction is difficult. First you have to find a **seam**, a place where the interface can go, and open it with small refactorings. In an extreme case, he accepts a branch only to reach that point [@humble2011, section comparing with branches].

Three questions tell you whether you are ready:

- **Do all the uses fit the same interface?** If a report reads the price table straight from the database, it does not fit. It has to change first, or stay out in writing.
- **Does the part have state?** A pure calculation changes sides whenever you like. A part that keeps data does not. "Break it on purpose" shows a repeated waybill number for that reason.
- **Is there a way to compare?** Without tests that run against both, you will find out whether the new one works on the day someone complains.

Depending on an interface, and not on an implementation, is a design idea you have already seen in [aula:inverter]. What changes here is the motive: the interface is born for a **change with a date**, and not for imagined flexibility.

## Neighbours that share the subject
| Lesson | What it replaces | Where the diversion sits |
|---|---|---|
| [aula:strangler] | A whole system, journey by journey | At the entrance, before the system |
| This one | A part inside the system | In the code, at an interface |
| [aula:sombra] | Nothing yet: it compares the answers of both | After the request, in parallel |
| [aula:expandir] | The shape of a table | In the database |
| [aula:coorte] | Who goes through the new one first | In the flag's rule |
| [aula:trunk] | The team's branch workflow | In Git |

All five neighbours can appear in the same project. The delivery migration may begin with a shadow comparison, continue with a flag per channel and end with the removal of a database column. This lesson looks after the middle, and after what is left to delete.

# imagine
## What the valves show and what they hide
**Where it is right.** The plumber spent the first day fitting valves, and nobody in the building gained anything from it. The work only makes sense because the boiler is going to be replaced. Steps 1 and 2 of the technique are like that: they cost, they do not show and they need defending.

**Where it misleads.** Water is water. The new boiler and the old one deliver the same thing, and mixing a little of each in the pipe does no harm. Data does not mix like that. If the boiler kept a notebook of how many showers each floor took, changing boilers in the middle of the month would leave two incomplete notebooks.

**What it hides.** The valves stay. Ten years later there is a set of valves on the wall that nobody knows whether they may turn. The plumber who fitted them has retired. In the building, an old valve takes up space. In the code, each one is a path someone can still open, and a question every new person has to ask.

# preveja
## "It merged with no conflict, so it is right"
Git compares lines. If two people changed different lines, it joins them and does not complain. Many people read the silence as approval.

Run the case. One branch renames the function `price` everywhere it is used. Another branch, opened before that, creates a report that calls `price`. Not one line in common.

```shell rodar
git init -q -b main delivery && cd delivery
printf 'price() { echo $((10 + 3 * $1)); }\n' > price.sh
printf '. ./price.sh\nprice 5\n' > site.sh
git add . && git commit -q -m "delivery price"
git switch -q -c rename
sed 's/^price/work_out/' price.sh > t && mv t price.sh
sed 's/^price/work_out/' site.sh > t && mv t site.sh
git commit -q -a -m "rename the function"
git switch -q main && git switch -q -c report
printf '. ./price.sh\nprice 9\n' > report.sh
git add . && git commit -q -m "create the report"
git switch -q main
git merge -q rename && git merge -q -m "join" report
echo "conflicts: $(git ls-files -u | wc -l | tr -d ' ')"
bash site.sh
bash report.sh 2>&1 | sed 's/.*price:/price:/'
```

Zero conflicts, and the report is broken. Each branch worked by itself. The defect was in neither of them: it was born at the merge. Martin Fowler calls this a **semantic conflict** and notes that not even a clean merge excuses you from running the tests afterwards [@fowler2020, sections on conflicts and on integration].

Brazilian research is strong on this point. A group at the Federal University of Pernambuco, with colleagues in Sweden and Germany, built a tool that generates tests by itself to find these conflicts. In a set of 85 pairs of changes, taken from 51 real merges, there were 28 conflicts; the best combination found nine [@dasilva2023, p. 2 and 4 of the manuscript]. One third, with a research tool. **Finding this kind of defect afterwards is difficult; giving it less time to form is cheaper.** That second part is this lesson's bet, and the next part does the sum.

One detail in the example is worth keeping. The change that broke the report was a renaming, the most innocent of refactorings. Luciana Gomes analysed more than 507,000 merges in 530 Java projects, in her thesis at the Federal University of Campina Grande. Refactorings were strongly associated with conflicts, even after allowing for the size of the change, and close to 43% of the merges with conflict in Git might be related to them [@gomes2026, abstract]. Step 2 of the technique, "make everyone go through the abstraction", is a refactoring that touches many files. That is why it must be **quick, alone and straight onto main**. Done in a three-week branch, it is the worst conflict of the year.

## "The branch only gets in the way on merge day"
The branch's bill seems to come all at the end. Christian Bird and Thomas Zimmermann measured another part of it in the development of Windows: the time a change takes to **reach** the other teams. One of people's biggest complaints was that delay, caused by too many branches. The two simulated what would happen without the branches of high cost and low benefit. Each change would have been spared 8.9 days of delay, in exchange for 0.04 more conflicts, on average [@bird2012].

Read the two numbers together. The isolation bought very little avoided conflict and charged more than a week. While the change waits in the branch, others build on the old version, and the repair of a defect does not reach those who need it. It is a study of one company, of a giant product, read here through its abstract. The signal holds for any size: **count the days of waiting, and not only the lines in conflict.**

## "In a branch I am in nobody's way"
This is the kindest prediction, and so the most difficult to dispute. Someone who opens a long branch wants to protect the team. The half-finished code stays far away. Nobody trips over it.

What the branch protects is **today's system**. What it hides is the **information**. During the three weeks, Davi does not know that Iara is changing the function he uses. The review does not happen, because there is nothing to review. The joint test does not happen. The risk has not shrunk: it has been moved to a single day, and on that day it arrives for everyone, including those who did not know about the branch.

DORA describes the turn of the screw. If review is heavy and takes days, people gather many changes into one submission. The large submission is harder to review, and the review takes longer still [@dora, section on common pitfalls]. People caught in that cycle do not open long branches for lack of discipline. They open them because merging is expensive. Saying "merge every day" without touching the review and the slowness of the tests asks people to pay that cost ten times.

Replacement by abstraction inverts the protection. The half-finished code is in sight, switched off, and **everyone's tests run with it present**. The team loses the feeling of a closed room. For many people, especially those starting out, that is frightening: the draft becomes public. It is worth agreeing that switched-off code may be ugly, and that a comment on it is help, and not judgement.

## "It is only a flag, we will take it out later"
How long does a temporary flag live? Xhevahire Tërnava followed two open codebases for years. In Kubernetes, half the flags were still there after 734 days. In GitLab, after 185 [@ternava2026, p. 10 and 11]. These are projects with process, review and people looking after the matter.

The same research counted what comes in and what goes out. In Kubernetes, 5.85 a month came in and 4.35 went out. In GitLab, 55.52 came in and 49 went out [@ternava2026, p. 7]. The teams **do clean up**. They clean up a little less than they create, and the difference builds up for years. It is the most common form of debt: nobody decided to leave it, and it stayed.

# rodar
## What is disputed grows with the square of the time apart
Why would merging every day help? A common-sense answer is that the work is the same, only sliced. The sum shows that it is not.

Iara and Davi work on the same project of 400 files. Each changes about 4 files a day. A file is **in dispute** when both have touched it without having seen the other's change. Not every disputed file becomes a conflict, but every conflict is born in one.

```python rodar
FILES = 400  # size of the project
PER_DAY = 4  # files each person changes per day
PERIOD = 60  # working days


def disputed(window):
    """Files changed by both before joining, on average."""
    touched = 1 - (1 - PER_DAY / FILES) ** window
    per_meeting = FILES * touched**2
    meetings = PERIOD / window
    return per_meeting, meetings * per_meeting


print("joins every | at the meeting | in 60 days")
for window in (1, 5, 20, 60):
    worst, total = disputed(window)
    print(f"{window:>6} days | {worst:>14.2f} | {total:>10.1f}")
```

Compare the first line with the last. The two people do the same work in the same 60 days. Joining every day, they go through 2 or 3 disputes in the quarter, one at a time. Joining at the end, they meet 82 files on the same day.

::: teorema The dispute and the window
In a project of $N$ files, suppose each of two people changes each file, each day, with chance $a$, unrelated to the other. If they join their work every $d$ days, the expected number of disputed files at each meeting is at most $N a^2 d^2$, and the total in $T$ days is at most $N a^2\, T\, d$.
:::

::: demonstracao
The chance that one person changes a given file in $d$ days is $1-(1-a)^d$, which does not exceed $a\,d$ (the chance of at least one event is at most the sum of the chances). The two people are independent, so the chance that both change the file is at most $a^2d^2$. Summing over the $N$ files gives the first bound. In $T$ days there are $T/d$ meetings. Multiplying, $\frac{T}{d}\cdot N a^2 d^2 = N a^2 T d$.
:::

The meeting grows with the **square** of the window. The total grows with the window. The drawing shows why.

```svg alt="Two equal squares. In the first, fully painted, the two branches join once. In the second only six small squares on the diagonal are painted" legenda="Each point in the square is one day of A against one day of B. Painted means: neither saw the other's change. Joining six times leaves one sixth of the area painted."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="102.0" y="22" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">joins once</text><rect x="20" y="36" width="164" height="164" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="20.0" y="36.0" width="164.0" height="164.0" fill="#fb8b8b" opacity=".75"/><text x="102.0" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">days of branch A</text><text x="298.0" y="22" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">joins six times</text><rect x="216" y="36" width="164" height="164" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="216.0" y="172.7" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="243.3" y="145.3" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="270.7" y="118.0" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="298.0" y="90.7" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="325.3" y="63.3" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><rect x="352.7" y="36.0" width="27.3" height="27.3" fill="#34d399" opacity=".75"/><text x="298.0" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">days of branch A</text><text x="12" y="118" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 12 118)">days of branch B</text></svg>
```

Each extra person makes the sum worse: with $k$ people there are $k(k-1)/2$ pairs, and each pair has its own square.

::: limite What the sum leaves out
Nobody changes files at random. There are files everyone touches, and the dispute gathers in them. People talk and steer round each other, which lowers the dispute. And joining has a fixed cost: waiting for tests, asking for review. If each merge costs an hour, merging ten times a day is expensive. The sum says that the cost of waiting grows fast. The right size of the window depends on the cost of merging, and that is why making merges cheaper comes before asking people to merge more.
:::

## What has been measured in real projects
The model is an argument. The evidence points the same way, with reservations worth reading.

**Time and size go with conflicts.** Klissiomara Dias, Paulo Borba and Marcos Barreto analysed 73,504 merges in Ruby and Python projects. Conflicts were more likely when the contribution was larger, had more people and had been developed for longer. Also when the two contributions touched the same slice of the system. And no factor managed to predict *how many* conflicts would appear [@dias2020].

**Frequency depends on where you look.** A study of 2,731 Java projects reports that between 10% and 20% of merge attempts end in conflict, citing earlier work [@ghiotto2020]. Marcela Cunha, Paola Accioly and Paulo Borba found that optimistic. They examined the **local** history of 61 people, which does not appear in the public repository. The hidden merges were more frequent than the visible ones, and the rate of conflict was higher [@cunha2022]. Those who use `rebase` rewrite history, and the conflict disappears from it.

**Exchanging branches for flags went with less effort.** This is the study closest to this lesson, and it comes from the Fluminense Federal University, in Brazil. Eduardo Prutchi, Heleno Campos Junior and Leonardo Murta found 949 open projects that adopted a flag library. In 158 of them a before and after could be compared. Average merge effort fell from 87.6 to 18 lines per 100 commits. The number of merges did not change. In 97 similar projects that did *not* adopt flags, there was no significant difference in the effort of each merge, which gives the result more weight [@prutchi2021, p. 8, 14 to 19 of the manuscript].

The authors are careful, and the lesson must be too. The effect is small on the usual scale [@prutchi2021, p. 21 of the manuscript]. In 30% of the projects the effort per merge **rose** [@prutchi2021, p. 16 of the manuscript]. Average defects and the time to repair them also rose, with no significant difference; in the comparison group the time rose significantly, which suggests that it grows with the age of the project [@prutchi2021, p. 23 and 24 of the manuscript]. The article's title speaks of correlation. A team that adopts flags is often changing other things at the same time.

## The abstraction has an entry price
The day of the merge grows with the square. The technique has an entry cost and a daily cost. Where do the two curves cross? The program uses the same project and invented numbers: half an hour to settle each disputed file, 12 hours to create the abstraction and the flag, 15 minutes a day to keep both implementations.

```python rodar
FILES, CHANCE = 400, 0.01
HOURS_PER_DISPUTE = 0.5
SET_UP = 12  # hours to create the abstraction and the flag
KEEP = 0.25  # hours a day with both live


def branch(days):
    touched = 1 - (1 - CHANCE) ** days
    return HOURS_PER_DISPUTE * FILES * touched**2


def abstraction(days):
    every_day = HOURS_PER_DISPUTE * FILES * CHANCE**2
    return SET_UP + days * (KEEP + every_day)


print("days | branch | abstraction")
for days in (2, 10, 30, 60, 90):
    a, b = branch(days), abstraction(days)
    print(f"{days:4} | {a:6.0f} | {b:4.0f}")
turn = next(d for d in range(1, 200) if branch(d) > abstraction(d))
print("the abstraction starts to cost less on day", turn)
```

For a ten-day change, the branch costs 2 hours and the abstraction, 15. For a three-month one, 71 against 36. **The turn comes on day 42.** That is why the first pass says to replace a single-use part directly: the technique is for long changes.

Move two numbers before you believe the result. If the project's most disputed file is the one you will change, the daily chance rises and the turn comes sooner. If the abstraction already exists, as in Humble's team, where all database access already went through a layer of its own [@humble2011, section on moving from iBatis to Hibernate], the 12 hours fall almost to zero, and the technique wins from the start. The sum lacks what we cannot measure in hours: the value of releasing halfway and the risk of everything happening on the same day. Both favour the abstraction.

## How many flags will you have live?
You can predict it with no tool at all. Little's Law, which [aula:little] demonstrates for queues, holds for anything that comes in, stays a while and leaves. If $\lambda$ flags are born each month and each lives $W$ months, the average number live is

$$ L = \lambda\, W. $$

Test it with the data from Tërnava's study, which publishes all three quantities [@ternava2026, p. 7, 8 and 10].

```python rodar
# (born per month, mean life in days, seen live on average)
projects = {
    "Kubernetes": (5.85, 471.6, 102.6),
    "GitLab": (55.52, 165.7, 394.2),
}
DAYS_IN_MONTH = 365.25 / 12

print("project     predicted  counted")
for name, (born, life, counted) in projects.items():
    predicted = born * life / DAYS_IN_MONTH
    print(f"{name:11}{predicted:>10.0f}{counted:>9.0f}")

print("flags per month and life, for a team with a cap of 10:")
for born in (2, 4, 8):
    days = round(10 / born * DAYS_IN_MONTH)
    print(born, "a month: up to", days, "days")
```

```svg alt="Bars of live flags. Kubernetes: the sum says 91 and 103 were counted. GitLab: the sum says 302 and 394 were counted" legenda="The blue bar comes from one multiplication: how many are born times how long they last. The yellow one was counted in the code. The sum falls short because mean life only includes flags that have already left."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="16" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Kubernetes</text><text x="84" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">sum</text><rect x="92" y="44" width="56.4" height="22" fill="#6aaeff" opacity=".88"/><text x="156.42000000000002" y="61" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">91</text><text x="84" y="90" font-size="15" text-anchor="end" fill="#a9b7c6">counted</text><rect x="92" y="74" width="63.9" height="22" fill="#facc15" opacity=".88"/><text x="163.86" y="91" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">103</text><text x="16" y="132" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">GitLab</text><text x="84" y="158" font-size="15" text-anchor="end" fill="#a9b7c6">sum</text><rect x="92" y="142" width="187.2" height="22" fill="#6aaeff" opacity=".88"/><text x="287.24" y="159" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">302</text><text x="84" y="188" font-size="15" text-anchor="end" fill="#a9b7c6">counted</text><rect x="92" y="172" width="244.3" height="22" fill="#facc15" opacity=".88"/><text x="344.28" y="189" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">394</text></svg>
```

The multiplication comes close and errs **downwards** in both cases. The reason teaches you how to measure. The published mean life includes only flags that have already been removed. Those still there, precisely the oldest, are left out. Anyone who works out "our flags last two months on average" by looking at those that left makes the same mistake. Measure also the **age of those that are live today**.

The last three lines use the law the other way round. A team that accepts ten flags and creates four a month needs to remove each one in 76 days, on average. If it creates eight, in 38. That turns "let us look after the flags" into a choice among three numbers, of which only two are free. A cap of ten, with eight new ones a month and a life of 90 days, is a promise born broken: the result would be close to 24.

# linhas
## When the swap is invisible: what has to be true
Lines 9 to 11 hide a promise: whoever calls `delivery_price` does not notice which engine answered. When is that promise true? The question is an old one in the theory of languages. John Mitchell showed in 1986 that, with abstract types, two implementations are equivalent when there is a **correspondence** between the behaviours of the operations of one and of the other [@mitchell1986]. They may keep their data in different ways. A program that uses only the operations cannot tell them apart.

Translate that to the flag. A flag *schedule* is the list that says, for each request, which engine answers: old, new, new, old.

::: teorema Swap without state
Suppose that (1) clients call the implementations only through the abstraction; (2) each request is answered entirely by one of them; (3) neither keeps information from one request to the next; and (4) for every input the clients use, both give the same answer. Then the answers are the same under **any** flag schedule.
:::

::: demonstracao
Take the requests $x_1, x_2, \dots$ and any schedule. By (1) and (2), the answer to request $i$ is $f(x_i)$ or $g(x_i)$. By (3), it does not depend on earlier requests or on who answered them. By (4), $f(x_i) = g(x_i)$. So answer $i$ does not depend on the schedule. Since $i$ is any request, the same holds for the whole sequence.
:::

The proof is short, and the value lies in the list of conditions. Every known defect of the technique breaks one of them:

| Condition | How it breaks | Where the lesson treats it |
|---|---|---|
| (1) only through the abstraction | The report called the table directly | First pass; "Who still uses the old one?" |
| (2) each request entirely in one | The flag is read twice in the same request | "Read the switch once per request" |
| (3) no memory | Both number waybills | "The return that repeated the number" |
| (4) same answer | The formula accepts 7 kg, and the table gives an error | "One test for both" |

Condition (4) says "for every input the clients use", and not "for every input". The table only knows 1, 5 and 9 kilos. The formula answers all of them. They are not equal, and the swap is safe as long as nobody asks for 7. On the day when the flag, switched on, lets you sell 7 kilos, **going back stops being invisible**: switching the flag off drops that customer. Every extra function the new part offers during the coexistence shortens your return.

And when there is state? The condition asks for more.

::: teorema Swap with state
Suppose there is a relation $R$ between the states of the old one and those of the new one such that, starting from related states, any operation gives the same answer in both and leads to states that are still related. If, at each change of the flag, the state of the one taking over is put into a state related to that of the one leaving, the answers are the same under any schedule.
:::

::: demonstracao
Compare the run with an imaginary run in which only the old one answers. Show, by induction on the number of requests, that the state of the one answering is always equal or related to the state of the imaginary old one. At the start, it is equal. If it holds before a request, the answer is the same, and the relation still holds afterwards, by the property of $R$. If the flag changes, the assumption about the change restores the relation. Therefore all answers coincide with those of the imaginary old one, which does not depend on the schedule.
:::

The theorem states the price of replacing something that keeps data: someone has to **restore the state at each turn of the switch, in both directions**. Writing to both all the time is one way. Converting on the spot is another. Both are difficult to get right, and [aula:migrarbanco] looks after that. If nobody wrote that code, the flag only goes one way.

## One test for both
Condition (4) is checked with a test written once and applied to both implementations. It calls the old one, calls the new one and compares. Treat an error as an answer: if the old one refuses a weight, that is behaviour too.

```python rodar
def old_table(weight):
    return {1: 13, 5: 25, 9: 37}[weight]


def new_formula(weight):
    return 10 + 3 * weight


def answer(engine, weight):
    try:
        return engine(weight)
    except Exception as error:
        return type(error).__name__


def compare(weights):
    same, different = 0, []
    for weight in weights:
        before = answer(old_table, weight)
        after = answer(new_formula, weight)
        if before == after:
            same += 1
        else:
            different.append((weight, before, after))
    return same, different


print("weights we sell:", compare([1, 5, 9]))
print("everyday weights:", compare([1, 5, 7, 9, 0]))
```

With the weights the table knows, everything is the same. With everyday weights two differences appear, and they are of opposite kinds. At 7 kilos the new one is **better**: it answers where the old one broke. At 0 kilos the new one is **worse**: it charges 10 for a parcel that does not exist, and the old one, without meaning to, stopped the mistake with an error.

No test decides that for you. It lists the differences, and each one asks for a sentence: *we accept it*, *we will repair it* or *it does not matter, and here is why*. Pay special attention to errors in the old one that someone relies on without knowing. Comparing with real requests, in volume, without affecting anyone, is the next step, and it lives in [aula:sombra].

## Read the switch once per request
The flag lives outside the program and can change at any instant, even in the middle of a request. The new delivery costs a little more and promises arrival in two days. One function reads the flag to work out the price. Another, written by someone else, reads it again to state the delivery time.

```python rodar
switched_on = {"site": True}


def price(new):
    return 40 if new else 37


def delivery_time(new):
    return "2 days" if new else "5 days"


def request_reading_twice(meanwhile):
    amount = price(switched_on["site"])
    meanwhile()  # someone else moves the switch now
    return amount, delivery_time(switched_on["site"])


def request_reading_once(meanwhile):
    new = switched_on["site"]
    amount = price(new)
    meanwhile()
    return amount, delivery_time(new)


def switch_off():
    switched_on["site"] = False


print("reads twice:", request_reading_twice(switch_off))
switched_on["site"] = True
print("reads once: ", request_reading_once(switch_off))
```

The person paid the new price and received the old delivery time. No version of the system would give that answer.

```svg alt="Two timelines of one request. In the upper one the switch is read before and after it changes; in the lower one only before" legenda="The blue line is one request, from left to right. The dashed line is the change of the switch. Reading twice can answer with half of each world."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="44" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">reads twice</text><path d="M40 66H360" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="66" r="9" fill="#fb8b8b"/><circle cx="290" cy="66" r="9" fill="#fb8b8b"/><text x="200" y="98" font-size="15" text-anchor="middle" fill="#e6edf3">new price, old delivery time</text><text x="20" y="144" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">reads once</text><path d="M40 166H360" stroke="#6aaeff" stroke-width="5" stroke-linecap="round"/><circle cx="110" cy="166" r="9" fill="#34d399"/><text x="200" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">new price, new delivery time</text><path d="M200 30V80M200 112V180" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">someone turns the switch off</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">each circle: one reading of the switch</text></svg>
```

Iulian Neamtiu and colleagues studied the problem somewhere else: programs that are updated without stopping. They gave the name **version consistency** to the guarantee that a chosen stretch appears to run entirely in the same version, even if the update arrives in the middle [@neamtiu2008]. A release flag is an update of that kind, with less ceremony. The practical rule is the same: **decide at the entrance of the request, keep the decision and pass it on.**

That has a second gain. If the decision travels with the request, it can go into the log. "Request 8812, new engine" answers in seconds the question that would otherwise take an afternoon: *who was served by what?*

When the request crosses several services, each with its own reading of the flag, the problem returns larger. Send the decision along with the call. And someone who makes three requests in a row should perhaps see the same engine in all three: choosing per person, and not per request, belongs to [aula:coorte].

## The decision lives in one place only
Line 10 of the prediction keeps the decision on one line. Hodgson recommends one more step: separating the **point** where the code divides from the **logic** that decides [@hodgson2017, section on implementation techniques]. The point asks "do I use the new formula?". The logic knows that this depends on the channel, the day or a draw. When the rule changes, it changes in one place.

Compare two ways of writing the same swap:

- **Scattered.** `if is_on("new_formula", channel):` in nine files. Deleting the flag is a hunt.
- **At assembly.** Whoever assembles the program chooses the engine and hands it over ready. The nine files receive something that can work out a delivery price, and do not know that a choice exists. Deleting the flag means changing one line.

The second has a limit: if the engine is chosen when the program starts, changing the flag means restarting, or assembling per request. Choose by how quickly you need to go back.

## Who turns the switch, and what happens when it vanishes
Today `switched_on` is a dictionary. When it becomes a service, consulted over the network, it gains two problems the first pass did not show.

**The service can go down.** The program has to decide without an answer. There is a sensible order: try the service; if it does not answer, use the last known answer; if there is none, use a default written in the code.

```python rodar
class NoAnswer(Exception):
    pass


def flag_service(name, up):
    if not up:
        raise NoAnswer(name)
    return {"new_formula": True, "charge_cover": True}[name]


DEFAULT = {"new_formula": False, "charge_cover": True}
last = {}


def is_on(name, up=True):
    """Tries the service, then the last answer, then the default."""
    try:
        last[name] = flag_service(name, up)
        source = "service"
    except NoAnswer:
        source = "last" if name in last else "default"
    return last.get(name, DEFAULT[name]), source


print("formula, service up:   ", is_on("new_formula"))
print("formula, service down: ", is_on("new_formula", False))
print("cover, never asked:    ", is_on("charge_cover", False))
last.clear()  # the program restarted during the outage
print("formula, after restart:", is_on("new_formula", False))
```

Look at the last line. The service went down, the program restarted in the middle of the outage, and the formula went back to the table without anyone asking. For delivery prices, which keep nothing, that is fine. For a part with state, that automatic return is the repeated waybills of "Break it on purpose", at the worst possible time. **The default is a design decision, and it changes during the swap:** while few use the new one, the default is the old; when everyone does, it becomes the new, before the old is deleted. In the survey by Mahdavi-Hezaveh and colleagues, setting the default was one of the most common practices: 17 of 20 people who replied said they used it [@mahdavi2021, p. 25 of the manuscript].

**Someone can turn the wrong switch.** A flag changes behaviour in production in seconds. It is the power to release, without the review of a release. Three precautions settle the matter for most teams: a short list of who may change each flag; a log with who, when, from which value to which; and the same notice in the team channel that a release would give. In the same survey, 12 of 20 log the changes [@mahdavi2021, p. 25 of the manuscript]. The other eight, on the day of the incident, will go from desk to desk asking.

## Who still uses the old one?
The first pass's challenge searched text. The explanation warned that this has limits. You can go further with Python's own [ast](https://docs.python.org/3/library/ast.html) module, which reads the program as a tree, and not as letters.

```python rodar
import ast

project = {
    "site.py": "from price import delivery\ndelivery(5)",
    "month.py": "from price import old_table as t\nt(5)",
    "batch.py": "import price\nrule = price.old_table\nrule(9)",
    "note.py": "# it used to call old_table(\nprint('ok')",
}


def uses(text, name):
    """True if the code, and not a comment, cites the name."""
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Name) and node.id == name:
            return True
        if isinstance(node, ast.Attribute) and node.attr == name:
            return True
        if isinstance(node, ast.alias) and node.name == name:
            return True
    return False


print("file      text search   reading the code")
for file, text in project.items():
    in_text = "old_table(" in text
    in_code = uses(text, "old_table")
    print(f"{file:9} {in_text!s:13} {in_code}")
left = sum(uses(t, "old_table") for t in project.values())
LIMIT = 2
print("left", left, "| limit", LIMIT, "|", left <= LIMIT)
```

The text search was wrong three times out of four. It missed `month.py`, which imported the function under another name. It missed `batch.py`, which kept it in a variable. And it accused `note.py`, where there was only a comment. Reading the code got all four right. It has a blind spot too: a name built while running, such as `getattr(price, "old_" + kind)`. For that, only a log of calls in production, for a full cycle of the business.

The program's last line is a **ratchet**. The limit is 2 today, and can only go down. If someone writes a new use of the old one, the number rises to 3 and the pipeline fails. Humble says his team had that discipline: add nothing to the old way, even when it was quicker, with the suggestion of making the build fail if the number of uses rose [@humble2011, section on moving from iBatis to Hibernate]. The ratchet turns "please stop using it" into a rule that does not depend on memory. Other rules tested like this are in [aula:fitness].

## The leaving date, checked by a program
The first pass's decision says: the flag is born with an owner and a date. A sentence in the minutes calls nobody to account. A program does.

```python rodar
from datetime import date

flags = [
    # name, type, owner, born, must leave by
    ("new_formula", "swap", "Iara", "2026-10-05", "2026-11-30"),
    ("xmas_note", "trial", "Davi", "2026-12-01", "2026-12-26"),
    ("stop_email", "brake", "Iara", "2025-03-10", None),
    ("night_route", "swap", None, "2026-12-10", "2027-01-31"),
]
today = date(2026, 12, 29)


def problems(flag):
    name, kind, owner, born, leaves = flag
    if owner is None:
        yield f"{name}: no owner"
    if leaves is None and kind != "brake":
        yield f"{name}: no date"
    if leaves and date.fromisoformat(leaves) < today:
        late = (today - date.fromisoformat(leaves)).days
        yield f"{name}: expired {late} days ago"


found = [p for flag in flags for p in problems(flag)]
print(*found, sep="\n")
print("the pipeline passes:", not found)
```

Today's date is written in the program so that the output is the same on any day; in the pipeline, use the real date. Notice the emergency brake, `stop_email`. It has no date, and the program accepts it, because its type allows it. The rule knows the difference between the families.

Hodgson describes the harshest version, the **time bomb**: a test that fails, or a program that refuses to start, if the flag is past its date [@hodgson2017, section on the cost of keeping them]. The survey by Rezvan Mahdavi-Hezaveh, Jacob Dremann and Laurie Williams gathered 17 practices from 99 practitioner texts and 10 articles, and found the bomb both described and criticised: one of the people quoted considers it extreme and does not recommend it [@mahdavi2021, p. 1 and the section on clean-up practices].

The criticism is right on one point. Refusing to **start** punishes the system's users for a delay by the team. Failing in the **pipeline** punishes those who can solve it. And there is a middle way: warn the owner seven days before, fail only on the day.

## Deleting can be automated too
Removing a flag looks like two minutes' work. You have to find the points, choose the side that stays, delete the other and delete everything only the other used. The program below does the first three parts in a small case.

```python rodar
import ast

before = """
def delivery_price(channel, weight):
    if is_on("new_formula", channel):
        amount = new_formula(weight)
    else:
        amount = old_table(weight)
    note = "new" if is_on("new_formula", channel) else "old"
    return amount, note
"""


class Clean(ast.NodeTransformer):
    """Replaces the question about the flag with the answer."""

    def __init__(self, flag):
        self.flag = flag

    def asks(self, node):
        return (
            isinstance(node, ast.Call)
            and getattr(node.func, "id", "") == "is_on"
            and node.args[0].value == self.flag
        )

    def visit_If(self, node):
        self.generic_visit(node)
        return node.body if self.asks(node.test) else node

    def visit_IfExp(self, node):
        self.generic_visit(node)
        return node.body if self.asks(node.test) else node


tree = Clean("new_formula").visit(ast.parse(before))
print(ast.unparse(tree))
```

The idea comes from industry. Uber built Piranha, which receives the flag's name and the winning side and prepares the change for the owner to review. Between December 2017 and May 2019, it generated the clean-up of 1,381 flags, 17% of the total. About 65% of the changes went in without any retouching [@ramanathan2020, p. 1]. The average hides an enormous difference: 94% in Objective-C and close to 28% in Java and in Swift [@ramanathan2020, p. 6]. Among the reasons the authors give are the style in which the flags were written and reliable information about which had expired [@ramanathan2020, p. 7]. **The way you write the flag on the first day decides whether a program can delete it on the last.**

The current front uses language models. A report from DoorDash describes a system that tried to remove 50 expired flags and managed 45, at an average cost of 4.79 dollars and 13.8 minutes each, against an internal estimate of one to two hours of manual work [@chandratre2026, p. 1 and 4]. Of the 45, 14 needed one revision. It is the company's own text, with no independent review that we could find, and the manual estimate was not measured. The lesson it repeats is Piranha's: without knowing which value is live, any automation risks deleting the wrong side [@chandratre2026, p. 5].

# quebre
## The return that repeated the number
The first pass warned: the flag swaps the calculation at once, and does not give back data saved in the new place. See the whole defect. Correio do Campo also replaces the part that numbers its waybills. Each implementation keeps the last number it issued.

```python rodar
class Notebook:
    """Keeps the last waybill number it issued."""

    def __init__(self, last):
        self.last = last

    def next_one(self):
        self.last += 1
        return self.last


old, new = Notebook(100), Notebook(100)
use_new = False
waybills = []


def issue():
    waybills.append((new if use_new else old).next_one())


issue()
use_new = True
issue()
issue()
use_new = False
issue()
print("waybills:", waybills)
print("repeated:", len(waybills) - len(set(waybills)))
```

Four waybills, two numbers. The first repetition came on the way **out**: the new one started from 100, unaware of waybill 101. The second came on the way **back**: the old one carried on from where it had stopped. Two parcels with waybill 102 will meet in a depot.

Each part's tests passed. Neither has a defect. It is condition (3) of the theorem that failed: both have memory, and nobody restored the state at the swap. Three possible repairs, from the cheapest to the most expensive:

1. **Take the state out of both.** One counter only, which both consult. The part becomes a calculation again.
2. **Separate the ranges.** The new one numbers from 500,000. The numbers jump, and nobody repeats. The business has to accept the jump.
3. **Convert at each turn.** It works, and both directions have to be rehearsed.

The question to ask before creating the flag: **what will this part remember tomorrow that it did not remember today?** If the answer is not "nothing", the flag needs a plan for the data before it has a button.

## Five flags are thirty-two versions of the system
Each flag that goes on and off doubles the number of possible systems. With five, there are 32. With 20, more than a million. In Microsoft Office, Michael Schröder and colleagues report about **12,000** active flags, and say that interactions between flags, neither documented nor tested, have already caused unwanted behaviour [@schroder2022, p. 1419 and 1420].

Nobody tests everything. The question is what each short cut loses. Richard Kuhn, Dolores Wallace and Albert Gallo examined system failures in several fields and concluded that they came from combinations of **few** conditions [@kuhn2004]. That suggests aiming at pairs. The program considers every possible defect between two flags, out of five, and counts how many each test plan would bring out.

```python rodar
from itertools import combinations, product

FLAGS = 5
pairs = [
    (i, j, a, b) for i, j in combinations(range(FLAGS), 2) for a, b in product((0, 1), repeat=2)
]


def catches(tests):
    """How many pair defects these tests would bring out."""
    return sum(any(t[i] == a and t[j] == b for t in tests) for i, j, a, b in pairs)


def greedy():
    """Always picks the test that catches most new pairs."""
    everything = list(product((0, 1), repeat=FLAGS))
    chosen = []
    while catches(chosen) < len(pairs):
        best = max(everything, key=lambda t: catches(chosen + [t]))
        chosen.append(best)
    return chosen


def one_different(base):
    return [tuple(1 - base if k == i else base for k in range(FLAGS)) for i in range(FLAGS)]


plans = {
    "all off": [(0,) * 5],
    "all on and all off": [(0,) * 5, (1,) * 5],
    "one on, one off": one_different(0) + one_different(1),
    "chosen by pairs": greedy(),
}
print("possible defects between two flags:", len(pairs))
for name, tests in plans.items():
    print(f"{name:20}{len(tests):>3} tests{catches(tests):>4}")
```

Read from top to bottom. Testing only the system with everything off, which is what many pipelines do, finds one in four. Everything on and everything off, half. The defects missed are of the kind "the new one on **while** the other is off", which is the situation of almost every day in production.

::: teorema Turning one on and turning one off covers every pair
With $n \ge 3$ flags, the $2n$ tests formed by "only one on" and "only one off" exercise every combination of two flags.
:::

::: demonstracao
Choose two flags, $i$ and $j$. On and off: use the test in which only $i$ is on. Off and on: only $j$ on. Both off: since $n \ge 3$, there is a third flag $k$; use the test in which only $k$ is on. Both on: use the test in which only $k$ is off. Those are the four possible combinations.
:::

That is ten tests for five flags; a smarter choice manages with six. Flávio Medeiros and colleagues, in work that included the federal universities of Campina Grande and Alagoas, compared ten selection algorithms. The large sets found more faults. The small ones, such as the one that tests almost everything on and almost everything off, were the most **efficient** in most contexts, in faults per test [@medeiros2016, p. 1 of the manuscript]. And the theorem's recipe did well: only one on, only one off and the two extremes, together, found 133 of the 135 known faults, with fewer than five configurations per file [@medeiros2016, figure 7]. The systems were different ones, with options chosen at compile time. The reading for the pipeline: the two extreme tests on each push, and pair coverage once a night.

Two measures shrink the sum before any test. **Fewer live flags**, because the number of pairs grows with the square. And **flags that do not meet**: if the delivery flag and the button text flag never appear in the same request, that pair does not exist. At Office, the team discovers which depends on which by reading the logs of flag queries, with more than 90% precision [@schroder2022].

## The old switch with a new job
There is a tempting short cut: reusing a flag that is already in the system and no longer used. In 2012, the broker Knight Capital did that. The flag used to switch on code abandoned years before, which was still on the servers. The new program did not reach one of the servers. When the flag was switched on, it woke the old code. The company lost more than 460 million dollars [@sec2013, p. 4 to 6]. [aula:reversivel] tells the whole morning, including the return that made everything worse.

For this lesson two rules remain: **a flag's name is never reused**; and dead code behind a flag is not dead, it is asleep.

## The halfway house that became an address
The technique's most common failure brings nothing down. The team creates the abstraction, moves the uses, writes the new one, moves 80% across and stops. The missing part was the difficult one. Another priority arrived.

Humble warns of this in plain words: because you can stop at any moment, it is tempting to stop halfway, as soon as the most urgent part is solved. Having two technologies for the same thing makes the system harder to maintain, and that choice may even be acceptable, provided it is **visible to the whole team** [@humble2011, section on how it works]. In his own account, the swap had been going on for more than a year.

The technique's greatest virtue produces its greatest vice. A long branch hurts and forces you to finish. Replacement by abstraction does not hurt.

What helps, from published experience and from this lesson's logic:

- **Begin with the most difficult use**, or at least try it early. If the interface does not suit it, it is better to know with two uses moved than with twenty. It is the same reasoning as choosing the first journey in [aula:primeirajornada].
- **Show the ratchet's number** where the team sees its work. "3 left" bothers people more than "in progress".
- **Write down the condition for giving up.** If more than five uses are left in 60 days, the team decides in writing: finish, go back and delete the new one, or accept both and say who looks after them.

At Uber, the first big clean-up was in April 2018. Within a few months the debt had returned, and it had to be repeated in October. That is what led the team to set up a continuous process [@ramanathan2020, p. 8]. A joint effort deals with the stock. The inflow is dealt with by routine.

## When the users live in another repository
Step 2 says to move every use. That assumes you can **see** them all and change them. The function in the prediction lives in the same project as the site and the counter. If it were a library used by five other teams, three things would change.

**The ratchet goes blind.** It counts uses in your repository. The others do not appear. You need a log of calls, or a search that crosses the company's repositories.

**The interface becomes a promise.** Inside the project, you can correct `delivery_price` on Tuesday and adjust the three uses in the same commit. Outside it, each change to the interface calls for a new version and time for others to migrate. A badly designed interface costs far more, and it is worth proving it with two internal uses before offering it.

**The calendar stops being yours.** Other teams have their own priorities. The part's owner can do the work for them, sending the finished change to each repository. It is more work at the start and it tends to finish. Asking by message for each team to "migrate when you can" is the shortest path to having both implementations for years.

The way out, when none of this is possible, is to move the diversion down: the old library keeps its name and starts calling the new one from inside. Its users do not change a line. The abstraction, in that case, already existed. It was the library itself.

### "I've sent the finished change", and the door closed
The part's owner can do the work for the others. The advice is right and has a hole in it: it does not say what the other person feels on opening the computer to find their own folder changed. The scene is composite and fictional, with invented numbers.

A games studio is replacing its sound engine. Nilza created the abstraction, moved 23 of the 26 uses and switched the new engine on. The three that remain live in the levels, a repository that belongs to Tomé. The launch is seven weeks away. While the two engines coexist, Nilza's team spends 5 hours a week testing twice.

On Monday she sends the complete change, with tests, and writes: "All done, it only needs your approval :)". She had worked on it for a whole Sunday. Tomé rejects it in four minutes: "nobody touches the levels before the launch".

In the team channel, each has an audience. To Nilza, he rejected it without reading. To Tomé, she decided his week without asking. Wanda, the producer, reads them both and writes: "folks, let's get this sorted soon".

### The study both of them could have quoted
Christian Bird and colleagues looked at who changed what in Windows Vista and Windows 7. Components with many people passing through, each with under 5% of the changes, had more failures, even after discounting size, complexity and volume of change [@bird2011, p. 3 and 7]. One of the recommendations goes against Nilza's Sunday. Instead of making the change directly, an outsider should find someone who knows the component and say what is needed, so that this person makes it [@bird2011, p. 10]. A point to Tomé.

Yet the authors warn that the rule may not fit when too many people need to change the same component [@bird2011, p. 10]. And Matthieu Foucault and colleagues repeated the analysis in seven open source projects. The relationship was weak: at best, fewer than half of the projects showed a correlation, and the size of the module weighed more [@foucault2014]. Of this one we read the abstract. A point to Nilza. A small studio is neither Microsoft nor an open source project. What the two studies allow us to say is modest: **finished does not mean agreed**, and "it's my folder" is not an argument about quality either.

### One hour at the same screen
Nilza deletes her next message before sending it and writes another: "I sent it without asking, at the worst time. I'm sorry. Could you spare an hour to look at the three uses with me? I want to know what it breaks in your week, and not only in the code".

They open all three. Two are a change of name, and Tomé approves them there and then. The third is a scene in which a door opens **when** its creak ends. The new engine reports the end of the sound 80 thousandths of a second earlier. The door would go through the character. None of Nilza's tests saw this, because she did not know that the picture depended on the sound. Tomé knew, and the four-minute rejection did not say so.

There were two reasonable ways out. Adjusting the scene now would close the swap and put the launch at risk. Waiting keeps both engines for seven weeks, 35 hours of Nilza's team, with one more switch in the game that goes to the shops. They wait. The switch's leaving date changes, and the new one carries **two** names: Nilza deletes, and Tomé adjusts the scene in the first week after the launch. If he cannot, he says so by the day before.

**One step up.** A principal writes down, as early as step 2, which uses live in someone else's house, and books that conversation before writing the new part. Wanda can read her own "sorted soon" again. She was the one who gave Nilza a target of finishing the swap within the quarter and Tomé one of zero risk in the levels, without telling either about the other's. The team channel only showed the place where the two met.

::: exercicio The message before the code
Your change depends on three files that belong to another team, in a bad week for them. Write the first message, in up to six sentences, **before** touching their code. Say also what you would do if the answer were a no without an explanation.
:::
::: solucao
One version: "Tomé, we are retiring the old sound engine, and three uses are left in the levels. I can write the change, or would you rather do it? Either way I need an hour of yours to learn what depends on the sound there. If before the launch is a bad time, it can wait: it costs my team 5 hours a week, and we can manage until December. Which of the three do you think is riskiest?"

Faced with a bare no: ask "what would it break?", once, in private. If there is still no reason, record the cost of waiting and take the choice of date, and not the person, to whoever leads both targets.

**Marking, from 0 to 5.** It offers two ways of doing it, and both are real (1). It says what waiting costs, without a threat (1). It asks something only the other person knows (2). Faced with the no, it looks for the reason before escalating, and escalates with the cost (1).
:::

## The side that is off needs testing too
With the flag at 80%, the pipeline's tests usually run with it on, because that is the future. The old one stops being tested and is still the way back. Three weeks later, someone changes a table only it uses. On the day the return is called for, it does not work.

While both exist, **run the test suite twice**, once with each side. The pipeline takes longer, and that cost is honest: it is the price of coexistence, charged every day, in plain sight. When someone complains that the tests are slow, the answer is ready: three uses are left before the old one can be deleted.

## Everyone creates, fewer than half clean up
Clean-up practices are well known, and they are the least used. In the replies of 20 people from at least 17 companies, all used a tool to manage flags. Practices for creating and setting up had an average use of 72%. Those for cleaning up, 39%. Half had some limit on the number of flags; 45% kept track of those no longer used; 20% created, along with the flag, the change that would delete it [@mahdavi2021, p. 24 and 25 of the manuscript].

Four of the people said that **every** new thing gets a flag, with no discussion [@mahdavi2021, p. 26 of the manuscript]. Remember the stock sum: inflow times life. A team that puts a flag on everything has chosen the maximum inflow, and can only work on life. Ask before you create one: *what would I do with this flag switched off?* If the answer is "nothing, I would repair it and release again", it does not need to exist.

The same pattern appears in Chrome. Md Tajmilur Rahman and colleagues followed the flags through 39 releases, over five years, and studied the spreadsheet the developers themselves used to look after them. The conclusion has two sides: flags reconcile rapid releases with slow features, and they bring debt and maintenance [@rahman2016].

## Would a better merge tool solve it?
If the branch's problem is the merge, why not improve the merge? The question is fair, and there are decades of work on it. Git compares lines. Other tools understand the structure of the program: they know that two new functions in the same place do not clash.

Luciana Gomes's thesis compares three: Git and two research tools for Java, one that reads part of the structure and another that recognises refactorings. The share of conflicts that might be related to refactorings fell from close to 43% in Git to 32% and 37% in the other two [@gomes2026, abstract]. It helps, and it does not solve it. The association between refactoring and running into conflict stayed strong in all three.

And there is a limit no improvement in text handling can reach. The report that called `price` had a perfect merge. To report the defect, the tool must know what the program **does**, and not what it says. On that frontier work the machine-generated tests that found nine of 28 conflicts [@dasilva2023, p. 2 of the manuscript]. They may improve a great deal. Meanwhile, the cheapest defence is still to run real tests straight after merging, and to merge early.

## What the studies do not let us say
Those who defend the technique like to quote numbers. It is worth knowing the inconvenient ones.

**It is possible to grow while releasing straight from main, in at least two places.** Tony Savor and colleagues describe Facebook and OANDA, a currency company. The first one's team grew 20 times and its code 50 times, with no fall in productivity or quality, by their measures [@savor2016]. Several authors worked at the companies. It proves that it is possible, and not that it happens to everyone.

**Continuous integration does not speed everything up.** João Helis Bernardo and colleagues, from the Federal University of Rio Grande do Norte and elsewhere, analysed 162,653 contributions in 87 projects. In only 51.3% of them did accepted contributions reach users sooner after a continuous integration service was adopted [@bernardo2023, p. 3]. That is heads or tails. The gain people reported was another: deciding better about each contribution, with more confidence [@bernardo2023, p. 1].

**The literature is favourable, and part of it is fragile.** The review by Eliezio Soares and colleagues, also from UFRN, started from 479 studies and kept 101. Most point to positive effects. There are also negative ones, such as more technical and process complexity, and results that contradict each other, partly because each study decides in its own way who "uses" continuous integration [@soares2022, p. 1, 21 and 38 of the manuscript]. Almost everything is correlation in open projects.

**An open project is not your company.** The conflict figures come from public repositories, many of them of people who do not know one another. In Ruben Silva's dissertation, at the Federal University of Ceará, the setting was industrial: two projects, ten people replying. Among the bad practices most cited, with seven mentions each, were using feature branches in place of flags and letting branches diverge [@silva2023, p. 46 to 49]. That is ten replies, most from people with basic knowledge of continuous integration. It counts as a description of one place.

**And the most quoted guide sums up an association.** DORA's figures on three branches and daily merging describe what better-delivering teams have in common. The page shows neither the sample nor the size of the effect, and an association does not prove that reducing branches improves delivery.

What is left standing? The window argument, which is a sum. The delay measured at Windows. The association between time, size and conflict. And the UFF study, with a comparison group. It is enough to prefer the technique, and too little to treat it as dogma.

## When the branch is the right choice
Pedro Lopes, Paola Accioly, Paulo Borba and Vitor Menezes listened to developers in Brazil: 22 interviews and 50 valid replies to a questionnaire. In the questionnaire, 84% used workflows with several branches and 12% worked straight on main. People associated working straight on main with small, experienced teams at a fast pace; and branches, with larger or less experienced teams [@lopes2025, p. 1, 3 and 5]. These are perceptions from a small sample, and the authors themselves avoid statistical conclusions because only six people used the second workflow [@lopes2025, p. 6].

The lazy reading would be "branches are for beginners". The useful one is another: merging every day **requires** tests you trust, quick review and someone nearby when something breaks. Without that, the branch is a reasonable protection. Removing the protection without building the rest makes the team's life worse. The choice of the whole workflow belongs to [aula:trunk].

Keep a branch, without guilt, when:

- the idea is an **experiment to throw away**; Humble accepts that case too;
- the part has a single use, and the swap fits in a day;
- the contributor is **from outside** and nobody knows their work yet;
- having both side by side is forbidden, by regulation or for security: a cipher with a known flaw must not stay reachable behind a flag.

And distrust the flag when the cost of a wrong choice is high. A flag is a setting that changes behaviour in production without going through the tests of that combination. It deserves the same care as a release: who may change it, a log of who did, and a rehearsed return.

## Who cleans up, and who stays on the old side
Deleting flags does not show in a demonstration. Piranha's authors list, among the causes of the debt, the **lack of incentive** to clean up and the turnover of people, which leaves the flag with no owner [@ramanathan2020, p. 1 and 2]. In the period studied, four people had processed more than 30 clean-ups each, in a group of 197 [@ramanathan2020, p. 8]. Every team has someone like that. If performance reviews only count what was delivered, the team is asking that person to work for nothing. Put the removal on the same card as the creation: **the change only ends when the flag leaves.**

There are also those who stay on the old side. The first pass's flag switches on the site before the counter. Those who buy at the counter have no internet at home, or are not at ease with it. If the new formula is better, those people wait. If it is worse, they were spared. Both can be fair for two weeks, and neither for a year. A flag forgotten at 80% is also a decision about the other 20%, taken by nobody.

## What we did not find
We looked for a study that measured **replacement by abstraction** itself: how many begin, how many reach the deleting step, how long the coexistence lasts. **We did not find one in this search**, in Portuguese or in English. What exists studies the neighbours: branches, continuous integration and flags. Accounts of the technique come from those who invented or teach it. Treat the sequence of steps as good craft, supported by an argument and by indirect evidence.

# agora
## On Monday: a swap plan on one page
Choose a part the team has wanted to replace for months and fill this in. The example is Correio do Campo's.

| Question | Answer |
|---|---|
| What will be replaced? | The delivery calculation: table by formula |
| Who uses it today, and how do you know? | Site, counter and monthly report; reading the code and two weeks of logs |
| What is the interface? | `delivery_price(channel, weight)` |
| Does the part keep data? | No. If it does, stop here and plan the data |
| How are the two compared? | The same test, with 40 real weights and errors included |
| Does it need a flag? | Yes, per channel, to go back in seconds |
| Who may change the flag? | Iara and the person on call; it is logged |
| When does it leave? | 30 January. Owner: Iara |
| What is the ratchet? | Direct uses of the table: 3 today, may only fall |
| When do we give up? | If any use is left in 45 days, we decide in writing |

Then, the order of the commits to main. Each line is a day or less, and the system can be released at the end of any of them:

1. Write the test against the table, as it is today.
2. Create `delivery_price`, which only calls the table.
3. Move the site. Move the counter. Move the report. One commit each.
4. Turn on the ratchet in the pipeline.
5. Write the formula and run the same test on it. Nobody uses it yet.
6. Create the flag, switched off, with owner and date.
7. Switch on for the site. Wait one cycle. Rehearse the return. Switch on for the counter.
8. Delete the table, the flag and the comparison test.
9. Ask whether `delivery_price` still deserves to exist.

Eight of the nine steps change nothing for customers. Tell those who follow the project, so that silence does not look like lack of work.

**When not to use it.** A single use, a change of less than two weeks, a part with state and no plan for the data, or an old implementation that must not stay reachable for security reasons.

## Exercises
::: exercicio 1. What kind of flag is it?
Classify as release, experiment, operations or permission, and say whether it needs a leaving date: (a) a music school opens recorded lessons only to those on the annual plan; (b) a bakery tries two photographs on its orders page; (c) a hospital can switch off reminders when the system is slow; (d) a library switches on the new search for staff before the public.
:::

::: solucao
(a) Permission. No date: it is part of the product, and it would be better treated as a business rule, with a test of its own. (b) Experiment. It has a date, the end of data collection, and a decision booked for the following day. (c) Operations. It may stay, if it is a brake someone rehearses; it needs an owner and a periodic test, because a brake nobody uses may not work. (d) Release. It has a date. If six months later staff still see one search and the public another, it became a permission without anyone deciding.
:::

::: exercicio 2. The window
In a project of 1,000 files, two people change 5 a day each. Use the bounds in the theorem. (a) How many disputed files per meeting, if they join every 2 days? And every 20? (b) What is the total in 40 days in both cases? (c) A third person joins, at the same pace. What changes?
:::

::: solucao
$a = 5/1000 = 0.005$. (a) $N a^2 d^2 = 1000 \times 0.000025 \times 4 = 0.1$; with 20 days, $1000 \times 0.000025 \times 400 = 10$. (b) $N a^2 T d$: $1000 \times 0.000025 \times 40 \times 2 = 2$, and $20$ with the 20-day window. (c) Pairs go from 1 to 3, and everything triples. The team grew by 50% and the dispute by 200%.
:::

::: exercicio 3. The cap that does not add up
A team says: "at most 12 live flags, we create 6 a month, and each lasts about three months". (a) What does Little's Law reply? (b) Give three possible adjustments. (c) The person who said "three months" looked at flags already removed. Why might the real number be worse?
:::

::: solucao
(a) $L = 6 \times 3 = 18$, above the cap of 12. (b) Create 4 a month; or cut the life to two months; or admit 18 and test for that. Combinations work too. (c) Those that have not left yet were not in the average, and the oldest are among them. It is the same bias that made the sum err downwards for Kubernetes and GitLab.
:::

::: exercicio 4. Repair the reading
A delivery service receives the request, calls the delivery time service and the insurance service. All three read the flag "new_formula" for themselves, with a local copy refreshed every 30 seconds. (a) Describe an answer impossible in either version. (b) Propose the smallest change. (c) What does it not solve?
:::

::: solucao
(a) Right after the change, delivery has already seen the flag on, and insurance has not: a new price with insurance worked out by the old rule. It lasts up to 30 seconds per change, and shows up as a handful of strange requests nobody can repeat. (b) Delivery reads once and sends the decision with the calls. The others obey what they receive. (c) Two calls in a row by the same person may fall on different sides. And a service on an old version, which does not know the field, will ignore it: the change in the other two has to go live first.
:::

::: exercicio 5. Demonstration: how many tests, at least?
Show that, with two or more flags, no set with fewer than four tests exercises every combination of pairs.
:::

::: solucao
Take any two flags, $i$ and $j$. They have four combinations: 00, 01, 10 and 11. Each test fixes one value for $i$ and one for $j$, and so exercises exactly one of those four. Three tests cover at most three. So at least four are needed.

With two flags, four tests are all the possible tests. With five, the lesson's program found a set of six; the proof guarantees that three will not do, and does not say whether four or five would be enough. The distance between what is proved and what is found is common in this subject.
:::

::: exercicio 6. Demonstration: coexistence shortens the return
Suppose the new implementation $g$ accepts all the inputs of the old one $f$, with the same answer, and some more. While the flag is on, at least one request $x$ arrives that only $g$ accepts, and the customer will repeat $x$ tomorrow. Show that no invisible return exists after that. What can the team do *beforehand*?
:::

::: solucao
Switching the flag off makes $f$ answer. Tomorrow $x$ arrives. Since $f$ does not accept $x$, the answer is an error, different from the one $g$ gave today. By the definition, the swap has stopped being invisible to that customer, and no state you restore changes that: the problem is in the function, and not in the data.

Beforehand: restrict $g$ to the inputs of $f$ while they coexist, and release the new ones only after deleting the old. The price is delaying the improvement that motivated the swap. Another way out is to teach the old one to accept $x$, which is rarely worth it. The third is to accept that the return has a cost and write down who will be told.
:::

## A qualifying case: the two diaries of the Boa Vista Clinic
The Boa Vista Clinic, which is fictional, replaced part of the system that books appointments. All the numbers are invented.

The swap began 14 months ago. There is an abstraction, `book`, used by 31 of the 38 places that book appointments. The new diary keeps its slots in another table. A program copies from the old to the new every hour, and not the other way. The flag is per site: 9 of the 12 are on the new one.

The team has 46 live flags. Twenty-two have been on for everyone for more than six months. Twelve have no owner. An internal report says that "the swap cut booking errors by 40%", comparing the 9 sites now with the same 9 fourteen months ago. In the same period the clinic began confirming appointments by message.

Last Tuesday, the Centre site was slow. The person on call switched the site's flag off. The old diary did not have the last week's bookings. Thirty-four people arrived for appointments that did not exist.

The director wants to know three things: whether to finish the swap, go back to the old one or keep both; why the button made things worse; and whether the flags are a problem.

**Task.** In up to three pages: answer the three questions; say what data is missing and how to get it in a week; write the plan for the next 30 days with a condition for giving up; and write what to say to the 34 people.

::: solucao A defensible answer, with criteria
**Why the button made it worse.** The flag swapped the calculation and not the data. The copy only went one way. By the theorem with state, restoring the state on the return was missing. The button was never a return: it was a trip to a diary a week old. Nobody had rehearsed. The person on call used what they had been told existed; the failing belongs to whoever offered the button.

**Finish, go back or keep.** Finishing is the most defensible option: 9 sites and 31 uses are already on the new side, and going back would mean converting months of bookings. But finishing comes **after** two things. First, remove the button, or build the copy in the other direction and rehearse it. Second, look at the 7 uses left: 14 months suggest they are the difficult ones. If one of them is impossible, the answer changes. Keeping both is defensible only with an owner, a budget and a review date.

**The 40%.** The comparison mixes three causes: the new diary, the confirmation messages and time. The 3 sites still on the old one are the comparison group nobody used. If errors fell there too, the diary explains less. With three sites, that is a hint, and not proof.

**The flags.** There are 46, and 22 have done their job. Twelve have no owner. The problem is real and not as urgent as the first. Start with those that change where data is saved.

**The data missing, in a week.** The list of the 7 uses, with the reason for each. The number of bookings that exist in one table and not in the other, site by site. The booking error at the 3 old sites.

**To the 34 people.** A call from someone at the clinic, with an apology, the information that the mistake was the system's and a new date offered on the spot. Without explaining flags.

**Criteria (10 points).** Identifies state as the cause, and not slowness: 3. Does not blame the person on call: 1. Uses the 3 sites as a comparison and recognises the limit: 2. Decides between finishing, going back and keeping, with a condition for giving up: 2. Separates dangerous flags from forgotten ones: 1. Looks after the 34 people before the code: 1. Two points are lost by anyone who proposes "more tests" without saying of what.
:::

## A small and feasible piece of research
**Question.** Do replacements by abstraction reach the end? How long do the two implementations coexist?

**Method.** Choose 30 to 50 open Python projects. In the history, look for interfaces that at some moment had two implementations and, before that, one. For each case, record four dates: creation of the interface, first use of the new one, last use of the old one, removal of the old one. Use survival analysis, because many will not have the fourth date. It is the same care Tërnava took with flags [@ternava2026, p. 10].

**Data.** Public and free. The lesson's `ast` module already does half the search.

**Threats to validity.** An interface with two implementations may be a plug-in, made to have several: read a sample by hand and publish the criterion. Open projects do not have a company's deadline pressure. A swap abandoned and reverted disappears from the current code; look in the commits.

**Feasibility.** One person, eight weeks, with half the time spent reading by hand.

**What would change this lesson's advice.** If most swaps never delete the old one, condition (d) of the definition is a wish, and the lesson should recommend the technique only to those who already have a clean-up routine.

# lembrar
## What is firm and what is a bet
**Firm, because it is demonstrated.** With no state and equal answers, the flag may turn at will. With state, someone has to restore it at each turn. The dispute at a meeting grows, at most, with the square of the time apart. The stock of flags is inflow times life.

**Well supported.** Larger and longer changes appear with more conflicts, in tens of thousands of merges. So do refactorings. Semantic conflicts exist, are silent, and research tools still miss most of them.

**Supported with a reservation.** Adopting flags went with less merge effort, with a small effect and a comparison group. Continuous integration helps in several ways, and faster delivery is not guaranteed.

**Craft.** The sequence of steps, the ratchet, the time bomb and the choice of flag families come from respected practitioners. None has been measured in a way that lets us quote an effect.

## Three open discussions
**Does a short branch count as a branch?** Many people who say they work straight on main use one-day branches, with review before merging. Hammant was against even short ones [@hammant2007]. The DORA guide accepts branches of a few hours [@dora]. The window theorem sides with those who measure **hours**, and not with those who argue over names. **How to investigate:** relate the branch's age at merge time to what happens next, within the same team. **Threat:** a difficult change takes longer *and* gives more trouble.

**Which flag combinations should be tested?** Schröder and colleagues disagree with the idea, common among practitioners, that flags almost never interact: at Office hundreds depend on one another [@schroder2022, p. 1420]. Their way out is to discover the dependencies in the logs. What we do not know is whether this works in smaller systems, with fewer logs. **How to investigate:** repeat the method in a medium-sized project and compare with reading the code. **Threat:** the log only shows pairs that have already happened.

**Can the machine delete by itself?** DoorDash's numbers are encouraging, come from the company itself, and a person reviewed each change [@chandratre2026, p. 1 and 4]. If deleting becomes cheap, teams may create more flags, and the stock may stay the same. **How to investigate:** measure inflow, life and stock before and after the automation. **Threat:** those who adopt the tool are in a clean-up campaign.

## What would make this lesson change its advice
- Measurements showing that the two implementations coexist for over a year in most cases. The technique would still be useful, and the recommendation would come with more warnings.
- Tools that detected most semantic conflicts at the merge. The long branch would become cheaper, and the turn in the sum would move beyond day 42.
- A study with random assignment, inside a company, in which merging every day changed neither defects nor delay.

## If you keep four sentences
- **One entrance, everyone through it**, and only then the new part.
- **If the part remembers something, the flag is not a way back.**
- **Read the switch once per request** and carry the decision along.
- **The swap ends when the old part and the flag leave.** Until then, you have two.
