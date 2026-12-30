# ideia
## Two forms live at once, and one rule that must not fail
Call each way of asking for the same thing a **form**: `book(day, month)` is one, `book_on(date)` is another. At any instant the provider offers a set of forms, and each client uses one or more of them.

::: definicao Parallel change
Let $O$ be the set of forms on offer and $U_c$ the set of forms client $c$ uses. The system is **sound** when $U_c \subseteq O$ for every client. A parallel change swaps form $a$ for form $b$ in three phases:

1. **expand**: $O$ goes from $\{a\}$ to $\{a, b\}$;
2. **migrate**: each client, on its own day, swaps $a$ for $b$ in $U_c$;
3. **contract**: $O$ becomes $\{b\}$, which is allowed only when no $U_c$ contains $a$.
:::

Notice who has power over each part. The provider controls $O$. The clients control $U_c$. The condition in phase 3 is about something the provider **does not control and often cannot see**. Almost everything that goes wrong with this technique grows out of that sentence, and the sections below keep returning to it.

The definition also shows what the technique does not promise. It guarantees that every call finds an open door. It does not guarantee that the old door gives the *right* answer. That depends on a faithful translation, and "Line by line" deals with when one is possible.

## Where the name came from, and who was already doing it
Danilo Sato described the pattern in 2014, with the three phases and the second name, expand and contract. His argument is about attention: changing an interface calls for two ways of thinking, writing the change and updating the uses, and doing both at once is hard, above all when there are outside clients [@sato2014].

The problem is older than the name. In 2004 Sameer Ajmani submitted a thesis at MIT on upgrading distributed systems that cannot stop. Because the computers do not all change version at the same instant, different versions have to talk to one another for a long time. His solution has two adapters: one makes a machine that is still old answer as if it were new, and the other makes a machine that is already new answer as if it were old [@ajmani2004, p. 15]. The lesson's `book` function is the second kind. The first hardly ever appears in writing about refactoring, and it is useful: it lets a client migrate *before* the provider has finished.

Hyrum Wright brought the operator's view. To him code is a liability, and the value lies in what it does. Keeping two systems with the same purpose charges you twice, and the old one also holds back the new, which has to stay compatible with it. Retirement is a project, with an owner, milestones and people, and not a memo [@wright2020dep].

| Who | Central question | What it adds |
|---|---|---|
| Sato, 2014 | how do we change without breaking? | the three phases in code |
| Ajmani, 2004 | what may each client observe? | rules for two forms sharing the same state |
| Wright, 2020 | how do we make the retirement happen? | an owner, a deadline and the means to enforce it |
| Litt and others, 2020 | what if the retirement never comes? | translators between versions that stay for good |

The last row disagrees with the others. Geoffrey Litt, Peter van Hardenberg and Orion Henry propose a layer that translates data between versions, in both directions, with no end date [@litt2020]. They have in mind programs in which nobody is in charge of all the participants. With nobody in charge, "set the retirement date" has no one to address. "To remember" compares the two positions.

## Neighbours that look like the same thing
**Deprecation** is the notice that a form is going away or is no longer recommended. It changes nothing in how things work. It is a tool for phase 2, and a team can deprecate for ten years without contracting.

**A version** is a name for the set $O$. Saying "3.0 no longer has `book`" announces the contraction; it makes nobody migrate. That subject belongs to [aula:versaoapi].

**Branch by abstraction** swaps the part *on the inside* and leaves the interface as it was: clients do not migrate, because there is nothing to migrate to. See [aula:branchabs].

**Expanding and contracting a table** uses the same phases and adds a problem that functions do not have: the data that was already there. This lesson's challenge shows the short version, and [aula:expandir] deals with two versions of the program over the same database.

# imagine
The clinic is right about what matters: there is a period with both numbers, somebody counts, and the old line costs money for as long as it exists.

It hides three things. The first is that the recorded message, "please note the new number", persuades few people. In software libraries this has been measured, and "Predict" shows how surprising the figure is.

The second is whoever rings once a year. If the counting lasted a month, the person with the annual appointment never showed up in it. Zero calls in a month is compatible with plenty of people who still have the old number in their address book.

The third is that both telephones ring on the same desk. An appointment made through one number has to be visible to whoever rings the other. With telephones that happens by itself. With software it is a property somebody has to guarantee.

# preveja
## Three predictions that tend to fail
**"If I tell people, they will migrate."** Romain Robbes, Mircea Lungu and David Röthlisberger followed seven years of projects in Smalltalk. In the cases where deprecating a method or class did provoke a reaction, the median share of affected projects that reacted was 20%. Leaving out dormant projects, it rose to 40% [@robbes2012, p. 7-8]. Anand Sawant, Romain Robbes and Alberto Bacchelli asked again with 50 Java libraries and almost 300 thousand projects: in 88% of cases, nobody did anything [@sawant2019, p. 3836]. Of the roughly 165 thousand cases they classified, only 36 swapped the old form for the one the authors recommended [@sawant2019, p. 3835].

That second figure needs care. The automatic classification found the recommended swap in 0.02% of cases, and a human reading of a sample of 380 found 3%. Both are small, and a hundredfold gap between them says that the exact figure deserves no trust. Besides, in 55% of the cases without a reaction the file was never changed again [@sawant2019, p. 3836], and few clients ever moved to a newer version of the library [@sawant2019, p. 3834]. Someone who does not update does not see the notice. The data does not prove that notices are useless; it proves that a notice alone is not a migration plan.

The same research carries the most useful lesson for anyone planning. The authors also *asked* 79 people how they react, and 69% said they always swap to the recommended form. In the projects, that happened in 0.02% of cases [@sawant2019, p. 3837 and 3839]. They explain part of the distance by the wish to give the acceptable answer. These are also two different groups, so the comparison is loose. Even so, it knocks down a common way of working: asking teams whether they have migrated yet. **Count calls, not promises.**

**"It compiled, so it is compatible."** Compiling only checks names and types. In a sample of 384 npm packages, 11.7% had at least one release whose tests failed because of a change in something they depended on. And 44% of those breaks arrived in releases announced as small fixes, with the same share in releases announcing new features [@venturini2023, p. 2 and 12]. Lyuye Zhang and colleagues built an analyser that looks for a change in *behaviour* behind an identical signature. In 546 pairs of Java library versions, they found two to four times more functions with a break in behaviour than with a break in signature [@zhang2022, p. 1]. The tool is wrong in nearly one alert out of five, so treat the ratio as an order of magnitude.

**"Refactoring is an internal matter."** Inside the project, yes. For those outside, moving and renaming are breaks. Aline Brito and colleagues watched 400 Java libraries for 116 days and wrote to whoever made a suspicious change. Of the 59 confirmed breaks, 47% were refactorings [@brito2018, p. 5]. That points the same way as the study by Dig and Johnson that this lesson already cites, with a smaller share. The two do not measure the same thing: one looked at five systems across whole versions, the other at day-to-day changes confirmed by the people who made them.

## How often libraries break: four studies, four figures
::: debate Is breaking common or rare?
| Study | What it counted | Result |
|---|---|---|
| Xavier and others, 2017 | interface changes between the last two versions of 317 Java libraries | 27.99% break compatibility |
| the same | clients that import a changed type | median of 2.54% |
| Ochoa and others, 2022 | 119,879 upgrades in the Maven Central repository | 83.4% honour the promise in the version number |
| Venturini and others, 2023 | npm packages with a failing test | 11.7% of clients |

The figures do not contradict one another. Each row has a different denominator. The first divides by *changes* [@xavier2017, p. 141]; the second by *clients* of each type [@xavier2017, p. 143]; the third by *upgrades* [@ochoa2022, p. 4]; the fourth by *packages that ran tests* [@venturini2023, p. 12].

Ochoa's case is a replication, with another tool and more years, of a study that had concluded that breaks paid no regard to the version number. The replication rejected that conclusion. Even so, 20.1% of the versions that promised not to break did break, and 7.9% of clients would be hit [@ochoa2022, p. 4 and 25].
:::

Putting the four rows together gives a reading that is the lesson's own, not the studies': **most breaks hit nobody, and the ones that do cannot be recognised in advance by the people making them**. That is a reason to measure use before deciding how much care to spend. A form with no clients can go today. A form with one client you do not control calls for all three phases.

Laerte Xavier's dissertation, at UFMG in Brazil, also asked whether people knew about the risk. Of the seven replies received, five showed awareness of it and two were vague [@xavier2017tese, p. 50]. Seven people cannot support a rule. They do support the suspicion that the problem is not a lack of information. In Brito's study, 17 people explained why they had not deprecated the old form before changing it, and 8 gave the same reason: keeping both is work [@brito2018, p. 7]. That is a sum about cost, and the next section does it.

# rodar
## The last use takes far longer than the first half
The lesson's count of 2, 1, 0 falls in a straight line because there are two screens and both migrate. With many uses, in projects belonging to many people, the fall has another shape. The most economical model assumes that each use leaves at a randomly drawn moment, without coordinating with the others, with the same chance every week. If the average time for one use is $m$, half of them will have gone at around $m \ln 2$, whatever the total. The last of $n$ uses, however, leaves on average at

$$ m \left( 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n} \right) \approx m\,(\ln n + 0.58) $$

The reason is short. While $k$ uses remain, the next departure comes $k$ times sooner than if one remained. The expected wait for it is $m/k$, and adding the waits gives the formula. The program draws departures with $m = 8$ weeks and compares.

```python rodar
import random


def simulate(n, rate, rounds=4000):
    draw = random.Random(13)
    half, last = 0.0, 0.0
    for _ in range(rounds):
        exits = sorted(draw.expovariate(rate) for _ in range(n))
        half += exits[n // 2 - 1] / rounds
        last += exits[-1] / rounds
    return half, last


print("uses  half have gone  last has gone  formula")
for n in [4, 20, 100, 500]:
    half, last = simulate(n, 1 / 8)
    formula = 8 * sum(1 / i for i in range(1, n + 1))
    print(f"{n:4} {half:11.1f} wk {last:11.1f} wk {formula:8.1f}")
```

The middle column hardly moves between 20 and 500 uses. The one for the last use goes from half a year to more than a year. If you report "half have migrated in five weeks" and project the end at ten, you will be wrong by a factor of three to five.

A similar real case is the replacement of a C++ pointer type at Google, with more than 500 thousand uses. The team reached over 700 independent changes a day at its peak, and the account speaks of a very long tail: behaviour somebody relied on without meaning to, races with other people, and generated code the tool could not see [@wright2020lsc]. The real tail is worse than the model's, because the uses left over are not a random draw. They are the hardest ones.

## When to stop waiting and do the migration yourself
The same model answers a question about money. Keeping the old form costs $c$ days of work per week. Migrating a use that belongs to somebody else costs $h$ days, counting the time to read their code and win them over. Is it better to wait or to do it?

With $k$ uses left, waiting for the next departure takes $m/k$ weeks and costs $c\,m/k$. Doing one migration costs $h$. Because the model has no memory, the choice at each point does not depend on what came before and compares only those two figures. Doing it pays when

$$ h < \frac{c\,m}{k} \quad\Longleftrightarrow\quad k < \frac{c\,m}{h} $$

At the start, with many uses, wait: somebody will leave soon, at no charge. At the end, do it. The rule gives an economic reason for Wright's advice to put the migration in the hands of a single team, instead of telling every team to do its own [@wright2020dep]. It also shows when the advice goes too far: if keeping the old form costs next to nothing, $c$ is small, and the tail can wait. The model is the lesson's; put your own figures in place of these.

## The last use has a name, and almost always a reason
The sum above calls $h$ the cost of migrating a use that belongs to someone else. On the other side of that $h$ is a person who received four notices and, as far as anyone knows, didn't reply. The scene is composite and fictional, and the numbers are made up.

A chain of opticians changed the way it orders lenses. The old form, `order_lens(power)`, accepts one power for both eyes. The new one takes one for each eye. Nádia looks after orders and warned the 20 programs that used the old form. Nineteen migrated. The insurance program, run by Everaldo, is still missing after 14 weeks. Keeping both forms costs 1.5 days a week, which makes 21 days so far. In the meeting, Nádia says: "he doesn't care".

### Four notices and one question
Everaldo has a team of two, and closes the billing of eleven insurers every month. One different field can make an insurer reject a whole batch. So any change to the order means certifying again with each of them.

To the first notice he replied: "who pays for the new certification?". Nobody wrote back. The reply landed in a notices inbox that no one read. From his side, the next three notices repeated the order and ignored the question. From Nádia's side, there was silence.

It would be tempting to name what Nádia did: "we explain others by their character and ourselves by the situation". The sentence is famous, and a meta-analysis by Bertram Malle of 173 studies didn't support it in general: the average effect was close to zero. The difference appears in more specific cases, negative events among them [@malle2006]. We read the abstract. A delay is a negative event, so the suspicion is legitimate **here**, and it remains a suspicion. Diagnosing Nádia solves nothing. Opening the inbox does.

### Does whoever changes it pay for the change?
Titus Winters reports that Google changed its policy in 2012. The infrastructure team now had to move its internal users itself, or update without breaking anyone. The argument is about scale: one group learns the problem once, instead of each team learning it, solving its own case and throwing the learning away [@winters2020]. It is one company's account of itself, in a repository everyone can edit. In a chain of opticians with two repositories and eleven outside contracts, the rule holds by half: Nádia can write the code, and she can't certify in Everaldo's place.

The rule in this part helps to decide. With $m = 8$ weeks, waiting costs $1.5 \times 8 = 12$ days. Writing the migration costs 9, including learning the insurance code.

| Path | Who pays | What is lost |
|---|---|---|
| Switch off on the announced date | Everaldo, in the middle of closing | up to a month of rejected billing |
| Wait | Nádia's team, 12 days on average | the date, and the weight of the next notice |
| Nádia's team writes; Everaldo's reviews and certifies | both: 9 days on one side, 4 on the other | one of Nádia's deliveries slips two weeks |

They take the third, starting after the monthly closing. There is a less visible price: Everaldo will maintain code he didn't write. He asks for an afternoon with the person who wrote it, and gets one. Nádia, who had said "he doesn't care" in front of twelve people, corrects it in front of the same twelve: "he asked on the first day, and we were the ones who didn't read it".

She also draws a lesson for future removals. Everaldo's use wasn't last through bad luck. It was last because it was the most expensive, and nobody had asked anyone the price.

::: exercicio Write the fifth notice
A team hasn't migrated after four notices. Write the message to the person responsible, in up to six sentences, without repeating the order.
:::
::: solucao
One version: "Everaldo, in August you asked who would pay for the new certification, and we didn't answer. I'm sorry. Keeping the old form costs us 1.5 days a week, so I propose that we write the change in your program. What only you can do is review and certify; I reckon four days, and you tell me if I'm wrong. We can start after closing on the 5th. Is there an insurer where this can't change this year?"

**Marking, from 0 to 5.** Answers what the person has already said, or asks what is stopping them (2). Says who gains and what waiting costs (1). Takes on part of the work and separates what only the other can do (1). Proposes a moment that respects their calendar (1). Copying in the other person's manager on the first line loses a point; if you have talked and found no agreement, say you will take the choice to whoever answers for both areas.
:::

**One step up.** A principal puts other people's migration days into the budget of whoever proposes the change, before approving it. A director notices that she signed both targets: "old form switched off by December" for Nádia and "no billing rejected" for Everaldo. Each was meeting their own. The conflict was already on her sheet in January.

## While new uses keep arriving, the count never reaches zero
There is a tap running into the bucket. People writing new code copy the code they find, and the code they find uses the old form. Wright reports this as experience at Google: existing uses pull in new ones, however often you ask for the opposite [@wright2020dep]. Robbes and colleagues saw the same from outside: active projects that *added* uses of the deprecated form and never removed any [@robbes2012, p. 8].

There is a new kind of copier. Chong Wang and colleagues asked seven language models to complete Python code. When they suggested one of the two forms, the deprecated one came up between 25% and 38% of the time, depending on the model. The detail that matters lies in the split by context. When the surrounding code was old, the share was between 70% and 90%. When it was current, between 9% and 18% [@wang2024, p. 6]. The models tested are a few years old, and the figures will have changed. The mechanism has not: whoever completes code carries on with what is around it. A half-migrated codebase asks for old uses.

If a fraction $s$ of the uses leaves each week and $e$ new ones arrive, the count settles at $e/s$. With figures invented for the lesson, 10% leaving per week and two new uses:

```python rodar
def uses_per_week(start, leave, arrive, ban_from=None):
    uses, series = start, []
    for week in range(105):
        series.append(uses)
        new = 0 if ban_from is not None and week >= ban_from else arrive
        uses = uses * (1 - leave) + new
    return series


warn = uses_per_week(100, leave=0.10, arrive=2)
ban = uses_per_week(100, leave=0.10, arrive=2, ban_from=12)
print("week  warning only  new uses banned from 12")
for week in [0, 12, 26, 52, 104]:
    print(f"{week:4} {warn[week]:11.1f} {ban[week]:16.1f}")
```

The team that only warns stops at 20 uses and stays there for ever. The team that bans new uses in week 12 gets close to zero, with the same rate of departure. The order of work changes: **turn off the tap first, empty the bucket afterwards**. Turning it off costs one test that fails when a use appears that was not on the list. Emptying costs months.

```svg alt="Line chart: both curves fall together from 100 uses until week 12; after that, warning only settles at 20 and banning new uses carries on to nearly zero" legenda="Lines, using the numbers from the program. The solid one only warns; the dashed one bans new uses in week 12. Compare where each one stops."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M52 30V204H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M117 78V204" stroke="#64748b" stroke-width="2" stroke-dasharray="4 5"/><polyline points="52.0,44.0 57.4,56.8 62.8,68.3 68.2,78.7 73.6,88.0 79.0,96.4 84.4,104.0 89.8,110.8 95.2,116.9 100.6,122.4 106.0,127.4 111.4,131.8 116.8,135.8 122.2,139.5 127.6,142.7 133.0,145.6 138.4,148.3 143.8,150.7 149.2,152.8 154.6,154.7 160.0,156.4 165.4,158.0 170.8,159.4 176.2,160.7 181.6,161.8 187.0,162.8 192.4,163.7 197.8,164.6 203.2,165.3 208.6,166.0 214.0,166.6 219.4,167.1 224.8,167.6 230.2,168.0 235.6,168.4 241.0,168.8 246.4,169.1 251.8,169.4 257.2,169.7 262.6,169.9 268.0,170.1 273.4,170.3 278.8,170.5 284.2,170.6 289.6,170.8 295.0,170.9 300.4,171.0 305.8,171.1 311.2,171.2 316.6,171.3 322.0,171.3 327.4,171.4 332.8,171.5 338.2,171.5 343.6,171.6 349.0,171.6 354.4,171.6 359.8,171.7 365.2,171.7 370.6,171.7 376.0,171.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="52.0,44.0 57.4,56.8 62.8,68.3 68.2,78.7 73.6,88.0 79.0,96.4 84.4,104.0 89.8,110.8 95.2,116.9 100.6,122.4 106.0,127.4 111.4,131.8 116.8,135.8 122.2,142.7 127.6,148.8 133.0,154.3 138.4,159.3 143.8,163.8 149.2,167.8 154.6,171.4 160.0,174.7 165.4,177.6 170.8,180.2 176.2,182.6 181.6,184.8 187.0,186.7 192.4,188.4 197.8,190.0 203.2,191.4 208.6,192.6 214.0,193.8 219.4,194.8 224.8,195.7 230.2,196.5 235.6,197.3 241.0,198.0 246.4,198.6 251.8,199.1 257.2,199.6 262.6,200.0 268.0,200.4 273.4,200.8 278.8,201.1 284.2,201.4 289.6,201.7 295.0,201.9 300.4,202.1 305.8,202.3 311.2,202.5 316.6,202.6 322.0,202.8 327.4,202.9 332.8,203.0 338.2,203.1 343.6,203.2 349.0,203.3 354.4,203.3 359.8,203.4 365.2,203.5 370.6,203.5 376.0,203.6" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 4"/><g font-size="15" fill="#e6edf3"><text x="44" y="49" text-anchor="end">100</text><text x="44" y="177" text-anchor="end">20</text><text x="44" y="209" text-anchor="end">0</text><text x="117" y="224" text-anchor="middle">12</text><text x="376" y="224" text-anchor="middle">60</text></g><text x="230" y="243" font-size="15" text-anchor="middle" fill="#94a3b8">weeks</text><text x="284" y="156" font-size="15" text-anchor="middle" fill="#fb8b8b">warning only: stuck at 20</text><text x="322" y="190" font-size="15" text-anchor="middle" fill="#34d399">ban: goes to zero</text><text x="125" y="90" font-size="15" fill="#a9b7c6">new uses banned</text><text x="60" y="22" font-size="15" fill="#94a3b8">uses of the old form</text></svg>
```

## Turning off the tap in the language itself
In Python the official mark is the `deprecated` decorator in the `warnings` module, which arrived in version 3.13 [@pywarnings]. It does three useful things: it warns at run time, it points to the line of *whoever made the call*, and it lets type checkers complain before anything runs.

```python rodar
import warnings
from warnings import deprecated


def book_on(date):
    return f"booking on {date}"


@deprecated("use book_on('DD/MM'); goes on 30/06/2027")
def book(day, month):
    return book_on(f"{day:02}/{month:02}")


def front_desk_screen():
    return book(5, 3)


with warnings.catch_warnings(record=True) as notices:
    warnings.simplefilter("always")
    print(front_desk_screen())
print(notices[0].category.__name__, "on line", notices[0].lineno)
print(notices[0].message)

warnings.simplefilter("error", DeprecationWarning)
try:
    front_desk_screen()
except DeprecationWarning:
    print("in the tests, a new use fails")
```

Look at the line it points to: it is the one inside the screen, not the one in the old function. This is what Wright calls an actionable warning, because the reader knows what to do, and a relevant one, because it reaches someone in a position to do it [@wright2020dep]. The message carries the replacement and the date. Gleison Brito measured, in his dissertation at UFMG, how many deprecated interfaces named a replacement: in the median system, 66.7% in Java and 77.8% in C#. The abstract says there was almost no improvement over time. The tables say something finer: in Java the median rose by 8 points, and in C# by almost 23 [@batista2016, p. xi and 29]. In JavaScript, Romulo Nascimento did not even find a standard way of warning: projects use a console message, an annotation, a comment or a prefix in the name, sometimes more than one in the same file [@nascimento2021, p. 39].

The second half of the program turns the warning into an error. Do that in the tests, not in production: in the tests, the error stops whoever is writing the new use; in production, it stops whoever is using the system.

For an interface over the network, the equivalents are two headers. `Deprecation` says from when the form ceased to be recommended, and does not change its behaviour [@rfc9745]. `Sunset` says when it is expected to stop answering [@rfc8594]. Both specifications repeat that this is a hint, which the client may ignore. They exist so that a machine can tell a person. They do not replace the count.

# linhas
## Why the three phases are unavoidable
The middle phase looks like a precaution. It is a necessity, under two assumptions that nearly always hold outside a single project. Here a state is sound when every client works with what is on offer. A tolerant client, one that tries $b$ and falls back to $a$ if it is missing, works with either.

::: teorema Coexistence is compulsory
Suppose that (1) each step changes *one* party, the provider or one client, and (2) there is at least one client. Then every sequence of sound steps leading from "offers $\{a\}$, everyone uses $a$" to "offers $\{b\}$, everyone uses $b$" passes through a state in which the provider offers both $a$ and $b$, or through a state in which every client accepts both.
:::

::: demonstracao
Look at the first step at which the provider stops offering $a$. It exists, because $a$ is offered at the start and not at the end. Immediately before that step the provider offered $O \ni a$. Immediately after, it offers $O' \not\ni a$.

If $b \in O$, the previous state had both forms, and the first alternative holds.

If $b \notin O$, then $O = \{a\}$ and $O' = \{b\}$. The step touched only the provider, so the clients are the same before and after. Before, each client worked with $\{a\}$; after, it works with $\{b\}$. A client that works with either one is a client that accepts both, and the second alternative holds for all of them.
:::

The theorem says more than "expand first". It says there are **two places** to put the coexistence: in the provider, which offers both, or in the clients, which accept both. The choice falls on whichever is cheaper to change first. If there is one provider and many clients, it goes in the provider. If the "client" is a single reader of messages written by many programs, it goes in the reader.

The program checks this by brute force. One program writes messages with the field `a`, `b` or both; another reads them. A pair is safe when the reader finds some field it knows. The search walks every path that changes one side at a time.

```python rodar
from itertools import product

writes = {"a only": {"a"}, "a and b": {"a", "b"}, "b only": {"b"}}
reads = {"reads a": {"a"}, "reads b or a": {"a", "b"}, "reads b": {"b"}}
safe = {(w, r) for w, r in product(writes, reads) if writes[w] & reads[r]}
print("safe combinations:", len(safe), "of", len(writes) * len(reads))


def paths(state, end, seen):
    if state == end:
        return [[state]]
    found = []
    for w, r in sorted(safe):
        changes_one = (w == state[0]) != (r == state[1])
        if changes_one and (w, r) not in seen:
            for rest in paths((w, r), end, seen | {(w, r)}):
                found.append([state, *rest])
    return found


start, end = ("a only", "reads a"), ("b only", "reads b")
every = paths(start, end, {start})
shortest = min(map(len, every))
for path in sorted(p for p in every if len(p) == shortest):
    print(" -> ".join(f"{w} / {r}" for w, r in path))
```

Seven of the nine combinations work. The two shortest paths are exactly those in the theorem: in the first, the writer starts sending both fields; in the second, the reader starts accepting both. Each takes three steps, and no path takes two. Changing "in one go" would mean touching both sides at the same instant, which is what assumption (1) rules out.

## When the old shell is faithful
The function `book` translates its input and calls the new one. Let us say precisely when that preserves behaviour. Let $A$ be the old inputs and $B$ the new ones; $t$ translates the input and $r$ translates the answer back. The shell is faithful when, for **every** input $x$ in $A$:

$$ \text{old}(x) = r(\text{new}(t(x))) $$

```svg alt="Four boxes in a square: from day 5, month 3 to booking by the old promise, along the top; or down through the translation to 05/03, across the new form and back up to the same booking" legenda="Read both routes from the top left box to the top right one. The shell is faithful when they reach the same place for every input."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="11.0" y="36" width="126" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="74" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">day 5, month 3</text><rect x="263.0" y="36" width="126" height="48" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="326" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">booking</text><rect x="11.0" y="166" width="126" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="74" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">05/03</text><rect x="263.0" y="166" width="126" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">new booking</text><path d="M137 60H253" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(253 60) rotate(0)"/><path d="M74 84V156" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(74 156) rotate(90)"/><path d="M137 190H253" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(253 190) rotate(0)"/><path d="M326 166V94" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(326 94) rotate(-90)"/><text x="200" y="46" font-size="15" text-anchor="middle" fill="#a9b7c6">old promise</text><text x="200" y="215" font-size="15" text-anchor="middle" fill="#34d399">new form</text><text x="86" y="130" font-size="15" fill="#facc15">translate</text><text x="314" y="130" font-size="15" text-anchor="end" fill="#facc15">back</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M74 84V190H326V94"/></circle></svg>
```

Two failures are common. The first: $t$ is not defined for everything the old form accepted. If somebody used to call `book(31, 2)` and got back a meaningless text, a new form that validates dates will refuse. That is an improvement, and it is a break. The second: the new answer has cases the old one cannot express. If the new form starts to answer "waiting list", $r$ has to choose between a lie and an error.

Type theory sums up what may change with no shell at all. Barbara Liskov and Jeannette Wing ask that any property proved about the old type should still hold for the new one [@liskov1994]. In practical terms, those of the signature rule and the methods rule as summarised by Ajmani [@ajmani2004, p. 34]:

| Change | In the input | In the answer |
|---|---|---|
| accept or return **more** cases | safe | breaks anyone not expecting the new case |
| accept or return **fewer** cases | breaks anyone who used the case | safe |
| new optional field | safe | safe if readers ignore what they do not know |
| new compulsory field | breaks | safe, on the same condition |

The case in the middle catches many people: adding a value to a list of possible states looks like a harmless addition. If it appears in the answer, it is a break. The test that checks these rules is the subject of [aula:substituir].

## When there is state, translating the call is not enough
So far the function only calculated. Now both forms read and write the same record. Ajmani gives the two requirements that were missing. **Specification**: each form, seen on its own, does what it promised. **Sequence**: what was done through one form shows up to whoever looks through the other, in the order it happened [@ajmani2004, p. 36-37].

Sequence is the one that breaks in practice. A record used to have one telephone and now has a list. The old program sees the first on the list. It opens the record, changes nothing, and saves. What happens to the second telephone?

The problem has a ready-made theory. Nathan Foster, Michael Greenwald, Jonathan Moore, Benjamin Pierce and Alan Schmitt call a pair of functions a **lens**: `view` extracts the reduced view from the full record, and `put` returns an altered view to the full record. A well-behaved lens obeys two laws [@foster2005, p. 3]:

$$ \text{put}(\text{view}(c),\, c) = c \qquad\qquad \text{view}(\text{put}(v,\, c)) = v $$

The first says that reading and returning untouched alters nothing. The second says that what was written is what is read afterwards. The paper allows functions that do not terminate or do not apply to everything; here we assume they always answer, and the laws become equalities. The program tests both on every small record.

```python rodar
from itertools import product


def view(new):
    return new["phones"][0]


def put_naive(phone, new):
    return {"name": new["name"], "phones": [phone]}


def put_careful(phone, new):
    return {**new, "phones": [phone, *new["phones"][1:]]}


numbers = ["11", "22", "33"]
records = [{"name": "Iara", "phones": list(p)} for n in (1, 2) for p in product(numbers, repeat=n)]

for put in (put_naive, put_careful):
    read_and_return = sum(put(view(c), c) != c for c in records)
    write_and_read = sum(view(put(p, c)) != p for p in numbers for c in records)
    print(put.__name__)
    print("  read and return damaged:", read_and_return, "of", len(records))
    print("  write and read differed:", write_and_read, "of", 3 * len(records))
```

Both versions pass the second law. Only the careful one passes the first. The naive one wipes telephones in 9 of the 12 records, and they are exactly the 9 that have two numbers. A test that writes and reads through the old form, the most natural one to write, does not find the defect. The data vanishes without an error, and the loser is the **new** client, which had done everything right.

Hence a design rule: during coexistence, the old form must not write the whole record from what it can see. It writes what changed, or it receives the current record to fill in the rest.

## Three versions do not call for three times as many translators
A retirement slips, the next change arrives, and now there are three forms. Writing a translator for every pair grows quickly: $N$ versions have $N(N-1)/2$ pairs. The way out is to translate only between neighbours, with $N-1$ translators, and compose them. For that to work, the composition of two good lenses has to be good.

::: teorema Well-behaved lenses compose
If $(\text{view}_1, \text{put}_1)$ links $C$ to $B$, $(\text{view}_2, \text{put}_2)$ links $B$ to $A$, and both obey the two laws, then so does the pair
$$ \text{view}(c) = \text{view}_2(\text{view}_1(c)), \qquad \text{put}(a, c) = \text{put}_1(\text{put}_2(a, \text{view}_1(c)),\, c) $$
:::

::: demonstracao
*Read and return.* Let $b = \text{view}_1(c)$. Then $\text{put}(\text{view}(c), c) = \text{put}_1(\text{put}_2(\text{view}_2(b), b), c)$. By the first law of the second lens, the inside is $b$. What remains is $\text{put}_1(\text{view}_1(c), c)$, which is $c$ by the first law of the first lens.

*Write and read.* Let $b' = \text{put}_2(a, \text{view}_1(c))$. Then $\text{view}(\text{put}(a, c)) = \text{view}_2(\text{view}_1(\text{put}_1(b', c)))$. By the second law of the first lens this is $\text{view}_2(b')$, which is $a$ by the second law of the second lens.
:::

The proof is short and the consequence is large: whoever writes version 4 needs to understand only version 3. This is the same modularity Ajmani pursues, on condition that each version is linked only to the one before [@ajmani2004, p. 21]. It has a price, which he also shows: if a step in the middle cannot represent an operation, everything passing through it is blocked, even if the two ends would have understood each other [@ajmani2004, p. 57]. One poor intermediate version impoverishes the whole chain.

## What cannot be translated should be refused
Sometimes no translation satisfies both requirements. The classic example is a promise about history. If the old form is a set that only grows, and somebody relies on that, a new form with `remove` makes the old one lie: an item that was there disappears. There is no good translation, because the flaw is in the promise.

Ajmani's way out is to **disallow** calls: on the simulated form, the operations that would lead to a contradiction fail explicitly. He sets a limit: the current form, the real one, may never have calls refused on account of the coexistence [@ajmani2004, p. 37]. He also points out the price: refusing makes the service worse, and sometimes it is better to weaken the relation demanded between the two forms [@ajmani2004, p. 49].

There is also refusal by choice. In the thesis's larger example, a file server replaces Unix permissions with access control lists. Every old permission fits into a list; many lists do not fit into permissions. You can store separately whatever did not fit, with a good deal of work. Or you can refuse, for as long as the coexistence lasts, the lists the old form cannot express [@ajmani2004, p. 52-55]. The second option restricts the new form for a few weeks and cuts away most of the complexity.

Litt and colleagues hit the same wall with a real task-tracking program. One version has a single assignee per task; the other has several. Somebody on the old version removes the assignee. What should happen to the rest? They describe three goals that do not fit together: both versions see the same reality, nobody alters what they cannot see, and the action has the effect the person expected [@litt2020]. Removing everyone violates the second. Removing only the first makes another name appear in its place, and violates the third. **Faithfulness has a limit, and choosing which goal to give up is a product decision**, not one for whoever writes the translator.

Translated into daily work: if `book` cannot represent the waiting list, it should answer "I cannot handle this case, use `book_on`", and not invent a confirmed booking. A clear error becomes a conversation. A false translation becomes a customer at the door with no seat.

# quebre
## No calls is not the same as nobody
The team in the example searched its own project and found no one. Swapping the search for a counter is a great improvement, and leaves a quieter mistake: treating "I did not see it" as "it does not exist".

Medical statistics has a rule for this. If a bad effect did not appear in $n$ patients, the upper 95% limit for its chance is about $3/n$, not zero [@eypasch1995]. The version for calls uses time in place of patients. If a client calls at independent moments, at a rate of $\lambda$ per day, the chance of its not appearing in $T$ days is $e^{-\lambda T}$. That falls below 5% only when

$$ T \ge \frac{-\ln 0.05}{\lambda} \approx \frac{3}{\lambda} $$

In other words, the window has to be three times the average gap between calls from whoever calls least.

```python rodar
from math import exp, log

rates = {"every day": 1, "every week": 1 / 7, "every month": 1 / 30, "every year": 1 / 365}
print("caller       unseen in 30 days  in 90 days  window for 95%")
for name, per_day in rates.items():
    missed = [exp(-per_day * days) for days in (30, 90)]
    window = -log(0.05) / per_day
    print(f"{name:12} {missed[0]:14.1%} {missed[1]:13.1%} {window:10.0f} days")
```

Thirty days without calls, the period many teams adopt, let through more than one in three monthly clients and nearly all the yearly ones. Year-end closing, the tax return, re-enrolment: those calls are rare, and they are the ones that hurt most when they fail.

::: limite What this model does not say
Closing-period calls are not independent. They have a fixed date. For them the model is pessimistic about time and blind to the calendar: a twelve-month window that includes the closing finds the client for certain, and an eleven-month one that leaves it out never does. The way out is to ask **which dates** the window must contain, and not only how many days. The model serves to knock down short periods, not to justify an exact one.
:::

## The rehearsed switch-off, and what it really finds
Wright reports that at Google a team about to turn something off announces planned outages, each longer than the last, in the months beforehand. They reveal dependencies nobody knew about [@wright2020dep]. The idea looks as if it shortens the wait. Do the sum with four outages, of 1, 4, 24 and 72 hours:

```python rodar
from math import exp

rates = {"every day": 1, "every week": 1 / 7, "every month": 1 / 30, "every year": 1 / 365}
outages_h = [1, 4, 24, 72]
print("caller       " + "".join(f"{h:>6} h" for h in outages_h) + "     all")
for name, per_day in rates.items():
    found = [1 - exp(-per_day * h / 24) for h in outages_h]
    everything = 1 - exp(-per_day * sum(outages_h) / 24)
    print(f"{name:12} " + "".join(f"{p:8.0%}" for p in found) + f"{everything:8.0%}")
```

Together the four add up to a little over four days, and they find the monthly client 13% of the time. That is the same chance as four days with the counter running, because the sum depends only on the time observed. **The outage sees no further than the log.** This conclusion is the lesson's, drawn from the model.

Its value lies elsewhere. The counter says that *somebody* called, often with nothing more than a network address. The outage makes that somebody come looking for you. And it tests something no counter measures: whether the client fails cleanly or drags others down with it. Use the counter to learn whether there is anyone, and the outage to learn who it is and what happens.

## The in-between period has defects of its own
During coexistence the system runs in a configuration that did not exist before and will not exist afterwards. It is the least tested. Yongle Zhang and colleagues studied 123 real upgrade failures in eight widely used distributed systems. The checker they built from this found more than 800 data-format incompatibilities between versions [@zhang2021]. We read only the abstract of that work, and it supports a modest piece of advice: the automated tests need to run the combination "old client with new provider" as well, and not only the two ends.

Four other defects are common in the code:

- **The shell grows a rule of its own.** Somebody corrects a rounding only in the old function, "for now". There are two rules now, and the retirement will change results.
- **The effect happens twice.** Both forms send the confirmation message, or the sales counter adds up in both. The old form should *call* the new one, and the effect should live in one place only.
- **The name leaves one place and carries on in another.** Gangqiang He and Guanping Xiao followed 830 deprecated forms from 33 Python libraries. In 25.2% of the cases where some ending was observed, the definition and the call ceased to be valid in different versions, nearly always because an alias kept alive a call whose definition had already gone [@he2026, p. 1 and 15]. Anyone who checks the contraction by looking for the definition in the code draws the wrong conclusion. Check by *calling*.
- **The double write is not a transaction.** In the challenge, the two columns sit in the same database and change together. Across two systems, one write may fail and the other not. That is the subject of [aula:duplaescrita].

## Migrations that finish, and what they cost
Celal Ziftci and colleagues describe a change of identifiers from 32 to 64 bits at Google. Done by hand, a single instance took around two years [@ziftci2025, p. 3]. With a tool that finds the places, asks a language model for the change and validates it with tests, three people carried out 39 migrations in twelve months: 595 changes, of which 74.45% were generated by the model [@ziftci2025, p. 1].

The paper's most quoted figure is "50% less time". Read the small print, which the authors do not hide. It is an *estimate* by the three people, with no measurement of the time spent; they also helped to build the tool; there was no comparison group; and only one kind of migration was studied [@ziftci2025, p. 7 and 9]. What the study shows firmly is that mechanical changes can be generated and reviewed in volume. How much that saves is still unmeasured.

## What the studies in this lesson cannot reach
Nearly all the evidence comes from open libraries, many in Java, where a tool compares signatures. That leaves three gaps.

1. **Behaviour.** A function that starts returning its list in another order keeps the same signature. The studies that compare signatures do not see it. The npm one, which runs tests, sees a part. "Predict" showed the size of what is missing.
2. **Real use.** Xavier and colleagues counted as affected every client that *imports* the changed type, and call this the worst case [@xavier2017, p. 140]. The figure may be lower. It cannot be read as "2.54% of programs stopped".
3. **Inside companies.** Two teams in the same firm can ring each other. Anonymous clients of a library cannot. The lesson applies to internal systems what was learnt from public ecosystems, and that step is an argument, not a result.

## When the two forms do not fit in the same program
In a library, coexistence has an adversary that does not arise in a service. A program uses parts P and Q. P asks for version 1 of the library, Q asks for 2, and the language will load only one. If version 2 has already contracted, the program has no way out: it must wait for P to migrate, and P belongs to somebody else.

One team that answered Laerte Xavier found a way: it published the incompatible version as a *new* library, under another name. Anyone who wished could install the two side by side and migrate a little at a time [@xavier2017tese, p. 51]. That is parallel change done with package names. The cost is the usual one, with an aggravation: whoever looks for a newer version under the old name finds nothing, and does not learn that it exists.

## When the technique is a bad bargain
Working in parallel costs the writing of the shell, the upkeep of both forms for $T$ weeks and the retirement. Doing it in one go costs one bigger step, in which everything changes together. If all the uses are in a single project, fit into one review and have tests, the single step is shorter and safer, because it leaves nothing to remember.

The single step stops fitting as the project grows. In the account from Google, the larger the codebase and the more people working in it, the *smaller* the largest change that can be made in one go, because of conflicts, tests and review [@wright2020lsc]. So the question is not whether the team is careful. It is how many people may touch those files while you work.

# agora
## Exercises
::: exercicio Does it break or not?
A function returns the state of an order, which may be "open" or "delivered". For each change, say whether it breaks some possible client: (a) also accepting the order number as text; (b) also returning "lost"; (c) no longer returning "open"; (d) requiring the tax number, previously optional.
:::
::: solucao
(a) Does not break: it accepts more in the input. (b) Breaks anyone with only two paths in the code, because it returns more in the answer. (c) Does not break anyone who handles both cases; the "open" path becomes dead code. (d) Breaks anyone who was not sending the tax number.

The asymmetry is that of the table in "Line by line": widen the inputs, narrow the answers.
:::

::: exercicio Which date should you promise?
There are 40 uses, and each takes 6 weeks to go on average. By the model in "Watch it run", when will half have gone? And 90%? And the last one? What would you tell the board?
:::
::: solucao
Half go in $6 \ln 2 \approx 4.2$ weeks, and 90% in $6 \ln 10 \approx 13.8$. The last goes, on average, in $6\,(1 + 1/2 + \dots + 1/40) \approx 25.7$ weeks.

Give two dates: the end of the bulky part, at around 14 weeks, and the start of individual work on the four uses that remain. Do not promise the last one by its average, because in about 4 cases out of 10 it takes longer than that, and the uses left over tend to be the hardest. The model does not know this.
:::

::: exercicio How long should you count?
The rarest client you know of calls once a month, on any day. What window without calls gives 99% confidence that it has stopped? And if it always calls on the 5th?
:::
::: solucao
$T \ge -\ln(0.01) \times 30 \approx 138$ days. If it always calls on the 5th, a 31-day window contains a 5th, and zero calls in it already shows that the client stopped or failed that month. Two months separate those two hypotheses better than one. Knowing the calendar is worth more than waiting.
:::

::: exercicio A lens for names
The record used to have a `full name` and now has the pair (first name, surname). The old form reads the two together, with a space, and writes by splitting at the first space. Which law fails, and for whom? Repair what can be repaired.
:::
::: solucao
Both fail, in different cases.

```python rodar
def view(c):
    return f"{c[0]} {c[1]}"


def put(v, c):
    first, _, rest = v.partition(" ")
    return (first, rest)


def put_better(v, c):
    return c if v == view(c) else put(v, c)


people = [("Iara", "Lima"), ("Ana Maria", "Lima"), ("João", "de Souza")]
views = ["Iara Lima", "Ana Maria Lima", "Raoni"]
for f in (put, put_better):
    law1 = [c for c in people if f(view(c), c) != c]
    law2 = [v for v in views for c in people[:1] if view(f(v, c)) != v]
    print(f.__name__, "| read and return:", law1, "| write and read:", law2)
```

"Ana Maria Lima" comes back as ("Ana", "Maria Lima"): reading and returning untouched damaged the record. The better version compares with the current view and, if nothing changed, returns the record intact. The first law now always holds, by construction.

The second still fails for "Raoni", who has a single name: reading adds a space at the end. That is repaired in `view`, by dropping the space when there is no surname.

One defect remains that neither law reports. If the old form changes "Ana Maria Lima" to "Ana Maria Souza", the split is a guess once more. The information about where the first name ends does not exist in the old view, and no code can invent it. This is a case for refusing the write through the old form, or for asking the person. Litt and colleagues reach the same example and the same conclusion: joining names is safe, splitting them is not [@litt2020].
:::

::: exercicio Wait, or do it yourself?
There are 20 uses left, each with an average time of 8 weeks. Keeping the old form costs 2 days of work per week, and migrating somebody else's use costs 1 day. From how many remaining uses does it pay to do it yourself? How much is saved compared with waiting alone?
:::
::: solucao
By the rule in "Watch it run", it pays when fewer than $c\,m/h = 2 \times 8 / 1 = 16$ uses remain.

Waiting alone costs $c\,m\,(1 + 1/2 + \dots + 1/20) \approx 57.6$ days. Waiting until 15 remain and doing those 15 costs $16\,(1/16 + \dots + 1/20) + 15 \approx 19.5$ days. One third. With upkeep of half a day per week, the limit falls to 4 and the saving shrinks: 14.4 against 10.1 days. What decides is not the team's patience. It is the weekly cost of keeping both.
:::

::: exercicio Messages in transit (qualifying level)
In the program in "Line by line", the reader always sees the latest write. Now there is a queue: old messages go on waiting after the writer has changed. Model the queue as the set of message kinds it may still contain, with the step "wait for the queue to drain". Find the shortest plans and prove that every correct plan contains a wait.
:::
::: solucao
The state now has three parts: the writer, the reader and what is in the queue. A state is safe when the reader understands **everything** in the queue.

```python rodar
from collections import deque

writes = {"a only": {"a"}, "a and b": {"a", "b"}, "b only": {"b"}}
reads = {"reads a": {"a"}, "reads b or a": {"a", "b"}, "reads b": {"b"}}


def safe(reader, queue):
    return all(writes[kind] & reads[reader] for kind in queue)


def neighbours(writer, reader, queue):
    for new in writes:
        if new != writer:
            yield f"writes {new}", (new, reader, queue | {new})
    for new in reads:
        if new != reader:
            yield new, (writer, new, queue)
    yield "wait for the queue to drain", (writer, reader, frozenset({writer}))


def search(start):
    pending, steps, shortest = deque([(start, [])]), {start: 0}, None
    while pending:
        state, plan = pending.popleft()
        if state[:2] == ("b only", "reads b") and len(plan) <= (shortest or len(plan)):
            shortest = len(plan)
            print(len(plan), "steps:", " | ".join(plan))
        for name, new in neighbours(*state):
            short = steps.get(new, len(plan) + 1) >= len(plan) + 1
            if safe(new[1], new[2]) and short:
                steps[new] = len(plan) + 1
                pending.append((new, [*plan, name]))


start = ("a only", "reads a", frozenset({"a only"}))
search(start)
```

These are the two earlier paths, each with one wait, in different places. Whoever doubles the writing waits before changing the reading. Whoever doubles the reading waits before narrowing it.

**Proof that the wait is necessary.** At the start, the queue contains "a only" messages. The only step that takes a kind out of the queue is the wait; writing only adds. In a plan with no wait, "a only" is in the queue in every state, including the last. The last has a reader that understands only b, and "a only" has no b. The final state is not safe, a contradiction. $\blacksquare$

In practice the wait lasts as long as the queue retains messages. If it keeps them for seven days, the plan takes at least seven days, however quickly you program. If it keeps them for ever, the tolerant reader is for ever too, and the contraction does not exist.
:::

## A research plan that fits into one term
**Question.** In an open project, does banning new uses speed up the retirement of a deprecated form?

**Data.** Choose 30 deprecated functions in libraries with a public history. Count the uses in each month, separating those that arrive from those that leave. Mark the month in which the project began to fail the tests on a new use, if it did.

**Method.** Compare the rate of departure before and after the ban, and with functions that never had one. This lesson's model predicts something that can be refuted: the ban changes the *arrivals*, and the rate of *departure* per use stays the same. If departures speed up too, the ban is working by some other route, perhaps as a sign that the retirement is serious.

**Threats.** A team that bans new uses is already better organised, and the difference may come from that. Uses outside the repository do not appear. Thirty cases allow you to describe and suggest, not to generalise.

# lembrar
## Retire, or translate for ever?
::: debate Two answers to the same tail
**Retire.** Wright starts from the view that keeping two systems charges every year and holds back the new one. Without an owner and a deadline, he says, the migration does not finish: deprecation by notice alone yields slightly fewer new uses and almost no departures [@wright2020dep]. His setting is a single repository, in which the team can see every use and edit it.

**Translate.** Litt, van Hardenberg and Henry isolate the translation in a layer made of lenses that can be composed. The main program knows only the current form, and the old ones are served by the layer, indefinitely. Their setting is the opposite: programs that run on people's own machines and exchange data without a centre [@litt2020].

The two positions turn on who pays. Christopher Bogart and colleagues interviewed people from three package ecosystems, Eclipse, npm and CRAN, and showed that each one's norms *shift* the cost of a break between those who maintain and those who use [@bogart2021]. There is no zero cost. There is a decision about who bears it.
:::

A criterion that combines the three, and is the lesson's own: **retire when you can list the clients and help them; translate when you cannot**. In the second case, treat the translator as a product, with tests of both laws and people responsible for it. The worst place is the middle, where retirement is promised and everyone lives as if it were not going to happen.

## What is still open
::: aberto Detecting a break in behaviour
**Question.** Can you warn, before publishing, that a change with no alteration in the signature will break clients? Ochoa and colleagues say that benchmarks are lacking for comparing tools on this kind of incompatibility [@ochoa2022, p. 41]. Zhang and colleagues put one together, with 671 functions, and their analyser found 90% of the breaks, with 81% of its alerts correct [@zhang2022, p. 2]. The benchmark was made by the authors of the tool itself, and no automatic decision can tell, in general, whether two programs behave alike.

**How to investigate.** Run the clients' tests against the new version, as the npm study did, on a larger scale. **Threat.** You see only what clients test. A client without tests counts as "did not break". **It would change the conclusion** to show that the breaks found this way match the ones people report later.
:::

::: aberto How much automation saves
**Question.** Does a tool with a language model reduce the total work of a migration, review included? The authors of the Google study point to the lack of a direct measure of effort and of a comparison with other techniques [@ziftci2025, p. 9].

**How to investigate.** Allocate the places to migrate at random between two groups, with and without the tool, and time the reviewers as well. **Threat.** People who know the tool work faster with it. **It would change the conclusion** to find that the time left the writers and went to the reviewers.
:::

::: aberto Why so many people do not react
**Question.** Those who ignore a deprecation: did they not see it, could they not act, or did they not want to? The 79 people surveyed by Sawant and colleagues cited, in this order, the lack of a suitable alternative, the high cost and the absence of an incentive [@sawant2019, p. 3826]. These are the answers of people willing to answer.

**How to investigate.** Offer one randomly chosen group of projects the finished change, and another only the notice. If the first accepts in large numbers, the obstacle was cost. If not, it was interest. **Threat.** Dormant projects respond to nothing and have to be counted separately, as Robbes and colleagues did.
:::

## What to take away
The technique fits on one line, and the difficulty is in its last word. Expanding is code. Migrating is living alongside other people, with a tail that grows with the logarithm of the number of uses. Contracting is a statement about what you cannot see. Shut out new uses on the first day, count over a window that includes the rarest client, and treat the translation between the two forms as real code, with two laws to test.

The cost of *not* contracting, added up month by month, has a name, and it is the subject of [aula:divida].
