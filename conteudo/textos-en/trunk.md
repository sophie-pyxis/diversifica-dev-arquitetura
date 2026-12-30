# ideia
## The name of the flow matters less than two measures
Follow Valley Sun, an invented cooperative that installs solar panels and meters the energy of 1,200 homes. Thirty people work on the same code, and around twenty changes are ready each day. All its numbers are invented.

::: definicao Two measures of a branching flow
**Age of divergence:** how long the oldest change has been away from the main line.
**Live lines:** how many lines of history receive new work at the same time.
In trunk-based development, the age stays at a day or less, and there is one live line. In GitFlow, there are two permanent lines, and the age follows the release calendar.
:::

With the two measures, the discussion leaves the realm of taste. A team that "does trunk" and has nine-day branches does not. A team that "does GitFlow" and releases the same version every day carries the second line for nothing.

The authors agree more than the names suggest. Martin Fowler treats "trunk-based development" as almost a synonym of continuous integration and admits that usage is not consistent [@fowlerbranch]. DORA puts the difference in the **scope**: a feature branch gathers several people for days or weeks, and a trunk branch typically lasts hours [@doratbd].

## What the author of GitFlow said ten years later
Vincent Driessen published the model in 2010. In 2020 he added a note at the top of the page. To teams that deliver continuously, he suggests a much shorter flow instead of forcing GitFlow on the team. For those with numbered versions, or several of them out in the world at once, the model may still fit. And he asks each reader to look at their own context [@driessen2010].

The useful question is how many versions **live** at the same time, because the team does not choose that alone.

| Situation | Live lines needed | Flow that fits |
|---|---|---|
| a service the team itself runs | one | trunk, branches lasting hours |
| a program installed in each home's meter, with two models in use | one, plus one per supported model | trunk with a branch per version |
| a library other companies use in three versions | one, plus three | trunk with version branches |
| an open project, with people nobody knows | one, with separate copies | review before merging, with no one-day limit |

## When the trunk becomes contested
Suppose the team got it right: short branches, one line. Now twenty changes a day want to enter the same place. Each was tested against a main line that **has already changed** when its turn comes.

The answer that spread has several names: *merge queue* on GitHub, *merge train* on GitLab, *gating* in Zuul, *SubmitQueue* at Uber. They are all a **merge queue**. Instead of testing the change as it was, it tests the main line as it **will be** [@ghqueue; @gltrain; @zuul].

Every queue creates waiting, and every wait creates the question no tool answers: who goes first, and who decides? The rest of this lesson deals with both together, the arithmetic and the politics, because one without the other ends in a quarrel.

## Neighbours
**What happens after merging**, all the way to live, is [aula:esteira]. **Showing the version to a few people** is [aula:canario]. **Building once and carrying the same package** is [aula:umafoto]. **Taking the same version from one environment to another**, without creating a branch for each, is [aula:promoverinfra]. **Making the environment follow the repository** is [aula:gitops]. **What evidence a rule asks for** is in [aula:mudanca]. **Swapping a large part without a long branch** is [aula:branchabs]. **Finding out why a test wavers** is [aula:instavel]. **The law linking queue, pace and time** is in [aula:little].

# imagine
## The quilt with a single sewing machine
In the first pass, each person stitches on one square a day. Now bring in thirty people and a single machine. A queue forms beside it.

Whoever is fourth can already cut their square to fit **the quilt with the three ahead**. If the second one comes out crooked, the third and fourth have to cut again. A person who jumps the queue does not only gain a place: they force everyone to measure again. Keep that picture. It is the whole merge queue.

## Where it misleads
**A crooked square is visible.** Two changes that do not fit together can pass without a sound: the files are different, and Git reports nothing.

**There is one sewing machine.** Tests can run on twenty machines at once. That changes the arithmetic of queue jumping in a way almost nobody expects, as you will see in "Watch it run".

# preveja
## Two greens do not add up to green
Each change, alone, passes the tests. Call $r$ the chance that any given **pair** does not fit together. With $n$ changes made in parallel, there are $n(n-1)/2$ pairs. If the pairs are independent, the chance of at least one mismatch is $1 - (1-r)^{n(n-1)/2}$.

With $r$ at half of one per cent, an invented number:

| Changes in parallel | Pairs | Chance of some mismatch |
|---|---|---|
| 2 | 1 | 0.5% |
| 5 | 10 | 5% |
| 10 | 45 | 20% |
| 20 | 190 | 61% |

Most people predict that twice the changes bring twice the trouble. They bring about four times as much, while the chance is small. It is the same square as in the first pass, now with people instead of days.

And what tends not to fit? Luciana Gomes's thesis, at the Federal University of Campina Grande, in Brazil, analysed more than 507,000 merges from 530 Java projects. About 43% of the conflicting scenarios in Git could be linked to refactorings, such as renaming, moving a class and extracting a method [@gomes2026]. It is an association, in one language. It serves as a warning: **improving** everyone's code is what collides most with everyone's work, and so it asks for quick merging and a heads-up.

## The queue does not grow in a straight line
Valley Sun receives 2.5 changes an hour, and each test takes 18 minutes. The machine is busy 75% of the time. How long is the wait in the queue? And if traffic rises by 20%, to a 90% load?

The intuitive answer is "about 20% more". The arithmetic, which comes later, gives **27 minutes** in the first case and **81** in the second. Three times as much. A queue close to its limit turns a slightly busier day into a lost afternoon, and the team looks for a culprit for what is arithmetic.

# rodar
## The queue refuses what the branches approved
Rosa renamed a function. Caetano wrote a new bill that uses the old name. Zuleica touched a help text. The program tests each branch alone and then imitates the queue: it creates a rehearsal branch with the main line plus the next change, tests the sum, and only then moves forward.

```shell rodar
git init -q -b main sun && cd sun
save() { git add . && git commit -q -m "$1"; }
run_tests() {
  for f in *.sh; do bash "$f" 2>/dev/null || return 1; done
}
echo 'price() { echo 2; }' > lib
echo '. ./lib; price > /dev/null' > use.sh; save "base"
git switch -q -c rosa
echo 'tariff() { echo 2; }' > lib
echo '. ./lib; tariff > /dev/null' > use.sh; save "rename"
git switch -q -c caetano main
echo '. ./lib; price > /dev/null' > bill.sh; save "new bill"
git switch -q -c zuleica main
echo 'new text' > help.txt; save "help"
for r in rosa caetano zuleica; do
  git switch -q "$r"; run_tests && echo "$r alone: green"
done
for r in rosa caetano zuleica; do
  git switch -q -C rehearsal main
  git merge -q -m "join $r" "$r"
  if run_tests; then
    git switch -q main; git merge -q --ff-only rehearsal
    echo "$r in the queue: went in"
  else echo "$r in the queue: taken out, the sum broke"; fi
done
```

Three greens become two. Notice **who** was refused: Caetano, who did nothing wrong. With another order, the one refused would be Rosa. The queue decides who repairs by **order of arrival**, not by fault. The automatic message needs to say so, or somebody will read "you broke it".

Moving forward with `--ff-only` guarantees that the main line receives exactly what was tested, and not a new merge made on the spot.

## Testing in parallel, betting that it will work
One at a time is safe and slow. The tools place a bet. While A is being tested, they already test A+B, A+B+C and so on. If all pass, they go in together. If B fails, it leaves, and the tests of those behind are run again without it [@gltrain; @zuul].

```svg alt="Five tests in parallel. A is nearly done, U starts now. Each includes the earlier changes. A jump by U discards 34 minutes of testing" legenda="U is the urgent one. Without jumping, it already finishes in 18 minutes if nobody ahead fails. Jumping, the same: 18."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">each test already includes those ahead</text><rect x="14" y="40" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="59" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="150" y="40" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="40" width="195" height="26" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="376" y="59" font-size="15" text-anchor="end" fill="#e6edf3">3 to go</text><rect x="14" y="78" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="97" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="78" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="97" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="150" y="78" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="78" width="143" height="26" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="376" y="97" font-size="15" text-anchor="end" fill="#e6edf3">7 to go</text><rect x="14" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="135" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="135" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="116" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="135" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="150" y="116" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="116" width="78" height="26" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2"/><text x="376" y="135" font-size="15" text-anchor="end" fill="#e6edf3">12 to go</text><rect x="14" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="173" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="173" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="173" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="89" y="154" width="22" height="26" rx="4" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="100" y="173" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">D</text><rect x="150" y="154" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><rect x="150" y="154" width="26" height="26" rx="4" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2"/><text x="376" y="173" font-size="15" text-anchor="end" fill="#e6edf3">16 to go</text><rect x="14" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="25" y="211" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">A</text><rect x="39" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="211" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">B</text><rect x="64" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="75" y="211" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C</text><rect x="89" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="100" y="211" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">D</text><rect x="114" y="192" width="22" height="26" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="211" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">U</text><rect x="150" y="192" width="234" height="26" rx="4" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="376" y="211" font-size="15" text-anchor="end" fill="#e6edf3">18 to go</text><text x="200" y="252" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">a jump throws away 15 + 11 + 6 + 2 = 34</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#e6edf3">minutes of testing already done</text></svg>
```

Now U arrives, an urgent change. The button for going first exists. On GitHub, the documentation warns that it causes a rebuild of **all** those in progress, and that heavy use slows the queue down [@ghqueue].

How much does U gain? Suppose there are machines to spare and each change has a 5% chance of failing.

```python rodar
from itertools import product

TEST = 18
FAILURE = 0.05


def means(ran, jumps):
    """mean finish of the urgent one, sum of the others"""
    urgent = total = 0.0
    for failures in product((False, True), repeat=len(ran)):
        chance = 1.0
        start = [0 if jumps else -done for done in ran]
        finish, restart = 0, 0
        for i, failed in enumerate(failures):
            chance *= FAILURE if failed else 1 - FAILURE
        for i, failed in enumerate(failures):
            finish = max(finish, start[i] + TEST)
            total += chance * finish
            if failed:
                restart = finish
                start = [finish] * len(start)
        urgent += chance * (TEST if jumps else restart + TEST)
    return urgent, total


running = [15, 11, 6, 2]
wait = means(running, jumps=False)
jump = means(running, jumps=True)
print(f"urgent finishes: {wait[0]:.1f} waiting,", f"{jump[0]:.1f} jumping")
print(f"it gains {wait[0] - jump[0]:.1f} minutes")
print(f"the others lose {jump[1] - wait[1]:.1f} minutes in total")
```

The result surprises people who like the button. U gains **2 minutes** on average. The other four lose **36** in total. Without jumping, U was already being tested from the first moment. The jump only frees it from the risk that someone ahead fails.

The arithmetic changes if the queue is **serial**, with one machine. Then U would wait for the end of A and three more tests: 57 minutes, plus 18 for its own test. Going right after A, it would be 21. Before arguing about who deserves to go first, ask which of the two queues you have.

# linhas
## Why the queue keeps the main line green
::: teorema Green by construction
Suppose the tests are deterministic: the same code always gives the same result. If the main line starts green, and only moves to a version that was tested **exactly as it ended up** and passed, then it is green at every point of its history.
:::
::: demonstracao
By induction on the number of moves. At the start, green by hypothesis. Suppose it is green at version $n$. The move leads to version $n+1$, which is, byte for byte, the one that was tested and passed. Since the test is deterministic, it is green.
:::

The proof is short, and the hypotheses carry the weight. There are three places where the guarantee breaks in real life.

**"Exactly as it ended up."** If the tool tests one sum and records another, the theorem says nothing. That is what happened on GitHub on 23 April 2026: with one of the merge methods and more than one change in the group, the queue recorded wrong results and undid changes already merged. It affected 658 repositories and 2,092 pull requests [@ghincidente]. The main line was wrong **with every test green**.

**"Deterministic."** A test that wavers takes down an innocent change or lets a guilty one through. The greater harm comes later. In the interviews Sarra Habchi and colleagues held with 14 practitioners, flakiness leads people to disregard red, the genuine kind included [@habchi2022, p. 6].

**"Green."** It means that what was tested passed. What nobody tests still has no guarantee.

## Where the time goes
Model the serial queue. Changes arrive at random, $\lambda$ an hour. The test always takes $S$. The load is $\rho = \lambda S$. The mean wait in the queue is
$$ W = \frac{\rho}{1-\rho}\cdot\frac{S}{2} $$

::: demonstracao
Whoever arrives waits for two things: the rest of the test in progress and the tests of those already queueing.
With probability $\rho$ the machine is busy, and the rest, as seen by someone arriving at random, is $S/2$ on average. So the first term is $W_0 = \rho S/2$.
By Little's law, there are $\lambda W$ changes waiting on average, and each asks for $S$. The second term is $\lambda W S = \rho W$.
So $W = W_0 + \rho W$, and $W = W_0/(1-\rho)$.
:::

With $S = 18$ minutes and $\rho = 0.75$, the wait is $6.75/0.25 = 27$ minutes. With $\rho = 0.9$, it is $8.1/0.1 = 81$. The denominator does the damage.

Now cut the test in half, to 9 minutes, with the same traffic. The load falls to 0.375, and the wait goes from 27 to **2.7** minutes. Ten times less queue with half the test. Money spent on faster tests pays more than any priority rule. [aula:paraleloci] shows how, and what it costs.

## Whoever goes first charges the others
With an urgent class, each group's wait changes. In 1954 Alan Cobham derived the formulas for queues with priority and random arrivals [@cobham1954]. Here, the urgent ones go ahead of the common ones, without interrupting the test in progress. Let $\rho_1$ be the load of the urgent ones:
$$ W_{\text{urgent}} = \frac{W_0}{1-\rho_1} \qquad\qquad W_{\text{common}} = \frac{W_0}{(1-\rho_1)(1-\rho)} $$

The first comes from the same reasoning, counting only urgent ones. The second adds the urgent ones that arrive **while** the common one waits.

```python rodar
TEST = 18
LOAD = 0.75
REST = LOAD * TEST / 2

print("  urgent  urgent waits  others wait    mean")
for share in (0.1, 0.4, 0.8):
    urgent = REST / (1 - share * LOAD)
    others = urgent / (1 - LOAD)
    mean = share * urgent + (1 - share) * others
    print(f"{share:8.0%}{urgent:14.1f}{others:13.1f}{mean:8.1f}")
```

Read the last column: **27 on every line**. That is no coincidence.

::: teorema Waiting does not vanish, it changes owner
In a queue with one machine that is never idle while there is work, where the order does not depend on how long each test takes and no test is thrown away, the sum $\sum_p \rho_p W_p$ is the same for any priority rule.
:::
::: demonstracao
Look at the total work held in the system: the rest of the test in progress plus the tests of those waiting. It goes up when someone arrives and down by one minute per minute. The order of service does not come into it. So its mean is equal under all the rules.
That mean is $W_0 + \sum_p \lambda_p W_p S_p = W_0 + \sum_p \rho_p W_p$, by Little's law in each class. $W_0$ does not depend on the order. So neither does the sum.
:::

The result is Leonard Kleinrock's *conservation law*, from 1965 [@kleinrock1965]. Translated for a meeting: **every priority is a transfer**. Somebody paid. It may be fair, and sometimes it is truly urgent. It is never free.

In the queue that bets in parallel it is worse. There the jump **throws work away**, the theorem's hypothesis falls, and the sum rises. The 36 minutes lost to gain 2 are exactly that.

```svg alt="Two wait curves as the urgent share grows. For those who wait their turn it rises from 27 to nearly 100 minutes; for the urgent ones it rises from 7 to 27, the plain queue wait" legenda="The dotted line is the queue with no privilege: 27 minutes. When everyone claims urgency, the green curve reaches it, and the privilege is over."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M52 26V222H356" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 174H356" stroke="#26323f"/><text x="46" y="179.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><path d="M52 127H356" stroke="#26323f"/><text x="46" y="132.0" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><path d="M52 80H356" stroke="#26323f"/><text x="46" y="84.5" font-size="15" text-anchor="end" fill="#a9b7c6">75</text><path d="M52 32H356" stroke="#26323f"/><text x="46" y="37.0" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="52.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="202.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="352.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><polyline points="52.0,170.7 64.0,169.1 76.0,167.4 88.0,165.6 100.0,163.7 112.0,161.6 124.0,159.4 136.0,157.1 148.0,154.5 160.0,151.7 172.0,148.7 184.0,145.4 196.0,141.8 208.0,137.9 220.0,133.6 232.0,128.7 244.0,123.3 256.0,117.3 268.0,110.5 280.0,102.7 292.0,93.7 304.0,83.4 316.0,71.1 328.0,56.5 340.0,38.8" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="52.0,209.2 64.0,208.8 76.0,208.4 88.0,207.9 100.0,207.4 112.0,206.9 124.0,206.4 136.0,205.8 148.0,205.1 160.0,204.4 172.0,203.7 184.0,202.9 196.0,202.0 208.0,201.0 220.0,199.9 232.0,198.7 244.0,197.3 256.0,195.8 268.0,194.1 280.0,192.2 292.0,189.9 304.0,187.3 316.0,184.3 328.0,180.6 340.0,176.2 352.0,170.7" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><path d="M52 170.7H356" stroke="#facc15" stroke-width="2" stroke-dasharray="2 5"/><text x="150" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">those who wait</text><text x="150" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">those who claim urgency</text><text x="70" y="18" font-size="15" text-anchor="start" fill="#e6edf3">wait, in minutes</text><text x="204" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">share that claims to be urgent</text></svg>
```

## If saying "urgent" is free, everyone says it
::: teorema The race for the label
If each person chooses their own class, at no cost, claiming urgency is always better for them, whatever the others do. And if everyone does it, the wait goes back to that of the queue with no privilege.
:::
::: demonstracao
For any $\rho_1$, the ratio $W_{\text{common}}/W_{\text{urgent}}$ is $1/(1-\rho)$, greater than 1. One person alone hardly changes $\rho_1$, so they gain by claiming urgency. If everyone does it, $\rho_1 = \rho$ and $W_{\text{urgent}} = W_0/(1-\rho) = W$.
:::

With jumps that discard tests, the end is worse than the beginning: everyone urgent, and the queue slower than if nobody were. Nobody has to be selfish for this to happen. Each person only has to think that their own case is the one that matters. The label needs a **criterion** and a **cost**, and that is where mathematics hands the subject over to politics.

## How many bets to place at once
Each parallel test costs a machine, and some of them will be run again. Think of rounds of $w$ bets, with a chance $p$ that each change fails.

::: teorema What a round yields
The mean number of changes decided in a round of $w$ bets is $\dfrac{1-(1-p)^w}{p}$.
:::
::: demonstracao
The change in position $i$ is decided if none of the $i-1$ ahead failed, which has chance $(1-p)^{i-1}$. Add from $i=1$ to $w$: it is a geometric sum, with the value in the statement.
:::

| Failure per change | Bets | Decided per round | Tests paid per decision |
|---|---|---|---|
| 5% | 5 | 4.5 | 1.1 |
| 5% | 20 | 12.8 | 1.6 |
| 20% | 5 | 3.4 | 1.5 |
| 20% | 20 | 4.9 | 4.0 |

With 20% failures, four times the machines hardly changes the throughput: the ceiling is $1/p = 5$ per round. That is why Zuul adjusts its window by itself, with the idea of the internet's flow control: it starts at twenty, adds one at each success and halves at each failure [@zuul].

Uber hit the same wall. In 2025, its team reported that between 40% and 65% of builds were aborted before the end. It began to estimate the chance that each bet would be useful and to run only the likely ones. The pipeline's resource use fell by about 53%, and the 95th percentile of the wait by 37% [@juloori2025, p. 1]. It is the company measuring its own product, before and after, over 21 weeks [@juloori2025, p. 8].

## Putting several into one test
Another way out is the batch: test $k$ changes together. If it passes, one test served $k$. If it fails, test them one by one. The idea of examining in groups comes from Robert Dorfman, in 1943, to find a few cases in a large population [@dorfman1943]. The mean cost per change is
$$ c(k) = \frac{1}{k} + 1 - (1-p)^k $$

```python rodar
def best(failure):
    def cost(k):
        return 1 / k + 1 - (1 - failure) ** k

    k = min(range(2, 60), key=cost)
    return k, cost(k)


for failure in (0.01, 0.05, 0.10, 0.20, 0.31):
    k, tests = best(failure)
    verdict = "worth it" if tests < 1 else "not worth it"
    print(f"failure {failure:.0%}: batch of {k}, {tests:.2f} tests per change, {verdict}")
```

::: teorema When the batch stops paying
There is some batch size, with two changes or more, that saves tests if and only if $p < 1 - 3^{-1/3} \approx 30.7\%$.
:::
::: demonstracao
Saving means $c(k) < 1$, or $(1-p)^k > 1/k$, or $1-p > k^{-1/k}$. Such a $k$ exists if $1-p$ is greater than the smallest value of $k^{-1/k}$, that is, one over the largest value of $k^{1/k}$. The function $\ln k / k$ rises until $k = e$ and then falls, so the maximum among integers is at 2 or 3. Since $3^2 > 2^3$, we have $3^{1/3} > 2^{1/2}$. The best is 3.
:::

In practice, the gain is large and fragile. Armin Najafi, Peter Rigby and Weiyi Shang simulated batches with nine months of data from three Ericsson systems. The saving was 72% of the runs. When flaky tests entered the sum, it fell to 42% [@najafi2019]. Emad Fallahzadeh, Amir Bavand and Rigby measured the other side, with data from Ericsson and Chrome: batches of four kept the mean response time with up to 72% fewer machines [@fallahzadeh2023, p. 1].

The batch charges somewhere else. If merging triggers the release, the test batch becomes a **release** batch, with all the suspects together. GitHub's documentation separates the two limits for that reason [@ghqueue].

## Going first without charging anyone
There is a case in which the jump is free. Suppose a large change $G$, which takes long, and a small one $P$ behind it. Test $P$ on the main line, and also on the main line with $G$. If the two results are the same, the decision about $P$ does not depend on $G$, and $P$ can go in now. Uber calls this bypassing large changes and writes the condition as a commutation: the final state is the same in both orders [@juloori2025, p. 4].

It is the difference between a privilege and a rule. The privilege looks at **who** is asking. The rule looks at what changes, and it holds for anyone.

## What the switch that hides unfinished work costs
Trunk asks you to merge before you finish, and the feature flag hides the incomplete part. Each flag doubles the possible paths: with five independent flags, there are 32 combinations, and nobody tests them all.

Rezvan Mahdavi-Hezaveh, Jacob Dremann and Laurie Williams gathered 17 practices from 99 practitioner texts, 10 papers and a survey of 38 companies [@mahdavi2021, p. 1]. Among them is recording each flag's owner, status and creation date [@mahdavi2021, p. 15]. The case that opens the paper shows why: in 2012, a brokerage firm reused an old flag by accident and switched on code that had been idle for eight years. It took 45 minutes to manage to switch it off, and lost close to 400 million dollars [@mahdavi2021, p. 2].

Valley Sun's rule fits on one line: a flag with no owner and no removal date does not get through the queue.

# quebre
## The cost of each wait, in person-minutes
"The queue is slow" helps nobody decide. Turn each wait into the time of people who are **stopped**, which is different from clock time. Someone who is waiting for the queue and has already started something else loses almost nothing. Someone who pulled a broken main line loses everything.

One day at Valley Sun, with twenty changes and invented numbers:

| Wait | The sum | Person-minutes a day |
|---|---|---|
| review | 20 changes × 2 switches of subject × 10 min | 400 |
| test on their own branch | 20 × 18 min × half the people watch the screen | 180 |
| serial queue | 20 × (27 + 18) min × 1 in 4 depends on it to go on | 225 |
| red main line, with no queue | once × 40 min × 12 people who pulled it | 480 |
| long branch | 2 hard merges a week × 3 h × 2 people ÷ 5 days | 144 |

```svg alt="Bars: red main line 480, review 400, serial queue 225, branch test 180 and long branch 144 person-minutes a day" legenda="The first bar goes away when the third appears. After that, the largest wait is the review, not the queue."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">person-minutes a day, invented numbers</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3">red main line</text><rect x="126" y="40" width="200" height="28" rx="4" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="334.0" y="60" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">480</text><text x="134" y="60" font-size="15" text-anchor="start" fill="#e6edf3">no queue</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#e6edf3">review</text><rect x="126" y="80" width="167" height="28" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2.5"/><text x="300.66666666666663" y="100" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">400</text><text x="14" y="140" font-size="15" text-anchor="start" fill="#e6edf3">serial queue</text><rect x="126" y="120" width="94" height="28" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2.5"/><text x="227.75" y="140" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">225</text><text x="134" y="140" font-size="15" text-anchor="start" fill="#e6edf3">with queue</text><text x="14" y="180" font-size="15" text-anchor="start" fill="#e6edf3">branch test</text><rect x="126" y="160" width="75" height="28" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2.5"/><text x="209.0" y="180" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">180</text><text x="14" y="220" font-size="15" text-anchor="start" fill="#e6edf3">long branch</text><rect x="126" y="200" width="60" height="28" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="194.0" y="220" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">144</text></svg>
```

Read three things. **The queue pays for itself:** it removes 480 and adds 225. **It is not the largest cost:** once it exists, the review takes that place. **The multipliers rule:** "half", "1 in 4" and "12 people" are the numbers to measure in your team, and they are the ones nobody writes down.

Research points to the same place. Gunnar Kudrjavets and colleagues studied half a million reviews. On Phabricator, between 29% and 63% of a change's life was waiting **after approval** and before merging [@kudrjavets2022b, p. 6]. Automatic merging solves a good part of that. The median time to approval, on the other hand, was 42 hours on Gerrit and 16 on Phabricator [@kudrjavets2022b, p. 5]. Those are people's hours, and no queue shortens them.

Another result from the same group goes against common advice. In 845,316 requests from 100 GitHub projects, the size of the change and the time to merge had a weak correlation, of 0.26 [@kudrjavets2022a, p. 7]. The authors conclude that small changes do not merge faster. That does not bring trunk down: a small change collides less and is undone better. It brings down a promise. If the review takes two days for lack of an agreement, cutting the change in half gives two waits of two days.

## What is known about branches and quality
Christian Bird and Thomas Zimmermann simulated, with Windows data, the removal of expensive and little-used branches. Each change would arrive 8.9 days earlier, with only 0.04 more conflicts on average [@bird2012]. With Emad Shihab, they compared components of Windows Vista and Windows 7. Branches **misaligned with the structure of the organisation** were associated with more failures after release [@shihab2012].

The second finding matters to anyone who designs teams. The problem was not only having branches. It was the branch cutting through a group of people who needed to talk.

DORA linked better performance to three habits: three active branches or fewer, daily merging and no freezes [@doratbd]. These are surveys from 2016 and 2017. None of these studies assigned teams at random to one flow or the other. Good teams may manage to use trunk *because* they already have fast tests.

## Monday, 2 pm: three people want the next place
Valley Sun's queue has four changes under test. Two requests arrive at the same time.

**Áureo**, from product, has a demonstration at 4 pm. He asked Caetano to adjust the colour of a chart. **Caetano**, who has been there for nine years, has administrator permission: "Let me push it through, it's a quick one." **Zuleica**, from billing, discovered a wrong reading in 1,200 bills. Closing time is 6 pm.

In third place is the change by **Rosa**, who joined three months ago. It is the third time today that it starts again because someone went first. She has said nothing. She thinks that is how it works. **Noêmia**, who maintains the repository, saw it and is tired of being the queue police.

**The interests, stated generously.** Caetano has saved small hours by going first, and learnt that speed is care. Áureo has a contract that pays part of the payroll. Zuleica will answer the phone calls if the bills go out wrong. Rosa wants to deliver something in the week when her probation will be discussed. Noêmia wants the rule to exist without having to be the rule.

**First, the arithmetic.** The queue is parallel, with machines to spare. The two changes go in at the end and are ready at around 2.20 pm. Neither needs to go first. The jump would give two minutes to each and make Rosa start again for the fourth time. Half of all queue quarrels end when somebody shows the expected arrival time on the screen.

**Now suppose the queue is serial.** The expected wait is 57 minutes, plus 18 of testing. The first is ready at 3.15 pm and the second at 3.33. There is still time for both. **Important** and **urgent** have parted ways:

::: definicao Slack
Slack is the deadline minus the expected arrival time, with no privilege. A change is urgent when its slack is negative. The wrong bills are the most important matter of the afternoon, and they have more than two hours of slack.
:::

The criterion belongs to the lesson, and comes from a common idea in scheduling. It has a political virtue: it does not ask who the person is, or how much their work is worth.

## Who decides
| Who decides | What it gains | What is lost |
|---|---|---|
| whoever has the permission | speed | administrator power becomes right of way; nobody finds out |
| whoever maintains the repository | knowledge of the code | one person becomes police every day, and the door stops when they take time off |
| the management | authority for the conflict | everything goes up; whoever shouts loudest wins |
| an automatic rule based on slack | the same for everyone | invented deadlines to get past; a new case the rule did not foresee |
| **queue keeper**, on a rota, with a written rule | someone judges the rare case; the cost is shared | judgements that differ a little each week; it takes time from whoever is on duty |

Valley Sun settled on the slack rule for the common case and the rotating keeper for the exception. **Whoever asks does not decide**, even if they are this week's keeper: in that case, the deputy decides. Keeper time counts as work, and that person takes on fewer tasks that week. Without this, the rota always falls on whoever cannot say no.

The loss is real. Caetano lost a shortcut he used well, most of the time. Noêmia went to talk to him before publishing the rule, in private: "You went first fourteen times this month. In five there were people without power, and it was right. In the other nine there was no deadline. I want those five to remain possible for anyone, and not only for those with your permission. What is missing from this rule?" He pointed to a case nobody had seen: repairing the test machine itself. It went into the text, with his name on the record.

The team saw the numbers by **reason**, never by person. With Rosa, the conversation was different: "Three restarts in a day is not normal. Next time, talk to the keeper at the second." Telling newcomers that is the job of those who have been there longer.

## The policy on one page
This is the text the cooperative published, beside the button. Copy the form and change the criteria.

1. **General rule.** Entry is by order of arrival. The screen shows the expected time of each one.
2. **Goes first** whatever has negative slack for one of these reasons: people without power or at risk; data exposed now; a legal or contractual deadline; repairing the queue itself.
3. **Does not go first** for being small, for a demonstration or for the position of whoever asks.
4. **Who decides** is this week's keeper. In their absence, the deputy. Whoever asks does not decide.
5. **How to ask.** One message in the channel: "I ask to go first: reason, deadline, expected time without going first."
6. **Whoever goes first tells** the people who were pushed back. Nobody is pushed back twice in one day without the keeper talking to them.
7. **Going first is not skipping the test.** Skip only with two people in agreement and the test machine down. The test runs the same day.
8. **Limit.** More than 1 accepted request in every 10 merges, for two weeks, opens a conversation about capacity, not about discipline.
9. **The rule's own deadline.** Reviewed every three months, with the record in hand.

The number in item 8 comes from the table: with 10% urgent, those who wait their turn go from 27 to 29 minutes, and hardly anyone notices. With 40%, they go to 39. Item 7 has support in GitLab's documentation, which offers a jump without rerunning tests and warns of the risk: the change that skipped was not verified together with the others in the queue, and the sum may break [@gltrain].

## Queue justice, according to those who study queues
Richard Larson, in a paper he himself calls speculative, argues that the attitude of those who wait may depend more on other things than on duration. The first is **social injustice**, which he defines as the violation of first in, first out. Information about the delay matters too [@larson1987]. Rosa was not annoyed by 18 minutes. What hurt was starting again with nobody saying why.

Gad Allon and Eran Hanany asked the opposite: why, in some places, is jumping the queue with a good excuse accepted? They treat the queue as a game without a manager. If people meet only once, the only norm that holds is order of arrival [@allon2012, p. 494]. If they meet again, giving way to whoever is urgent can become a stable norm, provided it is possible to find out later whether the urgency was true [@allon2012, p. 494]. The more patience with the future, the more readily it holds [@allon2012, p. 503].

It is theory, with bank customers as the example. But it says what a team has to supply: repeated meetings and **memory**. The lesson's reading: five people who see each other every day may not need nine items. Thirty need the record, because nobody remembers unaided who said "it's a quick one" and what came next.

And some openly choose the other side. When designing its queue, GitHub's team wrote that the throughput of the system should prevail over fairness to an individual change [@ghfila]. It is a defensible political position, written in an engineering document. The mistake would be to take it without noticing that it was taken.

**One step up.** A principal or a director reads requests to go first as a symptom. Nine jumps without a deadline in a month say that promises are made without looking at the queue, or that the test is too slow. The decision at that level is to pay for the 9-minute tests, which take the wait from 27 to 2.7. The best queue policy is to have hardly any queue.

# agora
::: exercicio Which flow, and why
Say how many live lines each case needs and which flow you would propose: (a) a website with one live version and 6-minute tests; (b) an application for tractors, with three versions in the field and one update per harvest; (c) a service with one live version and 50-minute tests that waver.
:::
::: solucao
(a) One. Trunk, with branches of up to a day. (b) One development line and one per supported version; the fix is born on trunk and copied to the versions. (c) One, and it is not yet time to discuss the flow. At 50 minutes, fewer than ten serial merges fit in a day, and the wavering takes down innocent changes. Repair and speed up the tests first.
:::

::: exercicio Before buying machines
3 changes an hour arrive. The test takes 15 minutes, in series. (a) What are the load and the wait in the queue? (b) And if arrivals rise to 3.6 an hour? (c) Compare two proposals for case (b): a 10-minute test, or an urgent class for 20% of the changes.
:::
::: solucao
(a) $\rho = 0.75$ and $W = 3 \times 7.5 = 22.5$ minutes. (b) $\rho = 0.9$ and $W = 9 \times 7.5 = 67.5$ minutes. (c) With 10 minutes, $\rho = 0.6$ and $W = 1.5 \times 5 = 7.5$ minutes, for all. With the urgent class, $W_0 = 6.75$ and $\rho_1 = 0.18$: the urgent ones wait 8.2 minutes, the common ones 82.3. The mean stays at 67.5. The first proposal reduces the wait; the second redistributes it.
:::

::: exercicio One batch a day
The chance that each change fails is 5%. Someone proposes testing the day's twenty in a single batch, at night, and going one by one if it fails. (a) How many tests per change, on average? (b) What does the sum not show?
:::
::: solucao
(a) $1/20 + 1 - 0.95^{20} = 0.05 + 0.64 = 0.69$ tests per change. A batch of 5 would give 0.43. The larger batch is worse even by its own arithmetic. (b) The feedback arrives the next day, when the memory has cooled. And on 64% of nights the batch fails, the second pass begins, and the result comes out even later. There are also mismatches that appear only in the sum: each one passes alone, and the batch fails again.
:::

::: exercicio Find the missing hypothesis
"We use a merge queue, so our main line is never red." Give three situations in which it is.
:::
::: solucao
A test wavers and passed by luck. The tool recorded something different from what it tested. Someone with permission merged outside the queue. A fourth: something outside the repository changed, such as an external service or a dependency without a fixed version, and the same code began to fail. *Criterion:* each answer has to say which hypothesis of the theorem fell.
:::

::: exercicio Answer Áureo
It is 2 pm, the queue is serial and the expected time is 3.15 pm. The demonstration is at 4. He writes: "I need it to go first. Talk to Caetano, he sorts it out." You are this week's keeper. Write up to 80 words.
:::
::: solucao
One possible version: "Áureo, without going first your change is ready at 3.15 pm, 45 minutes before the demonstration. So it stays in its turn. If the forecast goes past 3.40, I will tell you at once and we decide again. Would it help to open the demonstration on a copy that already has the new colour, as a safeguard? I can help set it up at 2.30."
*Criteria:* it begins with the time, not the rule; it says no to the jump and yes to the need; it brings a limit that reopens the decision; it does not mention Caetano or the shortcut. Points are lost for answering only "the policy does not allow it".
:::

::: exercicio Design the rule for your team
Write items 2, 4, 7 and 8 of the policy for a team of yours, real or imagined, in up to 150 words. Then hand the rule to someone who often asks to go first and ask what is missing.
:::
::: solucao
*Marking criteria.* Item 2 has reasons that two people would apply in the same way. Item 4 says who decides when the person is away, and what happens when they are the one asking. Item 7 separates going first from skipping the test. Item 8 has a number, and the number leads to a review of capacity. An extra point for anyone who changed the text after the conversation and recorded whose idea it was.
:::

## A small study
**Question.** In your queue, how many minutes did each jump gain, and how many did it cost the others?

**Method.** Export a quarter: time of entry, of each restart, of exit and the reason for the jump. For each one, compare the others' real exit with the one they would have had without the jump, rebuilding the queue in a program like the one in this lesson.

**Threats.** The reconstruction assumes the tests would take the same time. Reasons written after the fact tend to look more urgent. Publish by reason, never by person.

# lembrar
## Discussions that go on
::: debate Does the queue help trunk or hide its problem?
Fowler describes the technique of testing before merging and comments that a team that works well rarely sees the main line red; when it does, it learns from that [@fowlerci]. Those who run repositories with hundreds of people answer that "rarely" times hundreds is every day. Both are right at different sizes. With ten people and six-minute tests, the queue may be bureaucracy. With thirty, the bill for the red line decides.
:::

::: debate Throughput or fairness?
Bypassing large changes, batching low-risk ones, aborting unlikely tests: all of it improves the mean. And all of it may keep pushing back the same people, those who work on the core and have slow changes. A better mean while one group's 95th percentile gets worse is a choice. Measure both before celebrating.
:::

::: aberto Predicting the risk of each change
Recent research estimates the chance of failure to build batches and choose bets. In a 2026 study with Firefox data, the best combination cut performance test runs by 32.4% [@sayedsalehi2026, p. 1]. The effect on people remains open. If the model learns that newcomers' changes fail more, they wait longer, and the team teaches the newcomer not to try. *How to investigate:* compare the wait by length of service before and after the model, controlling for real risk. *Threat:* newcomers also receive different tasks.
:::

::: aberto A queue full of changes written by programs
In April 2026, GitHub attributed its race for capacity to the leap in agent-based development since the end of 2025 and said it was investing in the merge queue [@ghincidente]. If arrivals grow and the test does not shrink, the formula for the wait says what happens. What is not known is which priority rule fits when half the queue has no person waiting at the other end.
:::

## For Monday
1. Measure two ages: the oldest branch's and the median. Write them on the wall.
2. Find out whether your queue is serial or parallel. Few people know.
3. Put the expected arrival time on the screen, before writing any rule.
4. Ask who went first in the last month and why. If nobody knows, the record is the first repair.
5. Ask the newest person what they do when their change starts again.

## What to take to an interview
"Trunk or GitFlow?" is often an invitation to repeat a preference. Answer with the question about live versions. Then show that the pace has a physical limit, the queue, and that the wait explodes near full load. If they press with "and what is urgent?", say that priority is a transfer, that the criterion is slack, and that whoever asks does not decide. Close with what would make you change your mind.
