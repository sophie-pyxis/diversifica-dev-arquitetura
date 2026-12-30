# ideia
## An interface is a bundle of promises, and the name shows only one
When someone says "let's go over OData", the sentence tells you how the bytes travel. It is silent on the rest. Who keeps the order if the other side goes down? Does a repeat do the work twice? Has anyone authorised this use?

::: definicao Interface, in this lesson
An interface between two systems is a list of six answers:

1. **Waiting:** does whoever asks stand still until they hear back?
2. **Keeping:** if the destination doesn't answer, where does the request sit, and who looks after that place?
3. **Repeats:** does asking twice have the effect once or twice?
4. **Order:** do two requests arrive in the sequence in which they left?
5. **Volume:** how much gets through in an hour without harming the others who use the door?
6. **Permission:** who lets you use the door **for this purpose**, and where is that written?

Two ways of connecting with the same six answers are the same architectural choice, even if their names differ.
:::

The definition belongs to this lesson. The idea of choosing by criteria is an old one in the field: Hohpe and Woolf open their book on integration by saying that no approach meets every criterion well, and that one application may use different styles in different connections [@hohpewoolf2003, p. 41-42]. They compare file transfer, shared database, remote call and messaging. Their list deals with coupling, timing and reliability. The sixth question, permission, doesn't appear on those pages. In 2003, whoever had the system installed in their own machine room hardly ever needed to ask it.

## The four names answer different questions
RFC, IDoc, OData and events tend to appear side by side, like four flavours. They don't sit on the same shelf.

| Name | What it settles | What it leaves open |
|---|---|---|
| RFC | the way to **call** a function in the system | which variant, and with it keeping and repeats |
| IDoc | the **format** of the document and the record of what happened to it | the transport that carries the document |
| OData | the **protocol**: addresses, filters, pages, over HTTP | whether writing twice is safe |
| Event | the **meaning**: "this has happened" | who delivers the notice and how long it is kept |

An IDoc has to travel by some road, and one of the roads is RFC. The documentation for Microsoft's SAP adapter says that every IDoc it delivers to SAP is treated internally as a transactional RFC call, with a transaction number that has to be confirmed afterwards [@msidoc]. A meeting that spends an hour on "IDoc or RFC?" may be choosing between a letter and the post van.

The question that does separate them is another one: **an IDoc carried by what, and kept where?** We shall come back to it, because the short part of this lesson depends on the answer.

## One acronym, five promises
"RFC" on its own also hides a family. SAP's learning material describes five variants [@sapbapiidoc]. The table gathers what it says about each:

| Variant | Can the destination be down? | Is the request stored? | How many times does it run? | Does it keep the order? |
|---|---|---|---|---|
| synchronous (sRFC) | no | no | the caller finds out from the reply | the caller's own |
| asynchronous (aRFC) | **no** | **no** | same | no promise |
| transactional (tRFC) | yes | yes, in the sender's database | once | no |
| queued (qRFC) | yes | yes | once | yes |
| background (bgRFC) | yes | yes | once | if you ask for it |

Look at the second row. SAP's own text warns that the variant called asynchronous doesn't quite deserve the name [@sapbapiidoc]. It frees the caller to carry on working, and nothing more. That was the row that cost 600 orders in the short part.

Look too at **where** the transactional variant stores things: in the database of the sending side. The sender has to be an SAP system, or a program that can play the same part. Aroeira's partner chain runs another system. For them, "use tRFC" is a programming job, not a box to tick.

## Where so many doors came from
In 2002 Muriel Mignerat and Benoit Aubert, from a research centre in Montreal, drew a portrait of the connections of SAP R/3, the grandparent of today's system [@mignerat2002]. The oldest door imitated a person: a program filled in the screens, one by one, in batches [@mignerat2002, p. 18]. Then came the ones the lesson has already introduced.

The report holds a figure that explains why the business functions were created. Citing a book of the time, it says that the purchase order function may use data from **more than a hundred tables** [@mignerat2002, p. 25]. Whoever writes straight into one of them leaves the other ninety-nine uninformed. The function hides that complication, and the system takes responsibility for keeping them all consistent.

It holds a promise as well. Published functions would keep the same definition from one version to the next, so that outside programs wouldn't break [@mignerat2002, p. 26]. The report repeats what the supplier said, and doesn't measure whether it was honoured. The consequence is worth noting: even then, what you bought with a published interface was **stability**, not access. Plenty of people already had access by other means.

And why connect so many things, if the ERP promised to be one system? Themistocleous, Irani and O'Keefe put that to specialists in 2001. Their answers indicated that ERP had increased the need for integration, because the systems that already existed stayed on beside it [@themistocleous2001]. We read the abstract, and it doesn't give the sample size.

## The door is also an instrument of government
So far the interface has been a means of passing data. There is another reading, from research on platforms, and it explains the sixth question.

Ahmad Ghazawneh and Ola Henfridsson call interfaces, manuals and rules of use **boundary resources**. Whoever owns a platform designs them with two forces pulling: giving capability to those outside, and protecting their own control [@ghazawneh2012]. Their case is the iPhone, and we read the abstract. An API policy is a boundary resource in almost pure form: it doesn't carry a single byte, and it decides which connections exist.

Reading it this way avoids two opposite mistakes. The first is to treat the policy as a whim to be got round. The second is to treat it as a law of nature. It is somebody's decision, with technical and commercial reasons mixed together, and decisions like that are contested and do change. "Break it on purpose" has a case in which they changed fast.

## What belongs to the neighbouring lessons
Choosing between calling and notifying, in general, is the subject of [aula:sincassinc]. What the caller doesn't know when the reply never comes is in [aula:falhaparcial] and [aula:chamardireto]. Reading the three parts of an IDoc and refusing a repeat is the next lesson, [aula:sapidoc]. Paging through an API and looking up the detail behind a notice is in [aula:sapodata]. The permitted routes for copying data are in [aula:sapextrair], and what you pay for each document created from outside, in [aula:licencaindireta].

What stays here is what is peculiar to this decision: reading the six answers in real products, doing the sums that separate them, and treating permission as part of the design.

# imagine
## The pigeonholes are inside the building that closed
The front desk gets the main thing right: each way of talking suits a kind of waiting. It misleads on one point, and the point is expensive.

In the block of flats, the pigeonholes are always there. Whoever arrives at 22:05 leaves an envelope, even with nobody at the desk. In Aroeira's case, at 22:00 the **whole building** closes, pigeonholes and all. SAP under maintenance takes in no IDoc. The envelope has to wait somewhere else: on the desk of whoever wrote it, or in a postbox in the street, with an owner.

The analogy also hides the price of the bell. Ringing looks free. In the system, somebody has to assemble the notice, deliver it and keep it while no one answers.

And it hides who wrote the sign. "Staff only" may have been put up for safety, out of habit, or because the building sells a delivery service. All three reasons can be true at once. The sign holds in all three, and the conversation that would change it is different in each.

# preveja
## "Asynchronous survives the outage"
This is the mistake in the short part, and it has an honest origin. In daily life, "asynchronous" means two things at once: I don't wait, and the message is kept. Email does both. The word, though, promises only the first.

The test fits in one question: **if I switch off the destination now, and the computer that sent it a minute later, where is the order?** If the answer is "in memory", it no longer exists.

## "If it's published, I can use it"
The prediction joins two places: the list of interfaces and the agreed use. SAP's API policy separates them. A published API is offered for the purposes described in its documentation, and that has a name of its own: documented use [@sapapipolicy, section 1.1]. The same door serves the shop and doesn't serve the copy of 40 million lines.

Intuition fails because programs can't tell intentions apart. The call that reads one order for a screen and the call that reads order number 38,112,904 of a copy are identical, byte for byte. The system answers both with the same good will, and whoever gets the answer concludes that they were authorised.

## "Then a go-between will solve it"
Faced with a no, somebody always suggests: "let the integrator do the copying, then, and we'll read from the integrator". The prediction is that the rule looks at who knocks. The policy looks at what goes through. Its text names intermediary services, custom code, proxies and gateways among the things that may not be used to get round the controls [@sapapipolicy, section 3]. Putting a piece in the middle changes the design and may be excellent for other reasons. For permission, the total stays the same: 40 million lines a night.

## "An event costs less than asking over and over"
Almost everyone gets the direction right in an extreme case: asking every second about something that changes once a week is waste. The error lies in stretching the rule. When there is a lot of news, one notice for each item, plus one look-up for each notice, may be more work than a single enquiry that brings everything at once.

Before you go on, hazard a guess about the warehouse, which releases 10 deliveries a minute for 8 hours. If the program asked every 5 seconds, what share of the answers would be "nothing has changed" **with the warehouse open**: about 10%, 40% or 90%? The next part does the sum.

# rodar
## Where the order sleeps at 22:05
The short part says that an IDoc suits the maintenance hour because the document waits. It leaves out where. At 22:05 SAP is down, and a system that has stopped keeps nothing for anyone. The document has to sleep **before** it.

Follow a single order, number 512, sent at 22:05. Change the design and see who is holding it.

| Design | Where 512 is at 22:05 | Who delivers it at 23:00 | How anyone notices it has stopped |
|---|---|---|---|
| Direct OData call, no resend | nowhere | nobody | the shop complains the next day |
| Direct OData call, with resend | in the chain's system | the chain | the chain says so, if it looks |
| IDoc as a file, in a folder at the chain | on the chain's disk | the program that sweeps the folder | someone counts the files |
| IDoc through an integrator with a queue | in the integrator's queue | the integrator | an alarm on the queue's age |
| IDoc already stored in SAP | **impossible at 22:05** | not applicable | not applicable |

The last row is the one people usually have in mind. The IDoc stored inside SAP protects against **another** failure: the one in which SAP is up, takes the document in and can't post the order, because a record is missing or a period is closed. That protection is valuable, and it isn't the one for maintenance.

The documentation for SAP's own integrator is clear about the choice. If the sender can try again, the sender looks after delivery. If it can't, the integrator needs a stored queue in the middle [@sapeo]. In neither case does the format solve it alone.

```svg alt="The chain sends to the integrator, which holds three envelopes; the link to the switched-off SAP is cut" legenda="Follow the envelope. SAP, switched off, keeps nothing: the disk in the middle protects the order, and it needs an owner."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">22:05</text><rect x="14" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="68" y="64" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Chain</text><rect x="146" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="64" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Integrator</text><rect x="278" y="40" width="108" height="104" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="332" y="64" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">SAP</text><path d="M122 92H144" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M138 87l6 5l-6 5" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M254 92H276" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M260 85l10 14M270 85l-10 14" fill="none" stroke="#fb8b8b" stroke-width="2"/><rect x="170" y="76" width="26" height="18" rx="2" fill="#facc15"/><path d="M170 76l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><rect x="182" y="90" width="26" height="18" rx="2" fill="#facc15"/><path d="M182 90l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><rect x="194" y="104" width="26" height="18" rx="2" fill="#facc15"/><path d="M194 104l13 10l13 -10" fill="none" stroke="#0b1220" stroke-width="1.6"/><text x="332" y="98" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">off</text><text x="68" y="98" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">sends</text><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M122 92H144"/></circle><text x="200" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the disk holding the order is here</text><path d="M200 160V148" fill="none" stroke="#34d399" stroke-width="2"/><text x="200" y="206" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">owner, age alarm,</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">room for 3,000</text></svg>
```

The repair on Aroeira's sheet is one extra line: *"IDoc, with a queue in the integrator; the queue has an owner, an age alarm and room for a whole night"*. There are 600 orders an hour and one hour of downtime. If maintenance overruns and the whole night is lost, there are 3,000. The queue has to hold the 3,000, not the 600.

## Asking or being told: the sum
Cássia proposed checking the list every 5 seconds. Nair refused off the top of her head, with an argument that sounds right: nearly every answer would be "nothing has changed". It is worth checking. Suppose the releases arrive at random, 10 a minute on average, only while the warehouse is open.

::: lema Empty enquiries and mean delay
If news arrives at random with a mean of $\lambda$ a minute, and someone asks every $T$ minutes, then the chance that an enquiry comes back empty is $e^{-\lambda T}$, and each piece of news waits $T/2$ on average before it is seen.
:::
::: demonstracao
Random arrivals with mean $\lambda$ form a Poisson process. The number of them in an interval of length $T$ has mean $\lambda T$, and the chance of its being zero is $e^{-\lambda T}$. Given that an arrival fell in the interval, it may have fallen anywhere in it with equal chance. The wait until the next enquiry runs from 0 to $T$, uniformly, and its mean is $T/2$.
:::

```python rodar
from math import exp

per_minute = 10
hours_open = 8
print("interval  enquiries  empty  news arrives in (mean)")
for seconds in (5, 30, 60, 300):
    per_day = 86_400 // seconds
    while_open = per_day * hours_open / 24
    empty = per_day - while_open + while_open * exp(-per_minute * seconds / 60)
    print(f"{seconds:>5} s {per_day:>10} {empty / per_day:>6.0%} {seconds / 2:>10.1f} s")
chance = exp(-per_minute * 5 / 60)
print(f"with the warehouse open, every 5 s: {chance:.0%} empty")
```

The last line goes against the argument. **With the warehouse open, only 43% of the enquiries made every 5 seconds come back empty.** More than half bring work. The figure of 81% appears because the program goes on asking in the small hours, when there is nobody there to release anything. Switching the enquiry off outside working hours removes 11,520 of the 17,280 without a change of technology.

The case for the event isn't lost. It needs a better argument.

## The point at which the answer flips
Put a price on both. An enquiry costs $c$. A notice costs $e$, already counting the look-up it triggers. Each minute of delay of each piece of news costs $h$.

::: teorema Plenty of news favours asking
With the best interval, asking costs $\sqrt{2ch\lambda}$ a minute. Notifying costs $e\lambda$. Asking is cheaper exactly when $\lambda > 2ch/e^2$.
:::
::: demonstracao
Asking every $T$, there are $1/T$ enquiries a minute, and the $\lambda$ pieces of news a minute wait $T/2$ each. The cost is
$$ f(T) = \frac{c}{T} + \frac{h\lambda T}{2} $$
The sum of two positive terms with a fixed product is smallest when they are equal. The product is $ch\lambda/2$, so the minimum is $2\sqrt{ch\lambda/2} = \sqrt{2ch\lambda}$, with $T^* = \sqrt{2c/(h\lambda)}$. Comparing the two, $\sqrt{2ch\lambda} < e\lambda$ is equivalent to $2ch < e^2\lambda$.
:::

The cost of notifying grows in a straight line. The cost of asking grows with the square root, because one enquiry brings several pieces of news together. That is why the line always overtakes the curve in the end.

```python rodar
from math import sqrt

enquiry = 1.0  # cost of one enquiry returning the list
notice = 1.5  # cost of one notice plus its look-up


def asking(per_minute, delay):
    interval = sqrt(2 * enquiry / (delay * per_minute))
    return interval, sqrt(2 * enquiry * delay * per_minute)


print("delay costs  notices/min  best to ask every  cost  notify")
for delay in (0.5, 10):
    for per_minute in (0.1, 1, 10, 60):
        every, cost = asking(per_minute, delay)
        print(
            f"{delay:>11} {per_minute:>12} {every * 60:>15.0f}"
            f" s {cost:>6.1f} {notice * per_minute:>7.1f}"
        )
```

The costs are invented: the enquiry is worth 1, and the notice with its look-up, 1.5. Read the row for 10 notices a minute with expensive delay. The two options nearly tie: 14.1 against 15. In Aroeira's case, **processing cost doesn't decide**.

What does, then? Three facts the formula left out. The warehouse is closed for 16 hours, and notices cost nothing in that time. The longest delay matters more than the average one, because a lorry is waiting at the dock. And tomorrow the gatehouse and the billing team will want the same news. With notices, SAP emits it once. With enquiries, each interested party repeats the question.

The theorem assumes random arrivals and a delay whose cost is proportional to time. Releases in a burst, ten at once when a batch closes, favour asking even more. Cho and Garcia-Molina studied the general version of the problem, that of keeping copies of sources that change on their own, with data from 270 websites over more than four months [@cho2000]. We read only the abstract; it shows that the rule for when to ask makes a large difference to how fresh the copy is.

::: limite The notice has to sleep somewhere too
SAP's event service has published ceilings: 1 MB a message, and 2 GB for everything stored across all queues [@sapeventmesh]. With 2 KB notices, those 2 GB hold a million of them, more than two months of the warehouse working without a stop. With fat notices of 50 KB, which already carry the whole delivery, they hold 40 thousand: less than three days. Choosing between a thin notice and a fat one is also choosing how long the listener may be away. The ceilings were read on 30 December 2026, and they change.
:::

## The copy sits in the shop's chairs
Nair stopped Biel's request because of the rule. Suppose the rule didn't exist. There would still be a reason, and it can be worked out.

An SAP server handles calls with a fixed number of processes. Each RFC call takes up one of the interactive work processes while it runs, and the same parameters control how many HTTP requests can be served at the same time [@saprecursosrfc]. One of them reserves places for people using the screens. The documentation's example: with 10 processes and 3 reserved, outside calls take up 7 at most [@sapreserva].

The reservation protects the screens. **It doesn't protect the shop from the copy**, because the shop comes in over HTTP as well. Both compete for the same 7 chairs.

::: definicao The queue with $c$ chairs
Calls arrive at random, $\lambda$ a second on average, and each lasts $s$ seconds on average. The load is $a = \lambda s$. If $a < c$, the chance that a call finds every chair taken is Erlang's C formula:
$$ C(c,a) = \frac{\dfrac{a^c}{c!}\cdot\dfrac{c}{c-a}}{\displaystyle\sum_{k=0}^{c-1}\frac{a^k}{k!} + \frac{a^c}{c!}\cdot\frac{c}{c-a}} $$
and the mean wait in the queue is $C(c,a)\, s/(c-a)$. If $a \ge c$, the queue grows without limit.
:::

::: demonstracao
Suppose durations follow an exponential distribution. Let $p_k$ be the share of time with $k$ calls present, counting the queue. In equilibrium, going up from $k-1$ to $k$ happens as often as coming down: $\lambda p_{k-1} = \min(k,c)\,p_k/s$. So $p_k = p_0\, a^k/k!$ up to $k=c$, and from there each step multiplies by $a/c$. If $a<c$, the sum of the states with $k \ge c$ is a geometric series: $p_0\,\frac{a^c}{c!}\cdot\frac{c}{c-a}$. Dividing by the sum of all the states gives $C(c,a)$. Whoever finds the chairs full waits, on average, $s/(c-a)$: the queue drains at $c/s$ a second and takes in $\lambda$. If $a \ge c$, the series doesn't converge, and there is no equilibrium.
:::

Real durations aren't exponential, and the model is there to show the shape, not the second decimal place. For the shop, use 4 enquiries a second, half a second each: a load of 2. The copy opens several calls in parallel to finish before dawn, and keeps them all busy.

```python rodar
from math import factorial


def waiting(chairs, per_second, lasts):
    load = per_second * lasts
    if chairs <= load:
        return None
    full = load**chairs / factorial(chairs) * chairs / (chairs - load)
    before = sum(load**k / factorial(k) for k in range(chairs))
    chance = full / (before + full)
    return chance, chance * lasts / (chairs - load)


ceiling = 7  # 10 processes minus 3 kept for the screens
print("copy takes  left  has to queue  mean time")
for copy in range(6):
    r = waiting(ceiling - copy, per_second=4, lasts=0.5)
    if r:
        text = f"{r[0]:>13.0%} {0.5 + r[1]:>8.2f} s"
    else:
        text = "  the queue grows for ever"
    print(f"{copy:>10} {ceiling - copy:>5} {text}")
```

Notice the shape of the damage. The copy can take three chairs, and the shop hardly feels it: 0.54 seconds. With four, 44% of the enquiries are already waiting. With five, the queue never empties again, and Janaína loses the customer. **Between "it works" and "it has stopped" there is a difference of one chair.**

```svg alt="Four rows of seven chairs; the copy takes 0, 3, 4 and 5; the shop's reply goes from 0.50 to 0.54, 0.72 and then stops" legenda="A chair with an X belongs to the copy. Compare the second row with the last: two chairs separate next to nothing from everything."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">copy</text><text x="92" y="26" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">shop</text><text x="386" y="26" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">reply</text><rect x="16" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="56" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="96" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="176" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="42" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="63" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">0.50 s</text><rect x="16" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 96l14 14M38 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 96l14 14M78 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="88" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 96l14 14M118 96l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="176" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="88" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="109" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">0.54 s</text><rect x="16" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 142l14 14M38 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 142l14 14M78 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 142l14 14M118 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="134" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M144 142l14 14M158 142l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="176" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="216" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="134" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="155" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">0.72 s</text><rect x="16" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M24 188l14 14M38 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="56" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M64 188l14 14M78 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="96" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M104 188l14 14M118 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="136" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M144 188l14 14M158 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="176" y="180" width="30" height="30" rx="6" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><path d="M184 188l14 14M198 188l-14 14" fill="none" stroke="#0b1220" stroke-width="2"/><rect x="216" y="180" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="180" width="30" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="386" y="201" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">stops</text></svg>
```

That explains why Biel's test proved nothing. He copied a million lines, with few calls in parallel, on a quiet afternoon. His table would have stopped at the row for 2. It is also a plausible technical reason for a rule that forbids bulk copying through the enquiry door. SAP's policy says it wants to protect stability and equitable access [@sapapipolicy]. The model shows that the risk exists; it doesn't show that it was the only reason.

## The hourly limit belongs to everyone at once
Chairs limit how many calls run **together**. Many services also limit how many get through **per hour**, and SAP's policy says those limits are set API by API [@sapapipolicy, section 2.1]. Suppose, for the lesson, a ceiling of 6,000 calls an hour on the co-operative's account.

| Who calls | Calls per hour | Left under the ceiling |
|---|---|---|
| Shop, on a normal day | 1,200 | 4,800 |
| Picking, every 5 seconds | 720 | 4,080 |
| Partner chain, one order per call | 600 | 3,480 |
| Shop, on the Saturday before Mother's Day | 2,400 more | 1,080 |
| Chain, resending three times every order that failed | 1,800 more | **short by 720** |

Each row, on its own, would pass any review. The total bursts on the worst day, and the refusal falls on whoever calls at the wrong moment, not on whoever spent the most. The shop's till may hear "try later" because of the chain's resends.

Two measures fit on the decision sheet. Add up the worst days, not the averages. And give each connection its own slice, counted on your side, so that the chain uses up its share before it touches the shop's. How someone who resends should back off is covered in [aula:dlq].

## Putting orders together in one parcel
The chain sends 600 orders an hour. Does it need to open 600 conversations? Each call has a fixed cost, that of opening the connection and recording the arrival. Putting several orders in one call divides that cost and makes the first order wait for the last.

```python rodar
per_hour = 600
opening = 2.0  # seconds per call, whatever its size
each = 0.3  # seconds per order inside the call

print("orders per call  work per hour  mean wait")
for size in (1, 5, 20, 100):
    calls = per_hour / size
    work = calls * opening + per_hour * each
    wait = (size - 1) / 2 * 3600 / per_hour
    print(f"{size:>15} {work / 60:>10.1f} min {wait / 60:>6.1f} min")
```

The times are invented. The shape of the table isn't: the biggest gain comes in the first steps. From 1 to 5 orders per call, the work falls from 23 to 7 minutes and the mean wait rises by 12 seconds. From 20 to 100, almost nothing improves, and the wait becomes five times longer.

Here the sum meets a small clause in the documentation. The IDoc adapter in SAP's integrator has two content types. The one that accepts **several** documents per call doesn't offer exactly-once processing. The one that offers that guarantee carries one at a time [@sapidocadapter]. Whoever puts orders together to save effort also changes the third answer in the definition, the one about repeats, and may not notice.

There is a way out: put them together and recognise repeats at the receiving end, as [aula:sapidoc] does. What won't do is finding out about the exchange in January, on the first night that a parcel of 20 is sent again whole because the twentieth failed.

# linhas
## Permission isn't one criterion among others
It is common to put the options in a spreadsheet: marks from nought to ten, a weight for each criterion, a total at the end. If permission goes in as one more column, the spreadsheet may recommend what is forbidden. And that isn't carelessness on the part of whoever chose the weights.

::: teorema Adding points lets you buy permission
Give marks from 0 to 10 and positive weights that add up to 1. Let $w$ be the weight of permission, with a mark of 10 for what is permitted and 0 for what is forbidden. There is a guarantee that no forbidden option beats any permitted option only when $w > 1/2$.
:::
::: demonstracao
The best forbidden option imaginable scores 10 on everything except permission: it totals $10(1-w)$. The worst permitted option scores nought on everything except permission: it totals $10w$. The forbidden one never wins exactly when $10w > 10(1-w)$, that is, $w > 1/2$. For $w \le 1/2$, that pair is a counterexample or a tie.
:::

Giving permission more than half the weight solves it, and spoils the rest: time, cost and volume are left to share the other half. Ask the question first, as a filter. Compare only what is left.

```python rodar
from itertools import product

scores = {  # ready, cheap, volume, permitted
    "shop API": (10, 9, 4, 0),
    "extraction route": (4, 5, 9, 10),
    "manual spreadsheet": (7, 8, 1, 10),
}


def winners(options, total=20):
    count = dict.fromkeys(options, 0)
    for weights in product(range(total + 1), repeat=4):
        if sum(weights) != total:
            continue
        added = {name: sum(w * s for w, s in zip(weights, row)) for name, row in options.items()}
        count[max(added, key=added.get)] += 1
    return count


def show(title, count):
    print(title)
    for name, times in count.items():
        print(f"  {name:<19}{times / sum(count.values()):>5.0%}")


show("adding points:", winners(scores))
allowed = {name: row for name, row in scores.items() if row[3] > 0}
show("permission first:", winners(allowed))
```

The program tries every combination of weights in steps of 5% for the analytics request, with invented marks. Adding points, the shop API wins in 30% of the combinations. Three reasonable people, with reasonable weights, could approve it in the minutes. With the filter, it never reaches the comparison, and the conversation that is left is the useful one: a proper route or a manual spreadsheet.

The filter has a cost, and it should be said. It assumes that the answer to "may we or may we not?" is clear. When it is doubtful, the filter turns into a question with a deadline and an addressee, not into a no. The lessons [aula:ponderar] and [aula:matrizestilo] deal with what to do with criteria that do allow a trade.

```svg alt="On the left the shop API wins in 30% of the weights, the proper route in 44 and the spreadsheet in 26; on the right the shop API is not admitted, and the others get 52 and 48" legenda="Each bar is the share of weightings in which the option wins. On the left, what is forbidden still wins at times."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">adding points</text><text x="300" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">filter first</text><path d="M200 12V238" fill="none" stroke="#475569" stroke-width="2"/><text x="14" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">shop API</text><rect x="14" y="64" width="72" height="20" rx="4" fill="#fb8b8b"/><text x="92.0" y="80" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">30%</text><text x="214" y="56" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="400">shop API</text><text x="214" y="80" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">not admitted</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">proper route</text><rect x="14" y="126" width="106" height="20" rx="4" fill="#6aaeff"/><text x="125.6" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">44%</text><text x="214" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">proper route</text><rect x="214" y="126" width="125" height="20" rx="4" fill="#34d399"/><text x="344.8" y="142" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">52%</text><text x="14" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">spreadsheet</text><rect x="14" y="188" width="62" height="20" rx="4" fill="#6aaeff"/><text x="82.4" y="204" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">26%</text><text x="214" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">spreadsheet</text><rect x="214" y="188" width="115" height="20" rx="4" fill="#34d399"/><text x="335.2" y="204" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">48%</text></svg>
```

## Line 1, the shop: two seconds have owners
"2 seconds at most" sounds like a single number. It is shared between the shop's wireless network, the till program, the road to SAP, the queue for the chairs and the enquiry itself. Write down the split, and the discussion changes tone. If 1.5 seconds are already gone before SAP hears the question, swapping OData for RFC saves a small part of half a second.

The question hardly anyone asks is about the bad day: **what does Janaína say to the customer when the answer doesn't come?** "Come back tomorrow" and "there were 6 jars at 14:00" are different designs. The second needs a local copy of the stock figure, with the time written on it. An enquiry can be repeated without fear: the HTTP standard classes reading as safe, and repeating it has the same intended effect as doing it once [@rfc9110, section 9.2.2].

## Line 2, the partner chain: writing over OData needs a number
Sending a read again does no harm. Sending the **creation** of an order again makes two orders. The same standard leaves creation, the `POST`, off the list of methods that can safely be repeated [@rfc9110, section 9.2.2].

The OData community wrote a supplement for this. The caller sends an identifier for the repeatable request and the date of the first attempt. The server runs it once and gives the same reply to the ones that follow [@odatarepete, section 3.1]. The detail of the date shows experience: it is there because the server throws old identifiers away. If the repeat comes from a time it has already forgotten, it is obliged to return an error rather than take the risk [@odatarepete, sections 3.1.2 and 5].

It is a supplement, and a service may not offer it. The question for the sheet is concrete: *does this API accept a repeat identifier, and for how many days does it remember it?* If nobody can answer, the answer for design purposes is no.

## Line 3, picking: a notice that doesn't tell all
SAP's material says that S/4HANA exposes about 600 ready-made events of the notification type, documented in the public list [@sapeventos]. A notification is the thin notice: it says which delivery has changed, not what it looks like now.

The thin notice has a property that goes unnoticed. Whoever receives it looks up the detail **later**, and sees the delivery as it is at that moment, not as it was when the notice was born. If delivery 88 was released at 10:00 and cancelled at 10:01, a program running late reads "cancelled" while dealing with the notice for "released". For picking jars, that is excellent. For counting how many releases there were in the day, it is wrong.

The same material warns that emitting events puts load on the source system [@sapeventos]. An event requested "in case someone needs it" is work done every day for no one.

## Line 4, the scale: what the function calls inside
The scale's function belongs to the co-operative. The policy allows customers to use their own interfaces on their own premises and in a private cloud [@sapapipolicy, section 1.2]. The presentation SAP gave to the user groups adds the rest: the calls that this code makes to SAP's interfaces are still subject to the rules, and it can't be used as a short cut for taking data out in bulk [@sapapivisao, p. 11].

The rule is transitive, and that changes what you review. A list of interfaces that shows only the outer door says "own function, permitted". The problem lives one floor down.

| What the function does inside | Reading |
|---|---|
| Reads and writes the co-operative's own tables | Inside the house |
| Calls a published function, for its documented purpose | Permitted |
| Calls an internal SAP function that nobody published | Ground without a promise: it may change without notice |
| Returns any table the caller asks for | It is a general door dressed up as a scale |

The last row deserves attention from security. A function that takes the name of a table and returns its content looks economical: one serves everybody. It also rubs out the difference between who may see orders and who may see salaries.

## Line 5, analytics: why "read only" is no comfort
Biel has a serious argument: "I only read, I don't break anything". The previous part showed what reading breaks: the chair. There is a second cost. A copy made page by page takes hours, and in that time the orders change. Page 1 is from 22:00, and page 40,000 is from 4:00.

The OData protocol provides remedies: reading everything as in a snapshot of the same instant, or asking the server for an address that returns only what has changed since the last read. Both are optional, and the client has to find out whether the service offers them [@odata401, sections 8.2.6 and 11.3]. Whoever copies without them gets a group photograph in which each person blinked at a different hour.

## What if the caller is an agent?
The board wants an agent that finds out by itself which interfaces to call. The short part told it to stop. It is worth understanding what changes, because the request will be back.

In the five lines of the sheet, someone wrote the sequence of calls **beforehand**. Otávio knows that the shop makes one enquiry per customer. With an agent, the sequence is born on the spot. That touches three of the six answers. **Volume** is no longer predictable: one misunderstood question may turn into two hundred reads. **Repeats** gain a new author, who tries again with other words and other parameters, so that no resend identifier recognises it. And **permission** can no longer be settled by reading the list of calls, because the list doesn't exist until it happens.

SAP offers ways to do this. One of them turns chosen RFC functions into tools for agents, behind a gateway that limits and records. Among the prerequisites is allowing functions that **search** for other functions, and the one that **commits writes** [@sapmcprfc]. The second deserves a meeting. Whoever allows the commit has given the agent the power to make permanent what it has done.

A first step that fits on the sheet: the agent reads, up to an agreed number of calls per conversation, in the name of the person who asked. It proposes the write, and the person does the writing. Write down too what would lead the co-operative to take the next step, with a measure: how many proposals in a row a person accepted without correcting them, and what the corrected ones cost.

## Reading the policy as someone who will have to comply
The document is two pages long. It is worth reading whole, with three questions in the margin: what is clear, what depends, and whom to ask.

| What the policy says, in short | What is clear | What is left to ask |
|---|---|---|
| A published API serves its documented use (1.1) | The shop looking up stock | Where is the use of each API we call written down? |
| An unpublished interface must not be called, with exceptions (1.2) | New function: don't start there | What about the old ones, in use for years? |
| Rate and output limits are set per API (2.1) | They exist | What are ours, and who watches them? |
| Large-scale copying only by the routes indicated (2.2.2) | 40 million a night, no | Is 5 thousand lines an hour large scale? |
| An agent that plans calls only in endorsed architectures (2.2.2) | A free agent, no | An assistant that suggests and a person who clicks? |
| SAP may slow, suspend or end access (3) | The risk is operational, not only contractual | With what notice? |

The second row holds a real difficulty, and it shouldn't be hidden. The policy says that unpublished interfaces **must not** be used. The May presentation, from the same company, says that their use is at the customer's own risk, that the policy doesn't invalidate the old connections wholesale and that, up to then, only one specific interface had been declared forbidden [@sapapivisao, p. 8, 12 and 31]. Those are two tones of voice. The document that forms part of the product's documentation is the first; the presentation shows how the company says it will apply it.

Users of the product noticed the slack. DSAG, the German-speaking user group, said in April 2026 that clarity was missing about the policy's contractual standing, about which APIs are affected and about what counts as fair use, and asked that changes not be retroactive [@dsagapi2026]. The association has a side too: it represents customers, whose interest is in paying less and changing less.

For Brazil, there is a law that tends to come up in this conversation. The Software Law says that it doesn't infringe the owner's rights to integrate a program with an application or operating system, when that is technically indispensable to the user's needs, keeps the program's essential characteristics and serves only whoever did it [@lei9609, art. 6, IV]. That is about copyright. It doesn't say whether a cloud contract may limit calls per hour, or whether your integration is "indispensable". If the doubt is worth money, the question belongs to the lawyers, with the contract in hand.

## In whose name the call comes in
There is a question that runs through all five lines and that the team forgot. When the shop looks up the stock, does SAP see **Janaína**, or does it see a user called `SHOP`?

Both designs exist. With a technical user, the connection is stable, good to watch by volume, and blind: the record says that the shop read, not who. With the person's identity carried to the end, SAP applies her permissions and records her name. The price shows up in configuration details. In SAP's RFC adapter, for example, carrying the person's identity means opening a new connection for every call [@saprfcadapter]. That fixed cost of the parcel, which the sum in the previous part tried to divide, comes back whole.

A working rule, which is this lesson's own: the person's identity when the answer depends on who is asking, or when someone will have to explain a write; a technical user, one **per connection**, for the rest. A single user for every integration combines both defects. Nobody knows who did it, and switching off Biel's copy switches off the shop.

## The decision sheet, filled in
An interface decision fits on one page per connection. This one is the partner chain's, with invented figures:

| Field | Content |
|---|---|
| Purpose | Receive sales orders from the chain. Nothing beyond that |
| Permission | Documented use of the order interface; checked on 30 December 2026 by Otávio, with the address of the page |
| Identity | Technical user for this connection only; may create an order, may not read a salary |
| Waiting | The chain doesn't wait for the posting; it gets "stored" within 5 seconds |
| Keeping | The integrator's queue, with 3 days of room. Owner: Otávio; deputy: Lia |
| Repeats | Partner plus order number, recognised at the receiving end |
| Order | Only between changes to the same order |
| Volume | 600 an hour; worst night measured, 1,100 |
| When it stops | Alarm at 15 minutes of age; at 6:00, Cássia gets the list of what is missing |
| Review | If the policy or the edition changes, if the chain goes over 2,000 an hour, or in 12 months |

Three fields on that sheet have nothing to do with technology: the purpose, the owner and the review. They are the ones most often missing, and the ones someone will look for on the day of the problem.

# quebre
## The right repair may not exist in your product
The short part repairs the 22:00 problem with transactional RFC. Otávio went to set that up in the integrator and stopped at one line in the documentation: that service's RFC adapter offers the synchronous variant, and the transactional one **isn't supported** in the environments he uses [@saprfcadapter].

Nothing in the theory was wrong. The RFC family has the variant, and the product in the middle doesn't offer it. The guarantee of a connection is that of its **worst stretch**, not that of its handsomest. A transactional call from SAP to SAP, followed by a synchronous call from the integrator to the chain, keeps things as well as the second one does.

So the "keeping" field on the decision sheet is filled in stretch by stretch. Between the chain and the integrator, who keeps? Inside the integrator, where? Between it and SAP, who tries again? In Aroeira's case, the answer that was left was the stored queue in the integrator and the IDoc adapter, which can recognise a repeat when it always receives the same identifier [@sapidocadapter].

```svg alt="Two paths of three places; in the first, the second stretch keeps nothing and so the whole path keeps nothing; in the second, both stretches keep" legenda="Look at the dashed stretch. On its own it decides the guarantee of the path above."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="14" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="57" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">SAP A</text><rect x="150" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="193" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">integrator</text><rect x="300" y="18" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="343" y="43" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">chain</text><path d="M100 38H150" fill="none" stroke="#34d399" stroke-width="2" /><path d="M236 38H300" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="125" y="80" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">keeps</text><text x="268" y="80" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="400">doesn’t keep</text><text x="200" y="108" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the path doesn’t keep</text><rect x="14" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="57" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">SAP A</text><rect x="150" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="193" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">integrator</text><rect x="300" y="136" width="86" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="343" y="161" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="400">chain</text><path d="M100 156H150" fill="none" stroke="#34d399" stroke-width="2" /><path d="M236 156H300" fill="none" stroke="#34d399" stroke-width="2"/><text x="125" y="198" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">keeps</text><text x="268" y="198" font-size="15" text-anchor="middle" fill="#34d399" font-weight="400">queue on disk</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the path keeps</text></svg>
```

## Whoever has the strength chooses the door
The five-line sheet gives the impression that the co-operative decides. With the partner chain, it barely has a say. The chain buys from hundreds of suppliers and has its own way of sending orders.

Paul Hart and Carol Saunders dealt with this in 1997, writing about the electronic exchange of documents between companies, EDI. Whoever has more power gets the partner to adopt the system. How that power is used matters: coercion leaves the weaker side more exposed, and that feeling then **limits** how much either gets out of the connection [@hart1997]. It is a theoretical argument, and we read the abstract.

Frederick Riggins and Tridas Mukhopadhyay saw the other side of the same coin in two systems created by buyers. The buyer's gain depended on how the supplier connected the new system **internally**, and the supplier often had no reason to make the effort [@riggins1994]. Again we read only the abstract.

Karine Ferreira found both things in food companies in Brazil. In one of them, electronic exchange began because large customers demanded it, and later the company itself went on to suggest it to others [@ferreira2005, p. 101]. In another, orders arrived in electronic form and were **typed in again**, because nothing linked one thing to the other. It used the technology mainly to satisfy the customer's demand [@ferreira2005, p. 133, 136]. These are case studies, with few companies and accounts from the people who work there.

It is worth comparing a third company in the same study, where the connection went all the way. Twelve people processed about 300 orders a day. After the electronic exchange was linked to the system, nine came to process nearly a thousand, and typing errors, estimated at 30% before, almost vanished [@ferreira2005, p. 124]. The figures come from people who work there, with no comparison group, and other things may have changed in the period. Even so, both companies received the **same format**. What separates them is the last stretch, the one between the file that arrived and the order that was posted. That is the stretch which meetings about technology tend to leave for phase two.

The design that follows is a modest one. Accept the chain's door at the edge, and don't let it in. A translator takes in their format and hands over the house format. When the second chain arrives, with another door, the translator changes. That is the subject of [aula:acl]. And negotiate what can still be negotiated, which tends to be little and valuable: an identifier that doesn't change on a resend, a contact at 22:00 and a warning before the format changes.

## The rule may change while you are building
Biel asked, with reason, whether it was worth redesigning everything because of a document from April. What if it changes?

There is a public case of a rule that changed, studied closely. Ben Eaton and colleagues read 4,664 blog articles about 30 of the iPhone's boundary resources [@eaton2015, p. 217]. In April 2010 Apple altered the contract for people who wrote programs for the device and banned apps translated by third-party tools. A large toolmaker protested, and the press reported interest from the United States competition authority. In September of the same year, the ban fell [@eaton2015, p. 227-229].

It is tempting to conclude "wait, and they will back down". The same study undoes that conclusion. Another rule from the same period, the one that restricted publishers' access to data on their subscribers, withstood the pressure and stayed [@eaton2015, p. 234]. The doctoral thesis behind the work examined 45 contested innovations and argues that the owner of the platform doesn't decide the limits of the permitted alone [@eatontese2012]. We read only its abstract.

What does that teach Aroeira? That the rule has three futures: tightening, loosening and staying put. Building on a bet on any one of them is the fragile choice. A prudent architecture answers two questions. What would it cost to **leave** this door within three months? And who, in the house, reads the new version when it comes out? The second costs half an hour a quarter, and it usually has no name beside it.

Economics has a name for Biel's fear. Whoever invests in something that serves only one supplier is exposed to a change of terms once the investment has been made. The lessons [aula:custotransacao] and [aula:lockin] look after the theory. The practical measure is what counts here: **count how many lines of code know that there is an SAP on the other side**. If they all do, a change of rule hits everything. If they sit in a single translator, it hits one place.

::: debate Protecting the platform, or protecting its business?
SAP justifies the policy with stability, security and the growth of traffic from automatic agents [@sapapivisao, p. 5 to 8]. The user group accepts the concern and fears new costs, dependency and interrupted projects [@dsagapi2026]. Both texts have an interest in the matter.

An independent study helps to frame it. Wareham, Fox and Cano carried out 31 interviews around a large ERP maker, which they don't name, with people from the company, partners and customers, between 2007 and 2010. They found three permanent tensions: standard against variety, control against autonomy, collective against individual [@wareham2014, p. 3, 19]. Their thesis is that such pairs aren't resolved; they are managed. The pages are those of the 2013 working paper. It predates today's rules, and passes judgement on none of them.

For whoever designs, the question "are they right?" yields less than "what is our plan if the harshest reading holds?".
:::

## The seven o'clock dashboard
Nair read the policy aloud, Biel went quiet, and the meeting ended well. One piece of information was missing, and he gave it only in the corridor.

"It wasn't a test. It has been running for three weeks."

Every day, at seven, the copy made through the shop's door feeds a dashboard. It shows how much each chain bought the day before and what went undelivered. Rute, the commercial director, opens it before her coffee. On Monday, with it in her hand, she got the partner chain to accept a price rise the co-operative had been asking for all year.

Biel told the rest looking at the floor. He had asked for an official route in October. The answer was that the budget was closed. Rute asked whether there was "any way at all". There was.

Nair has a message to write to Rute. She wrote three.

**The first, at 16:00.** *"Rute, we have identified improper use of the SAP API by the data team. The extraction has been suspended."* True, short, and it puts the blame on a person who had given warning in October. Tomorrow at seven, Rute opens an empty dashboard, rings Biel and learns that architecture switches things off without asking. The next time someone has a copy running, nobody will say so in the corridor.

**The second, at 17:00.** *"Rute, we need to talk about integration governance when you have a moment."* Nobody is hurt, and nothing changes. The copy runs one more night, and one more. If the shop stops on a Saturday, Nair will have known and will have written "governance".

**The third, at 18:10**, after an hour with Biel and Otávio, doing sums:

*"Rute, the seven o'clock dashboard copies the whole database through a door made for the shop counter. SAP's rule doesn't provide for that use, and, if the copy opens one more connection at a time, the shop starts to wait. Tonight we are replacing the full copy with a file that SAP itself writes with yesterday's orders, 9 thousand lines. You will still have purchases and deliveries at seven. You lose the two-year history and the detail by product until we have the proper route: 6 weeks and £48,000. Biel asked for that route in October. I need your yes to the money by Friday; if it is a no, the dashboard stays at today's size, and that is fine too."*

The third cost more than an hour. Rute lost the chart she used to show the trend, in the week after her best negotiation. Biel had to explain to his team why the dashboard had shrunk. Otávio, who already looks after four kinds of connection, gained a fifth to watch. And Nair was betting on the reading that a file produced by one of the house's own programs, with yesterday's slice, isn't large-scale copying. She sent that question to the supplier in writing, the same day, without knowing the answer.

There is a fourth character. Valter, from the consultancy that installed SAP, heard about it on Tuesday and sent a proposal: replace **all** the connections with IDocs, using his firm's ready-made templates, in 14 weeks. It is tempting to see only the sale. Valter has a technical reason too: his team supports 30 customers, and uniformity is what lets them take a call at 22:00 without studying from scratch. What the proposal doesn't say is who, at Aroeira, will know how to work on it afterwards. Nair replied with the five-line sheet and a question: "which of these five people is better served by an IDoc, and which is worse served?".

### What is known, and what isn't
Marie-Claude Boudreau and Daniel Robey followed an ERP in a large government agency after it went live. People first avoided the system and later worked round it in ways nobody had foreseen [@boudreau2005]. Robert Davison and colleagues interviewed 31 people in a multinational with a system imposed by head office. The workarounds broke the IT policy **and** let essential work get done, with value for the company and its customers [@davison2021]. We read both abstracts.

Both are case studies, built from people's accounts. They don't say that working round is good. They say that behind a workaround that lasts there tends to be a need the official route didn't meet. Biel's had a date: October.

Nor does the scene absolve anyone. The copy put the counter at risk, and Janaína wasn't consulted. If the copy were taking customers' personal data to a place without controls, the route would be another one, with whoever is responsible for data protection, and on the same day.

::: exercicio The message that goes out before seven
In a fictional chain of laboratories, a robot goes into the system's screens every night and downloads the results into a spreadsheet. The collections co-ordinator, Íris, uses the spreadsheet to tell patients when a test has to be repeated. The robot uses the password of a colleague who has left the company. You found out today at 15:00. Write the message to Íris, in seven sentences at most.
:::
::: solucao
One version: "Íris, the spreadsheet you use to call patients is put together by a robot that logs in with the password of someone who has left. That password will be closed today at 18:00, because nobody answers for it. For tomorrow, the central laboratory will export the list of repeats at 6:00, and Caio will check it with you at 6:30. The list has no telephone numbers; you will need to open each person's record, which should cost you about 40 minutes. I have already told information security, as the rule requires, and said that the need is real. On Thursday I will bring two options for a permanent route, with costs. If there are more than 30 repeats tomorrow, ring me and I will put another person on it."

**Marking, from 0 to 5.** It starts with what changes in Íris's work (1). It gives the time and the reason for the cut, without pointing at a culprit (1). It keeps the calls to patients going the next day (1). It says what gets worse, with a number (1). It doesn't promise secrecy about the password, which is a matter for information security, and says so (1).
:::

**One step up.** A principal reads the case and looks for the others: if the official route got a "no" in October, how many seven o'clock dashboards exist today? She opens a thirty-day window to count them, with the promise, kept, that nobody loses what they use without getting something in its place. A director looks at October. Biel's request was turned down in one line of a spreadsheet, and the refusal didn't say what would cease to exist. Then she herself asked whether there was "any way at all". The sentence was hers, and the risk stayed with him.

## Rehearsing the outage, at a set time
Aroeira knows that SAP disappears at 22:00. That is a privilege: most outages give no warning. The nightly maintenance can serve as a rehearsal, without breaking anything on purpose.

1. **At 21:00, on Tuesday,** write down the prediction: how many orders will enter the queue, how old the oldest will be and at what time it will empty.
2. **At 22:05,** look at the queue. If it is empty, something is going very well or very badly; find out which before you go to bed.
3. **At 22:30,** switch the integrator off too, for five minutes, in a test environment. Does the chain send again? With the same identifier?
4. **At 23:00,** time it. With 600 stored and SAP posting 1,200 an hour, the queue is gone in 30 minutes, because the chain has already stopped sending. If the chain went on until midnight, it would be 60.
5. **At 7:00,** count three numbers: orders the chain says it sent, orders in SAP, orders that have stopped. The first has to be the sum of the other two.

The sum in step 4 is the usual one: what is stored, divided by the spare speed. With arrivals of 600 and departures of 1,200, the spare is 600 an hour.

Step 5 teaches the most. The difference between what the chain **says** and what SAP **has** is the only number that doesn't depend on any screen being right. Ask the chain for that total in the contract. It is one line of text a night, and none of the four technologies supplies it on its own.

## When none of the four will do
**When a person solves it.** Thirty confirmations a day, from a supplier who will change systems in three months, fit in one screen and ten minutes. The connection would cost more than the typing, and would be born with a date of death.

**When a file is honest.** Transferring one file a night looks old-fashioned. It has virtues that APIs lack: you can open it, count it, keep it and send it again whole. Hohpe and Woolf list it as the first of the four styles, with its known weakness, that the data arrive stale [@hohpewoolf2003, p. 41, 45]. For the seven o'clock dashboard, "stale" means "from yesterday", and yesterday is exactly what it shows.

**When the hurry is invented.** "Real time" turns up in requests whose result someone will read on Monday. Ask what the person will do differently if they know within five seconds. If nothing, the cheapest design has won.

**When both sides are yours.** If you control both the program that calls and the one that answers, and they change together, perhaps they shouldn't be two. That is the subject of [aula:lugarcerto].

# agora
## Exercises, from recognition to proof
::: exercicio Six answers for one connection
A delivery app calls SAP over OData to record "delivered", and the courier rides on without looking at the reply. If the call fails, the app tries again up to three times, within ten seconds. Fill in the definition's six answers and say which of them leaves a hole.
:::
::: solucao
**Waiting:** nobody; the courier has gone. **Keeping:** in the phone's memory, for ten seconds. **Repeats:** it depends on whether the write accepts an identifier; the sentence doesn't say. **Order:** "delivered" may arrive before "out for delivery", if that one is being repeated too. **Volume:** small. **Permission:** the documented use still has to be checked.

The main hole is keeping. A tunnel lasts longer than ten seconds. The app has to store the delivery on the phone itself, with an identifier created there, and resend until it gets a confirmation. The second hole is repeats: without the identifier, the resend that saves the delivery may also record it twice.
:::

::: exercicio How often to ask
A haulier checks for cancelled invoices. There are 3 cancellations an hour, at random. One enquiry costs 1 unit. Each minute of delay of each cancellation costs 0.2, because the lorry may already have left. A notice with its look-up would cost 1.5. (a) What is the best interval? (b) What share of the enquiries comes back empty? (c) Ask or be told?
:::
::: solucao
(a) $\lambda = 3/60 = 0.05$ a minute. $T^* = \sqrt{2 \cdot 1/(0.2 \cdot 0.05)} = \sqrt{200} \approx 14.1$ minutes.

(b) $e^{-0.05 \cdot 14.14} = e^{-0.707} \approx 49\%$.

(c) Asking costs $\sqrt{2 \cdot 1 \cdot 0.2 \cdot 0.05} \approx 0.141$ a minute. Being told costs $1.5 \cdot 0.05 = 0.075$. Being told comes out at half. The turning point would be $2 \cdot 1 \cdot 0.2/1.5^2 \approx 0.18$ a minute, close to 11 cancellations an hour. At Christmas the answer may change.
:::

::: exercicio Two chairs
After a change, only 2 processes are left for the shop. It makes 2 enquiries a second, half a second each. Work out by hand the chance of waiting and the mean wait. What happens if each enquiry comes to last 1 second?
:::
::: solucao
The load is $a = 2 \cdot 0.5 = 1$. The top term is $\frac{1^2}{2!}\cdot\frac{2}{2-1} = 1$. The sum below is $1 + 1 + 1 = 3$. The chance of waiting is $1/3$, and the mean wait $\frac{1}{3}\cdot\frac{0.5}{2-1} \approx 0.17$ seconds.

At 1 second per enquiry, $a = 2 = c$, and the queue grows without limit. Doubling the duration didn't double the wait: it took away the equilibrium. That is why an enquiry that has become slow, without a single extra customer, brings down a connection that seemed to have room to spare.
:::

::: exercicio The guarantee of the path is that of its worst stretch
An order passes through $n$ places. Each may write it to disk or only pass it on through memory. Whoever has written it erases it only after hearing "received" from the next, and resends until they do. Prove that the order survives the failure of any place, at any instant, **if and only if** nobody says "received" in their own name before having the order on disk. Assume that every machine comes back and that disks aren't lost.
:::
::: solucao
**If.** We claim that, until the destination writes it, there is always a disk holding the order. At the start it is that of whoever created it. A disk erases only on hearing "received", and whoever said so had already written. So at the instant one erases, another already has it. A place that only passes things on doesn't confirm in its own name. If it goes down, whoever wrote earlier gets no reply and resends. The property holds at every instant, and the order arrives once the machines are back.

**Only if.** Suppose place $X$ says "received" without having written. Whoever came before it erases. Bring $X$ down at that instant, before it passes the order on: no disk holds the order, and nobody will resend. One well-placed failure is enough to lose it.

The proof guarantees that the order **arrives**, not that it arrives only once. The resend after a lost confirmation creates the repeat that the next lesson deals with.
:::

::: exercicio Yes, no, or ask
Classify each use against the policy read in this lesson, and write the question where there is one: (a) the online shop reads a product's price through a published API; (b) a program copies every customer, once, in order to change CRM; (c) an assistant reads late orders and suggests a text, which a person sends; (d) one of the house's functions calls an SAP function that was found only by reading code; (e) a partner gets in through a published API with the co-operative's password.
:::
::: solucao
**(a)** Yes, if the use is described for that API. **(b)** Ask: it is large-scale extraction, done once. "Which route is indicated for this migration, and is it in our contract?". The policy sets aside legal obligations to hand over data [@sapapipolicy, section 4]; whether they apply is for the lawyers. **(c)** Ask. The text restricts systems that plan, select or execute sequences of calls. An assistant that receives the data ready and only writes is further from that than one that decides what to read. "Does our design fall within it?". **(d)** Don't start there. If it already exists, record it, weigh the risk and look for the published substitute. **(e)** Stop for another reason: a shared password rubs out who did what, before any API rule comes in.

Half the marks are for saying what the answer depends on confirming. Whoever answered a flat "yes" or "no" to all five read too fast.
:::

## A qualifying case: the seed co-operative
The Umbuzeiro Co-operative, which is fictional, runs S/4HANA on its own premises and will move to the public edition in 14 months. It needs to connect 60 collection points, which record the weighing of seeds. The facts arrive with sides attached.

- **Field:** the points have no internet for 3 hours a day on average. At worst, 2 days.
- **Integrator firm:** proposes a function of its own called by RFC. Ready in 5 weeks, £60,000. "We have done a dozen like this."
- **Data:** wants every weighing within 10 seconds, "for the dashboard".
- **Finance:** pays the grower on the weighing, at 17:00. In 2025, 41 payments went out twice.
- **SAP, in writing:** there is a published API for the receipt. Hourly limit: "see the documentation", which gives no number.
- **Board:** wants to use an agent to "sort out discrepancies by itself".

In two pages at most, recommend a connection, an order of work and what is left out.

::: solucao
**One defensible answer.** Each point stores the weighing locally, with its own identifier, and sends it when there is a network. An integrator receives it, keeps it and calls the published API, at the pace the API allows. The 17:00 payment considers only posted weighings, and a list shows the missing ones, by point. The dashboard reads from the integrator, not from SAP, with the time of each point's last weighing. The agent is left for later; in its place, a screen with the discrepancies and who resolves them.

**Why not the function of its own.** It is permitted today. In 14 months the edition changes, and a function called by RFC has to be checked again, perhaps rebuilt. The integrator firm's 5 weeks are true and count only the first piece of building work. If the change of edition is postponed, the sum is reversed, and that should be in writing.

**Where the data quarrel.** "10 seconds" and "3 hours without internet" don't fit in the same sentence. The dashboard has to show the age of the figure, or it will lie every day. The 41 double payments deserve more attention than speed: before connecting 60 points, find out whether they came from repeated weighings or repeated records.

**What remains to be known.** The hourly limit. Ask for the number in writing and, until it comes, measure in a test environment, with authorisation, and design with room to spare.

**Marking, from 0 to 10.** It treats the lack of a network as the fact that governs the design (2). It gives the weighing an identity at the source (2). It counts the change of edition in the cost (2). It separates what is permitted from what merely works, and says whom to ask (1). It protects the 17:00 payment and looks into the 41 (2). It says what it turned down and what would change its mind (1). Another technology earns full marks if it answers all six points.
:::

## A research project that fits in a semester
**Question.** When a company chooses an interface with its ERP, does permission to use it appear in the decision before or after the technology?

**Method.** Ask ten companies for the records of their last five integration decisions. In each, code the order in which the definition's six answers appear and which are missing. Two independent readers, with a measure of agreement. Then interview one person per decision and ask what caused trouble in the first year.

**Data.** Fifty documents and fifty short conversations.

**Threats to validity.** A company that keeps decision records is already different from the others. The memory of whoever tells the story favours the choice made. And the API policy changed in 2026: decisions from before and after can't be compared without separating the periods.

**What it would let you conclude.** An association between missing questions and reported problems. Not a cause.

## For Monday
Choose a single connection, the one that frightens you most. In forty minutes, with whoever looks after it:

1. Switch the destination off, in conversation, at 22:05. Where is the order? Put your finger on the place.
2. Find the page that describes the use of that interface. If nobody can find it, write down the question and whom it is going to.
3. Write the name of whoever gets the alarm, and of whoever stands in during their holidays.
4. Ask who else uses the data from this connection without having requested it. Promise not to switch anything off before talking, and keep the promise.

# lembrar
## What is firm, what is a model and what is a reading
**Firm, because it is written down or can be proved.** The asynchronous variant of RFC needs the destination to be up and doesn't store the request. An IDoc is a format with a record of its status, and it is another piece that keeps it during the downtime. Adding points lets permission be bought, unless it is worth more than half. An order is lost where someone says "received" before storing it.

**Model.** The turning point between asking and being told, the queue for the chairs and the best parcel hold under the assumptions stated. The numbers belong to the lesson. The shape of the curves helps; the exact value needs measuring in your own house.

**Reading.** Saying that an API policy is a boundary resource, and that the rule may tighten, loosen or stay put, is an interpretation supported by studies of another platform. The iPhone isn't an ERP: the customer there is a crowd, and here the customer signs a contract and has a user group.

**How far we read.** Of the 30 works in this lesson, 8 were read only in abstract: Themistocleous and colleagues, Hart and Saunders, Ghazawneh and Henfridsson, Riggins and Mukhopadhyay, Cho and Garcia-Molina, Boudreau and Robey, Davison and colleagues, and Eaton's thesis. SAP's page of questions and answers about the policy refused automatic reading; what we say about it comes from the May 2026 presentation.

## The underlying debate: one way, or the best way for each case?
Otávio wanted a single rule, and lost the argument in the short part. His case deserves a better defence than it got.

Every extra kind of connection charges a price that doesn't appear in the project: another monitoring screen, another way of failing at 22:00, another person who has to know. Four kinds with one specialist each make four dangerous holidays. A standard used in 80% of cases lets the team get to know it properly.

On the other side, a single standard passes the cost to whoever is at the far end. Someone sits waiting at a screen, or someone builds, off to one side, the queue that was missing. That cost exists all the same, only on another department's account, where architecture can't see it.

We didn't find, in this search, a study that measures both sides in ERP integrations. The lesson's position is a practical one: **two standards and a short list of exceptions**, each exception with an owner and a review date. Aroeira ended up with four because each of the five lines lost something concrete with fewer. If there were no shop, it would be three.

## Open problems
**How can "documented use" be checked by a program?** SAP says it will extend the lists that let you flag automatically, in code, the use of interfaces that aren't released [@sapapivisao, p. 8]. That reaches **which** interface is called. The **purpose** of the call remains beyond any checker that only reads code. It can be investigated through the pattern of traffic: volume, time of day, sweeps in key order. The threat is plain: a legitimate month-end report looks like a copy.

**What changes when the caller is an agent?** SAP's documentation already teaches how to expose RFC functions as tools for agents, and the list of prerequisites includes allowing search functions and the one that commits a write [@sapmcprfc]. A person who makes a mistake repeats the screen once. An agent may repeat it a thousand times, politely. Which of the six answers are enough for that caller, and what seventh question is missing? One candidate: who answers for what was asked.

**What does it cost to leave an interface?** There are many project estimates and few published measurements. A study that followed connections from birth to retirement, with hours spent per year, would answer more than ten comparisons of technology.

## What would make this lesson change its advice
- A version of the policy with limits in numbers. The column "what is left to ask" would shrink.
- An event service that kept notices for months and delivered them in order. The event would come to serve where the lesson now puts the queue.
- A published measurement showing that teams with a single standard have fewer stoppages, with the same service. Otávio's option would win.

## Four questions to take with you
1. Is this use written down somewhere, or does it merely work?
2. If the destination goes down now, which disk holds the order?
3. Who else sits in the same chairs?
4. When the rule or the edition changes, who will know first, and how long will it take us to leave?
