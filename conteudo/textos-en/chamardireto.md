# ideia
## Calling a function is a promise with four clauses
You have seen that the network adds waiting, conversion and a new way to fail. To decide when it is worth it, it helps to write down what an ordinary call delivers without anyone asking.

::: definicao A call in the same process
A **direct call** happens when the caller and the callee are in the same address space, the memory that a running program sees as its own. It guarantees four things:

- **The same memory.** The argument arrives as it is, with the type it has, and may even be the caller's own object.
- **The same fate.** If the program goes down, both go down. There is no case in which one carries on without knowing about the other.
- **The same version.** The two parts were released together.
- **The same transaction.** A single database operation can involve both.
:::

Crossing the network means giving up all four. Sometimes that is exactly what you want. Teams that need to release on different days are paying to be rid of the same version. Whoever isolates a reader of dangerous files pays to be rid of the same fate. The mistake this lesson fights is another one: paying without wanting to be rid of any of them.

## The inventors of the remote call wanted to hide it
In 1984 Birrell and Nelson published the construction that gave shape to the **remote procedure call**, known as RPC. Their stated aim was to make distributed computing accessible, with communication almost as convenient as a local call [@birrell1984, p. 41]. The rule that guided the design was to keep the behaviour of the remote call as close as possible to that of the local one. They took it so seriously that they decided **to offer no time limit**: a local call has no time-out, so the remote one would not have one either [@birrell1984, p. 43]. If the other side entered an infinite loop, the caller would wait for ever.

The authors were not naive. The same text says that RPC removes the unnecessary difficulties and leaves the fundamental ones: timing, the independent failure of the parts and the coexistence of separate environments [@birrell1984, p. 41]. They also measured the price. A remote call with no arguments took 1,097 microseconds at the median, and the same call made locally took 9 [@birrell1984, p. 57]. These were two machines on a lightly loaded network, and the difference was already more than a hundredfold.

## Ten years later, the reply: the difference is not one of speed
Waldo, Wyant, Wollrath and Kendall replied in 1994, in the laboratory version of the paper this lesson cites. Their thesis is that hiding distance is wrong in principle, and not for want of a fast machine. They separate four differences [@waldo1997, p. 53-58]:

| Difference | Can it be hidden? | Why |
|---|---|---|
| Waiting | In theory, yes | Machines improve, and tools show what to bring closer |
| Memory access | In theory, yes | It would mean controlling every access, including what the language offers |
| Partial failure | No | Nobody can tell whether the other side or the path to it went down |
| Concurrency | No | There is no shared referee to put the requests in order |

The sentence that sums up the section is worth keeping in paraphrase: a function may not end well, but it always ends in a way you can find out. In a remote call, there is no way to determine how much of the work was done.

Their best argument is a case. NFS, Sun's network file system, kept the same interface for opening, reading and writing local files. Two bad options were left. Either the network failure surfaced in programs that did not expect it and corrupted files, or the program froze until the server came back. No improvement to the implementation could solve it, because the defect was in the interface, designed for a world without partial failure [@waldo1997, p. 60-61].

::: debate Birrell and Nelson against Waldo and colleagues
Read side by side, the two works disagree less than their reputation suggests. Both list independent failure as a difficulty that does not go away. The divergence is about what the **appearance** of the call should do to the programmer. For the former, looking local attracts people and removes obstacles. For the latter, looking local teaches the wrong thing, because the code compiles without handling what matters.

History proved each of them right in part. The remote call form won and is everywhere. The decision to have no time limit did not survive: today, a call without one is treated as a defect. The lesson [aula:falhaparcial] shows what the lack of an answer lets you conclude. This assessment is the lesson's own.
:::

## The boundary in the code and the boundary on the network are two decisions
In 2023 a group at Google named the confusion behind many a pointless crossing. Small services mix the **logical boundary**, which says how the code is written, with the **physical boundary**, which says where it runs [@ghemawat2023, p. 110-111]. Those who want separate code end up with separate machines thrown in.

Once the two are separated, four cases appear, and not two:

- Separate modules, same process: the subject of [aula:modular].
- Separate modules, separate processes: services, with the price worked out in [aula:micro].
- Everything mixed together in the same process: the system nobody wants to touch.
- Everything mixed together, in separate processes: the worst of the four, because it keeps the coupling and adds the network.

This lesson's recommendation is to take the first decision always and the second only with a reason.

# imagine
## The letter shows the delay and hides the doubt
The picture of the two people at the table gets the absurdity right: there is an enormous effort to cover one metre.

It hides the worst part. At the table, if you ask and the person does not answer, you look at them. Are they asleep? Thinking? Gone? With the letter, the silence does not explain itself. The letter was lost on the way there, the person did not answer, or the reply was lost on the way back, and all three situations reach you in the same form. If the request was "pay the bill", sending another letter may pay it twice.

And it misleads on one point in the letter's favour. Sometimes you do not want to share the table. If the other person works with flammable products, a block of distance is protection.

# preveja
## "What goes into JSON comes out the same"
The lesson's program showed a `Decimal` that became a `float`. It is one case in a family. Before running it, say which of these six values come back identical from a round trip through JSON text.

```python rodar
import json
from datetime import date
from decimal import Decimal


def round_trip(value):
    try:
        return repr(json.loads(json.dumps(value)))
    except TypeError:
        return "refused: this type does not exist in JSON"


for value in [Decimal("0.30"), date(2026, 12, 26), (1, 2), {7: "seven"}, 0.1, None]:
    print(f"{value!r:<27} -> {round_trip(value)}")
```

Two come back, `0.1` and `None`. Two never even board, because the standard library refuses them. And two are the dangerous ones: the tuple comes back as a list, and the key `7` comes back as the text `'7'`. Nobody reports an error. The program that does `table[7]` after the trip will say that the key does not exist.

A more capable tool, such as FastAPI, converts the `Decimal` and the date instead of refusing them. That trades a visible error for a silent change of type, unless the other side declares what it expects.

## "A whole number loses nothing"
Account codes are often large whole numbers. This program is in JavaScript, the language of the browser that will receive the answer.

```js rodar
const account = "9007199254740993";
console.log("as a number:", JSON.parse(`{"account": ${account}}`).account);
console.log("as text:    ", JSON.parse(`{"account": "${account}"}`).account);
```

The last digit changed from 3 to 2. The JSON standard does not fix the precision of numbers. It warns that programs agree exactly on whole numbers between $-(2^{53})+1$ and $2^{53}-1$, because many readers store any number in the 64-bit binary format [@rfc8259]. Python would read the right value, and the defect would only show on the screen. **An identifier is not a quantity: it travels as text.**

## "Networks are slow, so services are slow"
This guess errs on the other side. A study of more than 10,000 remote methods at Google measured how much of each call's time was a tax paid to distance: queues, conversion, transport. On average, 2.0% of the total time [@seemakhupt2023, p. 504].

How can such a talked-about tax be so small? Because the calls there do a lot of work. In 90% of services, the median is 10.7 ms or more [@seemakhupt2023, p. 501]. A fixed tax weighs little on a large bill. In the 10% of methods that suffer most, by contrast, the median tax is 38%, and at the ninetieth percentile it reaches 96% [@seemakhupt2023, p. 504].

The useful question stops being "is the network slow?" and becomes "how much work does each crossing carry?". The next part turns that into arithmetic.

# rodar
## The ladder of distances, measured on one machine
Comparing numbers from different papers misleads, because the machines change. A 1993 work measured three distances on the same computer, a DECstation. An ordinary call took 0.10 microseconds. A call between two modules isolated by software, inside the same process, 1.11. The same round trip between two processes on the machine, through an operating system channel, 204.72 [@wahbe1993, p. 212].

```svg alt="Three bars on a multiplying scale: 0.10 microseconds for the function, 1.11 between isolated modules and 204.72 between processes on the same machine" legenda="Times measured on a DECstation, published in 1993. The scale is logarithmic: on an ordinary scale, the bottom bar would be two thousand times longer than the top one."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3">function in the same module</text><rect x="20" y="40" width="28" height="30" rx="5" fill="#34d399"/><text x="55.60000000000001" y="61" font-size="15" text-anchor="start" fill="#e6edf3">0.10 µs</text><text x="20" y="108" font-size="15" text-anchor="start" fill="#e6edf3">between isolated modules in the process</text><rect x="20" y="118" width="124" height="30" rx="5" fill="#facc15"/><text x="151.76971404837246" y="139" font-size="15" text-anchor="start" fill="#e6edf3">1.11 µs</text><text x="20" y="186" font-size="15" text-anchor="start" fill="#e6edf3">between processes on one machine</text><rect x="20" y="196" width="332" height="30" rx="5" fill="#fb8b8b"/><text x="344.22674510487985" y="217" font-size="15" text-anchor="end" fill="#0f1419">204.72 µs</text><path d="M48 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="47.60000000000001" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">0.1</text><path d="M140 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="139.60000000000002" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><path d="M232 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="231.6" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><path d="M324 232V244" stroke="#a9b7c6" stroke-width="2"/><text x="323.59999999999997" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><path d="M20 238H385" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">each long step multiplies by ten</text></svg>
```

Notice where the big jump is. It happens **before** any network: it is the change of process. Bershad and colleagues reached the same conclusion by another route, counting where the calls went in three operating systems. Only 3.0%, 5.3% and 0.6% of them left the machine [@bershad1990, p. 41]. The others were paying for a communication mechanism built for distance, without having any distance. Their remedy, a call between processes designed for the local case, brought the time down from 464 to 157 microseconds on the same equipment [@bershad1990, p. 39].

They also noticed the consequence for design. Because crossing was expensive, teams put parts that ought to have been isolated into a single process, trading safety for speed [@bershad1990, p. 37]. The price of the crossing decides the architecture, even when nobody writes that decision down.

The absolute values have aged. The order has not: call, process, network. You can check part of it on your own machine. The program compares adding up 200 prices with converting the same prices to text and back, with no network at all.

```python rodar
import json
from timeit import timeit

prices = [n / 4 for n in range(200)]


def direct():
    return sum(prices)


def with_trip():
    arrived = json.loads(json.dumps(prices))
    return json.loads(json.dumps(sum(arrived)))


quick = min(timeit(direct, number=200) for _ in range(5))
trip = min(timeit(with_trip, number=200) for _ in range(5))
print("same result:", direct() == with_trip())
print("converting costs more than the whole sum:", trip - quick > quick)
```

It does not show times, because each computer gives a different number. It shows what stays the same: for a small sum, **converting costs more than calculating**.

## The break-even point
Now the arithmetic that decides. A task takes $w$ in your process. On the other side, a machine $s$ times faster takes $w/s$, and the round trip costs $L$.

::: teorema Break-even point
With $s > 1$, sending the task away finishes sooner if, and only if,
$$ w > \frac{s}{s-1}\,L $$
With $s \le 1$ and $L > 0$, it never finishes sooner.
:::

::: demonstracao
Far away, the time is $L + w/s$. It is less than $w$ when $L < w - w/s = w\,(s-1)/s$. If $s > 1$, the factor $(s-1)/s$ is positive, and dividing by it keeps the direction of the inequality. If $s \le 1$, the right-hand side is zero or negative, and $L$ is positive, so the inequality is false.
:::

```python rodar
def break_even(round_trip_ms, times_faster):
    return round_trip_ms * times_faster / (times_faster - 1)


def far(work_ms, round_trip_ms, times_faster):
    return round_trip_ms + work_ms / times_faster


for times in (1.1, 2, 10, 100):
    print(f"machine {times:>4} times faster: breaks even at {break_even(1, times):.2f} ms of work")
for work in (0.05, 80):
    print(f"{work} ms here or {far(work, 1, 10):.3f} ms there, ten times faster")
```

Read the fourth line of the output: with a machine a hundred times faster, break-even is at 1.01 ms. The limit never falls below $L$. **No server is fast enough to make up for the crossing when the task is smaller than the crossing itself.** That is the case of the shopping total in this lesson.

The theorem also shows when the network pays off without argument: long tasks, with a machine that really is better. Training a model or converting a video belong here. And it is about the response time of one isolated task. If your machine is full, leaving it may be worth it even with $s = 1$, because the queue counts too. The lesson [aula:cauda] deals with that.

## How much of the gain comes from being close
The same Google group separated the effects in an experiment. They took a demonstration application with eleven services and ran it in three ways, always at 10,000 requests per second [@ghemawat2023, p. 114-115].

| Version | Processor cores used | Median response |
|---|---|---|
| Eleven services, common communication | 78 | 5.47 ms |
| Eleven separate components, with their own format and transport | 28 | 2.66 ms |
| All eleven in the same process | 9 | 0.38 ms |

The second row is the most instructive, because the components are still apart. The improvement of about two times in response comes from replacing the message format with one that assumes both sides have the same version. Being in the same process gives another seven times. Of the four clauses in the definition, two showed up on the clock: the same version and the same memory.

Read it with the brake on. It is a single demonstration application, in which each service does little work, and it was measured by the authors of the tool. By the break-even theorem, it is the setting in which the crossing weighs most. The study of 10,000 methods, at the same company, shows the opposite setting.

## The database that lives inside the program
The most common case of a pointless crossing may not be a service. It is a database. Raasveldt and Mühleisen measured what it costs to bring a whole table to the program that will analyse it, with the database and the program **on the same machine**. Sending the same data as plain text through a local channel took 10.25 seconds. The fastest database in the test took 101.22, and the slowest, 686.45. Connecting and running the query hardly counted: the time went into converting the result on one side and converting it back on the other [@raasveldt2017, p. 1022, 1024].

One way out was to change the format, and the column-based format they proposed was about ten times faster [@raasveldt2017, p. 1022]. The other was to remove the crossing. Raasveldt's doctoral thesis puts the database **inside the process** of whoever is analysing, and out of it came DuckDB, the database that the SQL examples in this course use [@raasveldt2020, p. 127].

The thesis is also worth reading for the bad news it reports. Turning a finished server into a library revealed what the separate process had been hiding [@raasveldt2020, p. 111-112]:

- Global variables made it impossible to open two databases in the same program.
- Memory never given back stopped being forgiven, because nobody restarts the server any more.
- A call that shut the server down on a serious error now shut down the program of whoever was using it.

And there is the price that does not go away: an embedded database that crashes takes its host with it, and only one client at a time reaches the data [@raasveldt2020, p. 25, 126]. It is the clause of the same fate, charged to a real product. For one person analysing their own data, the exchange is excellent. For a system with many clients writing, it will not do.

## Experiments that contradict each other, and why
Three comparisons between a single program and its divided version reach different results.

**Blinowski, Ojdowska and Przybyłek** built the same application in four versions. On one machine, the single version performed better. Making the machine larger was cheaper than multiplying it, and going beyond a certain number of copies made the result worse [@blinowski2022].

**Katole** found the opposite in an online shop: with 100 simulated users, the version in three services answered 25% faster on average, on the same machine [@katole2026, p. 3]. The paper itself points to an explanation that changes the reading: each service had its own pool of database connections, and the single version had one pool for everything [@katole2026, p. 3-4]. The division came with more resources. There were three repetitions per case, and the paper admits that statistical tests are missing. The experiment does not separate "dividing helps" from "more connections help".

**Cândido**, in a master's dissertation at the Federal University of Ceará, in Brazil, migrated a platform that runs tasks from mobile phones on a server. The first version, with each service in its own place, was so much slower that it made the product unviable. The investigation traced the cause to a pair of services that exchanged the task's data on the way in and on the way out. Put together again, the time returned to that of the single version [@candido2019, p. 71-72]. In the load test with 20 phones, however, the divided version won: three copies of the heavy part served 100% of requests, against 63.6% for the single version, which could not be multiplied [@candido2019, p. 76].

The third work reconciles the other two. Dividing was expensive where the conversation was intense and paid off where the load was uneven. **The right question is not how many services, but where the cut goes.** The next part answers that question with an algorithm.

# linhas
## Where to cut: the cut with the fewest crossings
Draw the parts of the system as points. Join two parts with a line and write on it how many times they call each other to serve one request. Separating the system into two processes means drawing a curve between the points. The cost is the sum of the lines it cuts.

::: definicao Cut between two processes
Given a graph with the parts of the system and a weight $c(u,v)$ of calls between each pair, a **cut** divides the parts into $A$ and $B$. Its cost is
$$ c(A,B) = \sum_{u \in A,\; v \in B} c(u,v) $$
the number of crossings per request.
:::

With no further condition, the best cut is not to cut: everything in one process costs zero. The division exists only because something forces it. One part needs a graphics card, another has to stay on the person's phone, a third processes dangerous files. These parts are **tied** to one side.

Harold Stone showed in 1977 that, with two sides, finding the best division is a maximum flow problem, with an efficient algorithm [@stone1977]. His model also includes the cost of running each part on each side. The program uses the shorter case, with the calls alone. The screen has to stay on one side, and the forecast, which needs another machine, on the other. The numbers are invented for the lesson.

```python rodar
import networkx as nx

calls = [
    ("screen", "order", 3),
    ("order", "price", 40),
    ("order", "stock", 25),
    ("price", "tax", 60),
    ("stock", "forecast", 2),
    ("price", "forecast", 1),
    ("order", "photo", 4),
    ("photo", "forecast", 6),
]
graph = nx.Graph()
for caller, callee, times in calls:
    graph.add_edge(caller, callee, capacity=times)


def crossings(groups):
    where = {part: g for g, parts in enumerate(groups) for part in parts}
    return sum(v for a, b, v in calls if where[a] != where[b])


parts = sorted(graph)
rest = [p for p in parts if p != "forecast"]
print("each part in a service:", crossings([[p] for p in parts]))
print("outside, only the forecast:", crossings([rest, ["forecast"]]))
cost, (near, far) = nx.minimum_cut(graph, "screen", "forecast")
print("best separation:", cost, "| outside:", sorted(far))
fixed = graph.copy()
fixed.add_edge("order", "screen", capacity=10_000)
cost, (near, far) = nx.minimum_cut(fixed, "screen", "forecast")
print("with the order tied to the screen:", cost, "| outside:", sorted(far))
```

```svg alt="Seven parts joined by lines carrying the number of calls. A yellow curve separates photo and forecast from the rest and cuts three red lines, with weights 4, 2 and 1" legenda="The thicker the line, the more calls. The yellow curve crosses only thin lines, the red ones, which add up to 7."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><path d="M50 60L140 120" stroke="#94a3b8" stroke-width="2.2"/><circle cx="95.0" cy="90.0" r="12" fill="#0f1419"/><text x="95.0" y="95.0" font-size="15" text-anchor="middle" fill="#e6edf3">3</text><path d="M140 120L60 210" stroke="#94a3b8" stroke-width="5.3"/><circle cx="100.0" cy="165.0" r="12" fill="#0f1419"/><text x="100.0" y="170.0" font-size="15" text-anchor="middle" fill="#e6edf3">40</text><path d="M140 120L200 205" stroke="#94a3b8" stroke-width="4.1"/><circle cx="170.0" cy="162.5" r="12" fill="#0f1419"/><text x="170.0" y="167.5" font-size="15" text-anchor="middle" fill="#e6edf3">25</text><path d="M60 210L60 292" stroke="#94a3b8" stroke-width="7.0"/><circle cx="60.0" cy="251.0" r="12" fill="#0f1419"/><text x="60.0" y="256.0" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><path d="M200 205L335 170" stroke="#fb8b8b" stroke-width="2.2"/><circle cx="286" cy="191" r="12" fill="#0f1419"/><text x="286" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">2</text><path d="M60 210Q250 300 335 170" fill="none" stroke="#fb8b8b" stroke-width="2"/><circle cx="172" cy="249" r="12" fill="#0f1419"/><text x="172" y="254" font-size="15" text-anchor="middle" fill="#fb8b8b">1</text><path d="M140 120L270 60" stroke="#fb8b8b" stroke-width="2.3"/><circle cx="188" cy="98" r="12" fill="#0f1419"/><text x="188" y="103" font-size="15" text-anchor="middle" fill="#fb8b8b">4</text><path d="M270 60L335 170" stroke="#94a3b8" stroke-width="2.5"/><circle cx="302.5" cy="115.0" r="12" fill="#0f1419"/><text x="302.5" y="120.0" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="8" y="43" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="50.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3">screen</text><rect x="98" y="103" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140.0" y="125.5" font-size="15" text-anchor="middle" fill="#e6edf3">order</text><rect x="18" y="193" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="60.0" y="215.5" font-size="15" text-anchor="middle" fill="#e6edf3">price</text><rect x="158" y="188" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="210.5" font-size="15" text-anchor="middle" fill="#e6edf3">stock</text><rect x="18" y="275" width="84" height="34" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="60.0" y="297.5" font-size="15" text-anchor="middle" fill="#e6edf3">tax</text><rect x="228" y="43" width="84" height="34" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="270.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3">photo</text><rect x="293" y="153" width="84" height="34" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="335.0" y="175.5" font-size="15" text-anchor="middle" fill="#e6edf3">forecast</text><path d="M196 14C214 70 236 130 256 180S290 280 318 326" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><text x="330" y="320" font-size="15" text-anchor="start" fill="#facc15">cut: 7</text></svg>
```

Follow the four lines of the output.

1. **Each part in a service: 141 crossings per request.** This is the "one box, one service" design.
2. **Only the forecast outside: 9.** It looks like the best possible, because it alone needed to leave.
3. **Best separation with no other condition: 3.** Everything leaves except the screen. It makes sense for a screen on the phone and the rest on the server.
4. **With the order tied to the screen: 7.** The photo goes along with the forecast, although it did not have to. It talks more to the forecast than to the order.

The fourth line is the lesson. **The right boundary may take along a part that had no reason of its own to leave.** Anyone deciding part by part does not see that.

The model is blind to three things, and you need to look on its behalf. Calls of different sizes count the same, which you correct by weighing in bytes. The chance of two parts changing together does not appear, and it may matter more than time, as the lesson [aula:coesao] discusses. And the cut assumes that the calls do not change, when a good batch interface brings 40 down to 1.

With three or more mandatory sides, the good fortune ends: the problem becomes NP-hard as soon as there are three, although there is an approximation guaranteed to stay within $2 - 2/k$ times the optimum, for $k$ sides [@dahlhaus1994]. With the few dozen parts of an ordinary system, you can test the options the team would take seriously.

## What the other side does not know
Conversion gets the bad name, but the most expensive losses are not about format.

**The version.** During a gradual release, new and old copies of the service answer at the same time. Ghemawat and colleagues cite a study of more than a hundred serious failures in eight well-known systems, in which two thirds came from the interaction between versions, and propose replacing the whole application at once, with each request served from start to finish by a single version [@ghemawat2023, p. 110, 113]. In a direct call, that already happens with no effort. The original study was not read for this lesson.

**The repetition.** Birrell and Nelson already gave each call a number so that the other side could discard repeated ones [@birrell1984, p. 50]. Waldo and colleagues tell the sad version: a queue that does not accept a request identifier will process things twice whenever someone repeats for lack of an answer, and no better implementation will fix it, because a field is missing from the interface [@waldo1997, p. 58-59]. For every remote operation, their question is: what happens if the client repeats it with the same arguments?

**The transaction.** In the same process, issuing the invoice and reducing the stock fit in one database transaction. Apart, they become two, and consistency turns into a protocol. That is the subject of [aula:saga].

## The interface that serves both places serves both badly
The temptation is to write a single interface and decide later where it runs. Waldo and colleagues show why that fails. If you design it as local, it ignores network failures and breaks when it becomes remote. If you design it as remote, every local use carries time limits, identifiers and errors that will never happen [@waldo1997, p. 57]. Their advice is to have two interfaces, which may share the same implementation [@waldo1997, p. 62].

That is the design of this lesson and of its neighbour [aula:bordafina]. The core offers functions, with rich types. The remote edge offers something else: fewer, larger operations, with a request identifier, a time limit and errors of their own.

| Aspect | Local interface | Remote interface |
|---|---|---|
| Size | Many small functions | Few operations, in batches |
| Arguments | Domain objects | Plain data, with a version |
| Error | Exception | Answer, refusal or silence |
| Repeating | Nobody thinks about it | Planned for, with an identifier |
| Time limit | None | Mandatory |

# quebre
## The service that telephones itself
The option "call the HTTP route itself" was refused in this lesson's decision because of its cost. There is a worse reason: it can lock up.

A server answers with a fixed number of workers, which are threads or processes. The report occupies one worker and asks for the total through a route on the same server. That second request needs another worker. The program imitates the situation with a group of threads. Each report asks its own group for a total and only frees its slot after the answer. The `Barrier` makes every report take its place before any of them asks, which is the worst case; without it, the result would depend on how fast the machine is. We count how many totals come out in one second.

```python rodar
from concurrent.futures import ThreadPoolExecutor, wait
from threading import Barrier, Event, Semaphore


def answered(workers, reports):
    queue = ThreadPoolExecutor(max_workers=workers)
    asked, release = Semaphore(0), Event()
    all_busy = Barrier(reports)
    totals = []

    def report():
        all_busy.wait()
        totals.append(queue.submit(sum, [1, 2, 3]))
        asked.release()
        release.wait()

    for _ in range(reports):
        queue.submit(report)
    for _ in range(reports):
        asked.acquire()
    ready = len(wait(totals, timeout=1).done)
    release.set()
    queue.shutdown()
    return ready


for workers, reports in [(1, 1), (2, 1), (4, 3), (4, 4)]:
    ready = answered(workers, reports)
    print(f"workers {workers}, reports {reports}: totals answered {ready}")
```

With one worker and one report, nothing comes out. With four workers, three reports work and **four stop everything**. No program is in error. They are all waiting for a slot that will exist only when somebody finishes.

::: teorema How many nested requests fit
A server has $w$ workers. Each external request occupies one of them and makes, in sequence, internal requests to the same server, without letting go of the slot. If at most $w-1$ external requests are active at the same time, the system always moves forward. If $w$ are active and all are already waiting for an internal answer, it never moves again.
:::

::: demonstracao
With at most $w-1$ external requests, there is at least one worker that none of them occupies. That worker takes internal requests from the queue. An internal request waits for nobody, so it finishes, frees the slot and answers. Hence, as long as there is an internal request in the queue, one finishes, and the corresponding external one moves forward.

With $w$ external requests waiting, all the slots are held by those who wait. An internal request starts only if a slot opens, and a slot opens only if an external request finishes, which requires a completed internal request. Neither can come first.
:::

The cruelty lies in the number. In testing, with one user, there is a worker to spare and everything works. In production, the lock-up appears at the first peak, exactly when $w$ reports coincide. A time limit unties the knot, at the cost of failing every request involved. The direct call removes the possibility: the total is calculated in the slot the report already has.

```svg alt="Four slots taken by reports that are waiting. Below, in the queue, four totals with arrows pointing up and no free slot" legenda="Each report waits for the total below it, and each total waits for one of the slots above. Nobody can take the first step."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">four workers, all of them busy</text><rect x="14" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="56.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">report 1</text><text x="56.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">waiting</text><rect x="110" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="152.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">report 2</text><text x="152.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">waiting</text><rect x="206" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="248.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">report 3</text><text x="248.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">waiting</text><rect x="302" y="40" width="84" height="60" rx="9" fill="#3d1d1d" stroke="#fb8b8b" stroke-width="2"/><text x="344.0" y="66.0" font-size="15" text-anchor="middle" fill="#e6edf3">report 4</text><text x="344.0" y="85.0" font-size="15" text-anchor="middle" fill="#e6edf3">waiting</text><rect x="14" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="56.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 1</text><path d="M56 170L56.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(56.0 111.0) rotate(-90.0)"/><rect x="110" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="152.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 2</text><path d="M152 170L152.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(152.0 111.0) rotate(-90.0)"/><rect x="206" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="248.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 3</text><path d="M248 170L248.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(248.0 111.0) rotate(-90.0)"/><rect x="302" y="170" width="84" height="44" rx="9" fill="#3d3413" stroke="#facc15" stroke-width="2"/><text x="344.0" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3">total 4</text><path d="M344 170L344.0 111.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(344.0 111.0) rotate(-90.0)"/><text x="200" y="238" font-size="15" text-anchor="middle" fill="#facc15">queue: each total needs a free slot</text></svg>
```

The same design appears under different names: two services that call each other in a circle, or a database connection requested by someone who already holds another from the same pool.

## The direct call's own defects
Defending the direct call means showing where it fails. The first clause, the same memory, cuts both ways.

```python rodar
import json

table = {"P1": (10, 12)}
loose_table = {"P1": [10, 12]}


def weights_as_text(code):
    return json.loads(json.dumps(loose_table[code]))


def weights_direct(code):
    return loose_table[code]


weights_as_text("P1").append(999)
print("changed the answer as text:", loose_table["P1"])
weights_direct("P1").append(999)
print("changed the direct answer: ", loose_table["P1"])
try:
    table["P1"].append(999)
except AttributeError:
    print("a tuple cannot be changed: ", table["P1"])
```

The caller added a weight to the **answer** and changed the **core's table**. Through the HTTP route that would not happen, because the answer would be a copy. Replacing a service with a direct call can therefore create a defect that did not exist. The defence is to hand over values that do not change, such as tuples and frozen data classes, or a copy made on purpose.

The other three clauses have a cost too:

- **The same fate.** A library that exhausts the memory brings everyone down. The POSTGRES database ran users' extension code inside its own process, and the risk was known. Wahbe and colleagues showed a middle way, with software isolation in the same process, which added between 1.7% and 5.7% to the time of four queries. The estimate for separate processes lay between 18.6% and 38.6% [@wahbe1993, p. 212].
- **The same version.** Correcting the report means releasing the core.
- **The same transaction.** A transaction that grows too large holds database locks for longer.

There is also scale. If one part needs ten times more machine than the rest, everything grows together. That is what limited the single version in the Ceará experiment.

## A case of going back: when the reasons did not exist
Istio is a program that manages communication between services. Its control centre was born as a set of small services and, less than three years after launch, was brought together into a single program. Mendonça, of the University of Fortaleza, and three people from Google explain why [@mendonca2021, p. 18-19]:

- **Separate release?** All the parts were installed together, by the same team.
- **Separate scale?** A single function dominated consumption. Separating the others saved nothing.
- **Security isolation?** Breaking into any one of the parts caused almost the same damage.

The boundaries between modules stayed in the code. Only the network ones went. It is the distinction between logical and physical boundaries, seen from inside a real project.

The authors say where the mistake came from: they knew similar services inside their own company and confused their experience of operating them with that of whoever would install the product [@mendonca2021, p. 20]. The reason existed, somewhere else.

::: limite How much a success story weighs
The Istio case is told by people linked to the project. A 2023 review looked for accounts of returning to a single program and found four companies, with cost as the most common reason. Of the 29 texts gathered, almost all came from outside the scientific literature, and the authors say it is too early to speak of a trend [@su2023, p. 2, 5]. Those who went back and regretted it, or who divided and were satisfied, have less reason to write. Use these cases to learn **which questions to ask**, and not to estimate odds.
:::

## The service someone would have to stop having
At Istio, the same team looked after everything. When the network boundary coincides with a team's boundary, removing the first disturbs the second. The scene is composite and fictional, and the numbers are made up.

At a printing company, the `calendar` service works out the day each item in an order will be ready. A single program calls it: the budget. It makes one call per item, 52 for a typical school order, at 170 milliseconds each. The screen takes close to 9 seconds to open. Priscila, from budgets, proposes bringing the calculation in as a library, in the same process.

Valter, who leads the three people responsible for `calendar`, replies: "you will lose independent releases". He repeats it in three meetings.

### What the objection carries with it
Priscila asks the Istio question: how many times was `calendar` released on its own last year? It was 3 out of 41. For her, the matter is closed, and Valter's insistence looks like vanity.

There are two things she doesn't know. The first is technical: in March, the printing presses' system, written in another language, will need the same dates. A Python library is no use to it. Valter mentioned this once, in the middle of a long sentence, and nobody wrote it down.

The second he would only say in private. Two years ago, creating this service earned him his promotion. His team exists, on the organisation chart, because a service with that name exists. If it becomes another team's library, what happens to three people?

### Losing a place costs more to those who had more
Jennifer Marr and Stefan Thau studied what happens to performance after a loss of standing. Among baseball players, those of high standing got worse, and those of low standing didn't. A group experiment pointed the same way. In another, giving people the chance to reaffirm their own worth restored the quality of their work [@marr2014]. We read the abstract. Baseball is not architecture, and the study doesn't entitle anyone to say "Valter reacts like this because he lost status". It is useful for planning: if the proposal takes something from a respected person, what remains theirs has to be on paper, and has to be true.

| Path | Gains | Loses |
|---|---|---|
| A single call, with all 52 items | the screen opens in under 1 second, and nothing changes owner | the server, the time-out and the on-call rota remain, for one client |
| A library, and the end of the service | no crossing, no on-call | in March, someone rebuilds the edge in a hurry |
| A library now; in March, a thin remote edge over it, if the other system confirms | each kind of call where it is needed | Valter's team changes tasks, and budgets now release together with it |

The first deserves respect. It settles Priscila's complaint in two days, and it can be chosen with a clear conscience. Whoever turns it down should say why. Here, the reason is the on-call rota: eleven night calls in the year, for a calculation that would fit in the program that uses it.

Edna, who manages both teams, chooses the third, and does a part that Priscila couldn't do. She talks to Valter before the meeting, in private. The team still owns the calculation and its rules. Two of the three move, in April, to the printing press integration. The service disappears from the organisation chart. "Does this count against me in my review?", he asks. Edna replies that she doesn't know yet, and will bring the answer within a week, in writing. She does: closing the service counts as a delivery.

The screen opens in half a second. Priscila gains speed and an obligation: when the calculation changes, she is the one who releases it. Valter still thinks the March edge should have come first. He may be right.

::: exercicio Propose the end of a service to its owner
You have good numbers for bringing another team's function inside your program. Write the first message to whoever looks after it, in up to six sentences.
:::
::: solucao
One version: "Valter, the budget makes 52 calls to `calendar` per order and takes 9 seconds. I see two ways out: one batch call, or the calculation as a library, with the rules still yours. The second removes the on-call rota and also removes the service, and I know that is no small thing. I don't want to take it to Edna without understanding what I can't see. Who else will need these dates in the next six months? And what would have to stay with your team for the second to make sense?"

**Marking, from 0 to 5.** Shows the problem with a number (1). Brings the alternative that keeps the service, without caricature (1). Says what the other person loses (2). Asks about future uses (1). Don't promise a role or a position you can't guarantee: that is a conversation for whoever manages, and the message loses a point if it does.
:::

**One step up.** A principal separates three questions that arrive together: where the code runs, who releases it and whose it is. A director looks at the list of promotions from the last four years. All of them cite something created, and none cites something closed. She paid for services, and she got services.

# agora
## Exercises, from a warm-up to a qualifying exam

::: exercicio 1. Which clause are you buying out of?
For each separation, say which of the four clauses the team wants to be rid of, or whether there is none: (a) the reader of PDFs sent by strangers runs in another process; (b) the delivery cost calculation becomes a service "to keep things tidy"; (c) the payment module becomes a service because another team releases it every week; (d) the forecast runs on a machine with a graphics card.
:::
::: solucao
(a) The same fate: a malicious file must not bring down or break into the rest. Another process on the same machine already solves a good part of it. (b) None. A module with a clear boundary gives the tidiness without the network. (c) The same version. (d) None of the four, strictly speaking: it is an equipment requirement, which forces the separation and loses all four. It is worth checking with the break-even theorem whether each call carries enough work.
:::

::: exercicio 2. Batch against break-even
Each item takes 0.2 ms in your process and 0.02 ms on a machine ten times faster. The crossing costs 3 ms. Does sending one item pay off? From how many items in a single call does it pay off?
:::
::: solucao
One item: $3 + 0.02 = 3.02$ ms against $0.2$. It does not pay off. With $n$ items together, the condition is $3 + 0.02n < 0.2n$, or $n > 3/0.18 \approx 16.7$. From 17 items upwards. The batch works because it shares the crossing among many items. The sum ignores the size of the message, which grows with $n$, so the real value is a little higher.
:::

::: exercicio 3. Deeper nesting
Now each request passes through $d$ levels inside the same server, and each level holds a worker while it waits for the next. The last level waits for nobody. With up to $k$ external requests active, how many workers guarantee that the system never locks up?
:::
::: solucao
A request holds, while waiting, at most $d-1$ workers, because the last level works without waiting. In the worst case, $k(d-1)$ workers are blocked. With $w \ge k(d-1)+1$, there is always one free or working, and the system moves forward. With $w \le k(d-1)$, there is an order of arrival in which all $w$ slots are held by those who wait, and it locks up. For $d = 2$, the formula gives $w \ge k+1$, the lesson's theorem. The value grows with the product, so deep circles between services call for slack that nobody sets aside.
:::

::: exercicio 4. Including the cost of running
In Stone's model, each part has a different running cost on each side. Show how to turn this problem into an ordinary minimum cut.
:::
::: solucao
Create two special points, $a$ and $b$, one for each side. For each part $u$, add a line from $u$ to $a$ with weight equal to the cost of running $u$ on side $b$, and a line from $u$ to $b$ with weight equal to the cost of running it on side $a$. If $u$ stays with $a$, the line to $b$ is cut, and you pay the cost of running on $a$, as intended. The other case is the same. The lines between parts keep the cost of the crossings, in the same unit. The total weight of the cut is running plus communication, and the minimum cut between $a$ and $b$ is the optimal division. A part tied to $a$ gets a line of enormous weight to $a$, like the `10_000` in the program.
:::

::: exercicio 5. Qualifying level
A paper states: "we migrated from a single program to eight services, and the median response fell by 30%, so services are faster". (a) Give three rival explanations. (b) Design an experiment that separates them. (c) Say which result would make you accept the conclusion.
:::
::: solucao
(a) More resources: eight pools of connections, memory and threads in place of one, as in Katole's work. Rewriting: the new code corrected bad queries. Isolation of contention: a slow operation stopped occupying the threads of the others, which a limit per operation would do in the single program.

(b) Compare four versions with the **same code**: single with the original resources; single with the combined resources of the eight; single with separate limits per operation; eight services. The same load, a random order, dozens of repetitions, with confidence intervals for the median and for the tail. The same code in different places is what the prototype by Ghemawat and colleagues allows [@ghemawat2023, p. 111-114].

(c) The eight services would have to beat the second and third versions, under more than one load. If they beat only the first, the cause is the resources. And the conclusion would still be limited to similar applications, with calls of the same size.
:::

## A small, feasible research plan
**Question.** In open applications with several services, how far is the current cut from the cut with the fewest crossings?

**Method.** Choose five to ten demonstration applications that record the calls between services. Run a fixed load, build the graph with counts and bytes, mark the parts tied to one side with a written justification, and compute the minimum cut. Compare it with the existing cut.

**Data.** Crossings and bytes per request, in the current design and in the computed one.

**Threats.** Demonstration applications are divided to teach, and not to produce, so they exaggerate the problem. The choice of tied parts is a judgement: ask two people and report where they disagree.

**What would change this lesson's conclusion.** If the existing cuts were already close to the minimum, the advice to measure before dividing would have little practical effect.

# lembrar
## What is under debate
**Can distance be decided later?** Ghemawat's group proposes writing a single program in components and letting the runtime choose which stay together [@ghemawat2023, p. 111]. It is, almost word for word, the vision that Waldo and colleagues attacked in 1994: write without thinking about place, and adjust afterwards [@waldo1997, p. 50-51]. The new proposal answers one part of the criticism, that of versions, because it replaces everything at once. The other part, that of partial failure, it does not answer, and the paper itself admits that the fundamental problems remain with the programmer [@ghemawat2023, p. 115]. This cross-reading is the lesson's. The test for any tool of this kind is to ask what the function returns when the other side disappears.

**What the crossing costs at scale.** At Google, remote communication consumed 7.1% of all the processor cycles measured, with compression as the largest share [@seemakhupt2023, p. 507]. An earlier study at the same company reached almost 30% by adding up a wider set of low-level tasks [@kanev2015]. In the retrospective its authors published later, that set also includes allocating and copying memory, which exist in any program [@kanev2023, p. 1]. The two numbers do not contradict each other, because they count different things. Before quoting a "tax", look at what went into it.

::: aberto Is going back as cheap as separating?
Freire, in a doctoral thesis at the University of Fortaleza, diverted internal calls to services with almost no change to the original code, so that it was possible to go and come back, and tested it on two applications [@freire2021]. The review by Su, Li and Taibi found few accounts of returning and asked for comparative studies [@su2023, p. 5]. **Open question:** how much of the cost of going back comes from the code, and how much from data that has already been separated? **Possible method:** follow projects that went back, counting the weeks spent on code, on data and on operations. **Threat:** only those that managed it appear.
:::

## What to take to your next design review
- Which clause are we willing to lose, and what does it buy?
- How much work does each crossing carry? Compare it with the time of the crossing itself.
- Does any route of ours call another route of ours?
- Is what the answer hands over a copy, or the core's own object?
- If the other side does not answer, what does the person see?
