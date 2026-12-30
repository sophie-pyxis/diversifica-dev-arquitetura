# ideia
## Three helpers share a body and face different ways
The names in this lesson were fixed in 2016, in a paper by Brendan Burns and David Oppenheimer of Google. They watched containers that lived in pairs on the same machine and separated three roles [@burns2016, p. 2-4]. The **sidecar** extends the program: it collects the logs the program writes, or refreshes the files it serves. The **ambassador** stands in the path of the program's communication and shows it a simplified outside world. The **adapter** does the opposite: it shows the outside world a standard version of the program, for instance with its measurements in the format monitoring expects.

::: definicao Outgoing helper, in this lesson
A separate process that (1) runs on the same machine, or in the same deployment unit, as the program it serves; (2) starts and dies with it; and (3) receives the calls the program would make to the outside and makes them in its place. The first two conditions define a sidecar. The third turns it into an ambassador.
:::

The paper's example is a program that talks to a cache server and believes there is a single one, at the local address. What answers is a helper that spreads the requests over many servers. The authors list three gains: the program is written as if there were one server; it can be tested on its own, with a real cache in the helper's place; and the same helper serves programs in other languages [@burns2016, p. 3].

```svg alt="Three rows. The sidecar takes data from the program and does not talk to the outside; the ambassador takes calls from the program to an outside service; the adapter is read by the outside monitor and reads the program" legenda="Follow the arrows. In the sidecar they stop alongside. In the ambassador they go out. In the adapter they come from outside in."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><path d="M262 30V312" stroke="#475569" stroke-width="2" stroke-dasharray="6 5"/><text x="134" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">same machine</text><text x="332" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">outside world</text><rect x="12" y="44" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="73" font-size="15" text-anchor="middle" fill="#e6edf3">program</text><rect x="146" y="44" width="104" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="198" y="73" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sidecar</text><text x="130" y="114" font-size="15" text-anchor="middle" fill="#e6edf3">stores the logs</text><rect x="12" y="134" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">program</text><rect x="146" y="134" width="104" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="198" y="163" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ambassador</text><text x="130" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">makes the calls</text><rect x="12" y="224" width="92" height="48" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="58" y="253" font-size="15" text-anchor="middle" fill="#e6edf3">program</text><rect x="146" y="224" width="104" height="48" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="198" y="253" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">adapter</text><text x="130" y="294" font-size="15" text-anchor="middle" fill="#e6edf3">standardises the view</text><path d="M106 68L133.0 68.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M142 68L133.0 62.5L133.0 73.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 68L142 68"/></circle><path d="M106 158L133.0 158.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M142 158L133.0 152.5L133.0 163.5z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M106 158L142 158"/></circle><path d="M252 158L291.0 158.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M300 158L291.0 152.5L291.0 163.5z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M252 158L300 158"/></circle><rect x="302" y="136" width="86" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="345" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">service</text><path d="M302 248L263.0 248.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M254 248L263.0 253.5L263.0 242.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 248L254 248"/></circle><path d="M144 248L117.0 248.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M108 248L117.0 253.5L117.0 242.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M144 248L108 248"/></circle><rect x="304" y="226" width="84" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="346" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">monitor</text></svg>
```

The laboratory in the first pass relies on a gain the paper did not stress: the helper serves a program nobody can change. Microsoft's documentation puts that case at the centre. It recommends the pattern for applications that are old or hard to modify, and also for when several languages need the same network functions [@azureamb2026].

## The practice is older than the name
Ten years earlier, Google already had an ambassador without calling it that. Mike Burrows reports that Chubby, the company's lock service, depended on a client library in C++ with 7,000 lines and a delicate protocol. When systems in Java began to appear, nobody wanted to rewrite the library, and linking the two languages was slow and awkward. The way out was to run copies of a server that spoke a plain protocol to the Java program and the difficult one to Chubby. Burrows does not celebrate: he writes that, even looking back, it was not clear how they could have avoided the cost of writing, running and maintaining that extra server [@burrows2006, p. 12 of the PDF].

Facebook offered both forms at once. The client logic of its cache existed as a library, embedded in the program, and as a separate process, mcrouter, which presented itself as if it were the cache server [@nishtala2013, p. 387]. In production, the choice depended on the operation. Reads went straight from the web server to the cache, without passing through mcrouter, and measurement showed about 20% less time to serve them. Connections that had to be kept open did pass through it, because joining them at one point saved memory and network [@nishtala2013, p. 387].

Both cases say the same thing. The useful question is not "sidecar or library?" for the whole company. It is "where should this function live, for this kind of call?".

## In 1992, the constraint was already "we do not have the code"
The story closest to the laboratory's comes from Eindhoven University of Technology, in the Netherlands. An intruder kept breaking into the computers and erasing everything. Wietse Venema noticed that he was spying on the machines through network services that almost never kept a record of use. Recording where the connections came from would have meant changing those programs. But they belonged to the manufacturer, and the university had neither a licence for the source code nor access to it [@venema1992, p. 85-86].

The solution was a swap. The original program was moved to another folder, and a tiny program took the old address. It wrote down the name of the machine of origin and then started the real one [@venema1992, p. 86]. Nobody noticed a difference, and the log showed where the intruder came from. TCP Wrapper looked at what comes **in**, which makes it a cousin of the ambassador rather than a sibling. The central idea is the same: when the code cannot change, change **who answers at the address**.

It holds one decision that modern helpers gave up. After taking its note and calling the real program, TCP Wrapper left the stage. It exchanged no data with either end, and the author gives this as the reason why the risk of a defect was very small [@venema1992, p. 91]. The ambassador in this lesson stays in the middle all the time, because it must see the answer to decide whether to repeat. The new ability came with a new risk.

## A process is a border, and each border separates five things
Why pay for another process if the function fits in a library? Burns and Oppenheimer answer with five benefits, and each one matches something the border separates [@burns2016, p. 2-3]:

| The border separates | What you gain | What you pay |
|---|---|---|
| Resources | Its own limit of CPU and memory | A reservation per copy, used or not |
| Authorship | Another team writes and tests | Two teams for one failure |
| Language | The same helper serves many programs | Messages are packed and unpacked again |
| Failure | The program may carry on when the helper falls | Only if the program can live without it |
| Deployment | Update and roll back without touching the program | More combinations of versions to test |

Part of the third column is this lesson's own. The last price, though, is in the paper itself: since the containers of a group are not usually updated at the same instant, tests must cover all the combinations of versions that may appear in production [@burns2016, p. 3].

The failure row deserves attention. The authors' example is a log collector: if it falls, the web server keeps serving. With an ambassador that does not happen. If it stands in the path of every outgoing call and falls, the program has no way out. The **sidecar that observes** isolates failures. The **sidecar that stands in the path** adds one.

::: exemplo The same border, two effects
At Laboratório Vitória, a sidecar that copies logs can stop for an hour and not one label fails to come out. If the ambassador stops for a minute, printing in that copy stops for a minute. Both are "a process alongside". The difference lies in who waits for them.
:::

## A library lives in the program's calendar
The library does the same work inside the process. It knows what the program knows: the reason for the call, the time left, whether the operation may be repeated. There is no second packing of the message and no second process to watch. In return, it only changes when the program changes. Fixing the library means compiling, testing and releasing every program that uses it.

That is the difference that decides almost everything, and it does not show in the drawing. The team behind Envoy, the network helper most used in meshes, presents it as one of the two advantages of its architecture: in a large organisation, upgrading libraries can be very painful, while the process alongside is swapped without the programs noticing [@envoywhat2026]. That is the version of the people who made the product. The next sections look for independent data.

## The sources disagree on two points
**One per copy, or one per machine?** For Burns and Oppenheimer, helper and program are scheduled together, as a unit [@burns2016, p. 2]. Microsoft accepts a shared ambassador: if several processes on the same machine use it, it can be a system service, and the documentation tells you to decide between a common instance and one per client [@azureamb2026]. Sharing saves memory and widens the reach of a failure. Our definition requires it to live together with the program, and so treats the per-machine service as a neighbour.

**Visible or invisible?** The ambassador in the paper is an address the program calls on purpose. In meshes, the machine's network rules divert the traffic, and the program does not even know there is someone in the middle [@zhu2022, p. 3]. The visible mode can be switched on and off in the program's configuration. The invisible one serves those who do not have even that setting, and it is harder to spot when something goes wrong.

## Neighbours that get mixed up
| Idea | The question it answers | Lesson |
|---|---|---|
| Ambassador | Who makes the outgoing calls for this program? | this one |
| Service mesh | Who commands hundreds of helpers at once? | [aula:mesh] |
| Gateway | Who receives what arrives from outside for many services? | [aula:gateway] |
| Anti-corruption layer | Who translates meaning between two models? | [aula:acl] |
| Circuit breaker | When to stop calling someone who is failing? | [aula:breaker] |

The border with the anti-corruption layer is the slipperiest. The ambassador looks after the **path**: time limit, repetition, encryption, log. When it starts swapping status codes or field names, it has begun to look after the **content**, and it needs someone who understands the business. Both may live in the same process. They should not live on the same list of responsible people.

# imagine
## The granddaughter gets the division of work right and hides three costs
**Where it is right.** The grandmother writes, the granddaughter delivers. Each changes at her own pace. If the post office moves, the letter stays the same.

**Where it misleads.** The granddaughter knows what she is doing. If the post office loses the receipt, she asks whether the letter was registered before sending another. The helper in the lesson has no such good sense. It sees silence and repeats, unless somebody has written the rule.

**What it hides.** First, the granddaughter falls ill too, and on that day no letter leaves. Second, the grandmother stops knowing that the post office got worse: the letters arrive, and nobody tells her it took three trips. Third, the granddaughter works for nothing in the story. In a company, someone owns the helper, updates it, answers for it at night and appears in the budget. If that someone has no name, the bill exists all the same.

# preveja
## "The helper solved the failure": it changed who sees it
The program showed the label, and the natural prediction is that the problem is over. The carrier is failing as before. What changed was the point of observation: two failures became lines in a log that somebody has to open.

This misreading is known in the literature on failures. Nathan Bronson and colleagues describe retries as one of the most common mechanisms that sustain an outage: they hide passing problems and, in doing so, multiply the work of whoever is already at the limit [@bronson2021, p. 222]. The lesson [aula:cascata] shows how that brings a system down. What matters here is the start of the story, when everything still looks fine.

The psychology of work found the same effect long before, in power stations and aircraft. Lisanne Bainbridge wrote in 1983 that automatic control can camouflage the failure of a system: it compensates each deviation, and the trend only appears once it is past the point where it could be controlled. Her advice fits a network helper word for word: the automation should also watch for unusual movement, and not only correct it [@bainbridge1983, p. 776].

She writes about operators in front of a panel, and we about a team in front of a log. The transfer is this lesson's own. What holds is the structure: whoever corrects in silence takes away the person's chance to notice.

## "It is local, so it costs nothing"
Running on the same machine removes the wire, and no more. The request is still written by the program, crosses the operating system, is read and interpreted by the helper, and makes the return journey. Three predictions tend to come out wrong:

- **The size.** The cost of a helper is measured in tens or hundreds of microseconds per call, not in tens of milliseconds. For a carrier that answers in 300 ms, it vanishes.
- **The cause.** Many people blame the passage between the two processes. In HTTP mode, measurements with Envoy put 70% of the delay down to interpreting the protocol [@zhu2022, p. 9].
- **The resource.** Whoever looks only at the delay forgets the CPU. In fast, frequent calls, it weighs first.

## "Another process, another failure"
Separation suggests independence. But the helper shares with the program the machine, the power, the network and, often, the configuration sent to every copy in the same minute. A configuration mistake does not respect the border between processes. The section "Break it on purpose" does the sum.

::: experimento Ask before you show
Draw a program, a helper and a server. Ask three colleagues, separately: "the helper has fallen; what does the person at the screen see?". Write down the answers. If they differ, the team has not yet decided whether the helper is in the path or beside it, and that decision comes before the choice of product.
:::

# rodar
## Three attempts take the failure off the screen long before they take it out of the world
Suppose each attempt fails with probability $p$, unrelated to the one before. The program sees a failure only when all three fail, with probability $p^3$. The carrier receives on average $1 + p + p^2$ attempts per request, because the second exists only if the first failed, and the third only if both did.

```python rodar
print("failure per attempt   program sees   attempts per request")
for p in (0.02, 0.10, 0.20, 0.50, 0.80):
    seen = p**3
    attempts = 1 + p + p * p
    print(f"{p:12.0%} {seen:18.3%} {attempts:16.2f}")
```

Read the second row slowly. The carrier fails one time in ten, and the old program sees one failure in a thousand. A supplier can get five times worse, from 2% to 10%, and the screen goes from almost nothing to almost nothing. When the screen finally complains, at the 50% row, the team has the impression of a sudden outage. It was a long decline, with a witness and no reader.

::: limite Independence is optimistic
Network failures come in groups. If the carrier was out for a minute, three attempts in the same second fail together, and the program sees far more than $p^3$. The model serves to show what retries **may** hide. How much they do hide, only the log can say.
:::

A rule of operation follows: the alarm belongs on the **rate of first attempts that fail**, measured by the helper, and not on the error rate the program shows. The first measures the supplier. The second measures the supplier after make-up.

### The clean screen that cost a discount
That witness with no reader also changes who is right in a meeting. A paper mill, as fictional as its people and numbers, weighs 640 lorries of waste paper a day. The weighbridge program dates from 2007 and queries a supplier's service before it opens the gate.

The contract gives a discount of 3,800 reais in any month when more than 2% of queries fail. The screen did the measuring: every month Hélcio, in purchasing, noted the failures and claimed. It paid, because the rate hovered around 3%. Then Marinês, from the network team, installed a helper with three attempts.

| | Failure per attempt | Failures on screen, per day | Discount claimed |
|---|---|---|---|
| Before the helper | 3% | 19 | yes |
| Seven months later | 9% | one every two days | no |

The last row uses the sum above, with independent failures. The supplier got three times worse. The screen got forty times better. In seven months the mill failed to claim 26,600 reais, and it renewed the contract at the same price.

**Who had noticed.** Quirino operates the weighbridge. At the meeting where Marinês showed the chart, to applause, he said: "to me it's got worse. The lorry stands there longer". It was true: every new attempt holds the gate. Someone answered that the data showed the opposite, and the minutes recorded "operator's perception". He didn't press the point. Marinês didn't lie. She showed the number everyone had used for years, in the month it changed its meaning.

**What she loses if she tells.** In the seventh month she opens the helper's log for another reason and sees the 9%. The applauded chart was hers. Hélcio signed the renewal on the strength of it. There are three ways to go:

- **Fix the alarm quietly.** The supplier starts being watched, and nobody is embarrassed. The renewal stays expensive, and Quirino stays in the minutes as the one who got it wrong.
- **Show both rates from now on, as something new.** It is half of the truth. Someone will ask since when, and the answer will land worse.
- **Say what the chart was hiding, to the same people.** Marinês loses part of the credit from March, and Hélcio the peace of a closed matter.

Charalambos Iacovou and two colleagues surveyed 561 project managers about what they told their executives. Reporting too optimistically made the quality of the reports worse, and better reports went along with projects that performed better. The power of whoever received the news, and the trust they inspired, influenced how much was held back [@iacovou2009]. We read the abstract, and it deals with project reports. The case here has something the study doesn't describe: the report came out wrong without anyone wanting it to.

Marinês chooses the third. Hélcio has a hard week: he reopens a conversation he had closed, with a signed contract in the other side's hands. The supplier finds a good argument, because the helper sends 9.8% more calls. In the end it agrees to measure the first attempt from then on. The seven months don't come back.

::: exercicio Say that your number was hiding a decline
You presented the screen's chart in March. Write the message to those who were at the meeting, in up to six sentences.
:::
::: solucao
One version: "The chart I showed in March is right about the screen and is no use for judging the supplier. The helper tries up to three times; the failure rate per attempt has gone from 3% to 9%, and the screen hardly shows it any more. Quirino said that day that it had got worse, and he was right. This affects the renewal Hélcio signed: for seven months we didn't claim a discount of 3,800 reais. From today the dashboard carries both rates, and the supplier's is the one for the first attempt. Hélcio, I can bring the logs to your conversation with them on Thursday."

**Marking, from 0 to 5.** Says what the number measured and what it stopped measuring (1). Brings both rates (1). Gives credit back to the one who warned, by name and in front of the same people (1). States the consequence, including for the person who decided on the strength of it (1). Changes the measure and offers help (1). "We have identified an opportunity to improve the indicator" scores nothing.
:::

**One step up.** A principal requires every layer that corrects in silence to publish what it corrected, and asks which contract or target was using the old number. Guiomar, the director, had asked for "a single number per slide", and she led the applause. The clean chart was what she rewarded. Quirino would have needed courage to insist, and the minutes showed him how far that got him.

## The price of the hop depends on what is on either side of it
Xiangfeng Zhu and colleagues broke the cost of an Envoy helper into parts. They used an echo server, messages of 100 bytes, 30,000 requests per second and 2.6 GHz machines [@zhu2022, p. 7-9]. The program below redoes the sums with the totals published in table 2 of the study.

```python rodar
# one helper: delay in µs and cores at 30,000 requests/s
modes = {
    "TCP": (38.63, 3.25),
    "HTTP": (167.25, 9.65),
    "gRPC": (194.79, 13.79),
}
print("mode    delay  CPU per request   5 hops in series")
for mode, (delay, cores) in modes.items():
    cpu_ms = cores / 30_000 * 1000
    series = 5 * delay / 1000
    print(f"{mode:5} {delay:4.0f} µs {cpu_ms:13.2f} ms {series:15.2f} ms")

print()
for lasts_ms in (0.2, 1, 5, 50):
    weight = 0.16725 / lasts_ms
    print(f"HTTP on a call of {lasts_ms:>4} ms: +{weight:.1%}")
```

The same helper adds 84% to a cache read of 0.2 ms and a third of one per cent to a call of 50 ms. The sentence "sidecars are slow" has no truth value until it says **on which call**. For the laboratory, which waits hundreds of milliseconds for the carrier, the delay decides nothing.

The CPU column tells another story. In HTTP mode, each request spends 0.32 ms of processor. It looks small, and at ten thousand requests per second it is three whole cores spent on passing messages along.

::: experimento Measure your own hop
We wrote an echo server in Python and compared three paths, with 20,000 calls each and the server in another process on the same machine. On a Mac with an ARM processor, in three repetitions, handling the message inside the function took close to 2 microseconds at the median. Crossing to the other process and reading the message there took from 16 to 24. At the 99th percentile, from 29 to 70. The numbers come from our machine, with a toy server, and they serve for the order of magnitude: tens of microseconds, with a tail much longer than the median. Repeat it with your program and under load, because load is what stretches the tail, as [aula:cauda] shows.
:::

## The point where the library comes back into the conversation has a formula
The exercise in the first pass compared memory. The full sum has four parts. The library costs $L$ per language per year. The helper has a fixed cost $F$, for whoever maintains it; a cost per copy, $m$; and a cost per request, $k$. With $\ell$ languages, $c$ copies and $r$ requests per second on average, the two break even when
$$ \ell L = F + m\,c + k\,r \quad\Longrightarrow\quad r^{*} = \frac{\ell L - F - m\,c}{k} . $$

Below $r^{*}$, the helper is cheaper. Above it, the library. If the numerator is negative, the helper does not pay for itself at any traffic.

```python rodar
FIXED, PER_LANGUAGE = 50_000, 60_000  # pounds a year, invented
CORE, GIGA = 300, 40  # pounds a year, invented
CPU_MS, MEMORY_GB = 0.32, 0.05  # per request, per copy


def break_even(languages, copies):
    room = languages * PER_LANGUAGE - FIXED
    room -= copies * MEMORY_GB * GIGA
    return room / (CPU_MS / 1000 * CORE)


for languages in (1, 2, 4, 8):
    r = break_even(languages, 400)
    print(f"{languages} language(s), 400 copies: {r:>10,.0f} requests/s")
for copies in (4_000, 40_000, 100_000):
    r = break_even(4, copies)
    print(f"4 languages, {copies:>7,} copies: {r:>10,.0f} requests/s")
```

All the prices are invented; only the 0.32 ms per request comes from the study. Three readings survive a change of prices. The number of languages pushes the break-even point far away, and strongly. The number of copies pulls it back slowly, until idle memory wins by itself: with a hundred thousand copies and four languages, the sum turns negative. And the traffic needed to defeat the helper is enormous for most companies.

This last point explains why sensible companies reach opposite answers. Meta routes tens of billions of requests per second. With the figure published by the Istio project, 0.35 of a core per thousand requests per second, the authors work out that sending 10 billion requests through helpers would need the equivalent of 1.75 million small virtual machines [@saokar2023, p. 970]. It chose the library. A laboratory with twelve copies and untouchable code learns nothing from that choice, except the formula.

::: limite What the formula leaves out
It assumes that the library is **possible**. For the 2009 program, $L$ is infinite: there is no code to change. It also puts no price on an incident, on the delay in fixing a security flaw or on the learning of a small team. The next sum deals with one of those three.
:::

## The fix arrives at the pace of the most idle service
A serious flaw is fixed in the library. The fix protects a service only when that service is released again. How long does that take?

::: teorema The wait for the next release
A service is released at intervals $d_1, \dots, d_n$, which repeat. If the fix comes out at any instant of the cycle, all equally likely, the mean wait until the next release is
$$ E[W] = \frac{\sum_i d_i^2}{2 \sum_i d_i} = \frac{\bar d}{2}\,(1 + v^2), $$
where $\bar d$ is the mean interval and $v$ is the standard deviation of the intervals divided by the mean.
:::

::: demonstracao
The probability that the fix falls inside interval $i$ is $d_i / \sum_j d_j$, because long intervals take up more time. Inside it, the instant is uniform, and the wait until the end is on average $d_i / 2$. Adding up the cases, $E[W] = \sum_i \frac{d_i}{\sum_j d_j} \cdot \frac{d_i}{2}$, which is the first form. For the second, divide numerator and denominator by $n$: the mean of the squares is $\bar d^{\,2} + s^2$, with $s$ the standard deviation. So $E[W] = (\bar d^{\,2} + s^2)/(2 \bar d) = \frac{\bar d}{2}(1 + s^2/\bar d^{\,2})$.
:::

```python rodar
def mean_wait(gaps):
    return sum(d * d for d in gaps) / (2 * sum(gaps))


regular = [7] * 52
irregular = [1] * 40 + [36] * 9
for name, series in (
    ("regular", regular),
    ("irregular", irregular),
):
    mean = sum(series) / len(series)
    print(
        f"{name:9} {sum(series)} days, {len(series)} releases,",
        f"one every {mean:.1f};",
        f"wait {mean_wait(series):.1f} days",
    )

fleet = [
    ("every week", 0.90, 3.5),
    ("every month", 0.07, 15),
    ("twice a year", 0.03, 91),
]
total = sum(share * wait for _, share, wait in fleet)
print(f"\nmean wait of the fleet: {total:.1f} days")
for name, share, wait in fleet:
    print(
        f"{name:12} {share:4.0%} of services,",
        f"{share * wait / total:3.0%} of the exposure",
    )
```

The first two rows have almost the same mean number of days between releases, and a wait four and a half times longer. The second team releases every day for a few weeks and then disappears for more than a month, several times. The number of releases per year, which is what usually appears on the dashboard, does not see the difference.

The second block, with invented shares, shows the fleet. The 3% of services that almost nobody touches carry 39% of the exposure. They are the ones for which the helper makes most difference, and the ones nobody remembers to put in the sum. The laboratory's program is the extreme case: an infinite interval.

# linhas
## Line 8: "up to three" is only three if nobody else retries
The limit of three attempts is a decision about the helper. The load that reaches the carrier depends on everyone who retries along the way. If the person clicks print twice, the helper tries three times and a mesh underneath tries another three, one request can become $2 \times 3 \times 3 = 18$ calls.

The third factor is no hypothesis. Istio's documentation states that, for HTTP requests, the default behaviour is to retry twice after the first failure [@istiotm2026]. Whoever installs a retrying ambassador inside a mesh inherits that multiplication without writing a line. Marc Brooker, of Amazon, does the sum with five layers and three attempts in each: 243 times the load on the database, at the worst moment. The practice he recommends is to retry at a single point in the stack [@brooker2019].

For the laboratory, the only possible point is the helper. So the complete decision has two sentences: the helper retries up to three times, **and** the mesh's retries stay off for that destination.

The fixed number still protects badly against a long outage: with everything failing, three attempts per request triple the load. The gRPC design proposes a brake that fits in a counter. The client starts with 10 tokens; each failure takes one away, each success gives back a tenth; at half the tokens or fewer, it stops retrying [@grpca6]. At what failure rate does the brake bite?

::: exemplo The rate hidden in the counter
If a share $f$ of the calls fails, the balance changes on average by $0.1\,(1-f) - f = 0.1 - 1.1 f$ per call. It falls steadily when $f > 0.1/1.1 \approx 9.1\%$. With the values in the example, the client agrees to retry while failures are rare and gives up when they pass one in eleven. The sum is this lesson's own, and it is the one to take to the meeting: "from what failure rate do we stop insisting?" is a question that someone in operations can answer.
:::

One detail remains that twelve copies reveal and one copy hides. If the carrier falls at 14:02 and every copy waits exactly one second before retrying, all twelve retry together, at the same instant, and together again the next time. If each one draws a random wait between zero and one second, on average 1.2 calls arrive in each tenth of a second, instead of twelve at once. The draw does not reduce the total. It breaks up the crowd of people leaving the lift at the same moment. Brooker recommends adding that random part to the waits for the same reason [@brooker2019]. In the helper's configuration, look for the word *jitter*.

What happens inside the overload is in [aula:cascata]. The circuit breaker, which stops calling altogether, is in [aula:breaker].

## Line 9: the inner time limit must fit inside the outer one
The lesson's code has no clock, and the real system has two. The 2009 program waits for a certain time and gives up. Nobody can change that number, and perhaps nobody knows it. The helper chooses the time limit of each attempt. With $n$ attempts of limit $\tau$, waits $b_1, \dots, b_{n-1}$ between them and a margin $g$ for the helper's own work, everything must fit inside the program's limit $T$:
$$ n\,\tau + \sum_{i=1}^{n-1} b_i + g \;\le\; T \quad\Longrightarrow\quad \tau \le \frac{T - g - \sum b_i}{n} . $$

Suppose somebody measured it and found $T = 30$ seconds. With three attempts, waits of 1 and 2 seconds and a margin of 1, that leaves $\tau \le 26/3$, which is 8 seconds with safe rounding. If the helper uses 15 seconds per attempt, the second one ends at second 31. The program already gave up at 30, and the person has already clicked again.

```svg alt="Two timelines. Three attempts of 8 seconds end at second 27, before the program gives up at 30. Three attempts of 15 seconds go past 30 and carry on until 48" legenda="Each box is an attempt. Whatever crosses the dashed line is work for someone who has already left, and it may create a label nobody is waiting for."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">fits: 27 s with the waits</text><rect x="14" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="44.4" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><rect x="82.4" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="112.8" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><rect x="158.4" y="40" width="60.8" height="34" rx="5" fill="#34d399" opacity=".28" stroke="#34d399" stroke-width="2"/><text x="188.8" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">8 s</text><text x="14" y="116" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">does not fit: 48 s</text><rect x="14" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="71" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><rect x="135.6" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="192.6" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><rect x="264.8" y="130" width="114" height="34" rx="5" fill="#fb8b8b" opacity=".28" stroke="#fb8b8b" stroke-width="2"/><text x="321.8" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">15 s</text><path d="M242 34V196" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="242" y="216" font-size="15" text-anchor="middle" fill="#facc15">30 s: the program gives up</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M14 182H363.6"/></circle><text x="313.44" y="190" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">orphaned</text></svg>
```

The lower half of the drawing is the worst of both worlds. The helper goes on working for someone who has left, and the next click arrives as a new request. That is why the first task with an untouchable program is to **measure its time limit**: put a server that never answers in the carrier's place, and time it.

## Line 11: whoever stands in the middle cannot tell a repeat from a new request
Line 11 separates an answer from silence, and only silence goes back into the loop. The fix in the first pass added a key. It remains to decide **who** creates it, and that choice has an answer that can be proved.

::: teorema The helper alone does not remove duplicates
Suppose the program puts nothing in the request that distinguishes a repeat from a new request with the same content. Then no rule, however clever, allows the helper to create one label when the person repeated the request and two when she wanted two.
:::

::: demonstracao
Compare two stories. In the first, the program sends the request, gets no answer in time and sends it again. In the second, the person wants two identical labels, the first answer is lost in the same way, and the second request leaves at the same instant it would have left in the first story. The messages that reach the helper are the same, byte for byte and at the same times. A rule can use only what arrives. So it does the same thing in both stories (or, if it draws lots, does it with the same probabilities). Creating one label is wrong in the second; creating two is wrong in the first.
:::

The argument is a version of what Jerome Saltzer, David Reed and David Clark published in 1984. They observed that a network can suppress the duplicates it creates itself, but not those the application creates when it repeats, because to the network they are different messages. Only the application knows how to recognise them [@saltzer1984, p. 6 of the PDF]. The helper stands exactly where the network stood.

The program below puts the two choices side by side. The person asks for the label, the helper tries twice, no answer comes back, and the person asks again.

```python rodar
from itertools import count


def run(who_gives_the_key):
    created, fresh = [], count(1)

    def carrier(key, lost):
        if key not in created:
            created.append(key)
        return None if lost else created.index(key) + 1

    def helper(order, losses):
        own = who_gives_the_key == "helper"
        key = next(fresh) if own else order
        for lost in losses:
            if label := carrier(key, lost):
                return label

    helper("test 12", [True, True])
    helper("test 12", [True, False])
    return len(created)


for who in ("helper", "program"):
    print(f"key given by the {who}: {run(who)} label(s)")
```

The key created by the helper protects against the helper's own repeats, and only those. The key that comes from the program protects against all of them. The standard being written at the IETF follows this line: the key is a unique value generated by the **client**, and the server uses it to recognise new attempts at the same request [@jena2026]. It is a draft, version 09 of 21 November 2026, valid until 25 May 2027. It may change.

And when the program cannot be changed? Three ways out remain, in order of preference:

1. **Use a key that already exists in the request.** The test number identifies the parcel. The helper uses it as the key, and someone at the laboratory confirms, in writing, that nobody ever asks on purpose for two labels for the same test. The theorem was not defeated: a business rule made the second story impossible.
2. **Ask before repeating.** If the carrier has a lookup by test number, the helper looks it up after the silence and creates only if nothing exists. A window remains: the first creation may be under way when the lookup answers "no".
3. **Stop at the first failure.** Telling a person is a correct answer when the other two do not exist.

The HTTP standard backs this caution in strong language. A client should not repeat a non-idempotent operation by itself without some means of knowing it is safe. For a proxy, the text raises its voice: it **must not**, in any case, repeat such requests automatically [@rfc9110, section 9.2.2]. The difference makes sense in the light of the theorem: the client may know something that whoever stands in the middle does not. Whether the helper counts as client or as proxy is open to argument; the prudent reading, this lesson's own, is that it is a proxy until someone gives it the missing knowledge.

The four possible promises of a call, and how long to keep the keys, are in [aula:falhaparcial].

## Line 13: giving up clearly means speaking the program's language
After three failures, the helper returns "tell operations". Now look at line 16. The old program puts whatever it received after the word "print". The result would be `print tell operations`, and a label with that text would come out of the printer and be stuck on a sample.

It is a real defect in the example, left in view because it is the most common defect of this pattern. The helper invented an answer the program does not know. The correct rule: **the answer for giving up must be one the program already knew how to receive**. To find out which those are, use the same test server as for the time limit and answer with each error the carrier documented in 2009. Write down what the program does.

| The helper's answer | What the 2009 program may do | Does it serve? |
|---|---|---|
| A new text, with success | Prints the text | No |
| The error it already handles | Shows the usual message and does not print | Yes |
| A modern, more precise error | Freezes, or treats it as success | Only after testing |
| Nothing, until its limit runs out | Shows "no connection" | Acceptable, and slow |

The rich information (three attempts, which one failed, why) goes to the log and the alarm. The program receives the version it understands.

## Line 10: the log sees the call, and not its story
The helper knows there were three attempts at 14:02. It does not know which person, which screen or which batch caused them, unless the request says so. Istio's documentation admits this limit: the helper sees what enters and what leaves the program, and has no way of linking an exit to the entry that caused it. The one who can is the application, by copying an identifier from one to the other [@istiotrace2026].

For an untouchable program, the full link will not come. What is worth writing down is this: time, destination, attempt number, result, duration and the request's key. And what you do **not** write down is a decision too: in a laboratory, the body of the request may carry the name of whoever took the test. Record the key and leave the content out.

## Seven tests the pair must pass before going live
Testing the helper by itself shows that it retries. The defect of the printed label appears only when the two run together. This list is this lesson's own and fits in an afternoon, with a fake server in the carrier's place:

1. **A server that answers well.** Does the program behave the same with and without the helper? Compare the label byte by byte.
2. **A silent server.** Who gives up first? It has to be the helper.
3. **A server that creates and does not answer.** After the retry, how many labels exist on the other side? Count there, and not on the screen.
4. **A server that returns each known error.** What does the program show for each one?
5. **The helper switched off while the program runs.** What does the person see, and who is told?
6. **The helper upgraded during a request.** Does the request finish, fail clearly or vanish?
7. **An expired certificate.** Does the alarm sound before the expiry or after the queue forms?

Tests 3 and 5 find the most surprises, because they ask you to look away from the screen. Repeat the list at every new version of the helper: what goes to production is the combination of the two versions, as Burns and Oppenheimer point out.

## Leaving the helper is a project too
Almost every text about the pattern teaches you to put the helper in. The day for taking it out does come, because the program was replaced, because the mesh arrived or because the library became possible. The difficulty is not in switching off a process. It is in finding out what it began to do without anyone writing it down.

Five steps, proposed by this lesson, reduce the surprise:

1. **List the intentions.** Time limit, retries, key, encryption, log, and any exception added during an incident. Each line with its date and its reason.
2. **Give each one a destination.** It goes to the library, to the mesh, or ceases to exist. "Ceases to exist" needs a reason too.
3. **Switch the destination on before switching the origin off, except for retries.** Two logs live well together. Two retriers multiply. Retries move from one to the other in the same change.
4. **Swap one copy and compare for a week**, including a busy day. Look at the first-attempt rate, and not only at the screen.
5. **Delete the credential.** A switched-off helper with a valid key on the disk is the most dangerous remnant of the pattern.

The same script works in reverse, on arrival. Whoever writes the list of intentions on the first day pays little for it. Whoever rebuilds it years later is doing archaeology.

## Being born together and dying together takes more work than it seems
The definition says the helper lives together with the program. For years, Kubernetes did not know what that meant. The proposal that created official support lists the problems [@kep753]:

- **At the start.** The program could start before the helper and lose the first calls.
- **At the end.** The helper could close first, and the program's last calls fell into the void.
- **In a task that finishes.** An end-of-day job finished, and the group stayed on for ever, because the helper did not finish.
- **When memory runs short.** The helper usually reserves less memory and, for that reason, was the first chosen to be stopped.

The text reports that more than one company kept its own modified version of Kubernetes to solve this. The feature appeared in version 1.28 and has been stable since 1.33 [@k8ssidecar2026]. The syntax is discreet. This passage is for reading and was not executed:

```yaml
spec:
  initContainers:
    - name: ambassador
      image: example/ambassador:1.4.2
      restartPolicy: Always      # marks the helper
      startupProbe:              # the program waits for this
        tcpSocket:
          port: 8080
  containers:
    - name: labels
      image: example/labels:2009
```

The phrase that changes everything is `restartPolicy: Always` inside `initContainers`. With it, the helper starts first, is restarted if it falls and does not stop a task from finishing.

::: limite What the platform still does not promise
The same proposal states what is outside its scope: it does not serve as a security control that guarantees the program runs only while the helper is healthy, and restarting is a best effort [@kep753]. If passing through the helper is mandatory for security, the network must refuse whoever tries to leave by another way.
:::

The 2009 program may not even run in a container. The four questions hold equally for an operating system service: who comes up first, who goes down last, who restarts it and who dies when memory runs short. Write the four answers before installing.

# quebre
## Inside the same machine, the helper is a door without a porter
An outgoing helper usually holds what the program cannot hold: the certificate, the password, the access key to the carrier. It takes plain requests at the local address and adds the credential. Think about what that means. Whoever can reach the local address speaks to the carrier **in the laboratory's name**, with no password at all.

In Kubernetes, those who can reach it are all the containers in the same group, because they share the network [@k8ssidecar2026]. And the usual blocking tool does not help: the documentation of network policies records that it is not possible, today, to prevent local access [@k8snetpol2026]. On an old server, it is every program on the machine.

There is a second door, less often remembered. Envoy has an administration screen, useful for diagnosis. The project's threat model says that problems exploited only through it are not treated as security flaws, and that protecting it is the responsibility of whoever operates it [@envoythreat2026]. An administration port open in every copy is a gift to anyone who gets into one of them.

The library carries the opposite risk. The rule runs inside the program, and a compromised program can skip the rule. The authors of Meshlib, who move access checks inside the process, admit this clearly: it is a weaker border than that of a separate process [@mostafaei2026, p. 12].

| Security question | Library | Helper |
|---|---|---|
| Can a compromised program skip the rule? | Yes, it sits in its memory | Harder, if the network forces the passage |
| Can another process on the machine use the credential? | Only by reading the memory or the file | Yes, if the local address asks for nothing |
| How many places hold the credential? | One per program | One per helper |

Three precautions fit a company of any size: one helper per program, and never one for the whole machine when there is a credential; communication through a socket file with restricted permission, when the program accepts it; the administration port closed or tied to an operations account. [aula:menorpriv] deals with the rest.

## Alongside or in the centre: the mean downtime is the same
The first pass turned down the central piece because its failure stops everyone. The argument is right and needs one refinement. Suppose that either piece, central or alongside, is out 0.1% of the time, and that there are 20 copies of the program.

```python rodar
from math import comb


def at_least(n, u, k):
    return sum(comb(n, i) * u**i * (1 - u) ** (n - i) for i in range(k, n + 1))


n, u = 20, 0.001
print(f"mean downtime, both designs:      {u:.1%}")
print(f"central piece: everything down    {u:.3%}")
print(f"alongside: some copy down         {at_least(n, u, 1):.3%}")
print(f"alongside: 2 or more down         {at_least(n, u, 2):.3%}")

print("\nshare of failures with a common cause, and all down:")
for common in (0, 0.01, 0.1, 0.5):
    print(f"{common:4.0%}  {common * u:.4%}")
```

The mean downtime, added over all the copies, is equal. What changes is the **shape** of the failure. In the centre, it is rare and total. Alongside, it is twenty times more frequent and small: 2% of the time some copy is down, and almost never two. If the laboratory can print from another copy while one recovers, the distributed design wins comfortably. If each department depends on its own copy, the department that is down finds no comfort in the mean.

The second block shows what spoils the advantage. If a tenth of the downtime comes from a common cause (everyone's certificate expired, the wrong configuration went to all), the chance of everything stopping comes back. Independence between the copies has to be **maintained**, by releasing changes to the helper in stages: one copy, then some, then the rest.

::: limite The comparison favours one side
A serious central piece also runs in several copies, and then the difference shrinks. What does not shrink is the cost of coordination: every team comes to depend on the calendar and priorities of whoever looks after the centre. [aula:gateway] discusses that arrangement.
:::

## Libraries age, and that has been measured
The best argument in favour of the helper is the fast fix. There are independent data on the other side, and they are bad for libraries.

Raula Kula and colleagues followed more than 4,600 projects on GitHub and 2,700 libraries. The abstract says that 81.5% of the systems kept outdated dependencies, and that 69% of the people consulted did not know they were using a vulnerable version [@kula2017, p. 1]. The second number needs a magnifying glass: it was 11 of 16 answers, from 64 projects that could be contacted [@kula2017, p. 27]. So does the first: in the body of the paper, 81.5% is the mean, across the libraries studied, of the share of users that stayed on the old version [@kula2017, p. 19]. The direction is clear. The precision, less so.

Antonio Nappa and colleagues measured what happens when two products embed the same faulty code. In 80 vulnerabilities of that kind, the gap between the fix in one product and in the other had a median of 11 days and reached 118. Many machines were fixed in one program and exposed in the other [@nappa2015]. It is a photograph of the library problem: one flaw, many calendars. We read the abstract of that work.

In Brazil, Wagner Ferreira analysed 585 Java projects in production at a large financial institution, in 2024. He found known vulnerabilities in 99.53% of them. The encouraging part: of the direct dependencies, 92.40% had a newer version, and the swap was compatible in 86.3% of the cases assessed [@ferreira2025, p. vii do abstract]. The author warns that, for confidentiality, nobody outside can repeat the analysis [@ferreira2025, p. 45]. In these numbers, the obstacle is less technical than it looks. The fix existed and it fitted. Someone had to release it.

::: debate So does the helper solve it?
It solves half. Swapping the helper does not require compiling any program. But it requires someone to swap it, and it ages as well. Envoy releases a version every quarter and maintains each one for about twelve months [@envoyrel2026]. An ambassador installed and forgotten is without fixes a year later. The difference is that there is **one** piece to update, by **one** team. If that team does not exist, the helper is one more outdated dependency, and now with the credential inside.
:::

## The largest published fleet chose the library, and the reason does not travel
The strongest opposite case comes from Meta. ServiceRouter routes 99% of requests with an embedded library and leaves 1% to helpers and dedicated pieces. The authors estimate that moving everything to helpers would need hundreds of thousands more machines [@saokar2023, p. 970]. In their experiment, going through an intermediary more than doubled the CPU spent compared with the library, and the delay was 107% greater than that of a direct call without mesh features [@saokar2023, p. 978]. One detail is seldom quoted: the intermediary in that test sat on **another** machine. The number does not measure a process alongside.

The paper is frank about the price. Releasing a new version of the library is harder than swapping a helper, because it is compiled into tens of thousands of services. Meta pays that price with three things few companies have: 97% of the services are released without manual intervention; there is an obligation, for the whole company, to release regularly; and every large change in the library is born behind a switch that can be turned off in seconds, without releasing anything [@saokar2023, p. 981]. And not even there does the library serve everyone: services in Erlang cannot use it [@saokar2023, p. 970].

The question the case leaves for another company is not "are we as big as Meta?". It is "what share of our services was released in the last thirty days?". If the answer is 97%, the library is a serious option at any size. If it is 40%, it is a promise.

## The studies agree there is a cost and disagree about the cause
| Study | What it measured | What it named as the cause | Care when reading |
|---|---|---|---|
| Zhu and colleagues, 2022 | Envoy, by component | Interpreting the protocol: 62% to 73% in HTTP and gRPC | Leaves memory and the tail for later |
| Song and colleagues, 2026 | Envoy and Linkerd, request by request | Time waiting in the internal queue: 55% at the median, up to 88% in the tail | Preprint of December 2026 |
| Bremler-Barr and colleagues, 2024 | Four meshes with encryption on | The extra work that is on by default | One author is from Red Hat |

The numbers come from [@zhu2022, p. 8], [@song2026, p. 1-2] and [@bremlerbarr2024, p. 2]. The disagreement between the first two matters to anyone about to optimise. If the cause is interpreting the protocol, it pays to simplify the protocol or to move the function inside the program. If it is the internal queue, the remedy is another: the second group reports that a one-line change in Envoy cut the median delay by 20% [@song2026, p. 1]. Both may be right under different loads, since the first adds up mean working times and the second follows each request, even while it stands still.

The third shows the weight of configuration. With mandatory encryption, the delay rose by 166% in Istio with a helper, 33% in Linkerd, also with a helper, and 8% in Istio without a helper per copy [@bremlerbarr2024, p. 2]. Two products with the same design ended up much further apart than the name "sidecar" would suggest. **The design does not determine the cost.** Measure the product, with your configuration and your message.

## There are places between the two
If the cost comes from packing and unpacking the message twice, the way out is to do it once, wherever that is. mRPC takes the packing out of the program and puts it in a service of the machine, with shared memory; the rule is applied before the message is packed, and the service can be upgraded without stopping the programs [@chen2023, p. 1-4]. Meshlib goes the other way: the rule moves to an optional library, and whoever does not use it keeps going through the helper [@mostafaei2026, p. 1]. gRPC without a network helper is the product version of that idea, and even so it keeps a small agent alongside to fetch configuration and certificates [@landow2021].

```svg alt="Four stacked places for the same rule: in the program, alongside, on the machine and on the network, with a downward arrow showing fewer pieces and larger failures" legenda="Read from top to bottom. At each step there are fewer pieces to update and more programs stopped when one of them fails."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">where the rule is applied</text><rect x="14" y="40" width="150" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="89" y="69" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">in the program</text><text x="180" y="60" font-size="15" text-anchor="start" fill="#e6edf3">library</text><text x="180" y="80" font-size="15" text-anchor="start" fill="#a9b7c6">no hop</text><rect x="14" y="98" width="150" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="89" y="127" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">alongside</text><text x="180" y="118" font-size="15" text-anchor="start" fill="#e6edf3">one per copy</text><text x="180" y="138" font-size="15" text-anchor="start" fill="#a9b7c6">one local hop</text><rect x="14" y="156" width="150" height="46" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="89" y="185" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">on the machine</text><text x="180" y="176" font-size="15" text-anchor="start" fill="#e6edf3">one per machine</text><text x="180" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">shared</text><rect x="14" y="214" width="150" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="89" y="243" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">on the network</text><text x="180" y="234" font-size="15" text-anchor="start" fill="#e6edf3">central piece</text><text x="180" y="254" font-size="15" text-anchor="start" fill="#a9b7c6">shared by all</text><path d="M356 48V248" stroke="#a9b7c6" stroke-width="3"/><path d="M356 260L349 246H363z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M356 48V250"/></circle><text x="386" y="290" font-size="15" text-anchor="end" fill="#e6edf3">downwards: fewer pieces, larger failures</text></svg>
```

Notice what is left in all the designs: **something** stays alongside. The traffic can be taken out of the helper. It is harder to take away its task of fetching keys and configuration, because that has its own calendar and does not belong to the program.

## When the program begins to know about the helper, the deal changes
The ambassador in this lesson is discreet: the program thinks it is talking to the carrier. There is another family, in which the program calls the helper on purpose and asks it for services. Dapr is the best-known example. The process alongside offers, at a local address, operations to keep state, publish messages, read secrets and call other services [@daprdoc2026].

The gain is real: any language that can make an HTTP call uses all of it without a library. So is the price. With the discreet ambassador, removing the helper means changing an address. In the second family, the program's code is written in the helper's language, and removing it means rewriting those calls. The documentation itself warns that, during start-up, the program cannot yet use the components [@daprdoc2026]. The helper has entered the program's starting order.

| Question | Discreet helper | Helper with services of its own |
|---|---|---|
| Does the program know it exists? | No | Yes, and depends on it |
| Does it serve untouchable code? | Yes | No |
| How do you leave? | You change the address | You rewrite the calls |
| What has it become? | A path | A platform |

Neither column is the wrong one. The mistake is to enter the second with the argument of the first: "it is only a process alongside, we can take it out whenever we like".

## The helper's product can end as well
In September 2024, AWS announced the end of App Mesh, its mesh service with helpers, for 30 September 2026, and named as successor a service in which the cloud itself looks after the helpers [@awsappmesh2024]. Whoever had put time limits, retries and encryption in that product's configuration had to translate it all into another configuration.

The program did not change, and that is the advantage of the pattern. But the network rules of dozens of programs were written in the language of one product. The practical lesson: keep, outside the tool, a sheet with the **intention** of each rule. "Labels: three attempts, 8 seconds, only with a key, because the program gives up at 30."

Slack lived without that sheet when it changed its network intermediary, from HAProxy to Envoy, in a six-month migration. The team says that it spent a great deal of time separating what mattered in the old configuration from what was left over, that it had to reproduce a mistake because other programs depended on it and that, for a while, it broke a metric of active users [@slack2021]. It is the account of those who did it, and a generous one. The case is about a piece at the entrance, not a helper per copy, and the teaching holds for both.

## A Brazilian case in health
Jacyana Nunes, in a professional master's dissertation at UFRN (the Federal University of Rio Grande do Norte), proposed a mesh with helpers for SigSaúde, an electronic health records platform for teaching clinics. Her problem was seeing: traditional monitoring tools could not follow a transaction across several services [@nunes2019]. The choice matches this lesson on one point: observation was added by the infrastructure. We read the abstract, which announces tests in a controlled environment and gives no numerical result. We did not find, in this search, a Brazilian study that measures the cost of helpers in production.

From Sri Lanka comes another variation. At the University of Moratuwa, Y. M. V. M. Yapa proposed putting the **choice of the form of communication** itself in the helper, so that it can change while the program runs, without altering the code [@yapa2024]. Again we read the abstract. The idea is attractive and dangerous: swapping a call for a message changes what the program may assume about the answer, as [aula:sincassinc] discusses.

## The layer that solves a problem between people
Why do so many companies choose the helper when the library would be faster? The papers speak of languages. The conversations usually speak of access. The network team cannot change other people's code, and asking forty teams to update a library is a negotiation of months. The helper turns forty requests into one release. The authors of mRPC say it from another angle: many policies are mandatory, and the team that operates the network may not be able to trust the library inside each program [@chen2023, p. 2].

It is a legitimate reason, and it brings a transfer of power that deserves to be said aloud. After the helper, the network team changes the behaviour of a program **without the owning team knowing**. A time limit cut from 10 to 5 seconds, on a Tuesday afternoon, becomes an incident in someone else's application, and that person opens their own code and finds no change at all.

The remedy is an agreement of three lines. Every change of rule appears in the same channel where the owning team sees its own releases. The owning team can roll back a rule of its own program without asking permission. And the time limit, the retries and the key of each destination are decided by the owning team; the encryption, the certificate and the helper's version, by the network team. [aula:resolvidorisco] helps to write that division.

## Who pays when the untouchable program lives longer
The ambassador gave the 2009 program a few more years. That is a benefit and a debt, and the two fall on different people. The laboratory postpones an expensive purchase. Whoever is on call gains one more piece that fails at night. Whoever works at the bench keeps the same old screen, with the same old defects. And the next person hired to look after it learns a program that nobody can fix.

None of this condemns the decision. It asks for three more lines in it: until when the helper will hold the old program up, what has to happen for the replacement to begin and who is called when it falls. A patch with a deadline is engineering. A patch without one is a decision not to decide, taken on behalf of whoever is on call.

## When not to use it
- **The program can change, there is one language and releases are frequent.** The library does it better, with fewer pieces.
- **The call is local, very fast and very frequent.** A hop of 0.17 ms on a read of 0.2 ms almost doubles the time.
- **The function needs to know the reason for the call.** Priority for an urgent patient is a business rule, and the helper only knows it if the program tells it.
- **There is no owner.** Without a team to update and answer for it, the helper ages with the credential inside.
- **The mesh already does it.** A second retrier multiplies requests. Add only what it does not cover.

# agora
## A script for Monday
Choose one outgoing call from a program you know. Fill in the sheet in an hour, with those who operate it and those who use it.

| Question | Laboratório Vitória (fictional) | Your case |
|---|---|---|
| Can the code be changed and released? | No | |
| When was the last release? | 2009 | |
| How long does the program wait before giving up? | 30 s, measured with a silent server | |
| How long does the call take, at the median and the 99th percentile? | 300 ms and 2 s | |
| Can a repeat create something twice? | Yes, a label that is charged | |
| Which key already exists in the request? | The test number, one label per test | |
| Who else repeats along the way? | The person, by clicking again | |
| What does the program do with each error? | Handles "no connection"; prints the rest | |
| Who updates and answers for the helper? | The operations team, with a deputy | |
| When should it leave? | When the program is replaced, review in 12 months | |

If the first answer is "yes" and the second is "last week", start with the library. If the row about duplicates stays blank, retries stay off until someone fills it in.

## Exercises
::: exercicio 1. Sidecar, ambassador or adapter?
Classify: (a) a process that turns the program's measurements into the monitoring format; (b) a process that downloads the new certificate and writes it to a folder; (c) a process that takes the query at the local address and chooses between two databases; (d) a single process per machine that encrypts the traffic of every program.
:::

::: solucao
(a) Adapter: it standardises what the world sees of the program. (b) Sidecar: it accompanies the program and is not in the path of the calls. (c) Ambassador: it simplifies the outside world for the program. (d) None of the three under our definition, because it does not live together with one program; it is a service of the machine. By Microsoft's documentation, it may still be called a shared ambassador. The criterion is worth more than the name: how many programs stop when it stops?
:::

::: exercicio 2. The time limit that fits
An old program gives up at 12 seconds. You want three attempts, with waits of 0.5 and 1 second and a margin of 0.5. What is the largest time limit per attempt? The supplier answers within 5 seconds 99% of the time. What do you do?
:::

::: solucao
$\tau \le (12 - 0.5 - 1.5)/3 \approx 3.3$ seconds. That limit would cut off good answers that would take between 3.3 and 5 seconds, and each cut would create a needless repeat. With two attempts and one wait of 0.5, the limit rises to $(12 - 0.5 - 0.5)/2 = 5.5$ seconds and covers the 99th percentile. Two patient attempts are better here than three hurried ones.
:::

::: exercicio 3. The token brake
A client uses the brake described in "Line by line", with a maximum of 20 tokens and 0.25 given back per success. It stops retrying at 10 tokens or fewer. From what failure rate does it tend to stop? Starting from 20 tokens, how many calls does it take to stop when everything fails? And when half fails?
:::

::: solucao
The mean change per call is $0.25(1-f) - f = 0.25 - 1.25 f$, negative when $f > 20\%$. With everything failing, it loses one token per call: 10 calls. With half failing, it loses $0.375$ on average, and takes about $10/0.375 \approx 27$ calls. The brake is fast in a total outage and slow in a partial one. If the partial one worries you, reduce what is given back.
:::

::: exercicio 4. Why regularity wins
Prove that, with $n$ releases in $D$ days, the mean wait for the next release is at least $D/(2n)$, and say when that minimum is reached.
:::

::: solucao
By the first form of the theorem, $E[W] = \sum d_i^2 / (2D)$. The Cauchy-Schwarz inequality gives $(\sum d_i)^2 \le n \sum d_i^2$, that is, $\sum d_i^2 \ge D^2/n$. So $E[W] \ge D/(2n)$, with equality only when all the $d_i$ are equal. The consequence for management: with the same number of releases a year, the regular calendar exposes you least. A target of "50 releases a year" can be met with a wait four times longer.
:::

::: exercicio 5. The sum that changes hands
Three languages, a library at 80,000 per language per year, a helper with a fixed cost of 90,000, a thousand copies at 2 a year each, and 0.096 a year for each request per second on average. Find the break-even point. Real traffic is 5,000 requests per second: who wins and by how much? What happens if the true fixed cost is 400,000, because the on-call rota needs more people?
:::

::: solucao
Break-even at $(240{,}000 - 90{,}000 - 2{,}000)/0.096 \approx 1.54$ million requests per second. At real traffic, the helper costs $90{,}000 + 2{,}000 + 480 = 92{,}480$ against 240,000. With a fixed cost of 400,000, it loses at any traffic. Almost all the sensitivity is in the fixed cost, which is people, and that is precisely the part product comparisons leave out.
:::

## A qualifying case: the blood centre and the three teams
::: exercicio 6. Decide and defend
Hemocentro Serra Azul, a fictional blood centre, has three programs that call the same state service for blood bags. The numbers are invented.

- **Screening**, in Java, released every week. It makes 900 queries per second to a local cache, of 0.4 ms each, and few calls to the state service.
- **Booking**, without source code, 12 copies. It makes 2 bookings per second, of 400 ms. It gives up at 10 seconds. A doubled booking blocks a bag another hospital could use.
- **Reports**, in Python, released three times a year. It only makes queries.

Management wants "one standard". The network team offers a helper for all. The Java team offers its library. The auditors require an encryption flaw to be fixed within 15 days. The state service accepts an optional idempotency key, and the order number appears in Booking's request. A nurse warns you: sometimes she asks for two bags for the same patient, in the same order.

Write the decision on one page: what each program uses, why, what you turn down and what you still need to find out.
:::

::: solucao
**A defensible answer.** Decide by type of call, with one common policy and two realisations.

- **Screening uses the library.** A helper in HTTP mode would add about 0.17 ms to a query of 0.4 ms, 42% more. CPU is not the argument: 900 queries per second would spend 0.3 of a core. A fix within 15 days suits a team that releases every week.
- **Reports uses the helper.** With three releases a year, the mean wait would be some 61 days, if they were regular. The library meets the 15 days only if the team changes its pace, and that is a legitimate way out too. As there are only queries, repeating is safe.
- **Booking uses the helper, for want of an option, with creation retries off at first.** The time limit allows three attempts: with waits of 0.5 and 1 second and a margin of 1, 2.5 seconds are left for each, well above 400 ms. What is missing is the key. The order number **does not serve by itself**: the nurse said that one order may be worth two bags. It is the second story of the theorem, happening for real.

**What to turn down.** The single standard. What gets standardised is the policy: time limits, a mandatory key to repeat a creation, logging, encryption fixed within 15 days. The mechanism varies.

**What to find out.** If the request carries the number of bags or an item number, the key becomes order plus item. If it does not, the way out is to query before repeating, or to tell a person. What Booking does when it receives each error. Whether another program on the machine can reach the local address.

**Another defensible answer.** A helper for all three, with Screening's cache queries kept out of it. It gains a single team to update and a single configuration to audit. It loses if Screening depends on rules by type of patient.

**Marking criteria.** (1) Used the nurse's warning to reject the naive key: 3 points. (2) Separated delay from CPU with sums: 2. (3) Linked the auditors' deadline to the pace of releases: 2. (4) Fitted the attempts inside the 10 seconds: 1. (5) Named an owner and a leaving date for Booking's helper: 1. (6) Told policy from mechanism when answering management: 1. Whoever chose a product without touching item 1 does not pass, because that mistake takes a bag from someone.
:::

## A research project that fits in one term
**Question.** How much of a supplier's decline is hidden by retries before anyone notices?

**Method.** In a laboratory of your own machines, put an ambassador with a log in front of a simulated server. Raise the failure slowly, in two regimes: independent failures and bursts. Compare when an alarm on the rate seen by the program goes off and when an alarm on the first attempt does.

**Data.** The delay between the two alarms, in minutes and in requests, with at least thirty repetitions per regime and a recorded seed.

**Threats to validity.** The simulated server has none of a real one's memory; the threshold of each alarm must be set for the same number of false alarms, or the comparison is unfair; and the result holds for the retry policy tested. If a company lends its logs, remove people's data before looking.

# lembrar
## What is firm, what is custom and what is a bet
**Firm, by proof.** Whoever stands in the middle cannot separate a repeat from a new request without help from the end. Inner time limits that do not fit in the outer one create orphaned work. Irregular releases wait longer for the fix than the mean suggests.

**Firm, by measurement, with context.** A helper in HTTP mode adds something in the hundreds of microseconds per passage and spends CPU in proportion to traffic. Embedded dependencies fall behind in most of the projects examined.

**Custom.** Three attempts. One helper per copy. Retrying at a single point in the stack. They are good choices from people who run large systems, with little controlled comparison behind them.

**A bet.** That taking the helper out of the path, and leaving only configuration alongside, will give the best of both worlds. There are prototypes with good numbers and little reported time in use.

## The debate: will the mesh swallow the ambassador?
On one side, Microsoft's own documentation recommends using the platform's solution when it already offers encryption, traffic and policies, instead of creating your own ambassador [@azureamb2026]. On the other, the same page lists what meshes do not cover well: unusual protocols and forms of connection. The 2009 program, which speaks a 2009 protocol, lives there.

This lesson's reading: for ordinary traffic between modern services, the home-made ambassador tends to disappear. It remains where it was always most useful, at the border with what cannot change. What would change our mind: meshes that accept the translation of old protocols with the same support they give HTTP.

## Open problems
::: aberto Where a helper's delay comes from
Song and colleagues state that there is no consensus about the origin of the cost and, for that reason, about the remedy [@song2026, p. 1]. **How to investigate:** apply both methods, by component and by request, to the same load and the same version. **Data:** time per request, with the queue separated from the work. **Threat:** the measuring instrument alters what it measures. **What would change the conclusion:** both techniques assigning the cost to the same part.
:::

::: aberto How to build systems that resist unknown outages
Bronson and colleagues leave open a systematic method against metastable failures not yet seen [@bronson2021, p. 221]. The survey that followed found 22 cases in 11 organisations, and retries appear among the mechanisms that sustain several of them [@huang2022, p. 1, 4]. **The question for helpers:** is a fleet of independent retriers, each with its own brake, stable as a whole? **Method:** simulation with load near the limit, varying the number of helpers. **Threat:** the model forgetting a hidden repeat, such as the person who clicks.
:::

::: aberto How much of the rule can live inside the program without losing the guarantee
Meshlib accepts a weaker border in exchange for speed and today serves only Java with a specific framework [@mostafaei2026, p. 12]. **How to investigate:** define attacks in which the program is compromised and check which rules still hold in each design. **Data:** rules bypassed per attack. **Threat:** attacks chosen by whoever created the defence.
:::

## What to take to the next decision
1. Ask who can change, and on what calendar, before asking what is faster.
2. A helper that observes isolates failures. A helper in the path adds one. Give it an owner.
3. Count every retrier and leave one.
4. Measure the old program's time limit and make everything fit inside it.
5. Repeating a creation requires a key, and the key comes from whoever knows the intention.
6. Give up with an answer the program already knew.
7. Put the alarm on the first attempt.
8. Write the leaving date.
