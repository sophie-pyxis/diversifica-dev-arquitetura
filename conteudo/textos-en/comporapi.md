# ideia
## Composing is doing a join with no database to help
When the three pieces of data lived in one database, the home screen was a query. The database chose the reading order, guaranteed that everything came from the same moment and, if something failed, returned a single error. With three services, that work did not vanish. It moved, and nearly always without anyone announcing it.

::: definicao Response composition, in this lesson
A screen asks for a function $Q$ of data that belongs to distinct services $S_1, \dots, S_n$. The **composer** calls the owners, joins what came back and returns $Q$ or part of it. It does not store the data and does not decide the owners' business rules. Whoever designs it signs three contracts:

1. **Deadline:** how long it waits.
2. **Gap:** what it returns when something did not come, and how it says so.
3. **Moment:** from what instant the data it joins is.
:::

The first pass dealt with the first two. The third was left in one phrase, "the three values may be from slightly different moments", and it is the one that causes most surprise in production.

Chris Richardson, who named the pattern, describes it in two lines: a composer calls the owning services and does the join in memory. He lists as a benefit that it is a direct way to query and, as a drawback, that some queries would join large sets in memory [@richardson]. Size is a real limit. This lesson argues that there are two others, less often cited: **certain questions have no partial answer worth having**, and **certain sums have no moment**.

## The partial answer has a vocabulary, and it fits in a table
Database engineers took this decision seriously before microservices. Willis Lang, Rimma Nehme, Eric Robinson and Jeffrey Naughton started from a practical annoyance: cloud customers who split a table across hundreds or thousands of databases and wanted to query the whole. Even with each one working 99.9% of the time, a query over a thousand pieces would nearly always meet one that was down [@lang2014, p. 1]. They propose that, in some cases, it is better to return and **explain** the partial result than to try to avoid it.

To explain it, they separate two questions [@lang2014, p. 2-3]:

- **How many rows?** The result may be complete, have rows **missing**, have **extra** rows or both. The extra rows they call phantoms.
- **Are the values right?** A value read from its owner is credible. A value **calculated** over incomplete data no longer is.

Apply it to Banco Alameda's screen on the day investments did not arrive:

| What the screen shows | Rows | Values |
|---|---|---|
| List of accounts and cards | Missing: the funds are not there | Right |
| "Your total: 840" | One, as ever | **Wrong** |
| "You do not invest yet. Start today!" | **Extra**: the offer should not exist | Right, and out of place |

The first line is the honest partial answer. The second is the defect that the first pass mended. The third is the most treacherous: nobody added anything up, no value is wrong, and the screen tells someone with 5,000 invested that they have nothing. The error was born from a question with a "not" inside. I come back to it with a proof.

## "I do not know", "there is none" and "does not apply" are three answers
The empty field carries at least three meanings. The person has funds and we could not read them. The person has no funds. The account is of a kind that does not allow funds. The program that returns `null` for all three has thrown away the information the screen needed.

The discussion is old. Maristela Ribas Biazzi devoted her master's dissertation at the Universidade de São Paulo to it in 1993: a review of the ways to represent empty values in the relational model, to query them and to interpret negative facts, with a proposal for a system that treats them correctly [@biazzi1993].

Healthcare had to settle this in a standard, because there the error hurts. HL7 FHIR, used to exchange medical records, has a list of reasons why a list may be empty. Among them: nil known, not asked, withheld for privacy, unavailable and not yet started. The definition of the first is exemplary. "Nil known" is a positive statement, made by someone after investigating, and **not** the default position of a computer that lacks the information [@fhir2023]. Replace "computer" with "composer" and the sentence serves as a rule for any screen.

Leonid Libkin, from the University of Edinburgh, gave the matter a criterion that applies directly to screens. An answer can err in two ways. It can **hide part of the truth**, leaving out something that was certain. Or it can **state what is not certain**. He takes sides: the second is worse, it is a lie, while the first omits [@libkin2016, p. 2-3]. And he shows that SQL, with its three-valued logic, commits both. The repair he proposes is to carry the "unknown" to the end of the calculation, instead of turning it into "false" along the way [@libkin2016, p. 3].

That is this lesson's rule. **The unknown has to cross the whole composer and reach the screen under its own name.** Every `or 0`, every `or []` and every `false` by default is a point where it becomes a statement.

```svg alt="Three distinct states lead to three phrases: there is none leads to start investing; I do not know leads to not available now; does not apply shows nothing. Below, zero or null for all three makes the screen pick a phrase at random" legenda="At the top, each state has its own phrase. At the bottom, what happens when the three arrive looking the same."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="10" y="14" width="186" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="103" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">there is none</text><text x="103" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">nothing invested</text><path d="M196 43H217" stroke="#34d399" stroke-width="2.5"/><path d="M226 43l-12 -7v14z" fill="#34d399"/><text x="234" y="48" font-size="15" text-anchor="start" fill="#e6edf3">“Start investing”</text><rect x="10" y="90" width="186" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="103" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">I do not know</text><text x="103" y="134" font-size="15" text-anchor="middle" fill="#a9b7c6">the service was silent</text><path d="M196 119H217" stroke="#facc15" stroke-width="2.5"/><path d="M226 119l-12 -7v14z" fill="#facc15"/><text x="234" y="124" font-size="15" text-anchor="start" fill="#e6edf3">“Not available now”</text><rect x="10" y="166" width="186" height="58" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="103" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">does not apply</text><text x="103" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">account without it</text><path d="M196 195H217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M226 195l-12 -7v14z" fill="#a9b7c6"/><text x="234" y="200" font-size="15" text-anchor="start" fill="#e6edf3">(nothing appears)</text><path d="M10 246H390" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="10" y="260" width="186" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="103" y="284" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0 or null</text><text x="103" y="304" font-size="15" text-anchor="middle" fill="#a9b7c6">for all three</text><path d="M196 289H217" stroke="#fb8b8b" stroke-width="2.5"/><path d="M226 289l-12 -7v14z" fill="#fb8b8b"/><text x="234" y="284" font-size="15" text-anchor="start" fill="#fb8b8b">the screen picks</text><text x="234" y="304" font-size="15" text-anchor="start" fill="#fb8b8b">a phrase at random</text></svg>
```

## Who composed before, and what they solved
Three lineages arrived at the same place.

**Querying over the internet.** In 2002, Vijayshankar Raman and Joseph Hellerstein wanted to join sources of very different speeds in one query. Instead of waiting for the complete row, their system delivered the row with some fields filled in and completed it later [@raman2002, p. 1]. One of their decisions deserves copying: what has been shown never needs to be **taken back** later [@raman2002, p. 4]. The screen only gains information.

**Web service composition.** In the 2000s, Brazilian research gave the subject a good deal of attention. Bruno Kuehne, at the USP campus in São Carlos, built a system in 2015 to compare approaches to automatic composition. One of the results is that the kind of load weighs on the choice: the best approach in one situation is not the best in another [@kuehne2015]. Automatic selection of services hardly caught on in industry, and that observation still holds.

**Fetching data in large sites.** Simon Marlow and colleagues described in 2014 the library that Facebook used for rules that read from many sources. The program is written as if it were sequential, and the library joins requests to the same source, does in parallel whatever depends on nothing and stores what it has already read [@marlow2014, p. 1]. The stored data brings a gain beyond speed: two parts of the screen that ask for the same balance receive the **same** balance.

## Neighbours that share the subject
**[aula:bancoserv]** explains why the data is apart. **[aula:bff]** and **[aula:gateway]** discuss where the composer lives. **[aula:cauda]** works out what happens to slowness as calls grow, and **[aula:breaker]** protects against the sick dependency. **[aula:descarte]** decides what to switch off under load. **[aula:leituramodelo]** keeps the ready-made copy that replaces composition when it stops being enough.

This lesson keeps the join itself: the order, the time budget, what can still be stated when a part is missing and from what moment the result is.

# imagine
## What the newspaper gets right and where it misleads
**Where it is right.** The decision about the weather forecast was taken before five. Had it been taken at five, with the printers waiting, someone would have made up "sunny". The reserved space is part of the decision too: the reader knows what is missing because the hole has the size and the title of the story.

**Where it misleads.** The paper comes out once. The screen can fill in the late part two seconds later. That is a resource and a risk: a reader never sees the page change while reading, and the person using the app sees the button slide down at the moment they were about to touch it.

**What it hides.** The stories in the paper do not talk to one another. The balance and the investments do: the same money can leave one and enter the other while the composer reads both. In the paper, it would be the same person appearing in the photograph on page 2 and in the one on page 5, in different places, at the same hour.

**Who does not appear.** Someone at the paper needs to know that the forecast failed **again**, for the fourth time this month. If the note exists only for the reader, the newsroom gets used to the hole.

# preveja
## "In parallel, the slowest one counts" holds only when nobody waits for anybody
The first pass's question had the three calls leaving together. Banco Alameda's next screen has no such luck. Balance and card need the customer number, which comes from the profile. The offers depend on the card limit.

Before looking, choose: does the screen take 260, 430 or 700 milliseconds?

```python rodar
parts = {
    "profile": (80, []),
    "balance": (120, ["profile"]),
    "card": (260, ["profile"]),
    "offers": (90, ["card"]),
    "investments": (150, []),
}


def end(name):
    ms, before = parts[name]
    return ms + max((end(a) for a in before), default=0)


def path(name):
    before = parts[name][1]
    if not before:
        return [name]
    return path(max(before, key=end)) + [name]


print("sum of everything:", sum(ms for ms, _ in parts.values()))
print("slowest call:", max(ms for ms, _ in parts.values()))
last = max(parts, key=end)
print("real wait:", end(last), "via", path(last))
print("within 400 ms:", [p for p in parts if end(p) <= 400])
```

It is **430**. The sum would give 700, and the slowest call, 260. Both intuitions miss. What counts is the **critical path**: the longest sequence of calls in which each waits for the one before. Here, profile, card and offers. Investments, at 150 ms, is not on it, and speeding it up changes nothing.

```svg alt="Bars over time. Profile runs from 0 to 80, card from 80 to 340 and offers from 340 to 430, forming the critical path. Balance ends at 200 and investments at 150. The deadline line is at 400" legenda="The yellow bars wait for one another and decide the wait. The blue ones have slack and can slip a little without changing the wait."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="116" y="57" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">profile</text><rect x="126" y="40" width="47" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="93" font-size="15" text-anchor="end" fill="#e6edf3">balance</text><rect x="173" y="76" width="70" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="116" y="129" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">card</text><rect x="173" y="112" width="151" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="165" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">offers</text><rect x="324" y="148" width="52" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="116" y="201" font-size="15" text-anchor="end" fill="#e6edf3">investments</text><rect x="126" y="184" width="87" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M359 30V224" stroke="#fb8b8b" stroke-width="3"/><text x="352.558" y="24" font-size="15" text-anchor="end" fill="#fb8b8b">deadline: 400 ms</text><text x="380" y="252" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">430</text><text x="126" y="252" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><rect x="14" y="266" width="20" height="14" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="42" y="279" font-size="15" text-anchor="start" fill="#facc15">critical path</text><rect x="196" y="266" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="224" y="279" font-size="15" text-anchor="start" fill="#6aaeff">has slack</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M126 51H173V123H324V159H376"/></circle></svg>
```

With a deadline of 400, the offers stay out, although their call takes only 90. They pay for their place in the queue. Three possible repairs, from the cheapest to the dearest: send the customer number on entry, and the profile leaves the path; ask the card service to return the limit along with another answer; or accept that offers arrive later.

In large companies the path is not evident even to those who built it. Michael Chow and colleagues rebuilt it at Facebook from the logs that already existed, without instrumenting everything afresh. They saw that the balance between server, network and device varies a great deal from request to request, and that in some the server has slack to spare: delaying it hardly changes the person's wait. In others, every millisecond of the server shows up in full [@chow2014, p. 3]. **Before speeding up a service, see whether it is on the path.**

## "Each one meets its target, so the screen does too"
This forecast fails with official numbers. In Brazil's Open Finance, an app may, with the person's consent, show on a single screen the balances they hold at several banks. The Central Bank publishes what each bank has to deliver. In the API Manual, version 7.0, high-frequency endpoints must answer within 1,500 ms 95% of the time, every day. Long-run availability must be 99.5%, as a 90-day moving average [@bcb615, p. 11-12 and 14].

Suppose they all meet the target **exactly** and that slowness is independent. How many screens are ready in 1.5 seconds?

```python rodar
print(" banks  all in 1.5 s       all up")
for n in (1, 3, 5, 10):
    quick, up = 0.95**n, 0.995**n
    print(f"{n:6}  {quick:13.0%}  {up:11.1%}")
```

With five banks, **about one screen in four** waits longer than 1.5 seconds, with nobody breaking the rule. With ten, four in ten. The sum is this lesson's. The independence assumption is debatable, and in practice many banks answer well below the target. The direction does not change: the target of each part is not the target of the whole. Lesson [aula:cauda] shows what p99 each part would need.

The manual also fixes at **fifteen seconds** the longest wait for whoever is asking [@bcb615, p. 15]. It is a technical limit between institutions. Copy the fifteen seconds onto the screen and the person is left watching a spinning wheel because of their slowest bank. The screen's deadline is another number, and it is yours.

## "Three parts at 99%, independent"
The first pass's challenge multiplied the availabilities and warned that the sum assumes independent failures. How much changes if they are not?

All three calls go through the same login. If it falls, all three fall. With the login working 99.9% of the time, the screen that demands only the balance sits at $0.999 \times 0.999 = 99.8\%$. That is 86 minutes down a month, not 43. **Half of the screen's downtime comes from a part that is not on the list of parts.** The bounds that hold for any dependence are proved in [aula:sincassinc].

The AWS documentation calls the product a rough estimate for the opposite reason: dependencies usually exceed what they promise [@awsdep]. The two caveats push in opposite directions, and the way out is the same. Use the sum to compare designs, and measure the screen to know the number.

## "The faster, the better" forgets what the person came to do
The fourth common forecast is that the person wants the whole screen as soon as possible. Fiona Nah studied how long people tolerate waiting for a page when looking for information and came to about 2 seconds, with more patience when something shows that the work is moving [@nah2004]. The number is old, it comes from an abstract that we read, and the second half is the one that helps here. Composition has an advantage the single query never had: it can show **something true** before it has everything.

Only "something" is not anything at all. Whoever opens the app in the supermarket queue wants to know whether there is money. If the balance arrives in 120 ms, their task is done, and the other 280 are free. If the offers arrive first, they look at an advertisement while the queue moves. Before arguing over milliseconds, write down the order in which the parts are **useful**. It is rarely the order in which they become ready, and sometimes the best thing to do with the fastest part is to hold it back.

# rodar
## The deadline is a time of day, and each call receives what is left of it
"A deadline of 400 ms" looks like a number to set on each call. Set that way, it multiplies. See the same chain under both readings: the screen's server works for 60 ms and calls the card service; card waits 150 in a queue, works for 40 and calls limits; limits needs 300.

```python rodar
def screen(deadline, stages, fixed=None):
    now = 0
    for name, work, queue_wait in stages:
        left = deadline - now
        limit = left if fixed is None else fixed
        start = now + queue_wait
        end = min(start + work, now + limit)
        wasted = max(0, end - max(start, deadline))
        note = f", {wasted} ms wasted" if wasted else ""
        print(f"  {name}: limit {limit}, stops at {end}{note}")
        now = min(end, start + work)


stages = [("BFF", 60, 0), ("card", 40, 150), ("limits", 300, 50)]
print("each with its own limit of 500 ms:")
screen(400, stages, fixed=500)
print("each receives what is left of 400 ms:")
screen(400, stages)
```

In the first block, each uses its own limit of 500. None is exceeded, and the limits service works until millisecond 600. The person received the screen at 400. **Two hundred milliseconds of machine time produced an answer that nobody read.** In the second, each receives what is left, and limits stops at 400.

```svg alt="Two scenarios. With a fixed limit, the limits service works from 300 to 600 ms, and the 200 after the deadline line are wasted. When what is left is passed on, it stops at 400" legenda="Blue is work before the deadline. Red is work after the person already has the screen."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">fixed limit of 500 ms each</text><text x="76" y="53" font-size="15" text-anchor="end" fill="#a9b7c6">BFF</text><rect x="84" y="36" width="30" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="83" font-size="15" text-anchor="end" fill="#a9b7c6">card</text><rect x="189" y="66" width="20" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="113" font-size="15" text-anchor="end" fill="#a9b7c6">limits</text><rect x="234" y="96" width="50" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="284" y="96" width="100" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="113" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">wasted</text><path d="M284 32V130" stroke="#facc15" stroke-width="3"/><text x="14" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">passes on what is left</text><text x="76" y="195" font-size="15" text-anchor="end" fill="#a9b7c6">BFF</text><rect x="84" y="178" width="30" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">card</text><rect x="189" y="208" width="20" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="76" y="255" font-size="15" text-anchor="end" fill="#a9b7c6">limits</text><rect x="234" y="238" width="50" height="22" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><path d="M284 174V272" stroke="#facc15" stroke-width="3"/><text x="388" y="292" font-size="15" text-anchor="end" fill="#facc15">400 ms: the screen has gone out</text></svg>
```

The gRPC documentation separates the two ideas. A **deadline** is an instant on the clock; a **timeout** is a duration. Whoever receives a request and makes another should pass on the original deadline. And since the clocks of two machines disagree, what travels over the network is the duration left, with the time already spent taken off [@grpc]. The same guide warns that there is no deadline by default: left unset, a call may wait for ever [@grpc].

::: teorema When it is passed on, nobody works after the end
A screen has deadline $D$, counted from the arrival of the request. Each service, on calling another at instant $t$, passes the limit $D - t$, and every service stops when its limit runs out. Leaving network time aside, no service in the tree works on this request after $D$, whatever the depth.
:::

::: demonstracao
By induction on depth. The root stops at $D$ by definition. Suppose a service at depth $k$ stops by $D$. If it calls another at instant $t \le D$, it passes $D - t$. The one called starts counting at $t$ and stops by $t + (D - t) = D$. So depth $k + 1$ also stops by $D$. $\blacksquare$
:::

Without passing it on, with a fixed limit $L$ at each level, the last in a chain of depth $k$ may work until close to $kL$. In the program, two levels below the screen were already enough to go past 400.

The network bends the hypothesis slightly. With 10 ms on the way there, the one called stops 10 ms later than it should. The usual correction is to reserve some slack: pass $D - t$ minus the time to come back and assemble the screen. Google's reliability book adds a habit: check **before each stage** whether the time left is still enough for it, and give up early if not [@ulrich2016]. Limits had 150 ms and needed 300. It could have refused at the start.

## Cancelling is a message, and someone has to listen
To stop waiting does not make the other side stop. The composer has to **tell** it, and the service has to be written to react. The program below shows both sides. The investments service never becomes ready; when the balance arrives, the composer cuts the rest.

```python rodar
import asyncio


async def service(name, ready, value):
    try:
        await ready.wait()
        return value
    except asyncio.CancelledError:
        print(f"  {name}: got the cancellation and stopped")
        raise


async def main():
    now, never = asyncio.Event(), asyncio.Event()
    now.set()
    tasks = {
        "balance": asyncio.create_task(service("balance", now, 840)),
        "investments": asyncio.create_task(service("investments", never, 5000)),
    }
    done, late = await asyncio.wait(tasks.values(), return_when=asyncio.FIRST_COMPLETED)
    for t in late:
        t.cancel()
    await asyncio.gather(*late, return_exceptions=True)
    for name, t in tasks.items():
        state = "did not arrive" if t.cancelled() else t.result()
        print(name, "=", state)


asyncio.run(main())
```

A note on what is simulated: here the cut happens when the first part arrives, and not when a clock rings, so that the output is the same on any machine. The mechanism is the same.

The line that matters is the `raise` in the service. It handled the cancellation and passed it on. A service that swallows the message carries on working. In gRPC, the server cancels the call by itself when the deadline passes, and the guide reminds us that **the program** is responsible for stopping whatever it has started [@grpc].

The message may also fail to arrive. The network that delayed the answer delays the cancellation. That is why the deadline travels with the request: it works even if the message is lost. Cancellation saves. The deadline guarantees.

::: limite Reads only
Everything here assumes that the calls **read**. Cancelling a write leaves the classic doubt: did it happen or not? A screen that mixes reading with writing, such as recording "last seen", has to separate the two. The unknown state is the subject of [aula:falhaparcial].
:::

## Thirty lines, thirty calls
The most common form of slow composition is not a sick dependency. It is a loop. The screen shows 30 purchases, and for each one somebody fetches the name of the shop. This is called the N+1 problem: one call for the list and N for the details.

```python rodar
from math import ceil

lines, round_trip, per_item = 30, 20, 1


def show(name, calls, ms):
    print(f"{name}: {calls} calls, {ms} ms", end="")
    print(f", {calls * 50} a second at the service")


print("30 purchases on screen, 50 screens a second")
show("one at a time", lines, lines * (round_trip + per_item))
rounds = ceil(lines / 10)
show("ten at a time", lines, rounds * (round_trip + per_item))
show("in a batch", 1, round_trip + lines * per_item)
```

One at a time, the screen takes 630 ms. In parallel, ten at a time, it falls to 63, and here many people stop, satisfied. Look at the last column. **The shop service receives 1,500 requests a second in both cases.** Parallel calls hid the load from whoever waits and kept it on whoever answers. The batch takes 50 ms and brings the load down to 50 requests a second.

For the batch to exist, the owner has to offer it: "give me the names of these 30 shops". It is a request for a contract, not for effort. With it comes a new decision: if shop 17 does not exist, does the whole batch fail or come back with 29? It comes back with 29 and **says** which one was missing. Facebook's library joins the requests by itself and stores what it has read, so the same shop in five purchases is fetched once [@marlow2014, p. 1]. Without a library, the composer does the same in two lines: gather the codes in a set before asking.

The batch has a ceiling. A thousand codes in one request are a heavy query that looks light. Set a maximum and split the rest.

## Is there room for a second attempt?
Repeating the call that failed looks like a cheap remedy. Within a deadline, it competes for time with everything else. Three questions decide.

**Is there time left?** If the first attempt used 300 of the 400 ms, the second has 100. If the service takes 260 on a normal day, repeating spends load for nothing. The rule: repeat only when what is left is longer than a **typical** response time, not than the best one.

**Did it fail quickly?** A connection refused in 5 ms leaves almost the whole deadline. A wait that used up its limit leaves nothing, and also suggests that the other side is overloaded. Repeat the first, not the second.

**Who else is repeating?** If the app, the composer and the service each try three times, one opening of the screen may become $3 \times 3 \times 3 = 27$ calls at the last one. Choose **one** level. For an optional part, the best number is usually zero: show the gap, and let the person pull the screen down when they want. The full sum is in [aula:catalogopadroes].

## How many calls are open at the same time
Parallel calls lower the person's wait and raise another number: the calls that are open. Little's law, from [aula:little], gives the sum: open calls are the ones arriving per second times how long each lasts.

The home screen receives 50 openings a second. On a good day, balance lasts 120 ms, card 260 and investments 150. That is $50 \times (0.12 + 0.26 + 0.15) = 26.5$ calls open, on average. On the day investments hangs, each of its calls lasts the whole deadline, 400 ms. The average rises to $50 \times (0.12 + 0.26 + 0.40) = 39$. It is a rise the machine can bear, **because of the deadline**. With the fifteen-second limit from the example of the banks, it would be $50 \times (0.12 + 0.26 + 15) = 769$. The connections run out, and the balance, which was fine, cannot get out.

An optional part without a short deadline is not optional. It takes the mandatory ones down with it. Besides the deadline, reserve a maximum number of calls for each owner, so that one queue does not take the others' places. The mechanism and the formulas are in [aula:breaker].

## The envelope: each part comes back with its state
Everything said so far has to fit into the answer that the composer returns. A `missing` list, like the one in the first pass, handles the small case. With more parts, an envelope that is the same for all is worth having. The example below is for reading; it was not run.

```json
{
  "request": "a91f",
  "parts": {
    "balance": {"state": "ok", "value": 840, "at": "10:00:00"},
    "card": {"state": "none"},
    "investments": {"state": "late", "last": 5000,
                    "at": "08:12:00"},
    "offers": {"state": "not_authorised"}
  },
  "total": {"state": "unavailable", "missing": ["investments"]}
}
```

There are four choices in it.

- **The state has a name.** `none` and `late` lead to opposite screens: "apply for your card" and "we cannot see it now". A `null` would serve both and be of use to neither.
- **The time goes with the value.** Without it, nobody notices that the parts are from distinct moments.
- **The total has a state too.** The composer, which knows what was missing, is the one that decides it cannot be worked out, not each screen on its own account. If the app receives only the parts, one day somebody adds them up.
- **`not_authorised` is not a failure.** Repeating the call will not help, and showing it as a defect confuses people. Care is also needed not to reveal that something exists there.

What should the receiving program do with a state it does not know? Treat it as "late": do not show, do not add, do not conclude. It is the same rule of the unknown, applied to the future.

# linhas
## What can still be stated when a part is missing
The screen has half of the cards. What of it is true? Put two questions to the same gap.

```python rodar
accounts = {"Ana": 840, "Bea": 120, "Carl": 60}
all_cards = {"Ana", "Carl"}
cards_seen = {"Ana"}


def report(name, cards):
    having = sorted(p for p in accounts if p in cards)
    lacking = sorted(p for p in accounts if p not in cards)
    share = len(having) / len(accounts)
    print(f"{name}: with {having}, without {lacking}, {share:.0%}")


report("all answered", all_cards)
report("half the cards", cards_seen)
```

With half the data, the list of who **has** a card came out short and right: Ana really has one. The list of who **has not** came out wrong: Carl went into it by mistake. And the percentage is neither short nor long, it is meaningless. The same gap produced an omission, a lie and a stray number.

::: teorema Questions that only grow are safe
Call a query $Q$ **monotone** when more data never withdraws an answer: if $D' \subseteq D$, then $Q(D') \subseteq Q(D)$. If $Q$ is monotone and the composer received only $D' \subseteq D$, every item it returns is in the complete answer. If $Q$ is not monotone, there are $D' \subseteq D$ for which it returns a false item.
:::

::: demonstracao
The first part is the definition: each item of $Q(D')$ is in $Q(D)$. For the second, if $Q$ is not monotone, the definition fails for some pair $D' \subseteq D$. So there is an item in $Q(D')$ that is not in $Q(D)$. If that is the pair the composer lived through, it shows that item, and the item is false. $\blacksquare$
:::

Lang and colleagues reach the same place by way of operators: the difference between sets, with the second side incomplete, generates phantom rows [@lang2014, p. 3]. The theorem turns that into a rule for reviews. **Look for the words "not", "none", "only", "all", "first" and "average".** They tend to mark questions that cannot bear a gap.

| What the screen wants to say | With a part missing | Write |
|---|---|---|
| "You have these cards" | True, perhaps short | "These, and there may be others" |
| "You have 3 accounts" | At least 3 | "3 accounts found" |
| "Total: 840", with positive values only | At least 840 | "Balance: 840. Investments missing" |
| "Total", with debts in it | Nothing guaranteed | No total |
| "You have no debts" | May be false | Nothing |
| "Your average spending" | Meaningless | Nothing |
| "Your largest expense" | At least this one | "Largest among those we saw" |

The fourth line deserves a pause. A partial total is a **floor** while every part is positive. If the card, which is a debt, is missing, the screen shows more money than the person has. They spend on the strength of it. That is the case where the gap is expensive, and the reason to separate what one has from what one owes before adding.

## Where to start the join
So far, each part of the screen was about one person. Other questions cross lists: who lives in Vila Nova **and** has an overdue bill? One service knows the addresses, another knows the bills. The composer takes the list from one and asks the other, in batches. Which does it start with?

```python rodar
from math import ceil

BATCH = 100


def cost(name, first_list, stay):
    calls = 1 + ceil(first_list / BATCH)
    print(f"{name}: {first_list} codes travel", end="")
    print(f", {calls} calls, {stay} remain")


live_in_town = 40_000
overdue = 900
in_both = 60
print("who lives in Vila Nova and has an overdue bill?")
cost("start with the town   ", live_in_town, in_both)
cost("start with the overdue", overdue, in_both)
```

The answer is the same, and the work differs by 40 times. The rule is to start with the condition that **leaves fewest people**, and to send the other service only the codes that remain. Distributed databases have studied this technique for more than forty years, under the name of semi-join. Philip Bernstein and Dah-Ming Chiu treated it in a paper from 1981 [@bernstein1981]. Inside a database, the optimiser chooses the order by looking at statistics. Between services, nobody chooses. The order is the one the first programmer wrote, and it is still there when the town grows.

Three cautions. The size of the lists changes over time, so record it. A list of codes that travels is data that travels: sending "customers in arrears" to the address service tells it who is in debt. And 900 codes are still ten calls, with ten chances of a gap, in a question that does **not** tolerate gaps. If it feeds a collection letter, take it out of the composition.

## The gap is not drawn by lot
One person's screen lost a part. Now add up everybody's screens, in a dashboard that answers "how many funds do customers have, on average?". The dashboard ignores whoever did not answer in time. It looks reasonable: some are missing, others not, and it evens out.

It would, if the gap were drawn by lot. Only the funds service takes longer for those who have more funds.

```python rodar
funds = [0, 0, 1, 1, 2, 2, 3, 5, 8, 18]


def duration(count):
    return 100 + 60 * count


def dashboard(deadline):
    arrived = [c for c in funds if duration(c) <= deadline]
    mean = sum(arrived) / len(arrived)
    return len(arrived), mean


print(f"true mean: {sum(funds) / len(funds):.1f} funds")
for deadline in (200, 400, 700, 1200):
    n, mean = dashboard(deadline)
    print(f"deadline {deadline}: {n} of 10 answered, mean {mean:.1f}")
```

The true mean is 4. With a deadline of 400 ms, eight out of ten answered, a rate many people would find good, and the mean came out at 1.8, less than half. **The deadline chose who goes into the sum, and left out those who have most.** Raising the deadline improves things slowly, because whoever is missing is always the extreme.

In 1976 Donald Rubin posed the question that needs asking: is the reason a value is missing related to the value itself [@rubin1976]? If it is, ignoring the missing ones bends the result, and more data of the same kind does not repair it. In systems, the relation is the rule. Large accounts are slow. Old customers have long histories. Regions with a poor network lose more requests.

Two defences. Never work out business statistics from responses composed under a deadline: go to the source or to the data platform. And when composition does feed a dashboard, publish beside it how many stayed out **and who they are**. "8 out of 10" sounds better than "the two largest are missing".

## The latest six entries from three services
The unified statement looks more innocent. Each service returns its entries by date, and the screen shows the six most recent. To save effort, someone asks for two from each.

```python rodar
sources = {
    "account": [28, 27, 26, 25, 24, 3],
    "card": [23, 22, 21, 20, 2],
    "investments": [19, 1],
}


def latest(k, per_source):
    merged = []
    for days in sources.values():
        merged += days[:per_source]
    return sorted(merged, reverse=True)[:k]


print("right:              ", latest(6, 99))
print("2 from each source:", latest(6, 2))
print("6 from each source:", latest(6, 6))
```

Asking for two from each showed day 1 and hid days 26, 25 and 24. The screen is full, sorted and wrong. No test with evenly spread data catches it.

::: teorema How many to ask of each
To obtain the first $k$ of the union of several lists sorted by the **same** key, it is enough to merge the first $k$ of each list. And asking any list for fewer than $k$ may fail.
:::

::: demonstracao
**It is enough.** Let $x$ be one of the first $k$ of the union, coming from list $L$. If $x$ were not among the first $k$ of $L$, there would be at least $k$ items of $L$ ahead of it. They are in the union too, and $x$ would not be among the first $k$. A contradiction.

**It is necessary.** If all the first $k$ of the union come from $L$, asking $L$ for $j < k$ loses $k - j$ of them. $\blacksquare$
:::

The price grows with the page. For the second page of six, it is twelve from each; for the tenth, sixty. The way out is a marker: "from day 23 backwards, the next six", in place of "skip six". Each service carries on from where it stopped.

Things look different when the order depends on **two** services: sorting funds by a score that adds return, from one, to risk, from another. There the best $k$ of each list are not enough, because the champion of the sum may be seventh in both. Ronald Fagin, Amnon Lotem and Moni Naor solved this problem in 2001. The algorithm goes down the lists in parallel, looks up the missing score of each item seen and stops when the worst of the $k$ it keeps is already as good as the best that could still appear. They prove that no correct algorithm of the same kind makes far fewer accesses, on any database [@fagin2002, p. 1]. The method requires the owner to offer two doors: the sorted list and the lookup by code. If it offers only one, composition is not the place for that question.

And when a whole list is missing? With the same key, the partial page is an omission again, and "latest entries" becomes a false statement. Say which services they come from.

## The sum of two moments is the balance of neither
The balance is read at 10 o'clock exactly. The investments, an instant later. Between the two, the person invested 500.

```python rodar
def read(order, transfer_minute):
    balances = {"account": 840, "investments": 5000}
    seen = {}
    for minute, part in enumerate(order):
        if minute == transfer_minute:
            balances["account"] -= 500
            balances["investments"] += 500
        seen[part] = balances[part]
    return seen, sum(seen.values())


print("truth: 5840 before and after")
print("account first:", *read(["account", "investments"], 1))
print("account last:", *read(["investments", "account"], 1))
print("no transfer:", *read(["account", "investments"], 9))
```

The person has 5,840 before, during and after. The screen showed 6,340 in one order and 5,340 in the other. No service was wrong, no call failed, no part was missing. **It is a complete and false answer**, and the only one of the three faults that leaves no trace.

::: teorema The error is what crossed the border
Let $B(t)$ and $I(t)$ be the balances of two accounts whose sum changes only through transfers between them, made in a single step. If the composer reads $B$ at $t_1$ and $I$ at $t_2 > t_1$, the sum read differs from the true one by exactly the net amount transferred from $B$ to $I$ between $t_1$ and $t_2$.
:::

::: demonstracao
Let $\Delta$ be the net amount transferred from $B$ to $I$ in $(t_1, t_2]$. Then $I(t_2) = I(t_1) + \Delta$. The sum read is $B(t_1) + I(t_1) + \Delta$. The true one is $B(t_1) + I(t_1)$, constant by hypothesis. The difference is $\Delta$. $\blacksquare$
:::

The theorem says three useful things. If nothing crossed, the sum is right, and that is nearly always: the window between reads usually lasts milliseconds. The error grows with the **distance between the reads**, not with their age. Two balances from yesterday, read from the same moment, add up correctly. And the real distance is longer than it looks: if one of the services stores answers for 60 seconds, $t_2 - t_1$ may reach 60 seconds.

In real life one hypothesis is missing. A transfer between two services is hardly ever a single step: it leaves one, travels, enters the other. During the journey the sum really does fall, for any observer. The remedy is to count what is in transit as a part of the screen, "500 on its way". It is the same money that accountants call items in transit, and it is visible in a well-designed [aula:saga].

```svg alt="Two timelines. The account holds 840 and drops to 340; the funds hold 5,000 and rise to 5,500. The composer reads the account before the transfer and the funds after it, and adds up 6,340" legenda="The circles are the two reads. The transfer went by between them, and the same money was counted twice."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M90 60H386" stroke="#6aaeff" stroke-width="4"/><path d="M90 160H386" stroke="#34d399" stroke-width="4"/><text x="80" y="58" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">account</text><text x="80" y="158" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">funds</text><text x="150" y="42" font-size="15" text-anchor="middle" fill="#6aaeff">840</text><text x="316" y="42" font-size="15" text-anchor="middle" fill="#6aaeff">340</text><text x="150" y="194" font-size="15" text-anchor="middle" fill="#34d399">5,000</text><text x="316" y="194" font-size="15" text-anchor="middle" fill="#34d399">5,500</text><path d="M230 60V148" stroke="#facc15" stroke-width="3"/><path d="M230 158l-7 -13h14z" fill="#facc15"/><text x="240" y="114" font-size="15" text-anchor="start" fill="#facc15">500 move</text><circle cx="150" cy="60" r="13" fill="#e6edf3"/><text x="150" y="65" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="316" cy="160" r="13" fill="#e6edf3"/><text x="316" y="165" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><text x="14" y="226" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Reads 1, then 2: 840 + 5,500 = 6,340</text><text x="14" y="250" font-size="16" text-anchor="start" fill="#e6edf3">Truth, all along: 5,840</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M230 60V150"/></circle></svg>
```

What to do, from the cheapest to the dearest:

1. **Do not add.** Show each part with its own time. Two separate truths are better than one false sum.
2. **Read from the same moment.** Each owner accepts the question "how did it stand at 10 o'clock?". It requires keeping versions. Dan Ports and colleagues built a cache along these lines: everything a transaction reads reflects a single snapshot of the database, slightly old and consistent, with an age limit chosen by whoever asks. An auction site gained up to 5.2 times in throughput, only slightly less than with a cache that lacks the guarantee [@ports2010, p. 1-3].
3. **Have an owner for the sum.** A service that receives the facts and maintains the total, as in [aula:leituramodelo]. The definition of a coherent page and reading at the common position are there too.

Change the words used in the meeting. Instead of "we want the data in real time", ask: "do you prefer fresh or coherent?". To check whether the deposit has landed, fresh. For the total that goes into a contract, coherent.

## How long to wait for an optional part
Where does the 400 come from? Usually, from a round number. There is a sum. Waiting longer brings the part more often and makes **everybody** wait longer. Give the part a value, give the wait a price, and the best deadline appears.

The program uses ten measured response times (invented) and a price of 1 point per 100 ms of waiting.

```python rodar
times = [90, 110, 130, 150, 180, 240, 320, 480, 900, 2500]


def balance(deadline, value, per_100ms):
    arrived = sum(t <= deadline for t in times) / len(times)
    wait = sum(min(t, deadline) for t in times) / len(times)
    return value * arrived - per_100ms * wait / 100


for value in (2, 5, 20):
    best = max([0] + times, key=lambda p: balance(p, value, 1))
    print(f"part worth {value}: best deadline {best} ms")
    for p in (240, 480, 2500):
        print(f"   with {p} ms: {balance(p, value, 1):.1f}")
```

A part worth 5 points deserves up to 480 ms. One worth 20 deserves waiting to the end. And the one worth 2 has a deadline of **zero**: it is not worth even the 90 ms of the quickest case. A deadline of zero means taking it out of the screen's path. Load it later, or do not load it.

The rule behind it: it is worth extending the deadline from $d$ to $d'$ while the gain $v \cdot \Pr[d < T \le d']$ exceeds the price of the extra wait, which is paid only by those still waiting. The last stretch of this list, from 900 to 2,500 ms, buys 10% of the answers at the price of up to 1,600 ms. Only a very valuable part justifies it.

The values are a judgement, and that is the point. The sum forces someone to say, beforehand, that the offers are worth less than the card. Without it, every part has the same deadline, and the part that belongs to whoever stands highest in the organisation chart ends up mandatory.

## "Optional" is a term on the sheet, and someone hears it as a verdict
The sum above forces someone to say that one part is worth less than another. Whoever looks after that part is listening too. The scene is composite and fictional, with invented numbers.

A bike-share company is going to rebuild the "unlock a bike" screen. It joins three services: Stations says how many bikes are there, Account checks the credit, and Routes suggests the way. Laís, who designs the composer, takes the finished sheet to the meeting. The line for Routes says "optional".

Benício coordinates Routes, with five people. "Optional is what gets cut when money runs short," he says. "Routes is the heart of the product." Laís replies with the number she brought. The screen opens 62,000 times on a working day, and Routes fails to answer in 1.3% of them. If it were mandatory, 806 openings a day would end with someone on foot next to a free bike. Benício repeats that Routes matters. Laís repeats the number. Odete, the director, closes the item: "you two can sort it out later".

The two were talking about different things, and each was right about their own. Laís was describing a morning of failure. Benício was thinking about the budget: the year before, a team that Odete called "ancillary" lost two posts. Nobody had said that the word on the sheet was not meant for that.

### The fact that did not come up in the meeting
The next day, Laís went to see him without the sheet. She asked a different question: "when Routes doesn't answer, what is the worst thing that can happen to the person cycling?".

The answer came at once. Four stretches are closed for works, and 2.1% of trips would go through one of them. The warning comes from Routes. Without it, about 17 of those 806 people would ride towards a closed stretch.

"Why didn't you say that yesterday?" "You were proving that I'm not needed. It would have sounded like an excuse."

Corinne Bendersky and Nicholas Hays studied this kind of dispute, in which people argue over each one's position in the group and not over the task. It harmed the groups' performance and got in the way of sharing information more than other types of conflict did [@bendersky2012]. We read the abstract. These are working groups, not service owners; reading the scene through that study is this lesson's step. Beware of the opposite use as well. Whoever insists is not always fighting for a place. Sometimes "this is important" means only that, and nobody has asked "important to whom, and at what hour?".

### Split the part
Mandatory, Routes protects 17 people and leaves 806 without a bike. Optional, as on the sheet, does the reverse. Laís proposes separating what had been joined. The **drawing of the route** becomes something the screen can open without, on a short deadline. The **closed-stretch warning** travels in the answer from Stations, which is already mandatory and keeps a copy of the list, renewed every hour.

The arrangement charges everybody. Stations gains data that is not its own and one more routine to watch. A closed stretch may now take up to an hour to appear. Benício is no longer the only path for the warning, and says that this bothers him. Laís loses her one-word sheet: the column "mandatory?" becomes "does the screen open without it?".

Changing the word does not settle the fear of cuts. Only Odete could answer that, and Laís asked her in writing: "the screen sheet will not be used to decide funding". Odete agreed with an honest reservation. Every team's funding would be reviewed in March, on other criteria, and she was not promising the result.

::: exercicio Tell him the screen will open without him
A colleague looks after a part that will no longer hold the screen back. Write the question you would ask before deciding and then the message, in up to six sentences.
:::
::: solucao
**The question:** "when your part is missing, what is the worst thing that happens to the person using it?".

**One version of the message:** "Benício, the screen will open even when Routes doesn't answer: today that would be 806 blocked openings a day. You told me about the closed stretches, and so the warning now travels with Stations, with Routes named as the source. This decides what to do in a failure, and not what the team is worth. Funding is Odete's, and I have already asked her. What have I not seen yet?"

**Marking, from 0 to 5.** The question comes first and can change the design (2). The message shows the effect on users without comparing teams (1). It separates failure from worth and does not promise what you do not decide (1). It gives credit for what the person told you (1). "Your team is still very important", with nothing else, scores nothing.
:::

**One step up.** A principal reads each column of the sheet asking who could use it against whom, and settles that before the meeting. Odete has to recognise her own part. It was the word "ancillary", followed by two fewer posts, that taught the company to read criticality as a threat. Since then, every service owner has had a good reason to ask for "mandatory", and the screens grow a little more fragile with each request granted.

## When the sum turns towards the ready-made copy
The first pass turned down the copy with everything together and said that it wins at eight services. Where does the turning point come from? Count the work per second.

A screen with $n$ parts, opened $V$ times a second, generates $nV$ calls. A ready-made copy generates $V$ reads and receives $E$ changes a second, added up over all the owners. The copy does less work when
$$ nV > V + E, \quad \text{that is,} \quad E < (n - 1)V . $$

With 3 parts and 50 openings a second, the copy wins if there are fewer than 100 changes a second. A bank with many purchases exceeds that, and composition makes sense. With 8 parts, the limit rises to 350. **What decides is how many times the data is read for each time it changes**, and the number of parts multiplies that ratio.

The sum measures load and leaves three things out. The copy brings a projection to operate, with the hours that [aula:poliglota] teaches you to count. Composition brings the multiplication of availabilities. And the copy answers questions that composition cannot bear: the list of who does **not** have a card, sorting by two owners, the sum at one moment. Often it is that third reason, not the load, that forces the change.

## Showing the last value seen
Between "did not arrive" and the right number there is a third option: the last known value. "Investments: 5,000, at 8:12." It is honest if three things come together.

1. **The time of the data**, not the time of the screen. They are different, and the second misleads.
2. **An age limit** decided for each part. Yesterday's balance helps someone who wants an idea. Yesterday's price may lead to a wrong order.
3. **A list of what is not done with it.** Showing, yes. Adding it to fresh parts, no: by the theorem of moments, the distance between the reads becomes hours. Approving a loan, no.

Who can change the value also matters. For a fund that earns only at the end of the day, 8:12 is worth as much as now. For an account with a debit card, one minute is already a lot. The question to put to the owner of the data is "how often does this change, and who suffers if I show the previous one?". The technical path, with copy, delay and position, is in [aula:leituramodelo] and [aula:lerescrita].

## Every optional part multiplies the screens
Making a part optional cost one word in the code. The price appears elsewhere: in the number of screens that can exist.

::: teorema Growth of the screens
With $n$ parts, each of which may be in $s$ states, there are $s^n$ distinct screens.
:::

::: demonstracao
Each part takes one of the $s$ states without depending on the others. The number of combinations is the product $s \times s \times \dots \times s$, with $n$ factors. $\blacksquare$
:::

With four parts and three states (arrived, late, none), that is 81 screens. Nobody draws 81. Two ways out add up.

The first is a matter of design: **make each part fail inside its own frame**. If a missing card changes only the card's frame, there are 4 parts times 3 states, 12 drawings, and the combinations come free. The 81 return when one frame depends on another: a total, a phrase such as "you are all up to date", a button that appears only if three parts arrived. Each such dependency needs a reason.

The second is a matter of testing. Defects of combination tend to appear when **two** states meet. Covering every pair is far less than covering everything.

```python rodar
from itertools import combinations, product

states = ("arrived", "late", "none")
parts = ("card", "funds", "offers", "insurance")
every = list(product(states, repeat=len(parts)))


def pairs(screen):
    return set(combinations(enumerate(screen), 2))


missing = set().union(*(pairs(s) for s in every))
chosen = []
while missing:
    best = max(every, key=lambda s: len(pairs(s) & missing))
    chosen.append(best)
    missing -= pairs(best)
print("possible screens:", len(every))
print("screens that cover every pair of states:", len(chosen))
for s in chosen[:3]:
    print("  ", dict(zip(parts, s)))
```

At each step the program chooses the screen that covers most pairs not yet seen. **Nine tests in place of 81.** Fewer than nine is impossible: two parts with three states form nine pairs, and each screen covers one of them. The method does not guarantee finding a defect that appears only with three states together. It is a good start for the pipeline, and the likeliest screens go in separately.

# quebre
## The day accounts appeared with zero
On 2 October 2024, customers of Bank of America opened the app and saw a zero balance. Reports on a website that collects complaints passed 20,000 at the peak [@ktvu2024]. One person wrote that five accounts, adding up to more than 20,000 dollars, showed zero. Another said that the debt appeared perfectly well [@abc72024]. The bank acknowledged that some customers had trouble seeing accounts and balances, said that the matter was largely resolved and **did not explain the cause** [@abc72024].

We do not know whether it was an `or 0`. The incident cannot be attributed to this lesson's defect, and this lesson does not do so. What can be used is the effect. For another customer, on the same day, the message said that the balance might be temporarily unavailable [@abc72024]. The two screens describe the same gap. One person waited. The other thought they had been robbed.

The detail about the debt shows the worst arrangement: the part that frightens arrived, the part that reassures did not. A partial result is not neutral. It tells a story, and the story depends on **which** part was missing.

## The alternative that brought down what was working
Faced with a gap, there is a temptation cleverer than zero: to fetch the data by another path. Jacob Gabrielson tells what that cost Amazon around 2001. The product page showed the delivery time, read from a cache on each server. If the cache failed, the server queried the database directly. It worked for months. One day, the caches failed at nearly the same time, every server went to the database, the database locked up, and the whole site went down. The same database served the distribution centres, which stopped all over the world [@gabrielson2019].

The original failure was one phrase fewer on the page. **Plan B turned one absent part into no part present.** The author's argument against distributed plan Bs has four points: they are hard to test, they may fail too, they tend to make the incident worse and they hold defects that appear only months later [@gabrielson2019].

Compare that with omission. Not showing the delivery time demands nothing from anyone. It creates no load, has no rarely used code, does not fail. Among the remedies for an optional part, **showing that it is missing is the only one that gets lighter when everything gets heavy**. That is why it comes before plan B, not after. The last known value is a safe middle way only if it is already to hand, with nobody to ask.

## A chapter description stopped the audiobooks
The error also happens in the opposite direction: treating as indispensable what is not. In the doctoral thesis he defended at Carnegie Mellon in 2024, Christopher Meiklejohn reconstructed an incident that Audible itself had described in public. To play an audiobook, the system fetched the audio and also the metadata, with the information about chapters. The code assumed that, if the audio exists, the metadata exists. One day, for a popular book, the metadata was not there. The reason was not disclosed [@meiklejohn2024, p. 28-29].

The service returned a generic error. The app took it to be temporary and repeated the request. When it gave up, the person tapped again. The repetitions of many people, for a request that would never succeed, used up the capacity and brought the application down [@meiklejohn2024, p. 29].

**The audio was available all along.** What was missing was the names of the chapters. Three decisions from this lesson would have changed the story, in our reading: marking the metadata as optional, saying "does not exist" instead of "failed" and not repeating what is not temporary.

The thesis also brings a finer definition than the first pass's. A dependency is mandatory or optional at **one place in the code, with those arguments**, and not by the nature of the service [@meiklejohn2024, p. 26]. The card is optional on the home screen and mandatory on the "pay bill" screen. A single list of "critical services" is no use for composing.

## The mandatory field that wipes out the screen
Whoever composes with GraphQL gets the partial result out of the box. The September 2025 specification says that, if a field fails, the answer carries `null` in its place and a list of errors with the path of each [@graphql2025, section 7]. It is the envelope from the previous part, almost ready.

There is a trap in the word "mandatory". If the schema declares that a field is **never** null and it fails, the error climbs to the object that contains it. If that one cannot be null either, it climbs further [@graphql2025, section 6.4.4]. The program imitates only that rule.

```python rodar
def build(kind, data):
    if kind == "value":
        return data
    out = {}
    for field, (sub, required) in kind.items():
        value = build(sub, data[field])
        if value is None and required:
            return None
        out[field] = value
    return out


data = {"balance": 840, "funds": {"total": None, "name": "Alameda"}}
leaf = "value"
funds = {"total": (leaf, True), "name": (leaf, True)}

for flag in (False, True):
    screen = {"balance": (leaf, True), "funds": (funds, flag)}
    print(f"funds required = {flag}:", build(screen, data))
```

The missing data is the same: the total of the funds. With the `funds` object optional, the screen loses the funds and keeps the balance. With `funds` mandatory, the whole screen becomes nothing. The balance, which was right, vanished with it.

Notice the first case as well: the name of the fund, which had arrived, disappeared because of the total. **"Never null" in the schema means "without this, wipe out whoever is around it".** The person writing the schema usually has something else in mind: "in the database, this column is mandatory". Those are different questions. A piece of data may always exist and not always arrive. For a field that comes from another service, the mandatory mark is the first pass's decision, balance yes, card no, and it should be taken with the business.

## A response that says 200 and arrived by halves
The screen came out with two of the three parts. What code does the composer return? Nearly always 200, for success. 206, "partial content", looks made for this and is not: the HTTP standard reserves it for someone who asked for a range of a file's bytes [@rfc9110, section 15.3.7].

Using 200 is defensible, because the composition worked as designed. Three consequences have to be dealt with.

- **The cache keeps the hole.** A screen without investments, stored for five minutes, shows the gap for five minutes after the service came back. A partial response is not stored, or is stored for seconds.
- **The alarm does not ring.** If the dashboard counts 500 errors, an optional service that has been dead for three days appears as 100% success. Armando Fox and Eric Brewer named the two measures in 1999: **yield** is the chance of a request being answered; **harvest** is the fraction of the data that went into the answer [@foxbrewer1999]. Whoever measures only yield sees a perfect home screen. Measure harvest by part: in what fraction of screens did the card arrive?
- **Another program believes it.** A robot that reads the screen to produce a report does not see the grey note in the corner. The state has to be in the data.

With harvest measured, "optional" gains a limit. Agree a number with the owner of the part: investments may be missing from up to 1% of the month's screens. Above that, the service is broken, even with the screen up. Without that number, making a part optional is a polite way of ceasing to look after it.

## The composer asks too often
Every opening of the screen becomes a call to each owner. Inside the company, that is load. Outside, it may be **forbidden**. The Open Finance manual limits how many times a month an institution may query each customer's data. For account balance and limits, it is 420 calls a month, and whatever goes past that is refused with code 423 [@bcb615, p. 11].

Do the sum: 420 in a month of 30 days is **14 a day**. An anxious person who pulls the screen down to refresh it on payday uses that up in a morning. An app that queries at every opening will show holes at the end of the month, precisely for those who use it most.

Pure composition will not do here. The design that fits stores each answer with its time, shows "at 9:40" and asks again only when the person requests it or when the data has passed the agreed age. The provider's limit **chose the architecture**. Look for the limit before designing, because it rarely appears in the documentation of the screen.

## The part that arrives later, and who does not see it
Filling in the screen bit by bit seems to solve everything: the balance appears now, investments comes in when it comes. Three cautions.

**Nothing that has appeared moves.** Reserve the space for each part at its own size. A button that slides down at the moment of the tap takes the person somewhere else, and in a bank that somewhere may be "confirm".

**People who use a screen reader need to know it changed.** The accessibility guidelines ask for status messages that assistive technology can announce without taking the focus away from where the person is [@wcag413]. "Investments not available now" is one of those. If it exists only as a grey frame, some people receive the incomplete screen **without** the note, which is the lying version.

**The gap has to look like a gap.** Hayeong Song and Danielle Szafir tested, with people recruited over the internet, ways of filling in and of showing missing data in line and bar charts. The way chosen may change what the person thinks of the quality of the data and their confidence in their own conclusion [@song2019]. We read the abstract. For the bank's screen, the direction is clear: a line joining two months with the month between them absent, and no mark, invites a certainty that the data does not give.

**Showing the work helps, and can be abused.** Ryan Buell and Michael Norton ran five experiments with simulated travel and dating sites. When the site showed the effort it was making, people went as far as preferring a longer wait to receiving the same result at once [@buell2011]. "Checking 5 banks: 3 have answered" informs and calms. The same technique with a false bar, moving while nothing happens, turns the finding against the person. The line is sharp: show only stages that exist.

In Brazil, there is a general duty behind this. The Consumer Protection Code lists, among the basic rights, adequate and clear information about products and services, with quantity correctly specified [@cdc1990, art. 6º, III]. A zero balance for someone who has money does not seem to fit there. Fitting the rule to a case is work for a lawyer.

## Whoever holds the key to every door
The composer talks to balance, card, investments and insurance. If each service trusts it blindly, it becomes the most valuable place in the bank for an intruder, and a defect in its code shows one person's balance to another.

The remedy is to pass on the identity of **whoever asked**, and for each owner to check whether that person may see that data. The composer joins what they could already see separately. It gains no power by joining. And there is an effect that appears only in the sum: two harmless pieces of information, side by side, may reveal a third. The neighbourhood in one service, the occupation in another and shopping hours in a third describe somebody. Before joining for an internal screen, ask whether whoever will look needs the set.

# agora
## The screen's sheet
Fill it in before writing code, with whoever answers for the business in the room. The example is Banco Alameda's home screen.

| Part | Owner | Mandatory? | Deadline | If missing, the screen says | Accepts an old value? | Acceptable gap |
|---|---|---|---|---|---|---|
| Balance | Accounts | Yes | 400 ms | The screen does not open; it offers another try | No | 0.1% |
| Card | Cards | No | 400 ms | "Bill not available now" | Up to 1 hour, with the time | 1% |
| Investments | Funds | No | 400 ms | "Not available. Last value at 8:12" | Up to 1 day, with the time | 2% |
| Total | Composer | No | depends | Does not appear | Never | follows the parts |
| Offers | Marketing | No | zero | Nothing | Does not apply | any |

Three columns tend to be missing from such sheets. The one for what the screen **says**, because someone always thinks it is a detail of wording. The one for the total, because nobody owns it. And the last, which turns "optional" into a commitment.

## What to ask of each owner
Good composition depends on things that only the owner can offer. Take this list to the conversation, and ask only for what your screen uses.

| Ask for | What it is for | Without it |
|---|---|---|
| A batch query, with the list of what was missing | Exchanging N calls for one | Their load grows with the lines on your screen |
| Respect for the deadline that comes with the request | Not working in vain | Work with no reader, on the worst day |
| "Does not exist" distinct from "failed" | Choosing the right phrase | Repeating what will never succeed |
| The time of the data in every answer | Showing age and refusing sums | Parts from distinct moments with nobody aware |
| A stable page marker | A unified statement | Items skipped and repeated |
| A read "as it stood at" | Adding safely | All that remains is not to add |
| The limit on calls, in writing | Designing with a copy from the start | Discovery at the end of the month |

The first four are cheap. The sixth is dear, because it forces versions to be kept, and is asked for only when there is a sum that matters. Offer something in exchange: the composer promises a maximum number of calls per second and gives notice before a campaign.

## Four tests that fit in an afternoon
A composed screen usually has a test for the day when everything answers. Meiklejohn's thesis calls latent the defect that is already in the code and appears only when a dependency fails, often once it is in production [@meiklejohn2024, p. 29]. Four tests bring it forward.

1. **One part at a time.** For each optional part, make the call fail and check two things: the others stay on the screen, and the phrase for the gap is the one on the sheet.
2. **The slow one, not the dead one.** Make the part answer after the deadline. It is a different path from the immediate error, and it is where the forgotten deadline shows up. In the reconstruction of the video service, one of the planted defects is exactly this: one service waits 10 seconds for another, while whoever called it gives up after 1 [@meiklejohn2024, p. 43].
3. **The truly empty one.** A person who has no card, with the service up. The screen has to differ from the one in the first test. If they are the same, "I do not know" and "there is none" have become one thing somewhere.
4. **Everything optional out.** With the three optional parts absent, is the screen still good for anything? If the answer is no, one of them is mandatory, and nobody had noticed.

## Exercises
::: exercicio 1. The path
A screen calls A (100 ms), B (200, after A), C (150), D (120, after B and C) and E (300). (a) How long does the screen wait? (b) What is the critical path? (c) How much does speeding B up to 100 ms help? (d) With a deadline of 350 ms, what stays out?
:::
::: solucao
(a) A ends at 100, B at 300, C at 150, D at 420, E at 300. The wait is **420**. (b) A, B, D. (c) B would end at 200 and D at 320. The wait falls to 320, a gain of 100. If B fell to zero, D would end at 270, because it still waits for C until 150 and for A until 100, and the wait would become 300, from E: the critical path changes owner. (d) Only D.
:::

::: exercicio 2. The budget
Screen deadline: 600 ms. The composer spends 50 ms before calling and needs 30 to assemble at the end. The network takes 15 ms each way. What limit should it pass to the service it calls?
:::
::: solucao
The answer has to be back by $600 - 30 = 570$. It leaves the service 15 ms earlier, at 555. The request leaves at 50 and arrives at 65. The service has $555 - 65 = 490$ **ms**. Passing 600, the full deadline, would give it 110 ms of work with no reader. Passing 550 (600 minus 50) would still give 60.
:::

::: exercicio 3. What is still true?
The debts service did not answer. Classify each phrase as safe, safe with a caveat or forbidden: (a) "You have 2 accounts"; (b) "Your net worth: 12,000"; (c) "You are up to date"; (d) "Your account with the largest balance is the savings account"; (e) "You spent less than last month", with this month's card absent.
:::
::: solucao
(a) **Safe**, because accounts came in full. (b) **Forbidden.** Net worth subtracts debts; without them, the number is not even a floor. (c) **Forbidden.** It is a "there are no arrears", and the source that could deny it is out. (d) **Safe**: it uses accounts only. (e) **Forbidden.** It compares an incomplete total with a complete one, and the gap always pushes the same way, towards good news. It is the most common error on this list in real dashboards.
:::

::: exercicio 4. The second page
Four services return notices by date. The screen shows 10 a page. (a) How many to ask of each to assemble page 1? And page 5, with "skip 40"? (b) What is the total number of items read for page 5? (c) What changes with a marker by date? (d) What can go wrong if two notices have the same date and time?
:::
::: solucao
(a) 10 from each for the first. For the fifth, 50 from each. (b) 200 items read to show 10. (c) Each is asked for "10 earlier than this date": 40 read, on any page. (d) If the page ends between two notices with the same date, "earlier than" skips the second, and "earlier or equal" repeats the first. The marker needs a tie-break, such as date plus service code plus notice number.
:::

::: exercicio 5. How much money crosses
The composer reads the account now, and the investments service answers with a value stored up to 90 seconds ago. On payday, a customer invests 300 every 10 minutes, for 1 hour. (a) What is the largest error in the sum? (b) What is the chance that a screen opened at random in that hour shows a wrong sum, if the stored value is always 90 seconds old? (c) Does showing "at 10:02" next to investments correct the sum?
:::
::: solucao
(a) At most one investment fits in 90 seconds. The error is **300**, on the low side: the money has left the account and does not yet appear in the stored investment. (b) Each investment spoils the screens opened in the 90 seconds that follow. That is 90 in every 600 seconds, **15%**. (c) No. The time warns that the **part** is old. The sum is still of two moments. Either the account is also read as it stood at 10:02, or no sum is made.
:::

::: exercicio 6. Prove the rule of order
Two accounts exchange money only in the direction from $B$ to $I$. Show that reading $B$ first never shows a sum lower than the true one, and that reading $I$ first never shows a higher one. Which order would you choose for a screen that says "available to spend"?
:::
::: solucao
Reading $B$ at $t_1$ and $I$ at $t_2 > t_1$, the theorem gives an error equal to $\Delta$, the amount that went from $B$ to $I$ in the interval. Since there are transfers in that direction only, $\Delta \ge 0$, and the sum read is greater than or equal to the true one. Reading $I$ first, at $t_1$, and $B$ at $t_2$: $B(t_2) = B(t_1) - \Delta$. The sum read is $I(t_1) + B(t_1) - \Delta$, less than or equal to the true one. $\blacksquare$

For "available to spend", prefer to err on the low side: read $I$ first. The person who thinks they have 500 less puts off a purchase. The one who thinks they have 500 more may go into overdraft. The order helps only while money moves in one direction. With both, the error may go either way.
:::

## A qualifying case
::: exercicio 7. The health centre's screen
The Health Department of Vila Nova, which is fictional, wants a screen for the nurses at triage: identification, allergies, current medicines, latest appointments and vaccines. That is five services from three suppliers.

The facts:
- Allergies answers in 80 ms and is down 2 hours a month. Current medicines comes from a state system, with 95% of answers within 3 seconds.
- The coordinator wants the screen in 1 second. The nurses say that "half a screen is worse than paper".
- The screen's supplier proposes showing "No allergies recorded" when the service does not answer, "so as not to alarm people".
- The board suggests copying everything into a database of its own every night.
- Triage sees 40 people an hour and cannot stop.

Write the recommendation on one page.
:::
::: solucao
There is no single answer. A good one goes through here.

**The supplier's sentence is the heart of the case.** "No allergies recorded" is a statement with a "not" inside, made without the source. It may lead to someone receiving the wrong medicine. The screen needs three states that are visible and clearly different: the list of allergies; "the service answered and there is no record"; "**allergies could not be checked**: ask the person". The third brings an action, not only a warning.

**Mandatory does not mean "blocks the screen".** If allergies is down for two hours, preventing triage harms 80 people. The useful answer separates two senses: mandatory **to open** (identification only) and mandatory **to decide** (allergies, before giving a medicine). The block goes to the second point.

**Current medicines does not fit in 1 second.** 5% of the time it goes past 3. Two paths: load it later, with the space reserved and a note, or store the last answer with its time. The person who arrives usually has a record; the query can be sent off **at reception**, minutes before triage. Changing the moment of the call solves more than speeding it up.

**The nightly copy** brings a delay of up to a day in data that changes at today's appointment, and creates a second place holding health data, with the duty to protect it. It may serve for vaccines and old appointments. Not for allergies recorded this morning.

**Listen to the nurses.** "Worse than paper" is a piece of data. Ask which missing part has already caused an error, and watch one shift before deciding the order of the frames.

**Marking criteria.** Worth more: refusing the supplier's sentence for the right reason (3 points); separating mandatory to open from mandatory to decide (2); giving a deadline, a text and a maximum age to each part (2); proposing the early call or another change of moment (1); measuring harvest by part, with a limit and an owner (1); saying what needs clinical and legal validation (1). Points are lost by solving everything with "more availability".
:::

## A small piece of research you can do
**Question.** What fraction of your organisation's screens comes out incomplete, and does anyone notice?

**Method.** Choose a screen that joins three or more services. For two weeks, record for each opening which parts came and how long they took. Then switch off an optional part in a test environment and show the screen to eight people, in two versions: with the note about the gap and with the space empty. Ask them to say what they see.

**Data.** Harvest by part, by hour of the day, and the people's descriptions.

**What the result allows.** Comparing what the error dashboard said with what really came out, and finding out whether the note is understood as a gap or as "I have none".

**Threats to validity.** Eight people show problems, not proportions. Colleagues know the system and guess. And whoever knows they are in a test reads notes more carefully than on the bus.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| With the deadline passed on, nobody works after the end, network time aside | Proved in this lesson |
| Monotone questions omit; the others may lie | Proved in this lesson; Lang and colleagues get there by operator [@lang2014] |
| For the first $k$, ask each one for $k$ | Proved in this lesson |
| The error of the sum is what crossed between the reads | Proved in this lesson, for single-step transfers |
| Stating what is false is worse than omitting what is true | Libkin's position, which this lesson adopts [@libkin2016] |
| Announcing the gap is better than hiding it | This lesson's opinion, supported by cases; we found no direct experiment on service screens |
| Plan Bs tend to make incidents worse | Experience reported by one company [@gabrielson2019] |

## Where to compose: four places, four owners
| Place | Gains | Costs |
|---|---|---|
| On the person's device | Each part appears when it arrives; no new piece | Many trips over a poor network; every service's address is exposed |
| On the screen's server, [aula:bff] | It knows the screen and decides the gap with it | One more service to operate |
| At the front door, [aula:gateway] | A single place | A screen's rule inside everybody's piece; the door's team becomes a queue |
| In a service with a copy, [aula:leituramodelo] | One read, with a known moment | Delay and one more projection to look after |

The choice follows the question "who knows what to do when a part is missing?". It is usually the screen's team. That is why the second place is the most common starting point, and the fourth is the destination when the parts go past half a dozen, when the question has "not", "all" or sorting by several owners, or when the sum needs one moment.

## Today's debate: conservative default or explicit state?
**Marlow and colleagues** describe a common practice at Facebook: when the source fails, the programmer chooses between failing the whole calculation or putting a **conservative default value** in its place [@marlow2014, p. 9]. **Libkin** would carry the unknown to the end [@libkin2016]. **Gabrielson** distrusts any rarely used detour [@gabrielson2019].

**Meiklejohn** writes that, for the customer, a slightly incorrect or incomplete answer is always preferable to an error, because they can go to a competitor [@meiklejohn2024, p. 33]. His example is the home page of a video service, which shows general recommendations when the personal ones do not come.

"Incomplete" and "incorrect" stand together in that sentence, and Libkin's criterion separates them. For films, the difference is small: a swapped recommendation deceives nobody about their own life. For balance, allergy and debt, it is the whole question.

The four positions answer different situations. Marlow's system identifies content and acts on it. A rule has to answer yes or no, on the spot, and "conservative" has a clear meaning: when in doubt, do not block. The bank's screen does not act. It informs, and the person is the one who decides. For them, a conservative default is invented information with good intentions.

The rule this lesson takes from the encounter: **when the output is an action, set the default with whoever answers for it. When the output is information, show the state.** Many screens do both, and then the same missing data needs two treatments.

## Composition without a screen
An artificial intelligence assistant that consults five services and writes a paragraph is a composer too. The three contracts hold, and the second becomes harder. On the screen, the empty frame gives the gap away. In running text, the sentence about investments vanishes, and nobody notices the absence of a sentence.

Hence a practical demand, which is this lesson's opinion: the tool the assistant calls should return the state by name, "could not be checked", and never an empty list. And the final answer should list what was consulted and what did not come. In this search we did not find a measure of how often assistants treat a tool's failure as the absence of the data. It would make a good study.

## Open problems
::: aberto Saying automatically what is still true
Lang and colleagues classify the result of a query inside a database, where the system sees the operators [@lang2014, p. 3-4]. Between services, the join is ordinary code, and nobody sees anything. **Question:** can each field of the answer be marked as certain, floor or meaningless from the composer's code? **Method:** annotate types with the state and propagate it through the operations. **Threat:** marking everything as uncertain is correct and useless.
:::
::: aberto One moment for many owners
Ports and colleagues showed coherent reads with one cache and one database [@ports2010]. With many services, each with its own product, stored versions and a common clock are missing. **Question:** what is the smallest concession each owner has to make for a screen to read from the same moment? **Threat:** the solution may cost more than the ready-made copy it avoids.
:::
::: aberto When the gap misleads
Song and Szafir offer preliminary guidance for charts [@song2019]. **Question:** on screens about money and health, which form of note makes the person conclude "I do not know" instead of "I have none"? **Method:** an experiment with decision tasks and gaps assigned at random. **Threat:** in a laboratory, nobody is afraid of having lost their wages.
:::

## What to take into Monday
1. Choose a composed screen and look for `or 0`, `or []`, `?? 0` and an empty `catch` in the code that joins. Each one is an "I do not know" turning into a statement.
2. For each part, write: mandatory to open, to decide or neither.
3. Find out whether the deadline is passed on or whether each level has its own.
4. Count the calls in one opening. If the number changes with the quantity of lines, there is a loop to exchange for a batch.
5. Cross off the screen the phrases with "not", "all" and "average" that depend on an optional part, or hide them when it is missing.
6. Put the harvest of each part on the dashboard, with a limit and an owner.
7. Switch off an optional part in the test environment and look at the screen with someone who did not build it.

## What would make this lesson change its mind
An experiment with real people showing that the note about a gap frightens more and helps less than the last value without a note would force the central advice to be reviewed. It would also change if a cheap way of reading several owners at the same moment appeared. Half of this lesson would become history.

Until then, the village paper goes on teaching. It closes on time, leaves the space, says what is missing. And it never prints zero degrees.
