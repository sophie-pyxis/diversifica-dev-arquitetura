# ideia
## Three uses share one name, and each answers its own question
The first pass separated a shadow from a parallel run: in a shadow nobody receives the new answer, and in a parallel run someone compares it with the old one. In practice the two terms get mixed up with four others, and the confusion has a cost. A team that measured load can leave the meeting with a reputation for having proved that the sum is right.

Martin Fowler records the problem for one of the terms. *Dark launching* used to mean calling new code without the person noticing, to measure load and performance before the announcement. Over time he has heard the same phrase used for a partial release, in which real people do receive the new version [@fowler2020]. For whoever is on the other side of the screen, those are opposite situations.

| What the team wants to know | What it does with the new answer | Name you will hear | What it still does not know |
|---|---|---|---|
| Can the new one take the load? | Throws it away | Shadow traffic, *dark launch*, *dark canary* | Whether the answer is right |
| Does the new one answer like the old one? | Compares it and keeps the difference | Parallel run, experiment, *shadow testing* | Whether the old one is right |
| Does the new one match what happens in the world? | Keeps it and waits for the outcome | Silent trial, in medicine | What changes when someone acts on the answer |
| Does the new one work for people? | Delivers it to some of them | Canary | Those left out of the group |

The last row is not a shadow. It is in the table to mark the border. Choosing which group goes first belongs to [aula:coorte], and the release mechanism to [aula:canario]. This lesson covers everything that happens **before** the first person receives a new answer.

::: definicao Running in shadow, in this lesson
A candidate system runs **in shadow** of a main system, for a set of observers $O$, when it receives the main system's inputs and nothing that the observers in $O$ see depends on it. The shadow is **compared** when there is a written rule that takes both answers and says "equal", "different with a known cause" or "different with no cause".
:::

The definition is this lesson's own. It forces you to finish two sentences that are usually left hanging. The first is "invisible **to whom**?". A shadow can be invisible to customers and very visible to a supplier that charges per query. The second is "equal **by which rule**?". Without a written rule, each person decides on the spot what counts as a difference, and the day's count means nothing.

## The idea was born at least three times
**In offices**, running the new system beside the old one for a while and checking the results is familiar practice in payroll. A 2018 report from Canada's House of Commons describes it as recognised practice when one system replaces another [@camara2018]. The reason a parliament took an interest is a sad one, and the "Break it on purpose" section tells the story.

**In internet services**, the idea became a mechanism in 2008, by two routes. In May, Facebook's chat team described how it went from zero to seventy million users overnight. During a dark launch period, pages opened connections to the chat servers, asked who was present and simulated sending messages, without drawing anything on the screen [@letuchy2008]. That was load, not comparison. In June, Amazon applied for a patent on a shadow testing service, which sends copies of production requests to a candidate version and looks for differences between the answers [@amazon2008]. That was comparison.

**In medicine**, the same design appears under another name and with another ethic. A model that helps with decisions receives the data of that day's patients, and the people providing care do not see the prediction. Jethro Kwong and colleagues, in Toronto, call this a silent trial and place it between development and the clinical trial, for a reason that holds for any system: finding the error in an environment of minimal risk [@kwong2022]. A 2026 review found 891 articles on evaluations of this kind, kept 75 and concluded that neither the terms nor what gets reported follow a standard, and that there is still no formal guideline [@tikhomirov2026].

The three origins teach different things. Payroll teaches comparing by cycle, not by day. The internet teaches copying requests without making the person wait. Medicine teaches that getting the past right and getting the present right are two separate proofs.

## Comparison measures equality, and equality is not correctness
To say that an answer is wrong, you need to know what the right one would be. Software testing calls whatever supplies that answer an **oracle**. In 1982 Elaine Weyuker described the programs for which no oracle exists, or for which checking the answer takes too much time [@weyuker1982]. An insurance fee with thirty years of exceptions is one of those: nobody in the company can work it out unaided, and the document is incomplete.

A shadow gets round the missing oracle by putting the old system in its place. Earl Barr and colleagues, in a broad review of the subject, treat earlier versions and alternative implementations of the same program as sources from which an oracle is **derived** [@barr2015]. The word matters. A derived oracle inherits the defects of its source.

So there are three possible situations when the two agree, and only one of them is good:

1. Both are right.
2. Both are wrong in the same way. The new one copied a rule the business already wanted to change, or both teams misread the same sentence.
3. One of them is wrong, and the comparison rule did not look at the right field.

The second case has long-standing evidence. Twenty-seven versions of a program, written separately from the same specification, went through one million tests, and the shared failures were more numerous than independence would predict [@knight1986]. Someone who writes the new system while reading the old one's code is in a worse position than the people in that experiment: they did not even try to be independent.

That is why the honest sentence at the end of a well-run shadow is "the new one does what the old one did, in the cases we saw". It is enough to replace a part without anyone noticing. It does not prove that the part should have gone on doing that.

## What stays in the neighbouring lessons
A shadow is one tool inside a larger plan, and the plan has other lessons. What it costs to keep both running, and in which month to stop comparing, is in [aula:dualrun], with the formula. Replacing the part from inside the code, with a switch that picks the path, is in [aula:branchabs]. Diverting requests at the edge is in [aula:strangler]. Copying the **data**, rather than the requests, is the subject of [aula:migrarbanco]. The daily check that carries on after the cut-over is [aula:reconciliar].

Here there is one question: **what has to be true for "there was no difference" to mean something, without anyone outside paying for the test?**

# imagine
## What the two scales show and what they hide
The market trader gets three things right. She weighs the **same** purchase on both, not a similar one. She decided beforehand which scales count. And she writes down each difference with the case beside it, instead of counting how many there were.

The picture misleads in four others.

**Weighing does not change the orange.** Putting the bag on the second scales leaves the bag as it was. Processing a request a second time can create another charge, send another message, use up the last item in stock. Scales only read. Most systems read and write.

**The customer waits a few seconds and sees everything.** She can see both scales and can ask. Someone using an app does not know that their request was copied, or where to. The part on personal data exists because of that difference.

**The trader weighs everything.** With thirty purchases a day, she can. With thirty million, the team picks a share, and the choice may leave out precisely the odd purchase.

**Both scales start the day at zero.** A system brings memory with it: balances, records, counters. If the new scales began with two hundred grams already on the plate, every weighing of the day would come out different, from a single cause.

The picture also hides a question the trader would ask herself in the third week. Are the old scales right? They are the reference out of habit. To find out, she needs a one-kilogram weight certified by someone outside. In your system, that weight is a list of cases worked out by hand by whoever answers for the rule.

# preveja
## Four guesses that experience knocks down
You predicted how many requests would come out different. Teams make bigger predictions before switching a shadow on, and four of them fail regularly. The list below brings together public accounts and sums; where a sentence is this lesson's inference, it says so.

**"The differences will show the new one's defects."** In 2015 GitHub replaced the code that merges two versions of a project. The experiment compared the old path with the new one in production, always returning the old result. Most of the first differences came from the **old** one, which ran out of time while the new one finished. The next ones were about time: each side stamped the moment at which it ran. Among the cases of a wrong result that the account describes in detail, two were old defects in Git itself, sitting there for years, and one was a step missing from the new code [@marti2015].

One of the two old defects deserves telling. A file had exactly 768 conflicts, and Git said the merge was clean. The program returned the number of conflicts as its exit code, and the shell keeps only the lowest eight bits of that code. As 768 is three times 256, what was left was zero, and zero means "all went well" [@marti2015]. Nobody would write a test with 768 conflicts. Real traffic brought one along.

**"A match rate of 99.9% is excellent."** It depends on the volume and on who is in the remainder. With 40 thousand requests a day, 0.1% is 40 people a day. And differences hardly ever spread evenly. They gather in one kind of contract, on one day of the month, in one group of customers. A high average lives comfortably with a small group in which everything comes out wrong.

**"If the numbers move together, the systems agree."** This error has a name and a date. In 1986 Martin Bland and Douglas Altman showed that medicine was comparing instruments with the correlation coefficient, and that it answers another question. Two air-flow meters had a correlation of 0.94, almost perfect at first sight. Their readings could differ by about 80 litres per minute one way and 76 the other, which the authors call unacceptable for clinical use [@bland1986]. Their example fits in a sentence: if one device always shows double the other, the correlation is 1 and there is no agreement at all.

**"A month without a difference is plenty."** A month without a difference supports a precise statement about the following month, and a much humbler one than it seems. The next section does the sum.

## The guess about the guess itself
There is a fifth error, and it is about method. The team looks at the differences, decides they are "noise" and changes the comparison rule until the screen turns green. Each change looks reasonable. In the end the rule was written **after** seeing the result, in order to produce that result.

Bland and Altman give the antidote in one line: the size of difference you accept should be defined in advance, because it is a matter of judgement, not of statistics [@bland1986]. Before switching your shadow on, write down three things in a place that carries a date:

1. The fields to be compared, and the slack for each one.
2. What you expect to find, in numbers. "I expect up to 2% of differences, nearly all about time."
3. What would make you **not** move forward.

The second item looks like a school exercise, and it is the one that teaches most. Whoever wrote "up to 2%" and saw 9% knows at once that they do not understand some part of the system. Whoever wrote nothing thinks 9% is normal for a first week.

# rodar
## How many comparisons are enough: the sum behind a zero
The program in the first pass compared three requests. Suppose now that Farol compared $n$ and found no difference at all. What can it say about the requests it has not seen yet?

The answer is not "zero". It is a ceiling.

::: teorema The rule of three
If every request has the same chance $p$ of coming out different, if one request does not influence another, and if $n$ comparisons gave zero differences, then, with 95% confidence, $p \le 1 - 0.05^{1/n}$, which is less than $3/n$.
:::

::: demonstracao
The chance of seeing no difference in $n$ requests is $(1-p)^n$. Look for the values of $p$ for which that silence would still be plausible, that is, would have a chance of at least 5%. The condition $(1-p)^n \ge 0.05$ is equivalent to $p \le 1 - 0.05^{1/n}$. For values of $p$ above that, seeing zero would be a stroke of luck of less than 1 in 20.

That leaves the $3/n$. Since $1 - x \le e^{-x}$ for every $x$, we have $1 - e^{-y} \le y$. With $y = \ln(20)/n$, it follows that $1 - 0.05^{1/n} \le \ln(20)/n$. And $\ln 20 = 2.996 < 3$.
:::

The rule is an old acquaintance in medicine, where the question is "we operated on a hundred people with no serious complication; what is the risk?". Ernst Eypasch and colleagues recalled it in 1995, because many surgical reports presented "no occurrences" as if it meant zero risk [@eypasch1995]. With a hundred operations, the ceiling is 3%.

| I want to be able to say the rate is below | Comparisons with no difference at all | With 99% instead of 95% |
|---|---|---|
| 1 in 1,000 | 2,995 | 4,603 |
| 1 in 10,000 | 29,956 | 46,050 |
| 1 in 100,000 | 299,572 | 460,515 |
| 1 in 1 million | 2,995,731 | 4,605,168 |

Read the table from the budget side. Farol has 40 thousand requests a day, an invented number. In one whole day with no difference, it can support "less than 1 in 13 thousand". In 25 days, one million requests, it can support "less than 3 in a million". Ten times more certainty costs ten times more time. There is no shortcut in the sum. The shortcut that exists is to repeat requests from the past, which gives you months in hours and has limits we will come to.

## The same sum, told to the board
"A rate below 3 in a million" helps nobody decide. Translate it into the following period. If a month of comparison has $n$ requests and no difference, next month, with the same volume, has on average up to $n \times 3/n = 3$ differences. The size of the company drops out of the sum.

**One clean period supports, in the worst reasonable case, up to three cases in the next period of the same size.** Three fees wrong by a penny are tolerable. Three claims refused by mistake may not be. The question for whoever decides becomes concrete: "do we accept up to three next month?".

Bev Littlewood and Lorenzo Strigini reached something similar by another route, and their result is colder still. For someone who starts with no formed opinion about the system, after a period with no failure there is about a 50% chance of getting through **another period of the same length** with none [@littlewood1993]. A clean month buys a coin toss for the next one.

The two sentences do not contradict each other. The first gives a ceiling for the average. The second gives a central chance, with an assumption about what was believed beforehand. Ricky Butler and George Finelli took the reasoning to its extreme, in systems on which lives depend, and concluded that measuring such high reliability by testing demands an amount of testing that is not feasible [@butler1993]. When the demand is very high indeed, a shadow alone does not support it, over any period. Another kind of proof is needed.

```svg alt="A falling line: with 100 comparisons and no difference the ceiling is 3%; with a thousand, 0.3%; with ten thousand, 0.03%; with a million, 0.0003%" legenda="Each step to the right multiplies the comparisons by ten and divides the ceiling by ten. What lies above the line can be ruled out by the silence. What lies below is still possible."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M84 26V214H384" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M84 44L364 196V214H84Z" fill="#6aaeff" opacity=".18"/><path d="M84 44L364 196" stroke="#6aaeff" stroke-width="4"/><circle cx="84" cy="44" r="6" fill="#facc15"/><text x="76" y="49" font-size="15" text-anchor="end" fill="#a9b7c6">3%</text><text x="84" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><circle cx="154" cy="82" r="6" fill="#facc15"/><text x="76" y="87" font-size="15" text-anchor="end" fill="#a9b7c6">0.3%</text><text x="154" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1,000</text><circle cx="224" cy="120" r="6" fill="#facc15"/><text x="76" y="125" font-size="15" text-anchor="end" fill="#a9b7c6">0.03%</text><text x="224" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">10,000</text><circle cx="294" cy="158" r="6" fill="#facc15"/><text x="76" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">0.003%</text><text x="294" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">100,000</text><circle cx="364" cy="196" r="6" fill="#facc15"/><text x="76" y="201" font-size="15" text-anchor="end" fill="#a9b7c6">0.0003%</text><text x="352" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1 million</text><text x="268" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ruled out</text><text x="160" y="190" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">still possible</text><text x="234" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">comparisons with no difference</text></svg>
```

## The assumption is worth more than the sum
The rule of three has three assumptions, and in software all of them tend to fail a little.

**The requests are independent.** If a customer looks up the same policy forty times, that is forty comparisons and one piece of information. Count distinct cases, not calls. A shadow with 1 million requests and 800 distinct combinations of product, band and status examined 800 things.

**Tomorrow looks like yesterday.** The sum speaks about the population the sample came from. If the sample is from a Tuesday, it speaks about Tuesdays. The close, the annual price rise and bank holidays are other populations.

**The program compared is the same from start to finish.** If the team fixed a defect on day 20, the requests from days 1 to 19 tested another program. The counter goes back to zero. That is annoying, and it is the same discipline Littlewood and Strigini ask for when they speak of failure-free time **since the last fix** [@littlewood1993].

The AWS case shows that discipline at scale. The company replaced the engine that decides whether each call to its services is allowed, used a billion times a second. The new engine had been **proved** against a specification, with an automatic verifier. Even so, it spent 2023 in shadow. It began by comparing 0.1% of the decisions and rose to 100% as differences became rarer. There were eight versions in shadow. Each one restarted the count, and the last agreed with the old engine on $10^{15}$ decisions [@chakarov2025, p. 4-5 and 9].

Do the sum with their number. The ceiling is $3 \times 10^{-15}$ per decision. At a billion a second, that still allows one case every 3.9 days. The largest public comparison we found in this search does not reach "never", and the authors do not say it does.

Notice too what the shadow found: seven differences, **none** of them in the proof or the tools. All came from the specification, which did not describe the old system well. One was about dates. The new engine dropped the milliseconds, because the team thought nobody would need them, and the old one kept them [@chakarov2025, p. 9]. The proof guarantees that the program does what was written. The shadow checks whether what was written is what existed.

## Waiting for a zero is not the same as getting one
There is an honest way and a misleading way of resetting the counter, and on the chart they look identical. In the honest one, the team found the cause, fixed it and started again. In the misleading one, a difference appeared, someone said "that must be a one-off", and the counter started again all the same.

::: teorema Whoever waits always reaches a clean period
If the rate of difference is $p > 0$ and nothing is fixed, a run of $n$ requests in a row with no difference is certain to appear in the end, and the average wait is $\dfrac{(1-p)^{-n} - 1}{p}$ requests.
:::

::: demonstracao
Let $q = 1-p$ and let $E_k$ be the average wait until $k$ clean requests in a row are complete, with $E_0 = 0$. To reach $k$, you must first reach $k-1$ and make one more request. With chance $q$, it is over. With chance $p$, the counter resets and the wait begins again from the start. So $E_k = E_{k-1} + 1 + p\,E_k$, and therefore $E_k = (E_{k-1} + 1)/q$.

Add $1/p$ to both sides: $E_k + \frac{1}{p} = \frac{1}{q}\left(E_{k-1} + 1 + \frac{q}{p}\right) = \frac{1}{q}\left(E_{k-1} + \frac{1}{p}\right)$, because $1 + \frac{q}{p} = \frac{1}{p}$. Then $E_n + \frac{1}{p} = \frac{1}{p}\,q^{-n}$, which is the result. As the average wait is finite, the run is certain to appear.
:::

Put numbers in. The team wants to be able to say "less than $3/n$", and the true rate is exactly $3/n$. If it restarts the counter at each difference without fixing anything, it gets its clean window after a little over six windows, on average.

```python rodar
from random import Random


def until_clean_window(rate, window, luck):
    in_a_row = total = 0
    while in_a_row < window:
        total += 1
        in_a_row = 0 if luck.random() < rate else in_a_row + 1
    return total


def teams(how_many, rate, window):
    luck = Random(3)
    return [until_clean_window(rate, window, luck) for _ in range(how_many)]


window = 300
rate = 3 / window
wait = teams(400, rate, window)
print("every attempt got to zero:", len(wait))
print(f"average wait: {sum(wait) / len(wait) / window:.1f} windows")
print(f"by the formula: {((1 - rate) ** -window - 1) / rate / window:.1f}")
```

Four hundred imaginary teams, with the same faulty system, and every one of them ended up with a clean window to show. That is why the report needs **the history of the counter**: how many times it was reset, on which date, and which fix justified each one. A zero after three fixes is a result. A zero after three excuses is patience.

## When the argument is about the assumption, not the sum
An invented example shows the most common argument about a proof like this. A chain has 641 shops, and each has its own till server. One night, the team repeats in all of them the same set of sales, with a known result, on the old program and on the new one. No shop diverges.

Apply the rule of three: zero in 641 gives a ceiling of 0.47%, **if** the shops were independent, each with its own luck. Lúcia, from audit, finds the sample small and does the sum assuming that many servers may have a problem, because nobody has proved otherwise. Caio, from operations, replies that they all run the same program, verified at installation, and assumes 0.01%.

Both use the same mathematics. They disagree about what is known **before** testing. And each premise carries its own work:

- If the units are all the same, because they run the same verified program, a handful of tests speaks for all. Confidence then depends on the proof that they are the same, which is another audit.
- If each unit can fail on its own, the sample has to grow, and sameness cannot be used as an argument.

A sample of 641 shops would almost certainly find at least one with a problem if 5% had one. If it were 0.01%, the chance of finding any would be 6%. Neither number comes out of the test. The lesson for your shadow is to write the premise beside the result: "zero differences in 641, assuming the servers run the same version, which we checked like this".

Keith Miller and colleagues gave this idea mathematical form in 1992: formulas for estimating the chance of failure when tests found none, which include what was assumed beforehand and accept requests of unequal frequency [@miller1992]. The premise stops being talk and becomes a term in the sum, open to discussion.

## How much of the world you have not seen yet
The rule of three answers "how often". Another question remains: **which kinds of request have never turned up?** During the war, while breaking codes, Alan Turing found a way of estimating that by looking at the sample alone. I. J. Good published it, and Marcel Böhme brought it to software testing [@bohme2018, p. 18].

::: teorema What appeared once measures what never appeared
Each request is of kind $k$ with chance $p_k$, independently. After $n$ requests, let $M_n$ be the sum of the chances of the kinds not yet seen and $f_1$ the number of kinds seen **exactly once**. Then the average of $f_1/n$ equals the average of $M_{n-1}$ and is therefore never below that of $M_n$.
:::

::: demonstracao
A kind $k$ appears exactly once with chance $n\,p_k(1-p_k)^{n-1}$. Adding over the kinds and dividing by $n$, the average of $f_1/n$ is $\sum_k p_k(1-p_k)^{n-1}$. On the other side, a kind is still unseen after $n-1$ requests with chance $(1-p_k)^{n-1}$, and then it contributes $p_k$. The average of $M_{n-1}$ is the same sum. As $(1-p_k)^n \le (1-p_k)^{n-1}$, the average of $M_n$ does not exceed it.
:::

In other words: count the kinds that appeared a single time, divide by the number of requests, and you have an estimate of the chance that the next request is of a kind the shadow has never seen. The program checks this with 2,000 invented kinds, some very common and most of them rare. As the kinds are invented, the truth can be worked out and set beside the estimate.

```python rodar
from collections import Counter
from random import Random


def measure(n, seed, kinds=2000):
    weight = [1 / (k + 1) for k in range(kinds)]
    luck = Random(seed)
    seen = Counter(luck.choices(range(kinds), weight, k=n))
    once = sum(1 for times in seen.values() if times == 1)
    missing = sum(p for k, p in enumerate(weight) if k not in seen)
    return len(seen), once / n, missing / sum(weight)


print("requests  kinds  estimate  truth")
for n in (500, 2000, 8000, 32000):
    kinds, estimate, truth = measure(n, seed=15)
    print(f"{n:8}  {kinds:5}  {estimate:8.2%}  {truth:5.2%}")
```

After 2,000 requests, the team has seen 651 kinds, and one in every five requests to come would be of a kind never seen. The same sample, if it found no difference, supports by the rule of three a rate below 0.15%. Both sentences are true at once. The first shows what the second leans on: the hope that unseen kinds behave like the ones seen.

Define "kind" with someone who knows the business, not from the program. At Farol it could be the combination of product, payment method, policy status and day of the month. Too broad a kind hides what is new. Too narrow a kind makes everything look new. A good rule is this: two inputs are of the same kind if the person who wrote the rule thinks they follow the same path.

::: limite What this sum does not reach
Good and Turing assume requests always drawn from the same population. A kind that exists only in December has zero chance in June, and June's estimate cannot see it. The sum measures what is missing **in this** regime. The missing regimes come from a list made by hand, with the calendar beside it.
:::

## The sample that runs away from the difficult hour
Copying requests costs machines. The usual advice, given by Google itself in a guide to dark launches, is to mark copied traffic as the first to be dropped when the system is under pressure [@hilton2017]. It is the right advice for protecting customers. It has a side effect on the proof, which is this lesson's inference: **the shadow loses precisely the requests from the moment of pressure.**

```python rodar
def one_day(arrivals, shadow_per_hour):
    rows, seen = [], 0
    for hour, requests in arrivals:
        compared = min(requests, shadow_per_hour)
        seen += compared
        rows.append((hour, requests, compared))
    return rows, seen


normal = [(f"{h}:00", 1000) for h in range(8, 17)]
day = normal + [("17:00, close", 6000)]
rows, seen = one_day(day, shadow_per_hour=1500)
total = sum(requests for _, requests, _ in rows)
print(f"coverage of the day: {seen / total:.0%}")
for hour, requests, compared in rows[-2:]:
    print(f"{hour}: {compared / requests:.0%} of {requests}")
```

```svg alt="Bars by hour, from 8 to 17: nine hours with a thousand requests, all compared, and the last with six thousand, of which fifteen hundred were compared" legenda="Green is what the shadow compared. The outline is what arrived. The average for the day is 70%, and the hour that matters most got 25%."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M34 196H388" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="169" width="24" height="27" fill="#34d399"/><text x="52" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><rect x="74" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="74" y="169" width="24" height="27" fill="#34d399"/><rect x="108" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="108" y="169" width="24" height="27" fill="#34d399"/><rect x="142" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="142" y="169" width="24" height="27" fill="#34d399"/><text x="154" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">11</text><rect x="176" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="176" y="169" width="24" height="27" fill="#34d399"/><rect x="210" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="210" y="169" width="24" height="27" fill="#34d399"/><rect x="244" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="244" y="169" width="24" height="27" fill="#34d399"/><text x="256" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><rect x="278" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="278" y="169" width="24" height="27" fill="#34d399"/><rect x="312" y="169" width="24" height="27" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="312" y="169" width="24" height="27" fill="#34d399"/><rect x="346" y="34" width="24" height="162" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="346" y="155.5" width="24" height="40.5" fill="#34d399"/><text x="358" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">17</text><text x="330" y="28" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4,500 left out</text><text x="330" y="48" font-size="15" text-anchor="end" fill="#fb8b8b">of the comparison</text><text x="180" y="136" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">all compared</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">hour of the day</text></svg>
```

The dashboard would show "coverage of the day: 70%", and someone would find that reasonable. At the close, 25% of the requests were compared. If the defect lives at the close, the shadow looked least at the place where it lives.

Two corrections work. The first is to show coverage **by hour and by kind**, not the average. The second is to keep the dropped requests and repeat them later, at night, with the clock and the data of that moment. A team that can do neither should at least write in the report: "the peak was not compared".

The same concern applies to how you draw the sample. Drawing 1% of the requests at random gives, out of 200 thousand, two cases of a kind that appears once in a thousand. The chance of getting none is 14%. Draw by kind: all the rare ones and 1% of the common ones cost almost the same and answer another question. And draw by **person or contract**, not by call, when today's result depends on yesterday's.

# linhas
## When a shadow really is invisible
Line 12 of the program calls both systems. The comment said the call to the shadow must not delay the person waiting. Delay is one of the ways of showing. To find the others, it is worth writing out the whole condition.

People who study security have already solved the hard part. A **noninterference** policy requires that nothing certain users can see is affected by what must stay hidden from them; programs may use the secret data freely, as long as the visible outputs do not change because of it [@sabelfeld2003, p. 4]. Swap "secret data" for "system in shadow" and "user without permission" for "customer", and the definition fits with no further changes.

::: teorema Three conditions make the shadow invisible
The main system has a state $s$ and, for each request $r_i$, produces the answer $o_i$ and the next state from $s_{i-1}$ and $r_i$. The shadow has a state of its own, $z$. Suppose that:
1. the shadow never changes $s$, nor anything the main system or the outside world reads;
2. the main system works out $o_i$ and $s_i$ without reading $z$ and without waiting for the shadow;
3. the shadow's outputs go only to the comparison log.

Then, for every $i$, the answer $o_i$ and the state $s_i$ are the same as they would be without the shadow.
:::

::: demonstracao
By induction on $i$. At the start, $s_0$ is the same in both worlds, because condition 1 stops switching the shadow on from changing it. Suppose $s_{i-1}$ is equal in both. By condition 2, $o_i$ and $s_i$ depend only on $s_{i-1}$ and $r_i$, which are equal. So $o_i$ and $s_i$ are equal right after the request. Between one request and the next, only the shadow could touch $s$, and condition 1 forbids it. Condition 3 guarantees that no other output reached an observer.
:::

The proof is short, and its value lies in turning the sentence "it affects nobody" into a list of three items to check. It also shows what was left out. The model has no clock, no machines, no money and no people. Those are four routes by which a shadow that is correct on paper still shows.

```svg alt="The request goes to the main system, which answers the person; a copy goes to the shadow, fenced in; five ways out of the shadow are barred: writes to database, sends a message, makes others wait, takes up machines and runs up a bill" legenda="The dashed fence is the promise. The three ways out in red break a condition of the theorem. The two in yellow slip past the model, which has no machines and no money."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="22" width="84" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="54" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">request</text><rect x="150" y="22" width="100" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">main</text><rect x="304" y="22" width="84" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="346" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">person</text><path d="M96 43L141.0 43.0" stroke="#6aaeff" stroke-width="2.5"/><path d="M150 43L141.0 49.0L141.0 37.0z" fill="#6aaeff"/><path d="M250 43L295.0 43.0" stroke="#6aaeff" stroke-width="2.5"/><path d="M304 43L295.0 49.0L295.0 37.0z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M96 43H304"/></circle><rect x="12" y="104" width="150" height="180" rx="12" fill="#173a30" stroke="#34d399" stroke-width="2.5" stroke-dasharray="8 6"/><text x="87" y="190" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">shadow</text><text x="87" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">copy of request</text><path d="M54 64L54.0 95.0" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M54 104L48.0 95.0L60.0 95.0z" fill="#34d399"/><path d="M162 122L213.0 122.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 122L213.0 128.0L213.0 116.0z" fill="#fb8b8b"/><path d="M184 114l14 16M198 114l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="127" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">writes to database</text><path d="M162 158L213.0 158.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 158L213.0 164.0L213.0 152.0z" fill="#fb8b8b"/><path d="M184 150l14 16M198 150l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="163" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">sends a message</text><path d="M162 194L213.0 194.0" stroke="#fb8b8b" stroke-width="2.5"/><path d="M222 194L213.0 200.0L213.0 188.0z" fill="#fb8b8b"/><path d="M184 186l14 16M198 186l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="199" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">makes others wait</text><path d="M162 230L213.0 230.0" stroke="#facc15" stroke-width="2.5"/><path d="M222 230L213.0 236.0L213.0 224.0z" fill="#facc15"/><path d="M184 222l14 16M198 222l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="235" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">takes up machines</text><path d="M162 266L213.0 266.0" stroke="#facc15" stroke-width="2.5"/><path d="M222 266L213.0 272.0L213.0 260.0z" fill="#facc15"/><path d="M184 258l14 16M198 258l-14 16" stroke="#e6edf3" stroke-width="3"/><text x="230" y="271" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">runs up a bill</text></svg>
```

## Seven leaks and where to close each one
Discarding the answer closes one route. The others have to be closed one by one, and each has a place where the lock works best.

| What escapes | Example at Farol | Where to lock it |
|---|---|---|
| Writing to the main database | The new fee goes on the bill | Read-only credential |
| A message to people | Email, text, app notification | No network route to the provider |
| A call to another company | A query charged per use | The main system's recorded answer, returned to the shadow |
| An event on a shared queue | Another system charges twice | A queue of its own, with a name nobody subscribes to |
| Shared fast memory | The shadow clears or warms the cache | A cache of its own |
| Counters and reports | The day's number of quotes doubles | A "shadow" mark on every measurement |
| Time and machines | The main system slows down at the close | Copying without waiting, a limit and dropping |

The GitHub team, author of Scientist, an open comparison library, is direct about the first rows: it should not be used on code that has effects. A candidate that writes to the same database or invalidates a cache is "dangerous and incorrect", and that is why they use it on reads only [@toth2016]. And "read" is a deceptive word. Opening a profile looks like a pure read, and along the way someone may add one to the visit counter.

One row of the table deserves explaining. **Calling another company** twice per request can cost money and leave a trace against the person's name. The way out is for the shadow to receive the answer the main system received, recorded, instead of asking again. The price is that the shadow does not test the call itself. Write that on the list of what was left unproved.

## Lock it in the credential, not in the program
The fix in the first pass uses an `if`. It works on the day it was written. Three months later someone adds a new notification in another part of the code, and no `if` knows about it.

The alternative is to take away the shadow's **power** to produce the effect. The program below opens the same database twice: the owner can do everything, and the shadow gets a read-only connection. It runs on your machine, with a file it creates itself.

```python rodar
import sqlite3

owner = sqlite3.connect("accounts.db")
owner.execute("create table account(id integer, balance integer)")
owner.execute("insert into account values (1, 5000)")
owner.commit()

shadow = sqlite3.connect("file:accounts.db?mode=ro", uri=True)
read = "select balance from account"
(balance,) = shadow.execute(read).fetchone()
print("the shadow read:", balance)
try:
    shadow.execute("update account set balance = balance - 167")
except sqlite3.OperationalError as error:
    print("the shadow tried to write:", error)
(balance,) = owner.execute(read).fetchone()
print("the real balance:", balance)
```

The shadow tried, and the database refused. Whoever wrote the new program did not have to remember anything. This is least privilege, the subject of [aula:menorpriv], applied to a rehearsal: instead of trusting the team's good memory, the permission does not exist.

The error is data as well. Each refusal goes into the log as "the shadow tried to write this", and the team compares the **intention** to write with what the main system wrote. That is how you test writing without writing.

## Double the load is not double
The last row in the table of leaks, time and machines, is the one that brings services down. Google's guide is explicit: each request now costs twice as much, and every system behind it has to withstand double, including those of other teams [@hilton2017]. "Double" is often wrong in both directions.

**Upwards, by multiplication.** If a request makes two hundred queries to other services, the copy makes two hundred more. The cost shows up in teams that do not even know about the experiment, and that is why the guide says to raise the quota agreed with them as well [@hilton2017].

**Downwards, for lack of warmth.** A shadow that receives 5% of the requests finds little ready in fast memory. It looks slower and more expensive than it will be at 100%. The guide draws attention to this: below half of the traffic, the load estimate tends to come out exaggerated [@hilton2017].

Three decisions keep the promise of delaying nobody. The copy leaves **after** the answer, or alongside it, and never in front. The queue of copies has a maximum size, and what exceeds it is dropped and counted. And there is a button that switches the shadow off in seconds, in the hands of whoever is on call, with no meeting. Rehearse the button on the first day.

## What to do with requests that change the world
Reading is the quiet part. Half the work of an insurer is writing. There are four ways out, and none is complete. The first two are in Google's guide to dark launches, with the drawbacks stated by its own author [@hilton2017].

1. **Stop before writing.** The shadow builds the command and returns a pretend answer. It is safe, and you do not find out whether the write would have worked.
2. **Write to a copy.** The shadow has a database of its own. It is more faithful. The risk is that the copy ages, or that someone one day answers a person from it, or that the new system goes live still pointing at it.
3. **Compare the intention.** Both produce a list of intended effects, and the lists are compared. It requires the old system to be able to say what it wrote.
4. **Write to both for real.** That is no longer a shadow. It is a dual write, with the problems that [aula:duplaescrita] demonstrates.

The second way out has a trap that eats weeks. In a shadow with a state of its own, **a single error turns into one error a day**.

```python rodar
def day_by_day(accounts, days):
    old = {a: 0 for a in range(accounts)}
    new = dict(old)
    differences = []
    for day in range(1, days + 1):
        for account in old:
            old[account] += 100
            new[account] += 100
            if day == 3 and account == 7:
                new[account] -= 1
            if old[account] != new[account]:
                differences.append((day, account))
    return differences


every = day_by_day(accounts=50, days=30)
first = {}
for day, account in every:
    first.setdefault(account, day)
print("differences written down:", len(every))
print("accounts and the first day of each:", first)
```

One penny wrong on day 3, in one account, and the month's report brings 28 differences. With a thousand accounts affected it would bring 28 thousand, and the team would call for help. Group by account and look at **the first** difference of each. The ones that follow are an echo. Once the cause is found, copy that account's state again, so that the next error does not hide behind the old one.

Stefan Strobl describes the initial care taken at the European airport whose system replacement he followed: at the start of each cycle, the data in the test environment and in production had to be identical, and it was best to begin from a complete copy [@strobl2019, p. 65]. In another case in the same thesis, he lists what still produces a difference without a defect: the transaction redone at another hour or on another day, and an order of execution that is not fixed [@strobl2019, p. 47].

## The twin that measures the noise
Taking the time out of the comparison solved the case in the first pass. In a system with three hundred fields, nobody knows beforehand which ones change by themselves. Diffy, an open tool used in production at Twitter and other companies, answers with an elegant idea: run **three** instances. The candidate has the new code. The primary and a twin have the old code. Whatever differs between the two old ones is noise, because they are the same. If the candidate differs from the primary equally often, there is no sign of a defect [@diffy].

```python rodar
from random import Random


def answer(amount, luck, defect):
    fee = (amount * 5 + (0 if defect else 50)) // 100
    notice = luck.choice(["A", "B"])
    time = luck.randrange(10**6)
    return {"fee": fee, "notice": notice, "time": time}


def measure(how_many):
    luck, tally = Random(7), {}
    for _ in range(how_many):
        amount = luck.randrange(1000, 9000)
        primary = answer(amount, luck, False)
        twin = answer(amount, luck, False)
        new = answer(amount, luck, True)
        for field in primary:
            noise, signal = tally.get(field, (0, 0))
            noise += primary[field] != twin[field]
            signal += primary[field] != new[field]
            tally[field] = (noise, signal)
    return tally


n = 4000
for field, (noise, signal) in measure(n).items():
    print(f"{field:7} twins {noise / n:4.0%}  new {signal / n:4.0%}")
```

The fee never differs between the twins, and differs 51% of the time in the new one: a defect. The notice differs half the time in both cases: chance. The time always differs. The tool separated the three without anyone listing fields.

The same table shows the limit. The notice could have a defect, and it would be hidden in the noise. The time could be three hours out, and nobody would see. Declaring a field to be noise is deciding **not to look** at it. There are three better answers than ignoring it, in order of preference:

- **Fix the cause.** Pass the same time and the same draw to both sides. That was GitHub's repair: the time became part of the request, and the differences disappeared [@marti2015].
- **Compare a property.** Is the time within five seconds of the request? Is the notice one of the two allowed?
- **Compare the distribution.** Among ten thousand notices, is the share of A and B the same?

## At which instant the two are read
Two right answers, taken at different instants, are different. The paper on the replacement of Facebook's storage engine shows that care taken seriously. To compare two databases that receive the same writes, the tool opened a frozen read on each, **at the same position in the transaction log**, and only then counted rows and added up. To compare real queries, it repeated on both the ones that had been captured, and it still had to filter out false alarms, such as queries that ask for the current time [@matsunobu2020, p. 3225].

If your two systems have no position in common, the second-best option is left: keep the differences and repeat them a few minutes later. A difference of timing goes away by itself. A defect stays. Write down how long you waited and how many went away, because a difference that goes away can also be a defect that comes and goes.

## The copy of the request takes the person with it
A real request carries a name, an identity number, an address, sometimes health data. Copying it to a system under construction is processing personal data, with rules of its own. Brazil's data protection law, the LGPD, does not mention shadows. It speaks of principles, and several of them reach this case [@lgpd, art. 6º, 15, 16, 37 and 46].

| What the law asks for | What it becomes in a shadow |
|---|---|
| Purpose and compatibility (art. 6, I and II) | Write down what the copy is for, and why that fits the reason for collection |
| Necessity: the minimum (art. 6, III) | Copy the fields the rule uses, not the whole request |
| Security from the design stage (art. 46) | The same protection as the original, in the environment that usually has less |
| A record of operations (art. 37) | The shadow goes into the inventory, with an owner |
| End of processing and deletion (art. 15 and 16) | A deletion date, set before switching on |

The case that best illustrates the last row is European. Digi, a Hungarian telecoms company, created a test database with customer data to correct a fault. The problem was solved, and nobody deleted the database. It stayed there from April 2018 to September 2019, when a security researcher warned that a flaw in the website made it reachable. The Court of Justice of the European Union separated two questions. **Creating** the copy in order to test and correct could be compatible with the original reason for collection. **Keeping** it for longer than that required could not. The fine, after the appeals, stood at 80 million forints, about 208 thousand euros [@birdbird2024].

The case is no precedent in Brazil, whose law has its own text. The logic of the two questions is useful all the same. Almost every discussion about a shadow spends an hour on "may we copy?" and not a minute on "when do we delete?". The NIST catalogue of controls adds the third question: the preproduction environment needs protection at the same level as the live data it receives, and the use has to be approved, documented and controlled [@nist80053, SA-3(2)].

The natural alternative would be to use invented data. It helps, and it has a limit that Brazilian research shows well. Helena Nogueira, at the Federal University of Minas Gerais, studied Python's most popular fake data library and 500 projects that use it. She found 589 generators, for 91 regions of the world, with very uneven diversity between them, and the three most requested were name, email and first name [@nogueira2025]. Invented data covers well what someone **thought** of inventing. A shadow exists to find what nobody thought of. The most defensible design uses both: invented data to develop, and real data cut to the minimum to compare, for a short time.

The most dangerous place is usually the **log of differences**. It keeps complete requests, for a long time, in a monitoring tool that half the company opens. And it keeps precisely the unusual cases, the ones most readily linked to a person. Record the internal identifier, the fields that diverged and a digest of the others.

A digest has a technical detail that misleads experienced people. Turning a CPF, the Brazilian taxpayer number, into a one-way code does not hide it. There are a billion possible CPFs, because nine digits are free and two are calculated. A machine that tries ten million a second goes through all of them in a hundred seconds. The program shows this with five digits.

```python rodar
import hashlib
import hmac


def digest(number):
    return hashlib.sha256(number.encode()).hexdigest()


def keyed(number, key):
    return hmac.new(key, number.encode(), "sha256").hexdigest()


def guess(target, digits):
    for n in range(10**digits):
        if digest(f"{n:0{digits}}") == target:
            return f"{n:0{digits}}"


secret = "04821"
print("with the digest alone:", guess(digest(secret), 5))
key = b"kept outside the log"
print("with a key:", guess(keyed(secret, key), 5))
```

With a key kept outside the log, someone who has only the log cannot test guesses. The comparison still works, because both sides use the same key. The data is still personal for whoever holds the key. The techniques, and the risk left over in each, are in [aula:protecao].

None of this is legal advice. The legal basis, the impact report and the retention period are a conversation with whoever answers for data protection in your company, **before** the copy is switched on.

# quebre
## A difference can have six causes, and only one is a defect in the new system
The doubled message in the first pass was an effect that escaped. Suppose nothing escaped and the comparison is running. The next way to fail is to misread what it says.

| Cause | The sign that gives it away | What to do |
|---|---|---|
| Noise | The two twins also differ | Fix the time and the draw, or compare a property |
| Different state | Goes away when repeated later | Read both at the same position |
| Echo | The same account, every day, from a certain date | Look at the first one and copy the state again |
| Wanted change | The new rule is written down and signed off | Replace the reference with cases worked out by hand |
| Defect in the old one | The case checked by hand sides with the new | Take it to whoever answers for the rule |
| Defect in the new one | The case checked by hand sides with the old | Fix it and reset the counter |

The table has a deliberate absence: "irrelevant". Whoever marks a difference as irrelevant is saying that it has a known cause and that someone accepted the consequence. Those are two pieces of information. Write both, with a name and a date.

```svg alt="Five questions in sequence: does the twin differ, is it gone when repeated, was it seen on this account, did the rule change, is the new right by hand; each yes gives a cause and the last no is a defect in the new" legenda="Ask the questions in this order. A machine answers the three in blue. The two in purple need a person, which is why it helps if few differences get that far."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="10" y="14" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="36" font-size="15" text-anchor="middle" fill="#e6edf3">Does the twin differ too?</text><path d="M236 31H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 31l-9 -6v12z" fill="#34d399"/><text x="254" y="25" font-size="15" text-anchor="middle" fill="#34d399">yes</text><text x="286" y="36" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">noise</text><path d="M60 48V57" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 64l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="61" font-size="15" text-anchor="start" fill="#a9b7c6">no</text><rect x="10" y="64" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="86" font-size="15" text-anchor="middle" fill="#e6edf3">Gone when repeated later?</text><path d="M236 81H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 81l-9 -6v12z" fill="#34d399"/><text x="254" y="75" font-size="15" text-anchor="middle" fill="#34d399">yes</text><text x="286" y="86" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">state</text><path d="M60 98V107" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 114l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">no</text><rect x="10" y="114" width="226" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">Seen before on this account?</text><path d="M236 131H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 131l-9 -6v12z" fill="#34d399"/><text x="254" y="125" font-size="15" text-anchor="middle" fill="#34d399">yes</text><text x="286" y="136" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">echo</text><path d="M60 148V157" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 164l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="161" font-size="15" text-anchor="start" fill="#a9b7c6">no</text><rect x="10" y="164" width="226" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="186" font-size="15" text-anchor="middle" fill="#e6edf3">Rule changed on purpose?</text><path d="M236 181H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 181l-9 -6v12z" fill="#34d399"/><text x="254" y="175" font-size="15" text-anchor="middle" fill="#34d399">yes</text><text x="286" y="186" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">wanted</text><path d="M60 198V207" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 214l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="211" font-size="15" text-anchor="start" fill="#a9b7c6">no</text><rect x="10" y="214" width="226" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">By hand, is the new right?</text><path d="M236 231H271" stroke="#34d399" stroke-width="2.5"/><path d="M280 231l-9 -6v12z" fill="#34d399"/><text x="254" y="225" font-size="15" text-anchor="middle" fill="#34d399">yes</text><text x="286" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">old defect</text><path d="M60 248V257" stroke="#a9b7c6" stroke-width="2.5"/><path d="M60 264l-6 -9h12z" fill="#a9b7c6"/><text x="74" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">no</text><rect x="10" y="264" width="226" height="34" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="123" y="286" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">defect in the new</text><text x="286" y="286" font-size="15" text-anchor="start" fill="#a9b7c6">fix, reset</text></svg>
```

The fifth row causes the most friction. The old system has been wrong for eight years, and the new one is right. Switching the new one on **changes** what people pay. To them, no defect was corrected: there was a price rise. The choice between copying the error, correcting it on the day of the switch or correcting it later is not a technical one. It is nearly always safer to copy the error first, with the decision recorded, and correct it on another date. That way, if something goes wrong, there is one candidate cause, not two.

## Thirty-seven lines that did not belong to the project
"Only 37 left. They are all the same, and the error is in the old system. Shall I mark them as expected, and we cut over on the 30th?"

The message is from Hélder, who leads the replacement of the grants system at Fundação Arandu. Salete, who triages the list, read it and did not answer for two days. The case, people and numbers included, is fictional.

The foundation pays 4,180 grant holders a month. The rules give a fieldwork supplement of £90 **per project**. The old program pays one per person. Thirty-seven grant holders have two projects. The new system gets it right, and so they appear on the list every month, with the same difference and the same sign.

Salete has looked after the old system for fourteen years, and this was not the first time she had seen it. In 2021 she wrote to the coordinator of the day: "people with two projects get only one supplement, is that right?". He did not reply, and she did not ask again. Now the question was back, with a name, a number and an amount.

### Two days of silence had three explanations
**Hélder** did not want to hide anything. The project's target is "zero differences without a cause", and this one has a cause. By the letter of the rule, he is right. An old debt is out of scope, and he has seen projects die from trying to mend the world on the way.

**Salete** feared one sentence: "so you knew?". She had known of a doubt, and not of an error. The gap is wide to her, and it vanishes in a set of minutes.

**Aurélia**, the finance director, still knew nothing. Hélder assumed she would say no, with the year's budget closed. Nobody had asked her.

The sums at stake:

- Each month, £3,330 is missing.
- The error is at least six years old. If it had always been 37 people, that would be £239,760, or £6,480 each. It is an order of magnitude: the number of people has changed, and somebody has to count month by month.

### Two decisions were stuck together as one
Hélder was asking what to do **with the line on the list**. There was another question, about what to do **with the people**, and it belonged neither to him nor to Salete.

For the line, the previous section advises copying the error and fixing it on another date. Here the advice hurts. Copying means writing into a new program a rule known to be wrong, and underpaying for one more month. Fixing it on cutover day pays correctly and spoils the evidence: if the total moves, nobody knows whether it was the rule or a defect.

Salete found a third way. The two systems stay the same, error included, until one month-end after the cutover. Meanwhile, the 37 receive the supplement through a manual entry, starting with this month's payroll. The comparison stays clean, and nobody waits for the project in order to be paid.

The price has a name too. It is 37 manual entries a month, made by her. And there is a trap with a date on it: on the day the new system is corrected, the manual entry has to stop, or everyone is paid twice. The line went into the cutover plan, with an owner and a check.

The old debt went to Aurélia the same day. How far back, in what form and with what notice are questions for her, with the legal team. The project brought the fact, the sum and the 2021 message.

::: exercicio Tell the person who did not ask
Write the message from Hélder and Salete to Aurélia, in up to seven sentences. She does not know that the comparison found an old error, and she has promised the board a cutover on the 30th.
:::
::: solucao
One version: "Aurélia, comparing the two systems has shown an error in the old one, and not in the new one. For at least six years, people with two projects have received one fieldwork supplement instead of two. Today that is 37 people and £3,330 a month. The total going back may come close to £240,000, and it still has to be counted. The cutover on the 30th still stands. We are asking for two things: approval by Friday of this month's manual payment, and a decision with the legal team on how to treat the past. Salete raised the doubt in 2021 and had no reply; we attach the message, because you will need the date."

**Marking, from 0 to 5.** Says whose error it is and who was affected, with a number (1). Separates what is known from what is estimated (1). Separates the current month from the old debt (1). Asks for a decision with a date (1). Tells the story of 2021 as a fact, without accusing the coordinator or exposing Salete (1). Loses a point for burying the matter at the end of a report on the cutover.
:::

### Research on errors that come to light
Amy Edmondson studied medication errors in teams at two hospitals. The teams differed in how many errors they made, and also in how likely they were to **notice** them and learn from them [@edmondson1996]. For anyone reading a list of differences, the consequence is direct: a short list may be the sign of a good system or of a frightened triage. The number alone does not tell the two apart.

And the fear that telling people will bring a flood of claims? A university hospital in Michigan began telling patients about errors and offering compensation. Lawsuits fell from 2.13 to 0.75 a month per 100,000 patient encounters [@kachalia2010]. It is a before and after, claims were already falling in the state, and the authors say that the design does not prove cause. We read the abstract of both studies. Neither deals with payroll. They do not guarantee that Aurélia will be well received. They weaken the sentence "if we tell them, it will be worse".

**One step up.** Before switching the shadow on, a principal agrees where a defect **in the old system** goes, with an owner and a deadline, because one nearly always turns up. Aurélia has more to reconsider. She asked for "an empty list by the 30th" and, without meaning to, rewarded whoever closed the line fastest. It was also her own house that left a question from 2021 unanswered. The shadow only repeated it, with 37 names.

## The one-penny slack that costs ten thousand pounds
"We accept a difference of up to one penny." The sentence sounds prudent, and the first pass has already given the example that knocks it down. The program compares 8,000 amounts with the slack switched on.

```python rodar
def compare(amounts, slack):
    outside, total, signs = 0, 0, {-1: 0, 0: 0, 1: 0}
    for amount in amounts:
        old = (amount * 5 + 50) // 100
        new = amount * 5 // 100
        d = new - old
        outside += abs(d) > slack
        total += d
        signs[(d > 0) - (d < 0)] += 1
    return outside, total, signs


outside, total, signs = compare(range(1000, 9000), slack=1)
print("outside the slack of 1 penny:", outside)
print("new lower, equal, higher:", tuple(signs.values()))
print("sum of the differences, in pence:", total)
```

No case fell outside the slack. The dashboard is green. Half the fees came out one penny lower, and **none** came out higher. In two million fees a month, an invented number, that is a million pence: ten thousand pounds a month in one direction only.

Slack per case hides the bias. An honest rounding error goes both ways, and the sum stays close to zero. So every slack asks for a second measurement: the **sum** of the differences, with its sign, and a count of how many went each way. Bland and Altman recommend exactly that pair, the mean of the differences and their spread, instead of a single index [@bland1986]. If all 4,000 of 4,000 differences went the same way, no chance explains it.

## The government that received the advice and did not take it
In February 2016, Canada began replacing the payroll of about 290 thousand federal employees with a system called Phoenix. Sixteen months later, 51 thousand people were owed 228 million Canadian dollars, and 59 thousand had been paid 295 million too much [@senado2018, p. 14].

The audit and the parliamentary committees reconstructed the decisions. The project had planned a pilot with one department. In June 2015 its executives cancelled it, because there were serious defects and no time to reschedule without a delay. A consultancy recommended, before going live, starting with a few departments and keeping the old system running in parallel, to compare the results. The audit concluded that the project's executives did not consider those recommendations [@camara2018].

Read the sequence carefully, because it is a common one. The defects found were the **reason for not doing** the check that would have measured them. The deadline beat the proof. The people deciding hid nothing from themselves: they had a report stating the risk.

This case does not prove that a parallel run would have avoided the disaster. The system went live without important functions, too few people were trained, and the problem had many parts. What it shows is narrower: comparing one payroll with the other, for one cycle, would have put numbers into a conversation that had only opinions.

## The trial that brought a model down from 0.90 to 0.50
The opposite case comes from a children's hospital in Toronto. The team had a model that reads kidney ultrasound images and estimates which babies will need surgery. On the stored data it did very well: 0.90 on a scale where 0.50 is a coin toss. In the silent trial, with that day's patients and the care teams not seeing the predictions, it fell to 0.50 [@kwong2022].

The new patients were younger, and the team suspected that. Adjusting for age changed almost nothing. The main cause was the **file format**. The old images had been saved in a format that compresses and loses detail. The new ones arrived in another. Saving the new ones again in the old format brought the measure to 0.85, and a second silent trial, with different patients, gave 0.91 [@kwong2022].

Three lessons carry over to any system. A test on stored data does **not** replace a shadow, because today's data travels another path. The first plausible explanation was wrong, and only an experiment ruled it out. And after the repair the team ran another trial, with cases the repair had never seen. The sample is small, 150 patients in the first trial and 202 in the second, and comes from a single hospital.

## Agreeing with the old system and letting people down
Go back to GitHub. In 2015 the replacement ended with 24 hours of full comparison and tens of millions of merges practically identical on both paths [@marti2015]. It is one of the best-reported shadows there are.

Eight years later the company replaced that part again, and explained why. There was a steady flow of support tickets from people asking why the site could not merge two files that the program on their own machine merged without complaint. To them, the site's answer was wrong [@cooper2023].

Both stories are true. The 2015 shadow compared the new code **with the site's old code**. People compared the site **with the program they had at home**. The right reference for them never entered the experiment. That reading is this lesson's, and the question it raises is useful in any project: what will the person on the other side compare our answer with? If it is not the old system, a third party is missing from the comparison.

## What a shadow cannot see, by construction
Some results exist only after someone acts, and a shadow does not act.

Suppose Farol tests in shadow a new criterion for accepting applications. The old one refused Jonas, and the new one would accept him. Which is right? There is no way of knowing: Jonas has no policy, and nobody will ever see whether he would have made a claim. Himabindu Lakkaraju and colleagues call this the problem of **selective labels**: you observe the outcome only of the cases the earlier decision-maker allowed to happen, and those cases are not a fair sample of the whole. They describe it in bail, health and insurance [@lakkaraju2017].

The consequence is uncomfortable. In decisions where the two agree, the shadow confirms. In decisions where they disagree, which are the ones that matter, it goes silent on one side. To get past that you have to **act** on a small share of the cases, with the consent of whoever answers for the risk, and then it is no longer a shadow.

The same goes for whatever changes when the person sees the answer: a confusing text, a button in the wrong place, a recommendation nobody follows. And it works the other way round. If the service team **sees** the shadow's result, it starts using it, and the trial is no longer silent. The Toronto study hid the predictions from the people providing care precisely so that they would not influence what was done [@kwong2022].

## A list nobody reads
A comparison in production generates a list a day. At first there are thousands of rows, with half a dozen causes. If the team works row by row, it gives up in the second week, and the list becomes part of the scenery.

The work pays off by **cause**. Group the differences by a plain signature: fields that diverged, direction, kind of request. Deal with the largest group first and see whether it goes away. The number worth following is how many new causes appeared this week, not how many rows. While new causes are appearing, the comparison is teaching. When only rows with known causes appear, it is charging.

There is a deeper reason for shortening the list, and it comes from the study of attention. Jeremy Wolfe and colleagues measured what happens to people looking for a **rare** target, such as a weapon in luggage or a tumour in a scan. When the target appears in 1% or 2% of cases, people miss it far more often than when it appears in half [@wolfe2007]. The problem does not go away with effort: several attempts to make participants change their criterion failed. A list in which 98 of every 100 differences are about time manufactures that situation. The defect passes in front of a capable, attentive person, and they do not see it.

The same study brings the way out that worked: short periods of training in which the target is frequent and the right answer appears at once [@wolfe2007]. Translated to sorting differences, which is this lesson's inference: plant a few false, known differences every week. If the person finds them, the reading is alive. If they slip through, the problem is the list, not the person.

Book the person before switching the experiment on. Someone who knows the **rule**, with set hours, not whoever is left over in the technical team. A shadow without sorting costs twice the machines and produces a feeling of care, which is worse than knowing no care was taken.

## Who is in the remainder
"Zero differences in 99.8% of the kinds" sounds good until you ask who the others are. The rare kinds are usually people: the pension split between three children, the policy with a court ruling, the name with no surname, the address that is a boat. They are rare in the database and whole in the lives of those who have them.

The average erases them twice. A random sample hardly ever draws them. And when they do appear, their difference is too small to move the rate. The remedy is the same both times: a list, made with the service team, of the cases that must be compared **one by one**, even if there are twenty.

## When it is not worth it
Do without a shadow, or stop insisting on one, in these situations:

- **The rule changed on purpose almost everywhere.** There is no reference. Use cases worked out by hand.
- **The volume is small and the case is serious.** With 30 requests a month, the rule of three will say nothing useful in a year. Check them all, by hand, with two people.
- **The past can be repeated.** If the requests and the state of closed months exist, repeat them in a week before waiting for a new month. The live shadow is for what the past does not show.
- **The effect cannot be separated from the calculation.** If the old system calculates by writing, and nobody knows where one ends, the risk of a leak outweighs the gain.
- **An error is cheap and can be undone in minutes.** A small canary answers sooner and speaks about real people.

::: limite What this lesson's evidence does not reach
The accounts from GitHub, AWS and Facebook were written by those who did the work, about projects that went well. In this search we did not find a study that compared teams with and without a shadow run and measured defects after the switch. What is proved is the sum and the condition for invisibility. What is well documented is that real traffic finds cases the tests did not have. How much that saves, nobody has measured independently that we have seen.
:::

# agora
## The shadow sheet, filled in
The challenge in the first pass sorts the differences. The sheet comes before it, and fits on one page. This is the model with Farol's case, and every number is invented.

| Field | Entry |
|---|---|
| Question | Does the new fee calculation give the same amount as the old one? It measures neither load nor screens |
| Invisible to whom | Customers, brokers and the message provider |
| What is copied | Product, amount, payment method, date. No name, identity number or address |
| Rule for equality | Fee: identical. Due date: identical. Time: within 5 seconds of the request |
| Slack and sum | Zero slack per case; the day's sum of differences with its sign |
| Effects locked | Read-only database; no route to the provider; its own queue; a "shadow" mark on measurements |
| Kinds that must appear | 14 combinations, plus 22 policies with a court ruling, one by one |
| Regimes | Ordinary day, close, annual price rise (repeating last January) |
| How much is left | 1 million requests in a row with no uncaused difference, since the last fix |
| Who sorts | Dalva, from the pricing team, two hours a day, until 30 June |
| Who decides whether the old one is wrong | Ícaro, responsible for the product, within two working days |
| When to switch the shadow off | If the main system's response time rises by 5% |
| When to delete | Copied requests: 15 days. Log of differences: 30 days after the cut-over |
| What we expect to find | Up to 2% of differences in the first week, nearly all about time |
| What will be left unproved | The call to the provider and people's reaction to the screen |

The fields teams most often leave blank are the last three. They are the ones worth most in an audit, because they were written before the result.

## Six questions for Monday
Take these questions to anyone who says "it is already running in shadow". You do not need to know how to program to ask them.

1. What happens to the new answer: does it go in the bin, or is it compared with a written rule?
2. If the new system tries to send a message right now, what stops it?
3. How many requests in a row with no difference, **since the last fix**?
4. Which kinds of case have not appeared even once? Who made that list?
5. Which personal data was copied, and on which day will it be deleted?
6. Who read the list of differences yesterday?

If the answer to the sixth is silence, the other five do not matter much.

## Exercises
::: exercicio 1. What can be said?
A shadow compared 12 thousand requests in a month and found no difference. Write the sentence the team can say, with the ceiling, and the one it cannot.
:::

::: solucao
It can say: "with 95% confidence, fewer than 0.025% of requests **like these** would come out different; next month, with the same volume, we expect about three at most". The ceiling is $3/12{,}000 = 0.025\%$. It cannot say "it is the same", nor speak about kinds that did not appear, nor about December if the month was May.
:::

::: exercicio 2. The counter
There are 8 thousand requests a day, for 30 days. On the night of day 20 the team fixed a defect. From day 21 to day 30 there was no difference. How many comparisons count?
:::

::: solucao
Those of the last ten days: 80 thousand, with a ceiling of $3/80{,}000$, or 3.75 in 100 thousand. The earlier 160 thousand tested another program. They are still good for one thing: repeated against the fixed program, they count again. That is the strongest argument for keeping the requests, and it has to fit within the deletion date agreed with whoever looks after the data.
:::

::: exercicio 3. Twelve kinds at once
Farol has 12 kinds of contract and wants to state, with 95% confidence for the set, that **in each one** the rate of difference is below 1%. How many comparisons per kind?
:::

::: solucao
If each statement fails with a 5% chance, twelve together can fail a good deal more. Split the risk: $0.05/12$ for each kind. The sum of the twelve chances of being wrong does not exceed 5%, whether or not the kinds are independent. The condition is $0.99^{n} \le 0.05/12$, which gives $n \ge \ln(0.05/12)/\ln(0.99) = 545.3$. That is 546 per kind, 6,552 in total. Without splitting the risk it would be 299 per kind.

The cost is less than double, and the sentence is much stronger. The hard part is not the sum: a kind with 20 contracts a month would take more than two years. For that one, check them all by hand.
:::

::: exercicio 4. The twin has spoken
In 10 thousand requests, the two old instances differ in 4% and the new one differs from the primary in 7%. Is there a defect?
:::

::: solucao
Compare it with the size of chance. The standard deviation of the difference between the two proportions is about $\sqrt{0.04 \cdot 0.96/10^4 + 0.07 \cdot 0.93/10^4} = 0.0032$. The gap is 0.03, more than nine deviations. There is a signal.

How much? If noise and defect are independent, a request agrees when neither appears: $0.93 = 0.96\,(1-d)$, and $d = 3.1\%$. The next step is no longer statistics. It is to open the cases and look for what they have in common. The sum treats the two proportions as if they came from separate samples; they use the same requests, and an analysis in pairs would be more precise.
:::

::: exercicio 5. Prove that total noise hides any defect
A field has $m$ possible values. In the main system it is drawn with the same chance for each value, with no relation to the shadow. Show that the rate of difference is the same for **any** behaviour of the new system in that field.
:::

::: solucao
Let $X$ be the main system's value and $Y$ the shadow's, independent, with $\Pr[X = x] = 1/m$ for every $x$. Then
$$ \Pr[X = Y] = \sum_{y} \Pr[Y = y]\,\Pr[X = y] = \frac{1}{m}\sum_y \Pr[Y = y] = \frac{1}{m}. $$
The rate of difference is $1 - 1/m$, and the distribution of $Y$ has dropped out. A new system that always returns "A", or that draws properly, gives the same number. That is what the program with the twins showed: the notice differs half the time in both cases.

The consequence: comparing one by one is useless in that field. Counting how often each value appears in the shadow gives away the "always A" within a few dozen requests.
:::

::: exercicio 6. Cut the request down
Farol's quote request carries: name, CPF, date of birth, postcode, car model, use of the car, voucher, telephone, amount, date. The fee uses age in years, region, model, use, amount and date. What goes to the shadow?
:::

::: solucao
Model, use, amount and date go as they are. From the date of birth, send the **age in years**, worked out before the copy. From the postcode, send the **region** the fee uses. Name, CPF, telephone and voucher stay behind. To link the two answers, use a request number created for that purpose.

Two cautions. If the defect is in the age calculation, this shadow will not see it: note that in the field "what will be left unproved" and test the age with invented dates. And age, region and model together can still point to one person in a small town. Cutting down reduces the risk and does not make the data anonymous.
:::

## A case with more than one defensible answer
::: exercicio 7. Qualifying question: the Serra Clara payroll
The Serra Clara Pensions Institute, which is fictional, pays 62 thousand benefits a month. The new system has been in shadow for three months. You decide whether it takes over next month.

**The facts.** In the first month there were 41 differences. In the second, the team fixed 38 and declared 3 to be "rounding noise". In the third, with no changes to the program, there were zero uncaused differences and the same 3 from rounding, always one penny less in the new one. Pensions split between dependants number 140 a month. There are 22 benefits with a court ruling, which the old system does not calculate: a member of staff does the sum in a spreadsheet. The thirteenth-month payment, a legal right in Brazil, is made only in December, and it is August. The old system's contract expires in 40 days and renews only for 12 months. The log of differences has names and CPFs and sits in a folder open to the supplier. The person with the spreadsheet retires in October.

Decide, say what you would do this week and what would change your decision.
:::

::: solucao
**What the numbers support.** Only the third month counts for the current program: zero in 62 thousand, a ceiling of 0.005%, up to three cases in the following month. In the split pensions, zero in 140 gives a ceiling of 2.1%, which is also up to three cases, now among 140 families. The 22 court cases have **zero** comparisons, because there is nothing to compare with. December also has zero.

**What is not noise.** Three equal differences, always in the same direction, have a cause: probably a rounding rule. The amount is small. Even so, someone has to say which rule is the right one, and the word "noise" prevents that conversation.

**What belongs to this week, whatever the decision.** Close the folder and assess the supplier's access with whoever looks after data protection. Calculate the 22 cases with the member of staff, by hand, while she is there, and compare with the new system. Repeat last December on both systems. Ask the old supplier what a one-off extension costs.

**Three defensible answers.**

*Take over next month*, with the 22 cases checked one by one, last December repeated and a full check of the first payroll before payment. It leans on the clean third month and on the retirement, which takes out of the building the person who knows how to check.

*Take over in part*: ordinary benefits next month, and the split pensions and court cases once a comparison exists for them. It costs keeping two paths and needs some agreement about the contract.

*Postpone*, paying for the 12 months, if repeating December shows an uncaused difference or if the 22 cannot be checked in time. It is the most expensive and the only one that protects against what is not yet known.

**Marking criteria.** Did you use only the month with no changes? Did you turn the ceiling into people? Did you see that the 22 and December have zero comparisons, not zero differences? Did you refuse the word "noise"? Did you treat the personal data as urgent, not as a footnote? Did you use the October date? Did you say what would change your mind? Anyone who answered "approved, 99.99% match" did not pass, even if the decision was right.
:::

## A research project that fits in one semester
**Question.** To find calculation defects, does drawing by kind take fewer comparisons than drawing at random?

**Material.** An open calculation library with a public history of fixes: dates, taxes, currencies. Choose 30 fixes in which the old version returned a wrong value. Each pair, before and after the fix, plays the parts of main system and shadow.

**Method.** Build a realistic population of inputs from open data. Define the kinds **before** looking at the defects, with two people working separately. For each defect, measure how many comparisons each way of drawing takes to reach the first difference, with 200 repetitions. Compare the medians per defect.

**Data to publish.** The list of defects, the kinds and the programs. Show the defects that neither way of drawing found as well.

**Threats.** Defects already fixed are the ones someone found, and may be the less difficult ones. Invented inputs may lack the odd cases of real life. If the kinds are defined by someone who knows the defects, the result is decided before it starts.

# lembrar
## What is firm and what is a bet
**It is firm**, because it was demonstrated: under three conditions, the shadow changes none of the main system's answers; a silence of $n$ comparisons leaves a ceiling close to $3/n$; the kinds seen a single time estimate what has never been seen. All three sums have written assumptions, and the honest argument is about them.

**It is well documented**, in accounts by those who did it: real traffic finds cases nobody wrote into the tests, some of the differences are defects in the old system, and even a program with a formal proof had seven differences found in shadow [@chakarov2025, p. 9].

**It is a bet**: how long to run, how much it saves, and whether the team will still be reading the list in the second month.

## Proof, shadow or canary?
::: debate Three schools for the same fear
**People from formal verification** say that comparing cases never covers them all, and that only a proof speaks about what has not been seen. **People from operations** reply that the specification is also a text written by people, and that the old system is the only complete description of what it does. **People from product** find both slow and prefer a 1% canary that can be undone in minutes, because only that measures people.

The AWS case suggests that the three speak of different things. The proof caught what the shadow would not: inputs nobody has sent yet. The shadow caught what the proof had no means of catching: seven points where the specification described another system. After the switch, the team still kept the old engine in shadow for a month, with the roles reversed [@chakarov2025, p. 9].

The order we propose is this lesson's inference: prove what is small and central, put in shadow whatever has unwritten rules, and use the canary for what depends on people. What would change the order is the cost of being wrong. If an error costs one click, start with the canary.
:::

Reversing the roles deserves to become a habit. After the cut-over, the old system can spend a few weeks receiving copies, answering nobody. It stops being the truth and becomes the second pair of eyes. The price and the length of that arrangement are in [aula:dualrun].

## Open problems
::: aberto A standard report for shadow runs
**Question.** What does a report need to contain for another team to trust it? The 2026 review of silent trials in medicine found names and reports very different from one another, and no formal guideline [@tikhomirov2026]. We found nothing equivalent for software. **Method.** Gather public accounts, extract volume, coverage by kind, comparison rule, causes and criterion for moving forward, and test a template with teams. **Threat.** Only what went well gets published.
:::

::: aberto Estimating what is missing when the sample adapts
**Question.** Turing's estimate assumes the draw is always the same. A team that enlarges the sample for the kinds in which it found a defect breaks that assumption. Böhme deals with this adaptive bias in automatic test generators and proposes corrections [@bohme2018]. **Method.** Repeat the analysis with real requests and a draw that changes over the month. **What would change the conclusion:** seeing that the estimate's error is small in practice.
:::

::: aberto Comparing decisions the old system did not allow to happen
**Question.** How much can be known about refused cases without acting on them? The technique from Lakkaraju and colleagues takes advantage of the fact that human decision-makers differ in strictness [@lakkaraju2017]. An old system is a single decision-maker, always the same as itself, and that way out closes. **Threat.** Any answer depends on assumptions the shadow itself cannot check.
:::

## What would make this lesson change its advice
A set of replacements in which teams drawn by lot to use a shadow had the same number of defects as those that did not. That would say that tests and the canary were enough, and that a shadow is an expensive ritual. In the other direction, a survey of incidents caused by the shadow itself, with doubled messages and leaked data, would show that the rehearsal carries a risk we now count through scattered cases.

## If you keep four sentences
1. A shadow proves that the new system does **what the old one did**, in the cases we saw. Write down the cases we did not see.
2. Zero differences in $n$ means "up to three in the next period like this one". Fix something, and the counter goes back to zero.
3. Lock the effect in the **permission**, not in an `if`. And set the day for deleting the copy before switching on.
4. Group by cause, look at the first one for each account and add up with the sign. Slack without a sum hides money.
