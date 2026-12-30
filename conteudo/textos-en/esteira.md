# ideia
## Three names for three questions
Follow an invented company, Una Ferries. It carries people and cars between two banks, and runs a system for fares, passes and occupancy. All its numbers are invented. When someone there says "we do CI/CD", it helps to swap the abbreviation for three questions.

::: definicao The three practices, as questions
Let $c_1, c_2, \dots, c_n$ be the sequence of changes on the main line.
**Continuous integration:** how long does a change stay out of the sequence? The practice asks for a day at most, with an automatic check on every entry.
**Continuous delivery:** can today's version $c_n$ go live if someone asks? The practice wants the answer to be "yes" nearly always.
**Continuous deployment:** does anyone need to ask? The practice answers "no": whatever passed the checks goes by itself.
:::

The first two measure a **state**: the age of what is outside, the readiness of what is inside. The third is a **decision rule**. That is why it depends on the others, and not the other way round.

The review by Mojtaba Shahin, Muhammad Ali Babar and Liming Zhu, covering 69 papers, separates the last two by who does the pulling. In delivery, the business decides what to release and when. In deployment, every change is pushed all the way to live [@shahin2017, p. 2]. The same authors warn that there is no consensus on the definitions [@shahin2017, p. 4].

## Where the authors disagree
**The size of continuous integration.** Martin Fowler defines it by the person: each one merges their work with their colleagues' at least once a day [@fowlerci]. A team that keeps branches for weeks with automatic tests is doing, for him, *semi-integration*: it pulls the main line into the branch and never gives back [@fowlerci].

**The border with delivery.** Fowler himself reports that some people put integration inside delivery, some treat the two as partners and some consider them synonyms [@fowlerci]. Always ask what the person includes, instead of correcting their word.

**The origin.** The term is often credited to Grady Booch. Fowler recalls that he used the expression in passing, in one sentence, and that the practice was defined by Kent Beck in the 1990s, in Extreme Programming [@fowlerci]. The staged pipeline came later. In 2006, Jez Humble, Chris Read and Dan North described a "deployment production line": an automated flow of several stages that creates, configures and releases environments at the click of a button [@humble2006].

## From code to live, for those who do not work in it
Neide runs the pier and has never programmed. She needs to know when the new fare applies. The drawing below is what Iracema, who looks after releases, shows her.

```svg alt="A path of boxes: your branch, click 1 merge, main line, the machine tests and publishes, rehearsal, click 2 release, and live" legenda="Follow the dot. The two yellow boxes are human decisions; between them the machine works alone and stops at the rehearsal."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><rect x="14" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="66.0" y="43.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">your branch</text><text x="66.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">you test</text><rect x="148" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="43.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">click 1</text><text x="200.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">merge</text><rect x="282" y="20" width="104" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="334.0" y="43.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">main line</text><text x="334.0" y="61.0" font-size="15" text-anchor="middle" fill="#e6edf3">everyone's</text><path d="M118 47H138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M146 47L136 41L136 53z" fill="#a9b7c6"/><path d="M252 47H272" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M280 47L270 41L270 53z" fill="#a9b7c6"/><path d="M334 74V112" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 120L328 110L340 110z" fill="#a9b7c6"/><rect x="224" y="122" width="162" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305.0" y="145.0" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the machine</text><text x="305.0" y="163.0" font-size="15" text-anchor="middle" fill="#e6edf3">tests, publishes</text><path d="M224 149H186" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 149L188 143L188 155z" fill="#a9b7c6"/><rect x="14" y="122" width="162" height="54" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="95.0" y="145.0" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">rehearsal</text><text x="95.0" y="163.0" font-size="15" text-anchor="middle" fill="#e6edf3">the line stops</text><path d="M66 176V214" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 222L60 212L72 212z" fill="#a9b7c6"/><rect x="14" y="224" width="104" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="66.0" y="247.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">click 2</text><text x="66.0" y="265.0" font-size="15" text-anchor="middle" fill="#e6edf3">release</text><path d="M118 251H240" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 251L238 245L238 257z" fill="#a9b7c6"/><rect x="250" y="224" width="136" height="54" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="318.0" y="247.0" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">live</text><text x="318.0" y="265.0" font-size="15" text-anchor="middle" fill="#e6edf3">travellers see</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M118 47H334V149H66V251H250"/></circle><text x="200" y="306" font-size="15" text-anchor="middle" fill="#a9b7c6">yellow: people decide; green: machine acts</text></svg>
```

**There are two human clicks.** One merges the change into the main line. The other releases a version to live. Between the two, the machine tests, publishes to the rehearsal and stops.

The **rehearsal** is a copy of the system in which nobody really travels. Much confusion goes away when each place gets a sentence that can be stated.

| Where the change is | What is already true | What is not true yet |
|---|---|---|
| on your branch | you tested your part | it works with everyone else's part |
| on the main line | it passed the tests with everything already in | somebody can use it |
| green in the rehearsal | it was published and opened in a similar environment | travellers see it; the data is real |
| live, switched off | it is installed in production | the behaviour changed |
| live, switched on | travellers use it | the result was the expected one |

This two-click path is the most common form of continuous **delivery**. Remove the second click and it becomes continuous **deployment**. Remove the daily routine of the first, and what is left is a test server.

## Neighbours that answer something else
**How many people see the version first** is [aula:canario]. **Why the rehearsal package and the live one must be the same** is [aula:umafoto]. **How infrastructure moves from one environment to the next** is [aula:promoverinfra]. **Who reconciles the environment with the repository** is [aula:gitops]. **What evidence a rule accepts in place of a meeting** is [aula:mudanca]. **In which cases the second click deserves a second person** is [aula:aprovacao]. **How branches reach the main line** is [aula:trunk].

This lesson looks after what lies between them: what each click means, what it takes along and what happens when two of them cross.

# imagine
## The ferry explains what the newspaper hides
In the newspaper of the first pass, each piece is a separate sheet. The editor can take one off the pile. On a pipeline that does not happen.

Think of Neide's ferry. Cars board in a queue and stand one behind another on the deck. When she casts off, the ferry carries across **everything that boarded**. There is no such thing as "the blue car's crossing". If the lorry in front has a loose load, it goes too.

The ferry also teaches about the way back. If the 6 pm crossing has already docked, the 5.30 one, running late, cannot pull in over it and leave the pier as it was before. Someone on the quay holds the late one. The pipeline's lock plays that part.

## Where it misleads
**A boarded car can get off.** A merged change only leaves through another change, which undoes it. History grows; it does not shrink.

**The empty ferry returns the same.** The system does not. A new version may have written data that the old version cannot understand. Going back is no longer the same trip in reverse, and the "Line by line" section proves when it is possible.

# preveja
## What the rehearsal's green light is worth
The green light invites a wrong sentence: "it works". The sum shows what it lets you say.

Suppose 10% of changes reach the rehearsal with a defect. The rehearsal catches 80% of defects and never blames a good change. Out of every 1,000 changes, 100 have a defect, 80 stop and 20 pass. The good ones are 900. Among the 920 green ones, 20 have a defect: **2.2%**. The green light cut the risk from 10% to 2.2%. It cut it; it did not remove it.

Now split the defects into two kinds. Half show up in the rehearsal, as before. The other half depend on what the rehearsal **does not have**: the volume of a bank holiday, the real fare at each pier, the permissions of the production user. For those, the chance of catching them is zero. Of the 100 defects, 40 stop and 60 pass. The risk after the green light rises to 60 in 960, or **6.3%**.

::: limite What the second sum teaches
The value of green depends on how closely the rehearsal resembles live, not on how many tests run there. More tests of the same kind take the first half to zero and leave the second untouched. The percentages are invented; measure your own.
:::

## How many suspects fit in a batch
Each change has a 3% chance of causing a problem when live, independently of the others. With $k$ changes in the same release, the chance of at least one problem is $1 - 0.97^k$.

| Changes in the release | Chance of a problem | Suspects to examine |
|---|---|---|
| 1 | 3% | 1 |
| 3 | 9% | 3 |
| 8 | 22% | 8 |
| 20 | 46% | 20 |

The two right-hand columns multiply in the small hours: with a large batch, things go wrong more often, and each time it takes longer to find the cause. Independence is a simplification. Changes on the same subject fail together, which alters the numbers and not the direction.

The DORA programme explains why batches grow all the same: handing a change over has a high **fixed cost**, and people gather many to pay it only once [@dorabatch]. The pipeline exists to lower that cost. If it has a step that lasts an afternoon, expect afternoon-sized batches.

# rodar
## See who boards together
Davi wrote the half fare. He wants to release "the top version". The command shows the whole load before the click.

```shell rodar
git init -q -b main ferries && cd ferries
change() { echo "$2" >> "$1"; git add .; git commit -q -m "$3"; }
change fare.txt "full 12" "first fare"
git tag live
change fare.txt "half 6" "Davi: half fare"
change weight.txt "limit 0" "Luzia: vehicle weight, unfinished"
change manual.txt "queue B" "Neide: manual wording"
echo "Davi wants to release the top version. Going along:"
git log --reverse --format='  %s' live..main
```

Two changes by other people go along, and one is unfinished. The range `live..main` means "what can be reached from the main line and cannot be reached from what is live". It is the **load** of the next release.

```svg alt="Four versions in a line: v1 live, v2 half fare, v3 unfinished weight and v4 manual. A bracket below shows that releasing v4 carries v2, v3 and v4" legenda="Whoever releases v4 with the half fare in mind also takes the unfinished weight. The load is everything between the live version and the chosen one."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50 96H350" stroke="#a9b7c6" stroke-width="3"/><circle cx="50" cy="96" r="22" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="50" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v1</text><text x="50" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">fare</text><circle cx="150" cy="96" r="22" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="150" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v2</text><text x="150" y="142" font-size="15" text-anchor="middle" fill="#34d399">half fare</text><circle cx="250" cy="96" r="22" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="250" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v3</text><text x="250" y="142" font-size="15" text-anchor="middle" fill="#fb8b8b">weight</text><circle cx="350" cy="96" r="22" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="350" y="101" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">v4</text><text x="350" y="142" font-size="15" text-anchor="middle" fill="#6aaeff">manual</text><text x="250" y="162" font-size="15" text-anchor="middle" fill="#fb8b8b">unfinished</text><path d="M50 40V62" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M50 70L44 60L56 60z" fill="#a9b7c6"/><text x="50" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">live today</text><path d="M350 40V62" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M350 70L344 60L356 60z" fill="#a9b7c6"/><text x="340" y="32" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">release here</text><path d="M122 184V194H378V184" fill="none" stroke="#facc15" stroke-width="3"/><text x="250" y="218" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">all of this boards together</text></svg>
```

From this comes the rule Una Ferries began to follow. Whoever merges states three things: *does this need a release?*, *who owns it?*, *what does it depend on?* Whoever releases reads the load and finds each person. The list does not rely on memory: it is the command above.

So that Luzia's unfinished change frightens nobody, it goes in **switched off**. That way it can travel on the deck without appearing to people buying a ticket. [aula:trunk] covers what those switches cost.

## The lock that prevents going back in time
Two releases can cross. The lock compares the requested version with the live one: it accepts only a version that **contains** the live one.

```shell rodar
git init -q -b main ferries && cd ferries
for n in 1 2 3; do
  echo "$n" > v.txt; git add .
  git commit -q -m "version $n"; git tag "v$n"
done
git tag live v1
release() {
  if git merge-base --is-ancestor live "$1"; then
    git tag -f live "$1" > /dev/null; echo "$1: live"
  else
    echo "$1: refused, it is older than the live one"
  fi
}
release v3
release v2
```

The `--is-ancestor` option answers with the exit code: zero if the first commit is an ancestor of the second, one if it is not, and another value if there was an error [@gitmb]. Watch the third case. A script that treats every non-zero value as "no" is safe here, because refusing is the prudent side. If the question were turned round, the error would become a "yes".

## Publishing the definition does not load the data
The following week, the occupancy screen went live. Neide opened it and read zero vehicles on every crossing. The table existed. Nobody had filled it.

```sql rodar
create table pass (crossing text, vehicles int);
insert into pass values ('07h', 12), ('07h', 9), ('08h', 15);
create table occupancy (crossing text, total int);
select 'after publishing' as moment, count(*) as lines from occupancy;
insert into occupancy
  select crossing, sum(vehicles) from pass group by crossing;
select 'after the job ran' as moment, count(*) as lines
from occupancy;
select * from occupancy order by crossing;
```

There are two clocks. The pipeline publishes the **definition**: table, query, job schedule. The data changes when the **job runs**, and that may be in the small hours. Between one and the other, the screen shows an emptiness that looks like an answer.

Three precautions fit any system with derived data. The screen says "no load since" instead of zero. The release plan includes running the job once. And the sentence "finished" is said only after somebody has counted rows.

**A new source goes round three times.** First it enters the rehearsal, with pretend data. Then it enters production, and real data begins to arrive. Only then can the calculation that uses it be released, because before that there would be nothing to calculate. Whoever promises "one release" for a new source promises the wrong date twice.

# linhas
## What the lock guarantees, with a proof
::: teorema No change leaves live without someone asking
If every accepted release puts live a version that contains the current one, then every change that has ever been live is still contained in all later versions.
:::
::: demonstracao
Write $a \preceq b$ when $a$ is an ancestor of $b$ or is $b$ itself. This relation is transitive: a path from $a$ to $b$ followed by a path from $b$ to $c$ is a path from $a$ to $c$.
Let $v_0, v_1, \dots, v_m$ be the versions put live, in that order. The lock guarantees $v_{i} \preceq v_{i+1}$ for every $i$. If the change $x$ is in $v_i$, then $x \preceq v_i$. By transitivity, $x \preceq v_j$ for every $j \ge i$.
:::

The theorem speaks of **containing**, not of **being in force**. A change undone by another stays in the history, and its effect is no longer there. That is how you go back without breaking the lock: by merging the opposite.

The proof also shows what cannot be swapped. Comparing by **time of arrival** looks the same and is not. GitLab's documentation describes its protection against outdated deployments and warns that age is measured by the start of the job, not by the commit. A newer version may be blocked in some cases [@glsafety]. Time orders runs. What orders versions is ancestry.

## The lock and the queue, in the pipeline file
This extract uses GitHub Actions syntax. It is here to be read and was not executed.

```yaml
on:
  push:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: ./test.sh
  rehearsal:
    needs: test
    runs-on: ubuntu-latest
    environment: rehearsal
    steps:
      - uses: actions/checkout@v4
      - run: ./publish.sh rehearsal
  production:
    needs: rehearsal
    runs-on: ubuntu-latest
    environment: production
    concurrency:
      group: production
      cancel-in-progress: false
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - run: ./lock.sh "$GITHUB_SHA"
      - run: ./publish.sh production
```

`environment: production` is where the second click lives. The environment can require a review: up to six people or teams on the list, and approval from one is enough. There is an option to stop whoever started the release from approving it. By default, repository administrators can bypass the rules, and that can be switched off too [@ghenv].

`concurrency` lets one release through at a time. The default behaviour deserves attention: when one is running and another is waiting, a third that arrives **cancels the one that was waiting** and takes its place [@ghconc]. The documentation also says that ordering is not guaranteed [@ghconc]. So this group prevents two releases at the same time and does not replace the ancestry lock. They are two protections, for two accidents.

`fetch-depth: 0` brings the whole history. Without it, the lock has no way to look for ancestors.

Decisions like these fit better in a script that runs on your own machine than in the configuration file. The reason is in [aula:semlogicayaml].

## The price of the lock: the race against the next merge
The lock has an effect nobody asked for. If the team releases only the newest version, and someone has to check it first, each new merge throws away the check in progress.

::: teorema How long until a release succeeds
Merges arrive at random, $\lambda$ an hour, independently (a Poisson process). Checking a version takes $A$ hours. Each merge forces the check to start again. The mean time until one full check is completed is
$$ E[T] = \frac{e^{\lambda A} - 1}{\lambda} $$
:::
::: demonstracao
Start a check. The time $X$ until the next merge is exponential with rate $\lambda$. If $X \ge A$, the check ends at $A$. If $X < A$, a time $X$ was spent and everything starts again unchanged, because the process has no memory. So
$$ E[T] = A\,e^{-\lambda A} + \int_0^A \left(x + E[T]\right)\lambda e^{-\lambda x}\,dx $$
The part with $x$ is $\dfrac{1 - e^{-\lambda A}}{\lambda} - A e^{-\lambda A}$. The part with $E[T]$ is $E[T]\,(1 - e^{-\lambda A})$. Add them up: the term $A e^{-\lambda A}$ cancels, leaving $E[T]\,e^{-\lambda A} = \dfrac{1 - e^{-\lambda A}}{\lambda}$. Multiply by $e^{\lambda A}$.
:::

```python rodar
import math
import random


def simulate(per_hour, minutes, times, seed):
    luck = random.Random(seed)
    needed, total = minutes / 60, 0.0
    for _ in range(times):
        while True:
            gap = luck.expovariate(per_hour)
            if gap >= needed:
                total += needed
                break
            total += gap
    return 60 * total / times


def formula(per_hour, minutes):
    a = per_hour * minutes / 60
    return 60 * (math.exp(a) - 1) / per_hour


for per_hour, minutes in [(1, 20), (3, 20), (3, 60)]:
    measured = simulate(per_hour, minutes, 20_000, 7)
    expected = formula(per_hour, minutes)
    print(
        f"{per_hour} an hour, checking takes {minutes} min:",
        f"formula {expected:.0f}, simulated {measured:.0f}",
    )
```

```svg alt="Three curves of the wait until release against checking time. With 3 merges an hour, a 60-minute check leads to a wait of more than 380 minutes" legenda="Each curve is a pace of merging. On the left the three almost touch. On the right, a slow check loses the race against the next merge."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><path d="M52 26V226H314" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 178H314" stroke="#26323f" stroke-width="1"/><text x="46" y="183.5" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M52 131H314" stroke="#26323f" stroke-width="1"/><text x="46" y="136.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 84H314" stroke="#26323f" stroke-width="1"/><text x="46" y="88.5" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><path d="M52 36H314" stroke="#26323f" stroke-width="1"/><text x="46" y="41.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><text x="139.33333333333331" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="226.66666666666666" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="314.0" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><polyline points="52.0,226.0 65.1,224.5 78.2,222.7 91.3,220.6 104.4,218.2 117.5,215.4 130.6,212.1 143.7,208.4 156.8,204.0 169.9,198.9 183.0,192.9 196.1,186.0 209.2,178.0 222.3,168.7 235.4,157.9 248.5,145.4 261.6,130.8 274.7,113.8 287.8,94.1 300.9,71.3 314.0,44.7" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="320" y="50" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">3 an hour</text><polyline points="52.0,226.0 65.1,224.5 78.2,222.8 91.3,221.0 104.4,219.0 117.5,216.8 130.6,214.3 143.7,211.6 156.8,208.5 169.9,205.2 183.0,201.5 196.1,197.4 209.2,192.9 222.3,188.0 235.4,182.5 248.5,176.4 261.6,169.7 274.7,162.2 287.8,154.0 300.9,145.0 314.0,135.0" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="320" y="140" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2 an hour</text><polyline points="52.0,226.0 65.1,224.5 78.2,223.0 91.3,221.4 104.4,219.7 117.5,217.9 130.6,216.0 143.7,214.1 156.8,212.0 169.9,209.8 183.0,207.5 196.1,205.1 209.2,202.6 222.3,199.9 235.4,197.1 248.5,194.2 261.6,191.1 274.7,187.8 287.8,184.4 300.9,180.8 314.0,177.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 5"/><text x="320" y="183" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">1 an hour</text><text x="190" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">minutes to check the version</text><text x="60" y="18" font-size="15" text-anchor="start" fill="#e6edf3">minutes until release</text></svg>
```

With one merge an hour, the lock costs almost nothing: 20 minutes become 24. With three an hour and a one-hour check, the mean wait goes past **six hours**. Nobody did anything wrong, and the team concludes that "the pipeline won't let us release".

The formula shows the ways out, and none of them is switching off the lock.

**Reduce $A$.** The exponent is the product. Half the check, in the worst case, takes the wait from 382 to 70 minutes.

**Reduce $\lambda$ by removing what does not need a release.** If 40% of merges touch only documents and stop counting, the pace falls from 3 to 1.8. With a 30-minute check, the wait falls from 70 to 49.

**Freeze the candidate, not the line.** Choose a version, check that one and release that one, while others keep coming in. The lock accepts it, because the candidate contains the live version. The time goes back to $A$. What you lose: the candidate goes out without the last hour's changes, and they wait for the next one.

**Separate what can go by itself.** A system with six merges an hour and a half-hour check waits 191 minutes on average. Split into three parts with their own pipelines, each gets two an hour and waits 51. The gain is real if the parts can truly go live without coordinating with the others. Shahin and colleagues interviewed 21 practitioners and surveyed another 91: a system in one block and continuous delivery do not exclude each other, and the block makes team autonomy, fast feedback and automation harder. The alternative that came up was units that are small and independent when it is time to deploy [@shahin2018, p. 2].

Here lies the meaning of a useful sentence: **your test lasts days; your turn in the queue lasts minutes**. Luzia's change spent three days under observation in the rehearsal while six others went through. Because the sequence only grows, today's rehearsal still contains her change. Nobody had to stop.

## What batch size the fixed cost asks for
The first pass said that a small batch is better. The sum says **how much** smaller, and what has to change first.

Each release costs $F$ minutes of people's time, whatever its size: announcing, reading the load, watching, checking. Changes arrive at $\lambda$ an hour. A change that is ready and idle costs $c$ minutes per hour of waiting, in memory that fades and benefit that does not arrive. If you release every $T$ hours, a change waits $T/2$ on average.
$$ C(T) = \frac{F}{T} + \frac{c\,\lambda\,T}{2} \qquad\Longrightarrow\qquad T^{*} = \sqrt{\frac{2F}{c\,\lambda}} $$

The minimum comes from setting the derivative to zero: $-F/T^2 + c\lambda/2 = 0$. With $F = 60$, $c = 2$ and $\lambda = 1$, invented values, $T^{*}$ is 7.7 hours: one release a day. To release every two hours without a loss, $F$ has to fall from 60 to 4 minutes.

Two readings. **Ordering more frequent releases without lowering $F$ raises the total cost.** It is the arithmetic version of what DORA says about fixed cost and batches. And the interval grows with the **square root** of $F$: cutting the cost twelve times shortens the ideal interval 3.5 times. The model leaves out the risk of the large batch, which pushes $T^{*}$ down even further.

## Getting documents out of the way, with care
Filtering by folder has a trap. On GitHub, when a whole workflow is skipped by a path filter, the check it was required to report stays **pending** and blocks the merge. When only one job is skipped by a condition, it counts as a success [@ghchecks]. The same wish, "do not run this for documents", blocks in one design and lets through in the other.

Separate by **folder**, not by extension. A `.md` file may be a manual, and it may be the text shown on the purchase screen. If the `manual/` folder does not go into the published package, the rule is safe, and a test can check that on every merge.

## Fix forward or go back
"If it goes wrong, we go back" is a promise about data, not about code.

::: definicao Safe return
Going back from version $n+1$ to version $n$ is safe when the code of $n$ can read everything that $n+1$ wrote.
:::

Martin Kleppmann names the two directions. New code that reads old data has *backward compatibility*. Old code that reads new data has *forward compatibility*, the harder of the two [@kleppmann2017, p. 112]. Going back needs the second. So does a gradual rollout, because for some minutes both versions write to and read from the same database [@kleppmann2017, p. 129].

The safe path splits the change into steps. The technique is called *parallel change*, or expand and contract: first accept both forms, then migrate whoever uses them, and finally remove the old one [@sato2014]. The program applies this to swapping the field `weight` for `weight_kg`. Each step says what it writes and what it reads.

```python rodar
steps = [
    ("1 today", {"weight"}, {"weight"}),
    ("2 write both", {"weight", "weight_kg"}, {"weight"}),
    ("3 read the new", {"weight", "weight_kg"}, {"weight_kg"}),
    ("4 stop writing the old", {"weight_kg"}, {"weight_kg"}),
]
for before, now in zip(steps, steps[1:]):
    missing = before[2] - now[1]
    answer = f"no, {missing.pop()} missing" if missing else "yes"
    print(f"{now[0]} -> go back one step? {answer}")
before, now = steps[0], steps[3]
direct = "no" if before[2] - now[1] else "yes"
print("straight from 1 to 4 -> go back?", direct)
```

Four small releases, each with a way back. One large release, with none. The program assumes that old records were filled with the new field before step 3; if they were not, step 3 fails going forward.

Research records the same disagreement heard in the corridors. The survey by Leonardo Leite, Carla Rocha, Fabio Kon, Dejan Milojicic and Paulo Meirelles notes that rolling back is usually treated as a DevOps practice, that it becomes tricky with complex integrations or database evolution, and that some practitioners prefer toggles or fixing the cause [@leite2019, p. 22, 31].

In the author's practice, most problems are fixed **forward**, with a small change that goes through the whole pipeline. That is prudent only if the pipeline is fast. If a fix takes three hours to go live, the way back has to be rehearsed.

## Two questions, one answer each
Whoever is about to press the button does not want twenty lights. They want to know: *may I merge? may I release?* And the reason. The function below answers the second.

```python rodar
def can_release(reading):
    if reading is None:
        return "don't know: the reading failed, try again"
    if not reading["contains_live"]:
        return "no: a newer version is already live"
    if reading["rehearsal"] != "green":
        return f"wait: rehearsal {reading['rehearsal']}"
    open_ones = [owner for owner, state in reading["load"].items() if state == "unfinished and on"]
    if open_ones:
        return "ask " + " and ".join(open_ones)
    return "yes, taking along: " + ", ".join(reading["load"])


base = {"contains_live": True, "rehearsal": "green"}
cases = [
    base | {"load": {"Davi": "ready", "Neide": "ready"}},
    base | {"load": {"Davi": "ready", "Luzia": "unfinished and on"}},
    base | {"rehearsal": "running", "load": {}},
    None,
]
for case in cases:
    print(can_release(case))
```

The last line matters most. When the reading fails, the answer is "don't know", and never "yes". A dashboard that shows the last known green after losing its connection lies at the worst moment. The whole screen can have a second defect: going stale. That is why every answer carries the time of the reading.

# quebre
## Case: the night the lock worked
Thursday, at Una Ferries. The case is fictional.

**10 am.** Davi merges the half fare. The rehearsal turns green in twenty minutes. He agrees with Iracema to release at 9 pm, after the last ferry.

**4.40 pm.** Neide asks for a corrected sentence in the pier manual. Luzia makes the change and merges. She tells nobody: it is a piece of text.

**9.05 pm.** Davi presses release. The lock refuses his version and shows that only the newest one may go. The newest carries Luzia's name. She does not pick up. Davi does not know whether the version brings anything else, and decides not to risk it.

**Friday, 6 am.** The posters announce the half fare. The till charges full.

Each person took their own step correctly. So did the lock: this is what it is for. What was missing lay **between** the steps.

| Way out | What it gains | What it costs |
|---|---|---|
| Agree rules: state whether it needs a release, name the owner, look at the queue first | starts tomorrow, no code | relies on discipline; a corridor agreement does not show on the screen |
| Make the lock ignore changes that touch only the `manual/` folder | ends this case for good | one more rule to test; the wrong filter lets through what matters |
| Forbid merging while a release is pending | no crossing | stops everyone's work because of one person |
| Release one by one, in order | each change has its moment | live falls further and further behind; the approval queue grows |

The team chose the first the next day and the second the following week, with a test. It turned down the third because that swapped a rare delay for a daily one. It turned down the fourth because it erases the information the rehearsal gives: green belongs to the **sum**, not to each part. Someone suggested moving the manual to another repository. That was turned down too: away from the code, the text ages alone.

**What was lost:** a morning of wrong fares, refunded at the desk to those who asked. **What was learnt:** releasing is a job with an owner, not a button left for whoever is last.

## The "if it goes wrong" board
Write this board before the first release and keep it beside the button. Each line says who is stopped, because that is what decides the hurry.

| What happened | Who is stopped | What to do |
|---|---|---|
| red test on your branch | you | fix it calmly; nobody depends on it yet |
| red main line | the whole team | undo the last change first and investigate afterwards |
| rehearsal red because the environment failed | whoever wants to release | run it again **once** and record it; the second time, it is a defect until proved otherwise |
| the lock refused your version | you | look at the newest one's load, talk to the owners, release the newest |
| released, and the screen is empty | whoever uses that screen | has the job run yet? count rows before touching the code |
| released, and travellers get an error | customers | switch it off, if there is a switch; if not, a small fix forward, or a rehearsed return |
| released someone else's unfinished work | the owner and the users | tell the owner at once; switching off comes before discussing |

The second line follows an old recommendation. Fowler reports that the best way to fix the main line is usually to revert the latest change, so that the team can carry on while the cause is studied elsewhere [@fowlerci].

## Ready-made messages
A corridor agreement does not show on the screen. Five short messages, always in the same channel, settle most crossings.

- **I am going to merge.** "Merging the half fare. It needs releasing today at 9 pm. Owner: Davi. Depends on nothing."
- **The queue is free.** "The main line is green and no release is booked before 9 pm."
- **I have started releasing.** "Releasing version 8f2. Going along: vehicle weight, switched off (Luzia); manual (Neide)."
- **Finished.** "Live at 9.12 pm. I checked: one half fare bought and 214 rows in occupancy."
- **May I go first?** "I have a fix that brings till 2 back. May I go before the half fare? It takes 15 minutes."

There is evidence for standard messages, from another craft, and it has two sides. In nine hospitals, a handoff programme with a script, training and observation was followed by a 23% fall in medical errors, over 10,740 admissions, without lengthening the conversation [@starmer2014]. In Ontario, 101 hospitals adopted a surgical checklist through a general policy, and mortality did not change significantly [@urbach2014]. Both studies compare before and after. This reading belongs to the lesson, not to the studies: a script with training and people observing is not the same intervention as a compulsory form. The five messages help for as long as somebody reads them.

## What the research supports, and what it does not
**Fast delivery did not turn up by itself.** João Helis Bernardo, Daniel Alencar da Costa, Uirá Kulesza and Christoph Treude compared 87 GitHub projects before and after they adopted a continuous integration service, with 162,653 pull requests. In 72 of them there was a statistical difference in the time to delivery. Of those, 37, or 51.3%, became faster: close to a coin toss, and with a small median effect [@bernardo2023, p. 13]. Part of the explanation is success: the median number of requests per release rose from 15.3 to 42.6 [@bernardo2023, p. 13]. The gain the authors highlight is another one, deciding better about each change [@bernardo2023, p. 1]. These are open projects and a testing service, not teams that merge every day. The study is a warning against buying the tool and expecting the effect of the practice.

**Stopping at the second click is a common choice.** Finnish researchers interviewed 15 companies. None had a fully automatic pipeline to live, they could do more than they did, and in many cases they had chosen not to go all the way [@leppanen2015]. The reasons included restrictions of the sector, customers' wishes and the team's confidence.

**More frequency did not harm quality, in one place.** In a study by Facebook itself, with seven years of data, the Android version went from one release every eight weeks to one a week, with no direct effect on productivity or quality. The authors put this down to the automation the pace forced [@rossi2016]. It is a huge company studying itself.

**Outside approval and safety.** DORA reports that heavyweight external approval harms delivery performance and that it found no evidence of fewer failures [@doraappr]. These are surveys and associations. The right sentence is "we did not find the benefit", not "it is proved not to exist".

**A Brazilian portrait.** Emanuel Galhardo de Oliveira studied a large financial institution and measured, on average, 16.2 deployments a month, 9 days for a change to go live and 30.6% failures [@oliveira2025, p. 88]. The pipeline existed. One of the people interviewed said that an uncomplicated deployment still waited weeks for approval [@oliveira2025, p. 87]. The bottleneck had moved: it left the machine and went to the decision.

## Friday, 5 pm: the director wants it live now
Tomé, the commercial director, comes to Iracema's desk. "The radio is going to announce the half fare at 6. Release it."

The load has three changes. Davi's is ready. So is the manual. The weight one, Luzia's, is **on** by mistake: she noticed at 4.50 pm and has not told anyone yet. The boarding screen may refuse heavy cars for no reason.

**The interests, stated generously.** Tomé promised this to the board, and there were already wrong charges that morning; his deadline is real. Davi wants his work to stop being "the one that never went out". Luzia fears becoming the culprit for a delay whose owner sits in another room. She is also the one on call this weekend, for the third time running, because she is the one who knows how to fix things. Iracema wants to say yes to a director without handing the bill to the team.

**The bad news came late, and there is an explanation.** Sidney Rosen and Abraham Tesser showed in 1970 that people pass on bad news less than good news, even with no earlier relationship with the receiver and no expected reward or punishment [@rosen1970]. Luzia's silence does not prove carelessness. Amy Edmondson studied 16 surgical teams learning a new technique. Ease of speaking up, and leaders who lowered the weight of hierarchy, were associated with adopting the technique successfully [@edmondson2003]. These are surgical teams and an association; it is not a recipe. But it says where to look: at the first reaction of the person who hears.

Luzia speaks at 5.10 pm. Iracema answers: "Thank you for saying so now. We have fifty minutes."

| Possible answer | What it preserves | What is lost |
|---|---|---|
| Switch the weight off with a small change, go through the pipeline and release at 5.50 pm | both promises | if something fails, it fails with the radio on air and the team going home |
| Do not release; the desk gives the half fare by hand, with a numbered voucher, until Monday | the weekend and the system | work at the desk, mistakes with change, and Tomé explains it to the radio |
| Release as it is and hope | the promised hour | cars refused on Saturday, and the person who answers is Luzia |

The first two are defensible. The choice depends on three facts Iracema needs: how long the pipeline takes (22 minutes, here), whether there is a rehearsed way back (there is, the switch) and who answers after 6 pm. She chooses the first, with a condition said aloud: "If it is not green by 5.45, the desk it is. Tomé, will you tell the radio in that case?" He agrees, because now he knows what he is buying.

The third loses on any reckoning. Even so, it is often chosen in silence, when nobody tells the person deciding about the risk.

**The on-call rota is part of the conversation too.** Whoever sets the hour of the release shares its cost. Una Ferries began to write, next to each Friday release, who is on call; the rota turns, and whoever asked for the hour stays available to decide. Hours, on-call time and pay follow the law and the contract: that is a conversation with the people team, not a favour between colleagues. And the knowledge only Luzia has becomes a written runbook, so that she can take time off.

**One step up.** A principal or a director reads the same scene and does not ask "who left the switch on?". They ask why the promise went to the radio before anyone looked at the load, and they change the path of the promise.

# agora
::: exercicio Four sentences, four states
Say what each sentence lets you state and what it does not: (a) "it is on the main line"; (b) "green in the rehearsal"; (c) "released, with the switch off"; (d) "we published the new table".
:::
::: solucao
(a) It passed the tests with everything already in; nobody uses it yet. (b) It opened in a similar environment; it says nothing about volume, real data or live permissions. (c) It is installed in production; the behaviour is the old one. (d) The definition exists; there may be zero rows until the job runs.
:::

::: exercicio The arithmetic of the race
Four changes an hour are merged, at random. Checking a version takes 45 minutes, and only the newest may be released. (a) What is the mean wait? (b) Two proposals: hire a machine that brings the check down to 30 minutes, or stop counting the changes that touch only the manual, which are half. Which helps more? (c) Is there a way out that depends on neither?
:::
::: solucao
(a) $\lambda A = 3$ and $E[T] = (e^3 - 1)/4 = 4.77$ hours. (b) With 30 minutes, $\lambda A = 2$ and $E[T] = (e^2-1)/4 = 1.60$ hours. With half the merges, $\lambda = 2$, $\lambda A = 1.5$ and $E[T] = (e^{1.5} - 1)/2 = 1.74$ hours. The machine helps slightly more; the filter may come free. (c) Freeze the candidate: the wait returns to 45 minutes, and the three changes that arrive in that time, on average, are left for the next one.
*Criterion:* anyone who noticed that real merges come in bursts, not at random, deserves an extra point. The burst makes the morning worse and the night better.
:::

::: exercicio Find the false step
"We always release the version that reached the server last. Therefore we never take down a change that was already live." Give a counterexample with two versions.
:::
::: solucao
Version 2 contains version 1. Someone re-runs the pipeline of version 1, which had stopped. Its run starts after the run of version 2 and "arrived last". Released, it takes down the change that only version 2 had. The false step is swapping the order of ancestry for the order of arrival.
:::

::: exercicio A plan for swapping a field
The register stores `tax_id` as a number and is going to store it as text. The system stays live during the swap, with two versions at the same time for some minutes. Write the steps, say at which one the return stops being safe and how to postpone that moment.
:::
::: solucao
1. Create `tax_id_text` and write both. 2. Fill the old records, with leading zeros, and count the missing ones until there are none. 3. Read from the new one, still writing both. 4. Stop writing the old one. 5. Remove the old one.
Going back one step is safe up to 4. After some time writing only the new one, going back to step 2 loses: the old field is empty in recent records. Step 5 has no return without a copy. Postpone 4 and 5 until nobody would want to go back to 2, and write that date down. *Criterion:* an answer that puts 1 and 3 in the same release is wrong, because the old version still running writes only the old field.
:::

::: exercicio Write Iracema's answer
It is Friday, 5 pm. The director asks for a release that takes along a colleague's unfinished work. Write up to 90 words, to him, as a message.
:::
::: solucao
One possible version: "Tomé, we can have the half fare at 6 pm on one condition. The version also takes a change that has to be switched off first. The fix goes through the pipeline in 22 minutes. If it is not green by 5.45, the desk gives the half fare with a voucher until Monday, and you tell the radio. Would you rather try now, or go straight to the voucher? I need your answer by 5.15."
*Criteria:* the answer to his question comes first; there are two paths with the cost of each; there is a time limit and who does what; no culprit is named; no abbreviations. Points are lost for "we will try" with no word on what happens if it fails.
:::

## A small study, with your own records
**Question.** In your team, how much of the time between merging and releasing is machine, and how much is waiting for people?

**Method.** For each release in a quarter, note four times: merge, green rehearsal, first attempt to release, live. Also count how many attempts the lock refused and how many changes went along. Work out the median and the 90th percentile of each stretch.

**Compare with the model.** Estimate $\lambda$ and $A$, use the race formula and see whether the measured wait is longer.

**Threats.** Merges come in bursts; the formula assumes chance. Difficult releases may have been left out of the record. Publish by stage, never by person: a flow measure readily turns into surveillance, and [aula:dora] shows what is lost.

# lembrar
## Discussions that go on
::: debate Remove or keep the second click?
For removing it: the click becomes a queue, the queue creates a batch, and the batch raises the risk the click was meant to lower. DORA describes this circle when it discusses heavyweight approvals [@doraappr]. For keeping it: not every change can be undone, and there are effects no test sees, such as announcing on the radio a fare that does not apply yet.
The two positions agree more than it seems. A click that only repeats what the machine already checked should go. A click that decides **when** and **with whom informed** is real work, and it deserves someone with time to read the load.
:::

::: debate Go back or fix forward?
Those who defend going back point out that it does not require understanding the cause. Those who defend the fix point out that the data has already changed. In the literature gathered by Leite and colleagues, the matter appears as a tension, not as a consensus [@leite2019, p. 31]. This lesson's criterion: without a safe return proved for this version, it is not a plan, it is a hope.
:::

::: aberto What the pipeline does to the people who work on it
The review by Shahin and colleagues found six studies reporting more pressure and workload for the team [@shahin2017, p. 15]. DORA reports the opposite, less burnout where there is continuous delivery [@doracd]. Both may be right under different conditions: who controls the pace, who answers in the small hours, how long ago the change began. *How to investigate:* follow teams before, during and two years after, with the on-call rota and out-of-hours time as well as a survey. *Threat:* the teams that suffer most are the ones that leave the study.
:::

::: aberto Measuring how closely the rehearsal resembles live
The sum about the green light depends on the share of defects the rehearsal has no way to show. We did not find, in this search, an established way to measure it. *How to investigate:* classify a year of live problems by the question "could the rehearsal have shown this?", with two people classifying without talking.
:::

## For Monday
1. Run the load command and read the list aloud with the team. Was anyone surprised?
2. Ask who owns the next release. If the answer is "whoever is free", you have found the first repair.
3. Disconnect the dashboard and see whether it says "don't know".
4. Write the "if it goes wrong" board with three lines. Add to it after each fright.
5. Pick a recent change and answer: could we have gone back? How do you know?

## What to take to an interview
If they ask about the difference between continuous delivery and continuous deployment, do not stop at the definition. Say who decides in each one, what a release takes along and why the lock compares ancestry, not time. Tell of one occasion when green misled you. Then state the limit: a fast machine does not shorten a decision nobody knows the owner of.
