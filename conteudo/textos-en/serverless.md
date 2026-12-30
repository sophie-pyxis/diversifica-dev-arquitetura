# ideia
## Three promises, and the word "serverless" does not guarantee all three
The name says what is missing and not what is there. There are servers, and many of them. What changes is who decides about them and how the bill arrives. The 2019 Berkeley report uses two criteria: to be called serverless, a service must grow and shrink on its own, with nobody reserving capacity, and it must charge by use [@jonas2019, p. 4]. It pays to split the criteria into three, because today's products meet some and not others.

::: definicao Three promises of a serverless service
Let $x(t)$ be the work that arrives at instant $t$ and $C$ the month's bill.

- **Capacity without reservation.** The team does not state how many machines it wants. The platform decides from $x(t)$.
- **A bill by use.** $C$ grows with the work done, not with the time something was left on.
- **Scale to zero.** If $x(t) = 0$ for the whole month, the running part of $C$ is zero.
:::

The split into three is the lesson's. It helps you read an advertisement calmly. An ordinary function at the observatory meets all three. The same function with environments kept running on purpose loses the third: there is a bill for silence. So does a container service with a minimum number of instances. A database sold as serverless that charges an hourly minimum meets the first and fails the third. When someone says "it is serverless", the useful question is: **which of the three are you buying?**

The third promise is the one most people hand back. In a public IBM trace with 1.9 billion calls, at least half of the programs were configured to keep one instance or more always on [@akbari2026, p. 3, 10]. Those who chose the platform that switches off also chose not to switch off.

## Four authors, four things that leave your hands
**Gojko Adzic and Robert Chatley**, in 2017, focused on the process that listens to the network. In an ordinary system, a program of yours receives the requests and hands them out. In serverless, that program is no longer yours, and that would be where the name comes from [@adzic2017, p. 1-2]. The consequence they stress is economic: idle time stops costing money.

**Eric Jonas and others**, at Berkeley, compared the change to the move from machine language to high-level languages. In one, the programmer picks registers. In the other, they need not know that registers exist [@jonas2019, p. 5]. Serverless computing would be the sum of functions and ready-made services, such as storage, queues and databases.

**Joseph Hellerstein and others**, also at Berkeley and almost in the same month, looked at the same technology and saw one step forward and two back. The step forward is automatic scaling. The two back are the difficulty of working close to the data and of making programs talk to one another [@hellerstein2019, p. 2].

**Simon Eismann and others** went and counted. They gathered 89 applications described in open projects, industry and science. Among those that stated a motive, 47% wanted to cut costs, 34% wanted to stop operating machines and 34% wanted ready-made scaling. In 84%, use came in bursts [@eismann2021, p. 3].

| Who | What leaves your hands | What worries them |
|---|---|---|
| Adzic and Chatley | the process that listens to the network | paying for reserved resources |
| Jonas and others | choosing and looking after the machine | administration work |
| Hellerstein and others | the machine, and with it control over the data | limits on inventing new systems |
| Eismann and others | it depends on the case | lack of evidence on who uses it and why |

The two Berkeley groups do not disagree about the facts. They disagree about what to do with them. One lists the limits of 2019 as research problems that will be solved. The other reads them as a consequence of the design, with an uncomfortable warning: the platform also serves to tie users to the provider's services [@hellerstein2019, p. 3-4]. Seven years on, you can check who was right about what. The last part of the lesson does that sum.

## What leaves the list, what changes shape and what appears anew
The Berkeley report lists eight concerns for anyone running a system in the cloud: redundancy, copies in different places, spreading requests, scaling, monitoring, logs, upgrades and moving to new machines [@jonas2019, p. 4]. The promise is that all of them pass to the provider. The table checks the promise at the observatory. The reading of the columns is the lesson's.

| Concern | What happens to it |
|---|---|
| Replacing a broken machine, spreading requests | leaves the list |
| Updating the operating system | leaves the list |
| Updating the language | changes: the provider sets the date, and the team runs |
| Scaling | changes: the question is no longer "how many machines?" but "what is the cap?" |
| Monitoring and logging | changes: there are more pieces to join into one story |
| Copies in another Region | still the team's decision |
| Cold start, time limit, spending limit | appear anew |

The language row surprises those who thought there would be no more upgrades. AWS publishes the date on which each version stops being supported and, some weeks later, the date from which the function can no longer be changed. For Python 3.11, for example, the dates forecast on 29 December 2026 were 30 June and 31 August 2027. Moving to a new version is a task for whoever wrote the function [@lambdaruntimes]. A function forgotten for three years works until the day someone needs to repair it in a hurry.

Sandro did not want to wake up to restart a machine. That much he gained. What he did not lose was responsibility for the result: a repeated photo, a lost photo, a high bill and personal data in a log still belong to the observatory.

## An idea older than its name
The novelty is smaller than it looks, and knowing that helps to predict its future. In the 1990s, shared hosting already ran a program on each request, with nobody looking after the machine. The Berkeley report itself recognises that ancestry, and also that of Google App Engine, a platform that scaled on its own and drew little demand at first [@jonas2019, p. 7]. What Lambda brought, according to the authors, was following demand closely, going down to zero and charging for running time in small slices.

That last change has an effect that usually goes unnoticed. When the customer pays by the reserved hour, an idle machine is income for the provider. When they pay by running time, an idle machine is **a loss for the provider**. The provider now has a direct interest in starting quickly and stopping early. Much of what this lesson describes on the inside, from cold starts to time limits, follows from that interest.

The sources do not even agree on the birthday. The paper by Adzic and Chatley places the announcement at the end of 2014 [@adzic2017, p. 1]. The one by the Lambda team itself speaks of a launch in 2015 [@brooker2023, p. 315]. Announcement and opening to the public are different dates, and texts about technology swap one for the other all the time.

## What stays in the neighbouring lessons
| Question | Lesson |
|---|---|
| Machine, container or function, in general? | [aula:computar] |
| Which AWS products suit each case? | [aula:awscomp] |
| How much work fits at the same time? | [aula:little] |
| Why does the slowest call decide? | [aula:cauda] |
| How many connections can the database take? | [aula:pool] |
| What do you do with the photo that always fails? | [aula:dlq] |
| How do you save once only? | [aula:idem] |
| Tell, bring the data or ask? | [aula:eventos] |
| What does it cost to be tied to a provider? | [aula:lockin] |
| How do you leave? | [aula:saida] |
| Split into services or not? | [aula:micro] |

This lesson keeps what belongs to the style itself: scale to zero, the limits and the dependency.

# imagine
## The room by the hour gets the bill right and hides the neighbour
The rehearsal room is right on three points: there is setting-up time, there is a maximum booking, and the band that rehearses all day does a different sum. It is also right on a fourth, less visible point. If three bands arrive at once, there are three rooms, with three set-ups. One band's hurry cannot use the equipment set up for another.

The image hides three things.

**The neighbour.** In a room by the hour, you see who leaves as you arrive. On the platform, programs from customers who do not know each other share the same machine at the same time. The wall between them is an engineering problem, and part of the setting-up time is its price.

**The cupboard.** In a real room, the band forgets a cable and finds it the following week. In a function's environment, what was left behind **may** be there next time. It may also have gone, because the room was a different one. Whoever counts on the cupboard finds out on the worst day.

**The caretaker.** If the building closes because the power has failed, no band rehearses, and there is nothing to repair from outside. Having your own room does not prevent the power cut. It changes who decides what to switch on first when the power returns.

# preveja
## The average number of photos an hour does not answer the question
Whoever got the prediction wrong usually counted photos. What decides is the **pause** before each one. Six photos in 90 minutes average four an hour, and that average fits one cold start (all together, in a queue) or six (one every 18 minutes). The number of arrivals is the same. The answer changes sixfold.

Three predictions follow soon after, and all three have a flaw.

**"Cold starts are rare, under 1%."** The AWS documentation says so, taking care to write "typically" [@lambdaciclo]. The sentence is true and may be useless to the observatory. The program shows how. The numbers are invented.

```python rodar
functions = [("search", 1, 2_000_000, 200)]
functions += [("rare report", 99, 20, 17)]

requests = cold = sum_rates = how_many = 0
for name, copies, per_month, cold_month in functions:
    rate = cold_month / per_month
    print(f"{name}: {rate:.2%} of its own requests")
    requests += copies * per_month
    cold += copies * cold_month
    sum_rates += copies * rate
    how_many += copies

print(f"average per request: {cold / requests:.2%}")
print(f"average per function: {sum_rates / how_many:.0%}")
```

There is one busy search and 99 reports that hardly anyone asks for. Out of every thousand requests, fewer than one waits. Out of every hundred **functions**, 84 make people wait almost every time. Both sentences describe the same system. The first speaks of the typical request. The second speaks of the typical function.

The example exaggerates only a little. In a month of Huawei records analysed by a group in Berlin, cold starts hit about 0.02% of requests and over 80% of functions, on average [@akbari2026, p. 6]. On Azure, in 2019, 81% of applications were called once a minute at most, on average, and together accounted for 0.4% of the calls [@shahrad2020, p. 4].

```svg alt="Two horizontal bars on the same scale, from zero to one hundred per cent. The one for requests is almost invisible, at 0.02%. The one for functions passes 80%" legenda="The same platform, the same month. The top bar answers how many requests wait. The bottom one, what percentage of the calls to any given function wait, on average. The observatory is in the bottom bar."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">requests that wait</text><rect x="20" y="44" width="360" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="44" width="3" height="30" fill="#6aaeff"/><text x="36" y="65" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">0.02%</text><text x="20" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">functions: average rate of waiting</text><rect x="20" y="124" width="360" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="124" width="295" height="30" rx="5" fill="#facc15"/><text x="168" y="145" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">over 80%</text><text x="20" y="178" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><text x="380" y="178" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">same platform, same month</text></svg>
```

The question for anyone showing a rate: **an average of what?** The observatory is a function that is seldom called. The rate that matters to Iracema is that one.

**"Then the language solves it."** Changing language helps less than people say, and it varies with the platform. In Alibaba's trace, from 2021, functions in Java had a median start of about 15 seconds. In Huawei's, which is newer, they stayed under 1 second, because the platform kept Java environments half ready [@akbari2026, p. 7]. The delay that seemed to belong to the language belonged, in part, to the house.

**"In production it goes away."** It goes away for those with volume. Volume is what is missing in the observatory's small hours, and in the least used parts of any large system: the rare refund, the yearly report, the search in another language. The wait falls precisely on those who use what is little used.

# rodar
## What the pause costs in waiting
The story of Iracema's photo fits into two letters. The platform keeps the environment on for a time $g$ after the last use. The photos arrive, on average, every $\tau$ minutes.

::: teorema Chance of a cold start with random arrivals
Assume arrivals in a Poisson process with mean interval $\tau$, a run much shorter than $\tau$ and a fixed keep-alive time $g$. The chance that an arrival finds everything switched off is
$$ p = e^{-g/\tau} $$
:::

::: demonstracao
In a Poisson process, the interval $X$ between two arrivals has an exponential distribution: $\Pr[X > t] = e^{-t/\tau}$. As the run is short, the pause between the end of one and the start of the next is practically $X$. The environment was switched off exactly when $X > g$. Hence $p = \Pr[X > g] = e^{-g/\tau}$.
:::

The program compares the formula with a random draw, for the 15 invented minutes on the sheet.

```python rodar
import math
import random


def simulate(interval, keep, draw, requests=20_000):
    cold = 0
    for _ in range(requests):
        cold += draw.expovariate(1 / interval) > keep
    return cold / requests


keep = 15
draw = random.Random(3)
print("interval    formula      draw")
for interval in [1, 5, 15, 60, 240]:
    exact = math.exp(-keep / interval)
    measured = simulate(interval, keep, draw)
    print(f"{interval:5} min {exact:9.1%} {measured:9.1%}")
```

With a photo every 5 minutes, 5% wait. With one every 15, more than a third. With one an hour, almost four in five. The curve is steep in the middle: near $\tau = g$, a small drop in traffic changes the experience a great deal. A rainy Sunday does more than reduce the number of photos. It raises the fraction of them that wait.

::: limite Hardly anyone arrives at random
The model assumes arrivals with no memory. On Azure, only a small share of applications looked like that. About 20% had an almost clockwork rhythm, and 40% had bursts more irregular than chance [@shahrad2020, p. 5-6]. Bursts and rhythm depart from the formula in opposite directions. Use it to understand the shape of the curve, and measure your own rate.
:::

## The clock that always arrives one second late
The rhythmic case deserves a sum, because it is the most common one in companies: the routine that runs every so often. Suppose a check every $P$ minutes, always the same. If $P$ is less than $g$, there is never a cold start after the first. If it is greater, **all** of them are cold. There is no middle ground.

Huawei keeps the environment for one minute [@joosen2024, p. 3]. Kunal Dhanda, in a manuscript from December 2026, examined a whole day in one region of that platform. He found 71 functions with an almost constant rhythm, of 1, 3, 10 and 30 minutes. They accounted for 45.5% of the cold starts recorded [@dhanda2026, p. 3 of the manuscript]. A function called every three minutes waited practically every time.

There is a design lesson in that. A scheduled routine has nobody waiting at the screen, so its cold start is usually only a cost. Raising the frequency to "keep it warm" swaps a wait nobody feels for a bill somebody pays. Before warming a function, ask who is on the other side.

## How long it is worth keeping
So far, $g$ has been given. Change places and think like the platform. Keeping an idle environment costs memory. Switching it off too early costs a start. How long do you keep it, without knowing when the next photo will come?

The problem has an old name, ski rental. A skier can rent by the day or buy, and does not know how many days of snow are left. Rohan Kodialam uses precisely the choice between your own server and on-demand cloud as a practical example [@kodialam2019, p. 1]. Measure cost so that one idle minute costs 1 and one start costs $B$.

::: teorema Keeping until break-even never costs more than double
Compare a fixed keep-alive rule $g$ with someone who knows the future. If $g = B$, the cost of the rule is, for any pause, at most 2 times that of the one who knows the future. No other fixed keep-alive guarantees a number below 2.
:::

::: demonstracao
Let $x$ be the pause. Whoever knows the future pays $\min(x, B)$: they keep it if the pause is short and switch off at once if it is long. The rule pays $x$ if $x \le g$, and $g + B$ if $x > g$.

*With $g = B$.* If $x \le B$, both pay $x$, and the ratio is 1. If $x > B$, the rule pays $2B$ and the one who knows the future pays $B$. The ratio is 2.

*With any $g > 0$.* Choose a pause an instant longer than $g$. The rule pays $g + B$. Whoever knows the future pays about $\min(g, B)$. If $g \le B$, the ratio is close to $(g + B)/g = 1 + B/g \ge 2$. If $g > B$, it is $(g + B)/B = 1 + g/B > 2$. In no case is it below 2. With $g = 0$ it is worse: for a tiny pause, the rule pays $B$ and whoever knows the future pays almost nothing.
:::

```python rodar
def pay(pause, keep, start):
    if pause <= keep:
        return pause
    return keep + start


def best(pause, start):
    return min(pause, start)


def worst_ratio(keep, start):
    pauses = [n / 10 for n in range(1, 1001)] + [keep + 0.001]
    return max(pay(p, keep, start) / best(p, start) for p in pauses)


start = 10
print("keep  worst case against someone who knows the future")
for keep in [1, 5, 10, 20, 40]:
    print(f"{keep:4}  {worst_ratio(keep, start):.1f} times")
```

With a start that costs 10, keeping for 10 gives the best guarantee. Keeping for 1 looks thrifty and can turn out 11 times dearer than the ideal. The result holds for the worst case and for a fixed keep-alive. Whoever knows the pattern of arrivals does better, and that was the proposal of the Azure team: learn the histogram of pauses for each application. In their simulation, a fixed keep-alive of 10 minutes had about 2.5 times more cold starts than the learned rule, with the same memory spent, for the application at the third quartile [@shahrad2020, p. 10]. Keep that number in mind. It returns, disputed, in "Break it on purpose".

The sum also explains why the platform does not promise a value. It adjusts $g$ to its own cost, which changes with the time of day and with the memory available. What is optimal for whoever pays for the memory is not what Iracema would choose.

## The start goes on the bill too
"We do not pay for the silence", said Paloma. That is true. She pays for waking up. Since 1 August 2025, AWS has also charged for preparation time in ordinary functions, which did not pay for it before [@lambdainit].

Redo the morning on the sheet with the times from the drawing: 2 seconds of work per photo and 4 of start. That is $6 \times 2 = 12$ seconds of work and $3 \times 4 = 12$ of start. **Half the bill is waking up.** In a busy system that share vanishes, and AWS itself says most users would feel little. In a quiet system it weighs. The repair is the same one that shortens the wait: load fewer things when starting.

The absolute values are calming. With 200 photos a day, 2 seconds and 1 GB of memory, that is 12 thousand GB-seconds a month. At the list price, 0.0000166667 dollars per GB-second, it comes to 20 US cents. And it fits in the free allowance, of 400 thousand [@lambdalista]. The observatory can stop discussing price. A system a thousand times larger cannot.

## When the function costs less: compare the peak with the mean
The first pass found the break-even at 3 million runs, with invented prices. The sum has a general form that does not depend on volume.

Fixed capacity has to withstand the **peak**. The function charges for the **mean**. Measure work in simultaneous runs. Let $P$ be the peak, $A$ the month's mean, $c$ the price of keeping the capacity for one run switched on for an hour, and $\varphi$ how many times more the same hour costs in the function.

::: teorema The function wins when the peak is higher than the premium
With fixed capacity sized for the peak, the function costs less exactly when
$$ \frac{P}{A} > \varphi $$
:::

::: demonstracao
Fixed capacity costs $cP$ an hour, used or not. The function costs $\varphi c$ per hour of running, and there are $A$ runs on average: $\varphi c A$. The second is less than the first when $\varphi c A < cP$. Dividing both sides by $cA$, which is positive, gives $P/A > \varphi$.
:::

In words: **how many times higher is your peak than your mean?** If it is more than the function's premium, pay by use. Volume does not appear. A huge, irregular system can live in functions, and a small, steady one may not.

The program puts real prices into $\varphi$. It compares the 1,769 MB function, which AWS says equals one virtual processor [@lambdacotas], with a container of one processor and 2 GB on Fargate. These are list prices in dollars, published on 10 December 2026 and read on 29 December 2026 [@lambdalista; @ecslista].

```python rodar
memory = 1769 / 1024
gb_second = 0.0000166667
fixed = {
    "Northern Virginia": 0.04048 + 2 * 0.004445,
    "São Paulo": 0.0696 + 2 * 0.0076,
}

function_hour = memory * gb_second * 3600
print(f"function busy for 1 hour: {function_hour:.4f}")
for region, hour in fixed.items():
    premium = function_hour / hour
    print(f"{region}: container for 1 hour: {hour:.4f}")
    print(f"  the same hour in the function: {premium:.2f} times")
    for peak, mean in [(2, 1.5), (10, 1.5), (10, 0.02)]:
        wins = "function" if peak / mean > premium else "fixed"
        print(f"  peak {peak:2}, mean {mean:4}: {wins}")
```

In Virginia, the function costs 2.10 times the same container hour. In São Paulo, 1.22. The reason is in the lists: the function's price per second is the same in both Regions, and the container's is 72% higher in Brazil. A master's dissertation at Unesp, a Brazilian university, found the same 72% difference for the container in 2024 [@canhizares2024, p. 82].

Look at the line with peak 2 and mean 1.5. **The same system, with the same load, should be a container in Virginia and a function in São Paulo.** Whoever copies from an American article the sentence "with steady use, a container is cheaper" may be copying another city's price.

```svg alt="A day of use drawn as a curve, with one high peak and long low stretches. A dashed line at the top marks the fixed capacity. The area under the curve is what the function charges for" legenda="The container pays for the whole rectangle, up to the dashed line. The function pays for the blue area, at a higher price per piece. The thinner the peak, the more empty rectangle."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="44" y="46" width="336" height="150" fill="#3a3216"/><path d="M44 196L44 188L80 190L112 184L140 178L160 150L176 60L186 46L196 58L212 140L236 172L262 176L290 168L306 130L318 118L330 134L346 176L380 188L380 196Z" fill="#1b4a78" stroke="#6aaeff" stroke-width="2.5"/><path d="M44 46H380" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><path d="M44 30V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="380" y="34" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">fixed capacity: pays up to here</text><text x="100" y="112" font-size="15" fill="#e6cf7a" text-anchor="middle">paid for,</text><text x="100" y="132" font-size="15" fill="#e6cf7a" text-anchor="middle">not used</text><text x="44" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">0:00</text><text x="186" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">10:00</text><text x="374" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">24:00</text><text x="212" y="246" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">in blue, what the function charges</text></svg>
```

::: limite What the theorem simplifies
Fixed capacity can also grow and shrink, in minutes rather than seconds, and that reduces the empty rectangle. A container can serve several requests at once. If each run spends most of its time waiting for a database, one processor serves $k$ of them, and the effective premium becomes $\varphi k$. **The ordinary function charges for the wait**, and the container makes use of it. (AWS now has another option, web functions, which charges for the processor only while it works and for memory while the environment exists [@lambdapreco]. Its sum is different.) Also left out are the price per request, the network, the second copy in case of failure and the hours of whoever looks after it. For the observatory, that last item decides alone.
:::

## The premium is insurance, and insurance is bought for a reason
Paying 2.10 times more per hour looks like a poor deal. Look at it another way, which is the lesson's: the premium buys three covers in one instalment. It covers the **peak** you did not foresee, the **machine that breaks** and the **empty small hours**. Whoever buys fixed capacity takes on the three risks and gets a discount for it.

The question becomes the one for any insurance. Does the risk exist here? An internal system with 40 people, always the same ones, in office hours, has no surprise peak. It is paying for cover against an event that does not happen. The observatory, on the day a newspaper publishes someone's rare photo, has one.

There is also what the insurance does not cover, and the policy does not say so on the front page. The database behind the function still has 100 connections. The Region can still go down. The program with a defect still has it, now in a thousand copies.

## Paying not to wait has a city's price
If the wait has become a problem, the first pass suggested paying for environments already running. AWS charges for that in two parts: a price per reserved GB-second and another, lower than the ordinary one, for the time running. You can ask at what occupancy the reservation pays for itself.

Let $r$ be the price of the reservation, $d$ the price of running with it and $o$ the ordinary one. At occupancy $u$, the reservation costs $r + du$ and the ordinary option costs $ou$. The reservation is cheaper when $u > r/(o - d)$.

| Dollars per GB-second | Virginia | São Paulo |
|---|---|---|
| Ordinary, $o$ | 0.0000166667 | 0.0000166667 |
| Reservation, $r$ | 0.0000041667 | 0.0000066372 |
| Running with reservation, $d$ | 0.0000097222 | 0.0000154867 |
| Break-even occupancy | 60% | no break-even |

In Virginia, whoever keeps the environments busy for more than 60% of the time **saves** with the reservation, besides not waiting. In São Paulo, the sum gives more than 100%, which does not exist: even at full occupancy, the reservation costs 33% more than the ordinary price. The table uses the same price list as the program. In one city, avoiding the wait can come free. In the other, it is always a cost, and has to be defended as such.

## One cold function on the way delays them all
Iracema's photo goes through one function. A real request goes through several. If each has a 1% chance of being cold, and there are five in sequence, the chance that the request meets at least one cold function is $1 - 0.99^5 \approx 4.9\%$. Independence is an assumption: after a quiet night, they are all cold together, and the real chance is higher precisely at that hour.

The effect on the tail is harsher. Whoever promises that 99% of requests answer within 300 milliseconds cannot have more than 1% going through a one-second start. Above that, **the target becomes the length of the cold start**, and improving the code on the fast path changes nothing. The reason is in [aula:cauda]. Joining five functions into one, when they always travel together, tends to pay more than optimising each.

# linhas
## Line 1: clusters and silences have a known shape
"Minutes 0, 2, 3, 40, 41 and 90" is a small case of a large pattern. The Berlin group compared eight public traces, from Azure, Alibaba, Huawei, IBM and a scientific platform. Three things recurred in almost all of them [@akbari2026, p. 5].

- **Concentration.** A few functions receive almost everything. At Huawei, 1% of functions accounted for over 99% of the calls.
- **A human rhythm.** Traffic falls at night and at weekends. At IBM, the fall from the day's peak to the small hours was over 68%.
- **Uneven bursts.** In some traces the peak did not reach twice the mean. In another, it reached 25 times. On the scientific platform, 310.

Take those numbers to the theorem of the peak and the mean. They belong to the whole platform, which adds up thousands of customers and is therefore smoother than each one. Your system is almost certainly more irregular than the total. Measure yours, by the hour, for a month that includes a bad day.

The authors warn that each trace mixes the behaviour of users with the rules of the house, and that you cannot separate one from the other by looking alone [@akbari2026, p. 15]. It is a serious limitation: a low rate of cold starts may come from busy customers or from a generous platform.

## Line 2: what happens in the seconds when the photo waits
"The platform starts an environment" sums up four jobs. Huawei's trace measures each one [@akbari2026, p. 7].

```svg alt="Four horizontal bars with the average time of each stage: network, routing and scheduling 1.17 seconds; dependencies 0.95; getting the environment 0.66; code 0.43" legenda="Average of each stage of a cold start at Huawei, in seconds. The code the team wrote, at the bottom, is the smallest part. The libraries it loads weigh twice as much."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start">network, routing, scheduling</text><rect x="20" y="38" width="281" height="22" rx="4" fill="#6aaeff"/><text x="309" y="55" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1.17 s</text><text x="20" y="86" font-size="15" fill="#e6edf3" text-anchor="start">dependencies</text><rect x="20" y="94" width="228" height="22" rx="4" fill="#facc15"/><text x="256" y="111" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0.95 s</text><text x="20" y="142" font-size="15" fill="#e6edf3" text-anchor="start">getting the environment</text><rect x="20" y="150" width="158" height="22" rx="4" fill="#c084fc"/><text x="186" y="167" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">0.66 s</text><text x="20" y="198" font-size="15" fill="#e6edf3" text-anchor="start">the team’s own code</text><rect x="20" y="206" width="103" height="22" rx="4" fill="#34d399"/><text x="131" y="223" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0.43 s</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">average, in seconds</text></svg>
```

The sum is about 3.2 seconds. The median is much lower, 1.29, and one start in a hundred goes beyond 36 seconds [@akbari2026, p. 6]. An average hides both ends.

**Getting an environment** means building the wall between neighbours. The AWS team describes the dilemma: ordinary containers share the same operating system kernel and are light; virtual machines isolate better and used to be heavy. The way out was to write a minimal virtual machine, Firecracker, which begins running the program in under 125 milliseconds and uses less than 5 MB of extra memory per environment [@agache2020, p. 420]. They did it because a single server may house thousands of functions from different customers.

Cloudflare chose another wall. Instead of one machine per function, it separates programs inside the same process, with the isolation of the JavaScript engine. In 2020, the company said it loaded a program in 5 milliseconds and hid that time inside the opening of the secure connection [@cloudflare2020]. That is the seller's own account. The trade is real: a thinner wall, an almost invisible start, and less freedom over what the program may use. The AWS text assesses that family of solutions and decides against it, because it had to accept any Linux program [@agache2020, p. 421-422].

**Bringing the code** looks like a question of size. AWS itself showed that it is not quite so. When it began to accept packages of up to 10 GB, it could not download everything at each start. It split the package into pieces and fetches only those the program asks for when starting. The paper cites a study in which, on average, 6.4% of the data was needed at the beginning, and reports that 67% of the pieces were already on the machine itself [@brooker2023, p. 315, 320]. What causes delay is not having a lot in the package. It is **using** a lot of it when starting.

**The dependencies** are where the team is in charge. A function that loads a whole library to use one date calculation pays for that at each start, in time and in money. Open the list of what the program imports and ask, item by item, whether the first photo needs it.

There is also a short cut, the **memory snapshot**: start once, store the state and copy that state the next times. Paulo Silva and Thiago Pereira, from UFCG in north-east Brazil, compared two techniques of that kind. In results they call preliminary, one of them started a minimal function 33% faster and served the first request of another in 69% less time [@silva2021, p. 1]. The useful comparison is the second: starting quickly and answering quickly are not the same measure.

A 2024 review gathered over a hundred items on the subject and kept 25 directly linked to solutions. Its conclusion is that the problem remains open [@golec2024, p. 1, 15].

## Line 3: what is left running, and what nobody promises
"The photo is processed at once" because something was left over from the time before: the program loaded, the connection open, the temporary files. The AWS documentation recommends reusing the database connection and warns that the environment will not last for ever. Even functions called without a break have their environment replaced every few hours [@lambdaciclo].

Two rules and a trap follow.

1. **Keep what is the same for every photo.** Connection, configuration, a loaded model.
2. **Treat what is left over as luck.** If it is there, use it. If it is not, redo it. Never assume.

The trap is keeping what belongs to **one** photo in a place that survives. If the volunteer's name stays in a global variable, the next photo may come out signed by her. The usual test does not catch it, because it starts a new environment each time. The same page describes another effect: a background job that did not finish is frozen with the environment and **continues in the next call**, someone else's. If the subject is personal data, that is a leak between customers of the same system.

## Line 4: the clock that each study found different
"More than 15 minutes" was invented for the sheet. See what others measured or declared, in order of date.

| Who and when | Platform | Idle time before switching off |
|---|---|---|
| Wang and others, 2018, with probes | AWS | at most 27 minutes, as a rule [@wang2018, p. 140] |
| Shahrad and others, 2020, citing others | AWS and Azure | 10 and 20 minutes [@shahrad2020, p. 2] |
| Joosen and others, 2024, the company itself | Huawei | 1 minute by default [@joosen2024, p. 3] |
| Canhizares Filho, 2024, with tests | AWS | 5 to 7 minutes, on average [@canhizares2024, p. 65] |
| Knative, read on 29 December 2026 | installed by you | configurable; zero extra minutes by default [@knative] |

Three numbers for the same AWS, and none is in its documentation, which speaks of "a period". The value changed, or it depends on conditions that each study caught in its own way. **A design that works only with a 15-minute keep-alive is resting on a rumour.**

The last row shows a way out. Whoever needs to control that clock can use an open platform and choose the number. In exchange, they go back to looking after machines, which is what Sandro did not want. Antonio Sousa, in a dissertation at UFS in Brazil, assessed combinations of system and container for running Knative, with up to a thousand simulated users [@sousa2025]. That is the kind of work the choice brings back.

## Line 5: one photo at a time is a rule for some, not for all
The sheet kept it small: each photo finishes before the next one. When they arrive together, the answer depends on the platform. In Lambda's ordinary model, each environment handles one request at a time, and ten photos together call for ten environments, with ten starts [@lambdaconc]. In Google's Cloud Run, one environment accepts up to 80 requests together by default on one processor, and up to 1,000 if the team asks [@cloudrunconc].

The difference changes three things.

- **The wait.** With many requests per environment, the burst finds room in one that is already running.
- **The bill.** Time spent waiting for the database is shared among several requests.
- **The program.** Two requests in the same process may touch the same variable. Code that was safe one at a time may stop being so. Google's own page suggests limiting it to one when the program was not made for that.

How many environments, then? AWS gives the sum: arrivals per second times the duration in seconds [@lambdaconc]. It is the law in [aula:little]. A hundred photos a second, at 2 seconds each, call for 200 environments.

## The noisy neighbour may be you
The wall between customers gets all the attention. A 2018 study found a problem on the inside. Liang Wang and others started many functions from one account and measured the network each one got. On the AWS of that year, when 20 functions shared the same machine, each had 19 times less network than when alone [@wang2018, p. 142]. (The paper writes the value in megabytes per second, and Hellerstein's text repeats the same digits in megabits [@hellerstein2019, p. 3]. The ratio of 19 does not depend on the unit, which is why we keep to it.) The platform packed the same customer's functions together to make better use of the space.

Today's quota page states a value per environment, 625 megabits per second, and lets you ask for more [@lambdacotas]. The 2018 number is no longer any use. The question it teaches still is: **what does each copy get when there are a thousand copies?** A test with one photo measures the function alone. The migration measures the function in company. Before trusting "2 seconds per photo", measure with 80 at once, which is how it will work.

## The limits age, and the decision ages with them
The first pass warned that the numbers change. You can show by how much. The middle column is the 2019 picture in the Berkeley report [@jonas2019, p. 5]. The right-hand one is the quota page, read on 29 December 2026 [@lambdacotas], and the pricing page [@lambdapreco].

| Lambda | 2019 | 29 December 2026 |
|---|---|---|
| Maximum time per run | 15 minutes | 30 minutes |
| Maximum memory | 3 GB | 10 GB |
| Smallest slice charged | 100 milliseconds | 1 millisecond |
| Preparation charged | in some cases, until 2025 | always |

The fourth row comes from the 2025 notice [@lambdainit]. The first three improved for users. The fourth got worse. A decision record that says "it does not fit in a function" needs to say **which number** did not fit and on what date, so that someone can reopen it. That is the subject of [aula:adrvivo].

Other providers have limits in different places. On Azure, the current plan sets no maximum time, but a reply over HTTP has to come out within 230 seconds [@azurefunc]. On Cloud Run, each request can last up to 60 minutes [@cloudruncotas]. "Serverless has a 15-minute limit" was a sentence about one product, in one year.

## When one function calls another and stands waiting
Sandro is thinking of splitting: one function receives the photo and calls another, which recognises the bird. The first waits 5 seconds for the second. Both are running, and **both are charged**. Each program is right. The bill doubled at the seam.

Ioana Baldini and others showed that this is not carelessness. They list three wishes: treating each function as a closed box, being able to use a composition of functions as if it were a function, and not paying twice. On a platform that only reacts to events, the three do not fit together. One of them gives way [@baldini2017]. We read the abstract, not the proof.

The most common way out is to take the wait out of the program: the first function leaves a notice in the queue and ends. The second starts later. There is no double charge, and in exchange nobody sees the whole path in one place. Who conducts and who follows along is the subject of [aula:sagatempo].

## The dependency lives in the services around it
Paloma read "code that talks to one provider's services" and asked how much of that is a problem. The function itself is a small program. In Eismann's sample, 82% of the applications had five functions at most, and only 12% used no ready-made service around them [@eismann2021, p. 6]. Interviews and questionnaires by Philipp Leitner and others reach the same picture: the function works as **glue** between services that already exist [@leitner2019].

```svg alt="Four stacked layers, from the one that changes least to the one that changes most when you switch provider: the bird rule, the event format, queue and files, permissions and deployment" legenda="Read from top to bottom. At the top, what comes along in the move. At the bottom, what has to be redone. The rule that recognises the bird belongs to the team; the permissions belong to the house."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="14" width="372" height="50" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="28" y="35" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">the rule that recognises the bird</text><text x="28" y="55" font-size="15" fill="#34d399" text-anchor="start">comes along</text><rect x="14" y="72" width="372" height="50" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="93" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">the event format</text><text x="28" y="113" font-size="15" fill="#6aaeff" text-anchor="start">adapts</text><rect x="14" y="130" width="372" height="50" rx="9" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="28" y="151" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">queue, files and database</text><text x="28" y="171" font-size="15" fill="#facc15" text-anchor="start">swap and test</text><rect x="14" y="188" width="372" height="50" rx="9" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="209" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">permissions and deployment</text><text x="28" y="229" font-size="15" fill="#fb8b8b" text-anchor="start">redo</text></svg>
```

Vladimir Yussupov and others tested it in practice. They took four cases, kept small on purpose, from one provider to another, among three. Even so, they stumbled on several kinds of tie [@yussupov2019]. Later they proposed a way of assessing portability before the move: list each service used, give it a score for equivalence at the destination and add up with weights [@yussupov2020, p. 462].

One attempted repair is to write against a library that hides the provider. Di Mo and others studied that with file storage, in seven functions, and with classes of students [@mo2023]. We saw only the abstract, which does not give the results. The question it leaves is worth keeping: the extra layer also has to be loaded at each start.

The lesson's recommendation is modest. Do not hide the whole provider. **Separate the rule from the seam.** The function that recognises the bird receives an image and returns a name, and does not know what a queue is. Another, ten lines long, reads the house's event and calls the first. Moving house means rewriting the second. It is the same separation as in [aula:hexagonal], and it also pays off in testing, which now runs on Sandro's computer, with no cloud account. The rest of the discussion is in [aula:lockin].

# quebre
## The cap has three addresses, and each protects something
The first pass set a limit of 80 functions and saved the database. It remains to say **where** that number lives, because there are three places in AWS and they fail in different ways.

| Where | What it protects | What it lets through |
|---|---|---|
| On the account, 1,000 per Region by default | the platform | one function of yours takes the others' places |
| On the function, reserved concurrency | the database, and the function itself | the reservation comes out of what the others can use |
| On the queue, maximum concurrency | the database, from one source only | another source calls the same function from outside |

The second has no extra charge and does two things at once: it guarantees up to 80 places and forbids the 81st [@lambdaconc]. The third accepts from 2 to 1,000, and the documentation asks that it never exceed the second, so that the queue does not hand over what the function will refuse [@lambdasqs].

The first produces an accident nobody connects to the migration. The observatory has another function, which tells the council when someone photographs an injured bird. On the day of the 5,000 photos, the migration took the account's 1,000 places. The notice about the injured bird was refused. Nothing in its code had changed, and nothing on its dashboard explains it. **A cap on the noisy function protects all the others.** The idea is that of a ship's compartment, in [aula:breaker].

There is also a detail the first pass left out. With an AWS queue in front, functions do not leap from zero to 1,000. They begin with 5 readings at once and grow by up to 300 a minute, to a ceiling of 1,250 [@lambdasqs]. The database with 100 connections still falls, only at around the 19th second, because $5 + 300 \times 19/60 = 100$. A ten-second test would have passed.

The price of the cap is time. At 2 seconds per photo, 63 rounds take 126 seconds: the last volunteer waits about two minutes. With a cap of 40, she waits more than four. Whoever chooses the number is choosing that wait, and it is worth showing both columns to Paloma before deciding.

## The cap is also the brake on the wallet
A limit on runs tends to be discussed as protection for the database. It is also the only brake that acts **at once** on the bill. A 1 GB function costs about 0.06 dollars per hour switched on, at the list price. So:

- with the account's cap, 1,000 at once, the most you can spend on running is 60 dollars an hour, 1,440 a day;
- with the cap of 80, it is 4.80 an hour, about 115 a day.

A budget alert warns. The cap **prevents**. The sum leaves out requests, logs, network and the other services, so the real number is higher.

This gains importance when the spending is provoked. Daniel Kelly and others, in Ireland, named the attack that brings nothing down and drains the money: **denial of wallet**. In a service that grows without limit, too many requests do not take the site off the air. They become an invoice [@kelly2021, p. 4-5].

Their example is almost the observatory's: a function that makes thumbnails of photos sent by the public. Increasing the image from 1,080 to 8,640 pixels a side took the average time from 0.38 to 9.9 seconds [@kelly2021, p. 20]. The sender chooses how much you pay. The authors calculate that a thousand machines, each making 2,000 requests an hour, would cost about 40 thousand dollars in a month [@kelly2021, p. 20]. We redid the sum at today's price and got about 36 thousand.

Two caveats. In 2021, they knew of no public attack of that kind, and the calculation is a simulation. And the remedy has a bad side the paper itself points out: when you set a limit, denial of wallet goes back to being denial of service. **You choose which of the two you would rather suffer.** For the observatory, refusing photos for an afternoon is better than a bill of 36 thousand. For a hospital, perhaps not.

A bill by use also runs away with no attack at all. In early 2022, a security specialist told how he paid over 11 thousand Australian dollars above normal in about a month. One of his files passed 15 GB, the limit of the service that copied it around the world, and each download began to come straight from the cloud [@cdncusto2022]. It was not a function. The mechanism is the same: a price by use, a limit nobody remembered and no warning. His first repair was an alert on volume, not on money, because volume changes earlier.

Limit the size of the photo before the function starts. It is the cheapest defence, and many configurations lack it.

## The function that wakes itself up
Sandro wants a thumbnail of each photo. The function reads the photo from the folder, saves the thumbnail **in the same folder** and ends. The folder announces that a file has arrived. The function wakes up to make a thumbnail of the thumbnail.

If each run saves one file, the chain grows one link at a time. If it saves two, the thumbnail and a watermarked copy, it doubles on each turn. AWS watches for chains like that and cuts them at around the 16th run [@lambdarecursao]. With two saves, that gives, per photo, by the lesson's own sum,
$$ 1 + 2 + 4 + \dots + 2^{15} = 2^{16} - 1 = 65{,}535 \text{ runs.} $$

One test photo costs some 2 dollars and looks like a small scare. The 5,000 from the migration give 327 million runs and close to 11 thousand dollars, if nothing else holds them back. At 1,000 at once and 2 seconds each, that would take more than seven days. The cap from the previous section, once again, buys time for someone to notice.

The automatic protection has three gaps written in the documentation itself. It sees only some services: if a DynamoDB database is in the middle of the circle, it does not cut. It depends on the version of the library used in the function. And the email notice may take up to three and a half hours [@lambdarecursao]. The design repair is older than the cloud: **input and output in different places**.

## The outage that was not yours, and the queue that was left for last
On 13 June 2023, Lambda failed in part of the Virginia Region. The cause was a defect that appeared only when the front fleet passed a size never reached before. Requests with someone waiting returned to normal in almost two hours. The accumulated queue took almost two more to empty [@aws2023]. AWS's own sign-in, console and support also stumbled, because they used Lambda inside.

On 19 and 20 October 2025, the origin was different. Two automations that updated addresses got in each other's way, and the address of one of the Region's databases was left empty. The database came back in under three hours. Lambda had problems, with spells of improvement, between 11.51 p.m. and 2.15 p.m. the next day, Pacific time: a window of **14 hours and 24 minutes** [@aws2025]. Both accounts come from the company itself.

The second has a sentence that changes the observatory's design. Short of capacity, AWS **deliberately reduced** queue readings and calls with nobody waiting, to give priority to those with a person at the screen. The design with a queue, praised in this lesson, was sent to the back. It is a reasonable choice by the provider, and queue users need to know about it.

Three questions with numbers follow.

1. **How long does the queue keep things?** If it is less than 15 hours, that day would lose photos.
2. **How many photos pile up, and how long does it take to empty them with the cap of 80?** Coming back from an outage is the biggest peak of the year.
3. **What is still worth doing after 14 hours?** The thumbnail is. The notice about the injured bird is not.

A machine of your own in the same Region would suffer too: on that day, starting new machines failed for hours, although those already running carried on [@aws2025]. That difference favours those who leave something on. Scale to zero depends on being able to **start**, and starting is precisely what tends to be missing on a bad day.

## Savings of 95%, savings of 90%, and in opposite directions
Whoever looks up prices finds famous cases on both sides. They are worth reading through the interest of the one telling them.

| Case | What it says | Who tells it |
|---|---|---|
| MindMup, 2016 to 2017 | moved to functions; cost per user about 66% lower [@adzic2017, p. 4] | one of the authors works at the company |
| Yubl, 2016 | moved to functions; estimated saving over 95% [@adzic2017, p. 4] | the team that did it; the company closed the same year |
| Prime Video's video monitoring, 2023 | left functions; infrastructure over 90% cheaper [@su2023, p. 3] | the team itself, quoted in a review |
| Unkey, 2025 | left functions; replies 6 times faster [@unkey2025] | the company, which now sells hosting |

All four can be true at the same time. The theorem of the peak and the mean explains the contrast. Yubl had peaks of up to 70 times the normal and kept spare machines for them [@adzic2017, p. 4]. The video system processed without a break, passed images from piece to piece through storage charged per access, and jammed at about 5% of the expected load because of the service that coordinated the steps [@su2023, p. 3]. Unkey checks keys on every request its customers receive, which is high, steady volume with every millisecond counted.

Take care with the video case. The original text no longer opens at its old address, and what we have is a review that sums it up. And the review treats the change as a return from microservices to a single program. What became expensive there was the **seam**, as much as the function.

Unkey says what it missed, and the list teaches: memory that survives between requests, and gathering many records before sending them. Without that, it built pieces around the functions to make up for it. The same text says that the old version, in functions, is still up while its use falls, because it costs almost nothing. **The company that left serverless uses serverless to say goodbye.**

::: debate Does serverless work out cheaper?
**It does**, say Adzic and Chatley, because idle time stops costing. Berkeley adds that comparing only the price per minute is a mistake. In 2019, a function cost 7.5 times the smallest equivalent machine, but included a spare copy, scaling and monitoring [@jonas2019, p. 20].

**It does not**, say Hellerstein and others, when the work is heavy on data. They trained the same model both ways: in functions, it took 21 times longer and cost 7.3 times more [@hellerstein2019, p. 4]. The machine used had the data next to it, and the function fetched it from afar on each turn.

**The Unesp dissertation** puts both in one table: 10 million runs of a small function cost less in functions than in a container at all three providers and in both regions tested [@canhizares2024, p. 81-82]. It is a short load, with 512 MB, the case in which the function usually wins.

**In the lesson's reading**, none of them measured the same thing. The answer depends on three numbers of yours: peak divided by mean, how long a run spends waiting and how many hours of people the machine asks for.
:::

## The simulator that was out by more than three times
Many studies on cold starts use a simulator: they take a record of calls, apply a keep-alive rule and count how many starts there would be. The usual assumption is a keep-alive of 10 minutes and one request per environment. Did anyone compare that with what happened?

Dhanda did, for one day in one Huawei region. The usual model predicted 7,113 starts. The platform recorded 24,205. Worse: there was almost no relation between the functions the model thought cold and those that were. Changing 10 minutes to 61 seconds corrected most of the error [@dhanda2026, p. 3 of the manuscript].

And the learned rule from Azure, which looked so much better? In that record, its advantage over the 10 minutes depended on **a single customer**. Without them, the rule did worse [@dhanda2026, p. 6 of the manuscript]. The author concludes that those data cannot settle the question.

Treat the finding with the same rigour. It is a manuscript without peer review, published days before this reading, about one day in one region of one provider. The author himself states that an AI tool wrote the code, including the code for the checks. What it does show well is more general: **a simulator needs to be compared with the world before it chooses a rule for you**. Your team's cost spreadsheet is a simulator. Has anyone compared it with the invoice?

## A bill that the yearly budget does not understand
Paloma has to write a number for next year. With a machine, the number is 12 times the monthly fee. With functions, it depends on how many photos arrive. The Berkeley report already pointed to that discomfort: organisations approve budgets once a year, and paying by use clashes with that custom [@jonas2019, p. 20]. In Brazil there is the exchange rate as well, because the list price is in dollars.

The way out is not to promise one value. It is to hand over three.

| Line | How to work it out | Observatory, per month |
|---|---|---|
| Expected | average volume times duration and price | 20 US cents, covered by the free allowance |
| Bad, and possible | the year's biggest day, repeated for a month | about 5 dollars, with 5,000 photos a day |
| Impossible to exceed | cap on runs, 24 hours a day | about 3,500 dollars |

The third line is the one that reassures or alarms. If 3,500 is unacceptable, the cap is too high for the money, even if the database can take it. A cap of 5 would lower the line to some 216 dollars and make the migration take half an hour. Whoever approves the budget understands that trade better than any explanation of cold starts. The table counts running only; logs, network and storage get lines of their own. The rest of the practice is in [aula:finops].

## The house would save 157 thousand, and two areas were against it
An institute runs language exams. Four times a year, tens of thousands of people arrive in the same minute; the rest of the time, almost nobody. It is the case described by the peak and average theorem. The institute, the people and the numbers in this scene are fictional, in thousands of pounds a year.

| Pocket | Fixed servers | Functions | Difference |
|---|---|---|---|
| Infrastructure (Dagmar) | 420 | 60 | −360 |
| Exams product (Hermes) | 0 | 150 | +150 |
| Hours for Hermes's team to operate it | 0 | 52.8 | +52.8 |
| **Institute** | **420** | **262.8** | **−157.2** |

Edite, the architect, took the last line to the meeting. She expected applause. Dagmar asked whether security had been heard. Hermes thought it was too soon. Both objections were technical, and neither mentioned what was worrying the person who raised it.

Edite read the table again, one line at a time, with the question that was missing: what happens to **this** person in January?

- **Dagmar** loses 360 of budget. At the institute, the size of the budget sets how many people an area may have. Two of her five posts would go under review. The saving was built with her help, and the reward would be redundancies.
- **Hermes** has a limit of 1,100, and his team's bonus depends on staying within it. The new bill breaks the limit by almost 14%. He would be punished for accepting the project that saves the house money.
- **Hermes's team** gains 40 hours a month of tasks that nobody called work.
- **Edite** is judged by the total saving. She was the only one in the room for whom the table held nothing but good news.

### The wrong pocket has a name
In public health it is called the **wrong pocket problem**. J. Mac McCullough describes it this way: one body pays for an initiative, and the benefit appears in another's budget. The department that prevents a case of measles does not receive what the health insurer no longer has to spend. So programmes that pay off for society lose funding [@mccullough2019].

The text is an opinion article, and not a measurement. The author lists ways out, such as sharing the cost with those who benefit or merging budgets, and warns that perhaps none will suit every case. Carrying the idea inside a company is our step, and it has one advantage: here both pockets have the same boss. The remedy that governments struggle to apply fits into a one-hour meeting.

### Move the money along with the bill
Edite came back with three options.

The first was approval by order of the board. Quick, and it would teach Dagmar that helping to save costs posts. The second was to keep the bill in Infrastructure. Nobody would lose anything, and the people writing the code would not see the spending they cause. The ceiling and the size of the photo, both subjects of this lesson, would go back to being somebody else's problem.

The third moves the budget with the expense: in the first year, 202.8 leaves Dagmar's budget and enters Hermes's, hours included. That leaves 157.2. Half returns to the institute. The other half, 78.6, stays with Dagmar for a year, to replace the network in the exam rooms, which she had been requesting for three.

That was the one chosen, and it has real losses. Hilda, the director, announced to the board half of the saving she could have announced. In the second year, the two posts return to the agenda: the proposal bought time and an open conversation, and not a guarantee. Edite had to say this to Dagmar in plain words. If there were a decision to make people redundant, the directors lead it, with the people department and the legal team.

The question about security was still on the table. Edite treated it as what it also was, a good question: two permissions were far too wide.

**One step up.** A principal never takes only the total: she takes the table by pocket, and talks to each owner before the meeting. A director recognises, in both refusals, the rule that she signed. A budget that shrinks for whoever saves and a bonus that punishes whoever receives the expense form a very efficient system, and what it produces is people defending servers that run for nothing.

::: exercicio Before you show the total
A bookshop is going to replace a server in the technical area with functions paid for by marketing. The house saves 30 thousand a year; marketing starts spending 20 thousand. Write the conversation you would have **with the head of marketing**, in up to six sentences, before the general meeting.
:::
::: solucao
One version: "On Thursday I will propose a change that saves the bookshop 30 thousand and puts 20 thousand on your bill. I came to tell you first because, as it stands, you pay for a saving that shows up somewhere else. I will ask for the budget to come with it, from the technical area to yours, in the first year. In the month of the book fair, the spending may double, and you are the one who sets the ceiling. Does that get in the way of a target of yours that I do not know about? If the budget does not come, I will recommend waiting myself."

**Marking, from 0 to 5.** Says what lands on her bill, with the amount (1). Separates the house's gain from the effect on the area (1). Proposes that the budget follow the expense (1). Shows the bad month and who controls the ceiling (1). Asks, and says what you will do if the condition fails (1).
:::

## Five tests that run with no cloud account
The complaint about testing tools appears in interviews with people who use functions [@leitner2019]. Much of what this lesson has told, however, can be tested on Sandro's computer, because the defects are in the program and in its assumptions.

| Test | How to do it | What it reveals |
|---|---|---|
| The same photo twice | call the function twice with the same number | a report counting two birds |
| Two people, one environment | call it with Iracema and then with Rui, without restarting the program | a name left over from the previous photo |
| Death halfway | interrupt right after saving and before reporting | work repeated or lost |
| Eighty together | run 80 processes against a local database with 100 connections | a connection that is not given back |
| The enormous file | send an image ten times larger | time and memory nobody had foreseen |

The second is the one hardly anyone writes, because the testing tool restarts everything each time, for hygiene. Here hygiene hides the defect. What you cannot test at home is the platform: the real start, the keep-alive and the network. For that there is the first month in production, with a low cap and someone watching.

## Who is left with what came off the bill
Scale to zero takes the bill for silence away from the user. The silence still costs someone. The provider keeps environments half ready, and their energy exists. Rohan Basu Roy and others show that the carbon attributed to a function changes with the method used to count that idle time, and ask for a standard [@roy2024]. We read the abstract. The consequence is direct: "serverless is greener" does not yet have an agreed measure to support it.

There is another transfer, inside the company. Before, whoever operated machines was a team with a name. With functions, the person who writes the code now answers for caps, permissions, failure queues and the invoice, often without anyone having said so out loud. Leitner's interviews already recorded the complaint about testing and deployment tools [@leitner2019]. "There is nobody to operate it" was the reason for the choice at the observatory. The honest sentence is: **the one who operates now is Sandro, in smaller doses**. Write that into his work plan.

::: limite When not to use it
**The person waits, and every millisecond counts.** Payment authorisation is the interview example. If you do use it, pay for the reservation and measure the tail.

**The work is steady and the peak is low.** The theorem has already answered.

**The program needs memory that lasts, or a lot of conversation between parts.** That is the territory of Hellerstein's criticism.

**The team cannot explain its own system.** Forty functions glued by events hide the flow more than a single program does. Consider [aula:monolito] first.
:::

# agora
## From the sheet of photos to the examining board
None of these exercises needs a cloud account. Paper, a calculator or Python on your own computer solves them all.

::: exercicio Count again, with a different keep-alive
Use the arrivals on the sheet, minutes 0, 2, 3, 40, 41 and 90. (a) How many cold starts are there with a keep-alive of 5 minutes? And of 45? And of 60? (b) Now suppose the photos from minutes 40 and 41 arrive **together**, at minute 40, and each environment handles one at a time. How many starts are there with a keep-alive of 15?
:::

::: solucao
(a) The pauses are 2, 1, 37, 1 and 49 minutes, and the first photo is always cold. With 5, the pauses of 37 and 49 exceed it: 3 starts. With 45, only the one of 49 does: 2. With 60, none: 1. From 5 to 15 nothing changed, and from 45 to 60 it did. **The gain from keeping longer depends on there being pauses in that range.**

(b) Two photos together call for two environments, and both are off: 2 starts at minute 40, plus the one at minute 0 and the one at 90. That is 4. The total number of photos is the same.
:::

::: exercicio The half-hourly routine
A checking function runs every 30 minutes. The platform keeps it for 6. The start takes 3 seconds, and the work, 1. (a) What fraction of the running bill is the start? (b) Someone proposes calling it every 5 minutes to "keep it warm". Does the bill go up or down? (c) What do you recommend?
:::

::: solucao
(a) Thirty is more than 6, so every call is cold. That is 3 seconds out of 4: **75%**.

(b) Today there are 48 calls a day, at 4 seconds each: 192 seconds. Every 5 minutes makes 288 calls, warm, at 1 second: 288 seconds. **It goes up 50%.** And there are six times more requests to whatever it checks.

(c) Nobody waits for this routine, so the start is only a cost, and the cost is small. Leave it as it is, or shorten the 3 seconds by loading fewer things. Warming it would mean paying more to improve a number nobody feels.
:::

::: exercicio The break-even in your Region
Use the program's prices. A service has a mean of 1.2 simultaneous runs and a peak of 2. (a) What costs less in Virginia and in São Paulo, by the rule of the peak and the mean? (b) And if each run spends 80% of its time waiting for the database, and the container manages to use that wait in full?
:::

::: solucao
(a) $P/A = 2/1.2 \approx 1.67$. In Virginia the premium is 2.10, and 1.67 is lower: container. In São Paulo it is 1.22, and 1.67 is higher: function.

(b) If 80% is waiting, a fully occupied processor serves $k = 1/0.2 = 5$ runs. The effective premium in São Paulo becomes $1.22 \times 5 = 6.1$. As 1.67 is lower, the container wins there too. The word "manages" carries the sum: a program that handles one request at a time makes use of no wait at all. And the theorem assumes capacity that can be divided. With peak 2 and $k = 5$, a single container would be enough, and the second would exist in case of failure.
:::

::: exercicio Prove that the reservation may never pay
With $r$, $d$ and $o$ from the section on reservation, give the condition under which **no** occupancy $u \le 1$ makes the reservation cheaper. Check it in São Paulo.
:::

::: solucao
The reservation is cheaper when $r + du < ou$, that is, $(o - d)u > r$. If $o \le d$, the left-hand side is not positive and never exceeds $r > 0$. If $o > d$, the left-hand side grows with $u$, and its largest value is at $u = 1$: $o - d$. So no occupancy works exactly when $o - d \le r$, or $r + d \ge o$. In São Paulo, $0.0000066372 + 0.0000154867 = 0.0000221239$, more than $0.0000166667$. The condition holds, and the reservation is justified only by the wait it avoids.
:::

::: exercicio Can the queue withstand the outage?
The observatory receives 200 photos a day, half of them between 6 and 9 a.m. The functions are stopped for 14 and a half hours, starting at 5 a.m. The queue keeps things for 12 hours. Each photo takes 2 seconds, and the cap is 80. (a) Which photos are lost? (b) How long does it take to empty the queue? (c) What changes in the design?
:::

::: solucao
(a) It comes back at 7.30 p.m. A photo sent before 7.30 a.m. has been in the queue for over 12 hours and is gone. If the morning's 100 photos arrive evenly between 6 and 9, those from 6 to 7.30 are lost: about 50, plus the few between 5 and 6. They are the ones from Iracema, who sends early.

(b) At most 150 photos are left, which fit in two rounds of 80: **4 seconds**, plus the starts. The bottleneck was keeping, not processing.

(c) Lengthen the time the queue keeps things, which costs almost nothing at this volume, and give a warning when the oldest photo passes one hour. The second item is what makes someone find out at around 7 a.m., and not at 7.30 p.m.
:::

::: exercicio Draw the circle
A function is triggered by files in the "photos" folder. It saves the thumbnail in the "photos" folder, a record in the "logs" folder and, if there is an error, the original photo in the "photos" folder again. Which circles exist? Which of them does a test with a good photo **not** show?
:::

::: solucao
There are two. The thumbnail one appears in any test. The error one appears only when a photo fails, and then it repeats for ever, or until the platform's protection cuts it. The "logs" folder triggers nothing. The second circle is the dangerous one: it passes every happy-path test and makes its debut in production, with the first corrupted photo. Repair: thumbnails in another folder, and failures in a separate queue with an owner, as in [aula:dlq].
:::

## Qualifying question: the report that cannot wait
::: exercicio The Serra Clara laboratory cooperative
A fictional cooperative brings together 14 laboratories. A system receives examination images, extracts measurements and returns a preliminary report. Today it runs in always-on containers, in São Paulo. The finance management wants to "go serverless and pay only for what we use". Data from the last quarter, invented:

| Fact | Value |
|---|---|
| Images per month | 90 thousand |
| Processing time | 12 seconds, 9 of them calculation |
| Simultaneous runs, mean and peak | 0.4 and 22 |
| Memory per run | 3.5 GB |
| Cold start measured in a test | 11 seconds at the median, 38 at the worst in a hundred |
| Examinations marked urgent | 4%; promised within 60 seconds |
| Connections the database accepts | 60, with 35 used by other systems |
| Provider outages in the year, in the Region | 2, the longest of 6 hours |
| People looking after operations | half of one person's time |

The medical coordination fears cold starts. The technical team fears being "locked in". Finance quotes a company that saved 95%. Give a recommendation in up to a page and a half, with what was not measured.
:::

::: solucao
**More than one answer can be defended.** What sets a strong answer apart is using the right numbers for each fear.

*Check the table first.* Ninety thousand images of 12 seconds make 1.08 million seconds. A 30-day month has 2.592 million. The mean is $1.08/2.592 \approx 0.42$. The table is consistent.

*The price.* $P/A = 22/0.4 = 55$. The premium in São Paulo is 1.22 for runs that use the processor. Even with 25% waiting, which would give $k \approx 1.33$ and a premium close to 1.6, the peak is far higher. **The function wins with room to spare**, if today's containers are sized for the peak. If they already grow and shrink, the margin is smaller, and the answer has to ask about that.

*The coordination's fear.* A cold urgent examination takes, at the worst in a hundred, $38 + 12 = 50$ seconds. It fits in 60, with 10 to spare, **if there is no queue**. The queue is the real problem: the database has 25 free connections and the peak is 22. They fit, by three. A cap of 20 protects the database and creates waiting at the peak, and the urgent ones wait with the others.

*A defensible recommendation.* Functions for the 96% that are ordinary, with a queue and a cap of 15. For the urgent ones, a separate entrance, their own cap of 5 and one or two reserved environments, accepted as a cost, because in São Paulo the reservation does not pay for itself. A queue that keeps things for at least 24 hours. A manual plan for urgent cases during an outage, because 6 hours do not fit in 60 seconds in any design that depends on the same Region.

*Another, also defensible.* Keep two containers on for urgent cases and the ordinary load, and use functions only for what goes beyond that. It costs more in the silence and preserves a path that does not depend on starting anything on a bad day.

*What does not hold.* Quoting the 95% saving as a forecast: that case had peaks of 70 times and a different load. Refusing for fear of being "locked in" without saying to which services: the calculation of the measurements is a program of the cooperative's and leaves with it. Promising 60 seconds without separating the urgent ones.

*What was not measured.* What it costs today, including the half of one person's time. Whether today's containers scale. How many urgent cases arrive in the same minute as the peak. What takes up the 11 seconds of the start. Whether examination images may leave today's infrastructure, a question for whoever answers for data protection.

**Marking criteria (10 points).** Compares peak and mean with the Region's premium: 2. Separates urgent from ordinary with their own cap: 2. Adds start and work against the promise and treats the queue as a risk: 2. Respects the 25 connections: 1. Says what happens in an outage: 1. Lists what was not measured and what would change the decision: 2. An answer that only discusses "I like or dislike serverless" gets 3 at most.
:::

## A research plan that fits in one semester
**Question.** Did the spreadsheet that justified adopting functions match the invoice a year later?

**Why it is worth it.** The published cases are told by those who adopted or by those who left. We did not find, in this search, a study that compares the forecast with the bill across several organisations.

**Method.** Find 8 to 12 organisations, at least three of them public, that have the decision document and 12 months of invoices. For each, record the peak, the mean, the duration and the price assumed, and those measured. Redo the forecast with the measured values, one at a time, to find which assumption was furthest out.

**Measures.** Ratio of real bill to forecast. Share of the invoice that comes from running, requests, logs and network. Hours of people declared before and after.

**Threats.** Those who agree to take part tend to have a good story. The system changed during the year. Hours of people are remembered, not measured. The price changed, and the sum has to be redone with the one of the time.

# lembrar
## Seven years on, checking Berkeley's bets
The two groups of 2019 made bets. You can check some of them against what this lesson has read.

| Bet | What you see at the end of 2026 |
|---|---|
| Serverless computing will be the cloud's default [@jonas2019, p. 22] | It does not show in the data here: on one platform, at least half of the programs keep something on |
| Almost any program will cost the same or less [@jonas2019, p. 22] | It depends on the Region and on the peak, as the theorem showed |
| Short time and small memory limit too much [@hellerstein2019, p. 3-4] | The limits rose; the distance between function and data is still in the design |
| The path leads to the provider's services [@hellerstein2019, p. 3-4] | Yes: only 12% of the applications studied used none |

The reading in the right-hand column is the lesson's, and each row rests on one or two sources. It points to a trend: the borders have moved. The Berlin group speaks of "Serverless 2.0", with containers that live for days, serve many requests together and use the platform only for its straightforward deployment and its ability to grow [@akbari2026, p. 10]. AWS's pricing and quota pages already separate ordinary functions from others that run on machines in your own account or serve web pages [@lambdacotas; @lambdapreco].

Whoever decides today no longer chooses between "function" and "server". They choose a point on a ruler, and the three promises from the start of the lesson are the marks on it.

## A form for one function, to use on Monday
Choose the function that worries you most and fill this in with whoever wrote it and whoever pays. An empty line is the subject of the conversation.

| Field | Example from the observatory |
|---|---|
| Who waits at the other end? | A volunteer, in no hurry |
| Peak divided by mean | Over 50; measured by the hour, for a month |
| Premium in our Region, and date of the price | 1.22 in São Paulo; list of 10 December 2026 |
| Cold start of **this** function | About half of the photos; 4 seconds |
| Cap on runs, and what it protects | 80; the database, which accepts 100 |
| Most it can spend per day with that cap | About 115 dollars |
| Maximum size of what comes in | 15 MB; refused before the function starts |
| How long does the queue keep things? | 4 days; the longest outage we have seen lasted 14 hours |
| Input and output in different places? | Yes, two folders |
| Failed three times: where does it go, and who looks? | Separate queue; Sandro, on Mondays |
| What runs on the computer, without the cloud | The rule that recognises the bird |
| Until when is the language supported? | Date on the provider's page; reminder six months before |

The form has not been tested in a study. Each line answers a failure this lesson has told. The values belong to the fictional observatory, except the price and the length of the outage.

## Three signs that the choice has aged
- **Someone created a routine to keep the function warm.** The wait has become a problem, and the team is paying for it under the table. Compare it with the reservation, in the open.
- **The cap rose three times in the year with no new sum.** The peak became routine, and the mean moved closer to it. Redo the division.
- **The function works only together with four others.** They never scale separately or change separately. They are a single program, paid for in five starts.

## Moving along the ruler without rewriting everything
If the sum has turned, the shortest path goes through the separation between the rule and the seam.

1. **Isolate the rule.** The program that recognises the bird imports nothing from the provider. Test it on the computer.
2. **Write the second seam.** Ten lines that read from the same queue inside a container.
3. **Run both on the same queue** for a week, with the repeatable save from [aula:idem]. Whichever finishes first saves.
4. **Compare with the invoice, not with the spreadsheet.**
5. **Leave the function ready and idle.** It costs no running while it sleeps, and it is the cheapest way back there is.

The fifth step is what Unkey did without planning to. Scale to zero is a good place to keep a plan B.

## Open problems
::: aberto How long to keep, really
Dhanda shows that keep-alive rules have been compared under assumptions that do not match the platform he observed [@dhanda2026]. *Question:* are the rules still better when the simulator is calibrated, at other providers? *Data:* the IBM trace, which has detailed times. *Threat:* the record that is missing is precisely that of cold starts, which only the provider sees.
:::

::: aberto Forecasting the bill before publishing
Leonardo Rebouças de Carvalho, in a 2026 thesis at UnB in Brasília, trained neural networks to predict the time and cost of functions at several providers. He shows that concurrency and the particulars of each house change the result a great deal [@carvalho2026, p. 146]. *Question:* does the prediction hold six months later, when the house changes inside without notice? *Threat:* the model learns the behaviour of one period, and the period passes.
:::

::: aberto Who owns the carbon of silence
Roy and others ask for a common method for attributing the energy of keep-alive time [@roy2024]. *Question:* should the little-used function carry the cost of being ready, or does it belong to the platform? The answer is not technical. It decides who has an incentive to change.
:::

## What would make this lesson change its mind
The lesson argues that the choice comes from a ratio, peak over mean, corrected by waiting and by hours of people. Two results would overturn it. The first: organisations whose real invoices departed from this sum systematically, because logs, network and the surrounding services outweigh the running. It is plausible, and the video and Unkey cases point that way. The second: measurements showing that the hours of people do not fall, they only change teams. In both cases, "function or container?" would be the wrong question, and the right one would be **how many pieces the system has**.
