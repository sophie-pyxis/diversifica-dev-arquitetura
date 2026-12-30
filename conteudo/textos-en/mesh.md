# ideia
## What a mesh sells is a place for the rule
The first pass compared hours. Before the sum comes a question: what exactly are you buying?

When Google, IBM and Lyft announced Istio, in May 2017, the promise was to connect, secure, manage and observe services in a uniform way, without changing their code [@istio2017]. The word that does the work is **uniform**. Encrypting one conversation was already possible. What was missing was encrypting all of them in the same way, with a rule written in one place.

::: definicao Service mesh, in this lesson
A **mesh** (service mesh) is a set with three parts:
1. a **data plane**: network helpers through which the calls between services pass;
2. a **control plane**: the program that hands out the rule to all the helpers;
3. an **identity for each service**, which the helpers check before accepting a conversation.
:::

Take away the control plane and what remains is a lone helper beside a program. That is a sidecar or an ambassador, and it is in [aula:ambassador]. Take away the traffic inside and leave only what comes from outside: that is a gateway, and it is in [aula:gateway]. The mesh begins when **someone starts to command all the helpers at the same time**. The gain and the risk are born of that same sentence.

## Four places for the helper to live
Many people use "mesh" and "sidecar" as synonyms. They are not. NIST, the standards institute of the United States, published a guide in 2024 that compares four arrangements [@chandramouli2024, p. 7]. Before the table, a few terms. A **pod** is one running copy of a service. **L4** is the layer that sees connections: who talks to whom. **L7** is the one that understands the request: which address, which method, which response.

| Arrangement | Where the helper sits | Example |
|---|---|---|
| Beside | One per pod, doing L4 and L7 | Istio in sidecar mode |
| Split | L4 per machine; L7 per service or group | Istio in ambient mode |
| Per machine | One per machine, doing both | An arrangement in which all the services there share the same L7 |
| Inside | A library in the program itself | gRPC with no external helper |

```svg alt="Four panels with two services each. Beside: one helper in each service. Split: L4 on the machine and L7 apart. Per machine: one helper with L4 and L7. Inside: the helper is part of the service" legenda="Count the helpers, in yellow and purple: that is what you pay for in machines. Then see who shares them: that is who fails, or is broken into, together."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="8" y="8" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="102" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Beside</text><text x="102" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">one per copy</text><rect x="28" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="68" y="53" width="20" height="20" rx="4" fill="#facc15"/><rect x="106" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="146" y="53" width="20" height="20" rx="4" fill="#facc15"/><rect x="204" y="8" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="298" y="32" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Split</text><text x="298" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">L4 on machine, L7 away</text><rect x="224" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="302" y="46" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="224" y="90" width="70" height="24" rx="6" fill="#facc15"/><text x="259" y="107" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L4</text><rect x="316" y="90" width="54" height="24" rx="6" fill="#c084fc"/><text x="343" y="107" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L7</text><rect x="8" y="158" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="102" y="182" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Per machine</text><text x="102" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">one for all</text><rect x="28" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="106" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="240" width="146" height="24" rx="6" fill="#facc15"/><text x="101" y="257" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">L4 + L7</text><rect x="204" y="158" width="188" height="142" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="298" y="182" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Inside</text><text x="298" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">in the library</text><rect x="224" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="248" y="203" width="20" height="20" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><rect x="302" y="196" width="68" height="34" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="326" y="203" width="20" height="20" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><rect x="20" y="314" width="22" height="14" rx="3" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="327" font-size="15" text-anchor="start" fill="#6aaeff">service</text><rect x="150" y="313" width="16" height="16" rx="3" fill="#facc15"/><text x="174" y="327" font-size="15" text-anchor="start" fill="#facc15">helper</text></svg>
```

The last row is a surprise. Can a library be a mesh? It can, if a control plane commands it. Meta has worked like this since 2012. In the paper that describes the system, 99% of calls go through a library linked into the program, and 1% through separate helpers or dedicated servers. The stated reason is the machine cost of the extra hop [@saokar2023, p. 969-970]. The 1% exists because there are services in Erlang, a language the library does not support [@saokar2023, p. 970-971].

This changes the question of the first pass. It set "library" against "mesh". A more exact opposition is between a **rule that each team applies when it can** and a **rule that someone hands out to all**. Meta's library is on the second side. The library at Banco Alameda, which each team updates at its own pace, is on the first.

## What the network can do completely, and what it only begins
In 1984 Jerome Saltzer, David Reed and David Clark wrote an argument that works as a sieve for any mesh. Certain functions can only be done completely with the knowledge of those at the ends, that is, of the application. Done along the way, they are incomplete, and are sometimes still worth having as a gain in performance [@saltzer1984, p. 2].

They applied the argument to encryption, in three parts. Whoever encrypts in the middle has to be trusted with the keys. The data is in the clear between the point that decrypts and the application. And the application still has to check whether the message is authentic [@saltzer1984, p. 5]. All three describe a sidecar, 33 years ahead of time.

Pass the mesh's tasks through that sieve:

| Task | What the mesh delivers | What stays with the service |
|---|---|---|
| Encrypting between machines | Complete, between the helpers | The stretch between helper and program |
| Saying which service is calling | Complete | Nothing |
| Saying whether **this person** may see **this account** | Does not deliver | Everything |
| Measuring requests, errors and time | Almost complete | The meaning: a "200" may carry a wrong balance |
| Trying again | The repetition | Knowing whether repeating is safe |
| Limiting time | The cut | What to show when time runs out |

The third row is the one most often forgotten in meetings. The fifth is the most dangerous, and comes back later with a sum.

The sieve also shows where the mesh is strong. The complete rows are exactly the ones every audit asks for and no team likes to maintain: encryption, identity and the same measurements in every language. **If your need lies in the complete rows, the mesh is a candidate. If it lies in the others, it will disappoint.**

## Three questions before the sum
1. **What requirement exists today, and who wrote it?** "It would be nice to have" does not pay for people on call.
2. **Who answers when the mesh goes down?** Give names. A piece that every call passes through needs someone awake.
3. **How do you get out of it?** If nobody can say, the choice is larger than it looks. The rigour should follow the cost of turning back, as in [aula:reversivel].

If any of them lacks an answer, the sum of hours is not yet the next step.

# imagine
## The post office can also bring the village to a halt
The picture of the post office gets the fixed cost right: the building costs almost the same with a hundred houses or with a thousand.

It hides three things. The first: before, if a family lost a letter, it was one family's problem. Now all the letters go through the porters, and all the porters follow the same rule book. A mistake in the rule book reaches **every** door on the same morning.

The second: the porter knows which house the letter came from. The porter does not know whether the person who signed it had the right to ask for that. A perfect seal on an improper letter is still an improper letter.

The third is the obliging porter. If nobody answers, the porter knocks again, and again. With one house, that is kindness. With a thousand porters knocking at the door of someone who is ill, nobody gets any rest.

# preveja
## "Everybody uses one already"
It is the most common argument in the meeting, and the weakest. Look at four figures from the same decade, all published by bodies from the industry:

| When | Who answered | What they said |
|---|---|---|
| End of 2021 | 253 people from the CNCF and Kubernetes communities | 70% run a mesh in production or development [@cncf2022, p. 2, 6] |
| 2023 and 2024 | CNCF's annual survey, 988 and 689 answers | Use in production fell from 50% to 42% [@cncf2025, p. 22] |
| 2023 to 2025 | Backend developers, in a SlashData survey | Use fell from 18% to 8% [@slashdata2025, p. 18] |
| Published in January 2026 | CNCF's annual survey, the most advanced group | 39% use one in production [@cncf2026, p. 16] |

```svg alt="Bars: 70% in the community survey of 2021; 50% and 42% in the annual survey of 2023 and 2024; 18% and 8% among backend developers in 2023 and 2025" legenda="Compare only bars of the same colour. Each colour is a question put to a different group; between colours, the distance shows who answered."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3">253 from the community, 2021</text><rect x="14" y="35" width="308" height="18" rx="4" fill="#facc15"/><text x="330" y="50" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">70%</text><text x="14" y="78" font-size="15" text-anchor="start" fill="#e6edf3">Annual survey, 2023</text><rect x="14" y="85" width="220" height="18" rx="4" fill="#6aaeff"/><text x="242" y="100" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">50%</text><text x="14" y="128" font-size="15" text-anchor="start" fill="#e6edf3">Annual survey, 2024</text><rect x="14" y="135" width="185" height="18" rx="4" fill="#6aaeff"/><text x="206.8" y="150" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">42%</text><text x="14" y="178" font-size="15" text-anchor="start" fill="#e6edf3">Backend developers, 2023</text><rect x="14" y="185" width="79" height="18" rx="4" fill="#34d399"/><text x="101.2" y="200" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">18%</text><text x="14" y="228" font-size="15" text-anchor="start" fill="#e6edf3">Backend developers, 2025</text><rect x="14" y="235" width="35" height="18" rx="4" fill="#34d399"/><text x="57.2" y="250" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">8%</text></svg>
```

The figure changes with **who answers**. The first survey asked people who were already part of the community, and the questionnaire was about meshes. Those with no interest do not reply. The third asked people who write programs, and some of them may be sitting on top of a mesh without knowing it: the report itself mentions the possibility that the technology has passed to platform teams and dropped out of sight [@slashdata2025, p. 18]. None of the four figures says whether **you** need one. The general subject, of taking the right rate as a starting point, is in [aula:taxabase].

What the figures support is modest and useful: a mesh is not the natural destination of every company, and the measured interest fell in two independent series. The CNCF report suggests complexity, cost and performance as possible explanations [@cncf2025, p. 22]. They are suggestions from those who wrote the report. The survey did not ask for the reason.

## "It is the encryption that weighs"
Almost everyone bets that the delay comes from cryptography. Anat Bremler-Barr and colleagues measured the two apart. With the program itself doing mTLS, and no mesh at all, 99th percentile latency rose by up to 3% [@bremler2024, p. 4]. With the mesh doing the same job, at 3,200 requests per second, it rose 166% in Istio with sidecars, 99% in Cilium, 33% in Linkerd and 8% in Istio ambient [@bremler2024, p. 2].

Switching off encryption in Istio with sidecars barely changed the throughput. Switching off the reading of HTTP as well multiplied it by almost five [@bremler2024, p. 5]. **Encrypting is not the expensive part. Opening, understanding and reassembling each request is.** Those who need only encryption and identity can pay far less than those who want to route by address, as long as they know how to ask.

Two cautions. One of the authors works at Red Hat, which supported the research. And the Cilium tested did not encrypt conversation within the same machine, by design [@bremler2024, p. 4-5]. Comparing its time with that of the others is comparing different services.

## "With no change to the code, the team will not even notice"
Yihao Chen and colleagues read what people ask when they adopt a mesh: 5,497 questions in public forums. Almost half, 48.3%, were about errors. In ordinary microservices, it was 29.9% [@chen2023, p. 3, 18]. Only 6.3% asked to understand a concept.

The most instructive detail is the shape of the repair. In 70% of cases, changing a few lines of configuration solved it. One of them took 24 messages and 13 months until someone found that the name of a port was wrong [@chen2023, p. 46]. The code of the service did not change. The place of the error did, from a program the team knows to a file that almost nobody can read.

They are public questions, asked up to the beginning of 2022. Those who had no trouble did not ask. The study says **how** people stumble, and not how many companies do.

# rodar
The five programs that follow run on your machine, with no network. The first uses the invented numbers of the first pass. The others start from published values, with the source beside them, applied to a fictional company. None of them installs a mesh: they show the shape of the sum, and not the behaviour of a product.

## The number of services that changes the answer changes with the price of machines
The first pass found the tie near 28 services, with three languages, and then showed that machines turned the result around. Put the two together.

```python rodar
from math import floor


def crossover(langs, fixed=80, lang=12, lib=2, mesh=0.4, machine=0):
    """First number of services at which the mesh costs less."""
    gain = lib - mesh - 4 * machine
    gap = fixed - langs * lang
    if gain <= 0:
        return "never"
    return max(0, floor(round(gap / gain, 6)) + 1)


print("languages           1     2     3     4")
for name, cost in [
    ("no machines", 0),
    ("helper at 10", 10 / 60),
    ("helper at 20", 20 / 60),
]:
    row = [crossover(n, machine=cost) for n in range(1, 5)]
    print(f"{name:14}", *(f"{x:>5}" for x in row))

print("3 languages, helper at 20, one guess at a time:")
base = {"fixed": 80, "lang": 12, "lib": 2, "mesh": 0.4}
for name, value in base.items():
    less, more = (crossover(3, machine=1 / 3, **{name: value * f}) for f in (0.7, 1.3))
    print(f"  {name:6} -30%: {less:>5}   +30%: {more:>5}")
```

```svg alt="Three lines. The library's crosses the hours-only mesh at 28 services and the mesh with machines at 166" legenda="Hours per month, with three languages and a helper at 20 per month. The dashed line climbs almost alongside the library's, which is why the crossing runs far away. Invented numbers."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><path d="M52 20V238H376" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="132" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="212" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="292" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">150</text><text x="372" y="257" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><text x="46" y="197" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><path d="M52 192.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="151" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><path d="M52 146.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="105" font-size="15" text-anchor="end" fill="#a9b7c6">300</text><path d="M52 100.0H372" stroke="#26323f" stroke-width="1"/><text x="46" y="59" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><path d="M52 54.0H372" stroke="#26323f" stroke-width="1"/><path d="M52 221.4L372 37.4" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M52 201.2L372 164.4" stroke="#34d399" stroke-width="3" fill="none"/><path d="M52 201.2L372 41.7" stroke="#fb8b8b" stroke-width="3" fill="none" stroke-dasharray="7 5"/><circle cx="96" cy="196.1" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="316" cy="69.6" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="116" y="218.14" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">28</text><text x="308" y="55.64" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">166</text><text x="214" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">number of services</text><path d="M60 297H92" stroke="#6aaeff" stroke-width="3"/><text x="102" y="302" font-size="15" text-anchor="start" fill="#6aaeff">library</text><path d="M60 319H92" stroke="#34d399" stroke-width="3"/><text x="102" y="324" font-size="15" text-anchor="start" fill="#34d399">mesh, hours only</text><path d="M60 341H92" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="102" y="346" font-size="15" text-anchor="start" fill="#fb8b8b">mesh with machines</text></svg>
```

Read the column for 3. Without counting machines, the mesh starts to cost less at 28 services. With a helper at 10 per month, at 48. With one at 20, the price in the first pass, at 166. **With the same hours, the turning point sits almost six times further away because of one line that is usually left out of the spreadsheet.**

The second part of the program gets one guess wrong at a time, 30% down and up. Notice the line `lib`, the hours per service that the library takes. Thirty per cent less, and the mesh never pays. Thirty per cent more, and it pays at 51 services. It is the guess that moves the decision the most, and almost always the one nobody has measured. Before comparing products, measure **that** number: how many hours, in the last quarter, each team spent updating the communication library.

## How much machine a mesh asks for
Istio publishes the consumption measured in version 1.24: at one thousand requests per second, of 1 KB each, a sidecar uses about 0.20 of a core and 60 MB; the machine helper, 0.06 and 12 MB; the L7 helper of ambient mode, 0.25 and 60 MB [@istioperf]. The program applies those values to 60 services with four copies each, on 12 machines.

```python rodar
SERVICES, COPIES, NODES = 60, 4, 12
THOUSAND = 6  # thousands of calls per second between services
pods = SERVICES * COPIES

# cores per thousand requests per second and MB (Istio 1.24)
modes = {
    "beside (sidecar)": (2 * 0.20 * THOUSAND, pods * 60),
    "per machine, L4": (2 * 0.06 * THOUSAND, NODES * 12),
    "L4 and L7 (waypoint)": (
        (2 * 0.06 + 0.25) * THOUSAND,
        NODES * 12 + SERVICES * 2 * 60,
    ),
}
print(f"{pods} copies             cores     GB")
for name, (cores, mb) in modes.items():
    print(f"{name:20} {cores:6.1f} {mb / 1000:6.1f}")

print(f"reserving 0.1 core per copy: {pods * 0.1:.0f} cores")
core, memory = 1500 / 15000, 5000 / 15000
print("at the pace of the paper's largest customer:", end=" ")
print(f"{pods * core:.0f} cores, {pods * memory:.0f} GB")
```

By measured use, everything looks cheap: 2.4 cores for 240 copies. The last part tells another story. A configuration that reserves 0.1 of a core per copy, like the one cure.fit found in the default of the time [@curefit2020], sets aside 24 cores, used or not. And 0.1 of a core per copy is also what appears at the largest customer described by Alibaba: 1,500 cores and 5,000 GB for 15 thousand copies, 10% of the total [@song2024, p. 862].

The tenfold difference has an explanation. The laboratory measures a small configuration, and the helper's memory grows with the size of the rule it holds [@istioperf]. In production, the rule is large and the slack is deliberate. **Always ask for two numbers: what the piece uses and what the company reserves for it.** The bill that arrives is the second.

The same paper lets you test another belief: that size dilutes the cost. Look at the five clusters Alibaba published [@song2024, p. 862]:

| Machines | Copies | Sidecar cores | Share of the total |
|---|---|---|---|
| 500 | 15,000 | 1,500 | 10% |
| 200 | 8,000 | 1,000 | 8% |
| 100 | 1,000 | 32 | 4% |
| 60 | 2,000 | 400 | 10% |
| 60 | 400 | 150 | 30% |

There is no downward slope. The largest pays 10%, the same as one of the smallest. The two with 60 machines range from 10% to 30%. What rules is what each helper does, and not how many there are. That agrees with the theorem in the next part: fixed hours are diluted by size, and the sidecar's machines are not. They are five customers chosen by the publishers of a product that competes with the sidecar. Use the table to ask "and ours?", and not to answer.

## The delay of a path in single file
The first pass used 1.2 ms per call, an invented number. Xiangfeng Zhu and colleagues measured how much an Envoy helper adds with 100-byte messages: 0.041 ms when it only passes connections along, 0.165 when it understands HTTP and 0.192 when it understands gRPC [@zhu2023, p. 9-10]. Each call goes through two helpers.

```python rodar
# milliseconds in one helper, there and back (Zhu et al., 2023)
HELPER = {"TCP": 0.04109, "HTTP": 0.16517, "gRPC": 0.19167}
PATHS = (3, 6, 20)


def row(name, per_call):
    total = (n * per_call for n in PATHS)
    print(f"{name:16}", *(f"{t:6.2f}" for t in total), "ms")


print("calls in a row:      3      6     20")
for mode, ms in HELPER.items():
    row(mode, 2 * ms)
row("lesson's figure", 1.2)
```

The values are much smaller than the invented one. With twenty calls in a row, they come to between 1.6 and 7.7 ms, inside the 10 ms of slack of the balance screen. Do not celebrate yet. The authors themselves say that the method works out the **best case**, with no contention for the machine, and that it does not serve to predict the tail, the slowest requests [@zhu2023, p. 4]. The tail is where the sum breaks down, and the part called "Line by line" shows why.

Notice the relationship between the rows. Understanding the request costs four times as much as passing it along. The choice between L4 and L7 weighs more than the choice between two brands.

## Two obliging layers multiply the problem
By default, Istio retries an HTTP request that failed twice [@istiotraf]. That makes up to three requests in place of one. If the application also tries three times, the two layers do not add up. They multiply.

```python rodar
def arrive(application, mesh, hops):
    """Requests at the last service when it refuses them all."""
    return (application * mesh) ** hops


print("  hops mesh only  mesh and application")
for hops in [1, 2, 3]:
    mesh_only = arrive(1, 3, hops)
    both = arrive(3, 3, hops)
    print(f"{hops:6} {mesh_only:9} {both:21}")

print("with a ceiling of 20% extra per hop:", end=" ")
print([round(1.2**h, 2) for h in (1, 2, 3)])
```

Let $a$ be the number of attempts by the application, $m$ those by the mesh and $h$ the number of hops. If the last service refuses everything, it receives $(a\,m)^h$ requests for each click. With three hops and both layers, one click becomes 729. The service that was already struggling receives the load of a crowd, created by its own house.

The last line shows the alternative: a ceiling that allows at most 20% of extra requests per hop. The worst case falls from 729 to 1.73. How to choose the ceiling and when to stop trying is the subject of [aula:breaker]. The task that belongs to this lesson is another: **on the day the mesh comes in, switch off retries in one of the layers.** Mohammad Reza Saleh Sedghpour and colleagues published experiments with these policies in Istio because, according to them, the effect of the settings was poorly understood and systematic studies were lacking [@sedghpour2022]. We read the abstract.

And before letting the mesh repeat a payment, go back to the table in the first part. It does not know whether repeating is safe.

## A mesh has an expiry date
Versions of Istio go out of support. The program uses the dates on the official page, read on 29 December 2026 [@istiosup].

```python rodar
from datetime import date

istio = {
    "1.28": (date(2025, 11, 5), date(2026, 7, 1)),
    "1.29": (date(2026, 2, 16), date(2026, 10, 15)),
    "1.30": (date(2026, 5, 14), date(2026, 12, 17)),
}
for version, (born, ends) in istio.items():
    days = (ends - born).days
    print(version, days, "days,", f"{days / 30.44:.1f} months")

shortest = min((e - b).days for b, e in istio.values())
print("upgrades per year, at least:", f"{365 / shortest:.1f}")
```

Each version lived between seven and eight months. Without an upgrade, from then on there is no guarantee of a fix for a known security flaw [@istiosup]. That is at least two upgrades a year, for ever, in the piece that every call passes through. The 80 fixed hours of the first pass come from here. If the adoption plan does not have next year's two dates, with a name beside them, it is not yet a plan.

# linhas
## The sum of the first pass, written once and for all
The program in the first pass compares three sizes of company. The comparison can be settled for every size. Call $S$ the number of services and $G$ the number of languages. The library costs $b$ hours per service and $g$ per language. The mesh costs $F$ fixed hours, $m$ per service and, for each of the $k$ copies of each service, $a$ hours in machine money.

$$ B = b\,S + g\,G \qquad\qquad M = F + (m + k\,a)\,S $$

::: teorema When the mesh costs less
Let $d = b - m - k\,a$ be the saving per service and $D = F - g\,G$ the fixed cost still to be covered. The mesh costs less than the library if, and only if, $d\,S > D$. Therefore:
1. if $d > 0$, it pays when $S > D/d$;
2. if $d \le 0$ and $D \ge 0$, it **never** pays, at any size;
3. if $d < 0$ and $D < 0$, it pays only with **few** services, $S < D/d$; if $d = 0$ and $D < 0$, it always pays.
:::

::: demonstracao
The mesh costs less when $M < B$, that is, $F + (m + k\,a)\,S < b\,S + g\,G$. Moving the terms with $S$ to the right and the others to the left gives $F - g\,G < (b - m - k\,a)\,S$, which is $D < d\,S$. If $d > 0$, dividing by $d$ keeps the direction and gives item 1. If $d \le 0$, since $S \ge 0$, we have $d\,S \le 0 \le D$ when $D \ge 0$, and the condition fails: item 2. If $d < 0$ and $D < 0$, dividing by $d$ reverses the direction and gives $S < D/d$, a positive number. If $d = 0$ and $D < 0$, the condition is $D < 0$, which is true. $\blacksquare$
:::

The second case is the one intuition gets wrong. "One day we shall be large, and then it will pay for itself" is only true if each new service **saves** something. When the helper's machine costs more than the hours saved, growing makes the sum worse. With $b = 2$, $m = 0.4$ and $k = 4$, the saving vanishes when each helper goes above 0.4 of an hour per month, which at 60 an hour is 24. The price in the first pass was 20. It was four away from "never".

The third case is a curiosity with a use. Imagine seven languages and a helper at 30 per month. Seven times 12 is 84, more than the 80 fixed hours, and each new service makes a loss of 0.4 of an hour. The mesh pays there with fewer than ten services, and stops paying after that. It wins through variety, and not through size.

The model leaves out whatever does not turn into hours: the risk of an incident that stops everything, a regulator's requirement, how readily a rule can be proved. Those items enter the decision beside the sum. They do not go **inside** it with a number invented to make it close.

## One request, step by step, and where it travels in the clear
Follow a call from the payments service to the limits service, in sidecar mode:

1. The payments program writes the request, **in the clear**, to what it thinks is the network.
2. The system diverts the request to the helper alongside.
3. The helper presents the certificate of `payments`, checks that of `limits` and encrypts the conversation.
4. The helper on the other side decrypts, consults the rule and decides whether `payments` may call `limits`.
5. The request goes on, **in the clear** once more, to the program.

Stretches 1 and 5 are inside the pod. If the requirement is "encrypted from program to program", the sidecar does not meet it. If it is "encrypted between machines", it does. They are different sentences, and the wording of the requirement decides.

There is a second open place, less well known. To smooth the way in, Istio has a **permissive** mode: the service accepts encrypted conversation and open conversation at the same time [@istioseg]. It is a good bridge and a terrible home. Kohsuke Sonoda, Jose Luis Martin-Navarro and Tuomas Aura examined 7,429 public repositories with Istio files. Only 13.4% said anything about the mTLS mode. The others stayed with the default, which is permissive. Only 5.5% defined mTLS, authentication and authorisation [@sonoda2026].

It is published configuration, and part of it is examples or teaching material. It does not prove that companies run like this. It proves that **installing the mesh and requiring encryption are two actions**. Ask the team: "if I call this service without a certificate, does it answer?". The reply comes from a test, and not from a dashboard.

## "Without changing the code" has an exception that matters
The promise of leaving the code alone holds for encrypting, measuring and retrying. It fails in the very feature that appears most in demonstrations: following a request through all the services.

Each helper knows that one call came in and another went out. It does not know that the second happened **because** of the first. The one who knows is the program. That is why Istio's documentation says the application has to copy certain headers from the request that arrived to the requests it makes. Without that copy, each stretch appears on its own [@istiotrac]. It is the argument of Saltzer, Reed and Clark again: the link between the two stretches exists only at the end.

This changes the plan. If the reason for adopting the mesh is to see the path of a request, there will be work in **all** the services, in all the languages, and it has to be in the sum of hours. A tracing tool inside the program asks for similar work, without the mesh. Compare the two with the same ruler.

And there are services that do not copy because nobody can alter them. Banco Alameda's bought product appears in the drawing as a hole: the request goes in, another comes out, and the mesh cannot say that they are the same.

## What each arrangement hands to an intruder
The NIST guide gives each arrangement a threat score. A higher total is worse: 22 for the split one, 23 for the sidecar, 28 for the library and 37 for the single helper per machine [@chandramouli2024, p. 18, 21, 24, 28]. The scores are expert judgement on a short scale, and not a measurement. The reasoning behind them is worth more than the total:

| If this is broken into | Sidecar | Split (ambient) |
|---|---|---|
| One program | It reaches that service's keys, which live in the same pod | It reaches no keys: they are on the machine |
| The L4 helper | One identity is lost | The identity of **every** service on that machine is lost |

Istio's own documentation describes the trade in these terms [@istiomodos]. No arrangement wins on both rows. There is one that suits what you fear most: a weak program or a captured machine.

NIST ends with a recommendation by risk. For low-risk applications, which need only a rule per connection, an L7 helper per pod is attack surface with no use. For medium risk, the split tends to be the best balance. For high risk, the sidecar is "highly recommended". And the guide adds that a company may use different arrangements for different applications [@chandramouli2024, p. 29-31]. The mesh does not have to be a single decision for the whole bank.

## Why the tail suffers more than the average
Ziyun Song and colleagues, in a paper from December 2026 not yet peer reviewed, followed request by request inside the helper. They found a cost that earlier studies did not separate: **waiting**. The helper receives several requests at once and deals with them in order. Whoever is at the end of the batch waits for the others, even when ready [@song2026, p. 3-4].

With HTTP/2, at moderate load, waiting was 55% of the mesh's delay for the median request and 88% for the 99th percentile [@song2026, p. 8]. The work of reading and filtering stayed almost constant as the load rose. It was the queue that grew.

Two practical consequences follow. The first: limiting the helper's machine to save money is expensive. With one core per sidecar, the load the system could bear in HTTP/1.1 fell from about 2,000 to 600 requests per second [@song2026, p. 9]. The second: adding up average delays, as the path program did, serves to rule out the impossible, and not to promise what the customer will feel. How the tail builds up along a long path is the subject of [aula:cauda].

The study also shows how much the field is still moving: one altered line in Envoy lowered median latency by between 12.5% and 21% [@song2026, p. 10]. A measurement from 2026 may not hold in 2027.

## The certificate that renews itself, and the order in which it does
One strong promise of the mesh is looking after certificates: issuing, distributing and renewing without anyone having to remember. Guilherme Silva Cardoso, in a master's dissertation defended at the Federal University of São Carlos, in Brazil, in 2026, tested what that automation needs to have. He did not use a mesh. He built a system of his own and compared four ways of changing certificates across ten services, with 212,204 requests, 252 renewals and 27 induced failures.

The result contradicts the idea that automating is enough. The way that issues the new certificate **before** revoking the old one never left a service without a credential. Those that revoke first left the service uncovered at every renewal, the automatic ones included [@cardoso2026, p. 115].

```svg alt="Two timelines. In the first, the old certificate ends before the new one starts, and there is a gap. In the second, both are valid for a stretch" legenda="Time runs to the right. At the top there is a moment with no valid certificate. Below, the two overlap. Both renewals may be automatic."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">revokes, then issues</text><rect x="20" y="42" width="130" height="26" rx="5" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="85" y="60" font-size="15" text-anchor="middle" fill="#6aaeff">old</text><rect x="230" y="74" width="140" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="300" y="92" font-size="15" text-anchor="middle" fill="#c084fc">new</text><path d="M150 71H230" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="6 5"/><text x="190" y="60" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">gap</text><text x="20" y="152" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">issues, then revokes</text><rect x="20" y="164" width="230" height="26" rx="5" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="135" y="182" font-size="15" text-anchor="middle" fill="#6aaeff">old</text><rect x="170" y="196" width="200" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="270" y="214" font-size="15" text-anchor="middle" fill="#c084fc">new</text><path d="M170 193H250" stroke="#34d399" stroke-width="4"/><text x="312" y="182" font-size="15" text-anchor="middle" fill="#34d399">both valid</text><path d="M20 238H366" stroke="#a9b7c6" stroke-width="2"/><path d="M376 238l-12 -7v14z" fill="#a9b7c6"/><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 238H366"/></circle></svg>
```

And there is a lesson about measuring. The success rate of the renewals came to 100% for all four ways. Anyone looking only at that dashboard would see no difference at all [@cardoso2026, abstract]. It is a laboratory, with one instance per service and an author assessing his own tool, and he says so. The question for your mesh supplier comes ready made: **at renewal, what happens first, and what happens if the issuer goes down halfway through?**

## What the Brazilian regulator asks for, and what it does not
Banco Alameda heard that "the Central Bank requires a service mesh". It is worth opening the rule. Resolution CMN No. 4,893, as amended by No. 5,274 of December 2025, lists the minimum that a financial institution's cyber security policy must cover in Brazil. It includes authentication, encryption mechanisms, traceability, access controls, network protection and management of digital certificates [@cmn4893, art. 3, § 2]. Institutions had until 1 March 2026 to comply [@cmn5274, art. 2].

The rule mentions no mesh, no sidecar and no product. It asks for results. Compare:

| What the rule asks for | How the mesh helps | What it does not settle |
|---|---|---|
| Authentication and encryption | mTLS with the same rule for all | Conversation with whoever is outside it |
| Certificate management, with controlled access to private keys [@cmn5274, art. 1] | Issues and renews | Certificates for Pix, for signing and for partners |
| End-to-end traceability of transactions, with an audit trail | Records who called whom | The transaction number and what it did |
| Network segmentation, with special care for production | A rule by service identity | The physical and logical separation of the Pix and STR environments |

Pix is Brazil's instant payment system, and STR is the transfer system between banks. The mesh can be one of the ways of meeting these rows. So can the library, with proof. The mistake is to present the tool as the requirement: those who approve stop comparing alternatives. Read the rule with whoever answers for compliance. This lesson is not legal advice.

## What stays outside the mesh in a bank
The drawing in the presentation shows all the services inside a circle. A real bank has a great deal of conversation outside it. Make the list before writing "all communication will be encrypted by the mesh":

| Who is talking | Why it usually stays outside | What to do |
|---|---|---|
| Database | The helper may not understand its protocol, or may get in the way | The database's own encryption, with the rule written somewhere else |
| Mainframe and virtual machines | The mesh was born for containers. In Istio, sidecar mode accepts virtual machines, and ambient does not yet [@istiomodos] | An encrypted entry point, treated as a border |
| Partners and regulators | They have their own certificates and rules | Gateway |
| Overnight jobs | They are born, work and die. The sidecar outlives them, and the documentation warns that this complicates matters [@istiomodos] | Test one before switching on for all |
| Messages in a queue | The mesh protects the journey to the queue, and not what is stored in it | Encryption and permission in the queue itself |

cure.fit went through the first row. With the diversion switched on for all traffic, the helper's connections to one of the databases gave trouble, while two others worked well. The team left the databases out while it tested a newer version [@curefit2020].

The result of the list is a percentage: of every hundred conversations that handle customer data, how many does the mesh reach? If it is 40, the mesh settles 40, and the other 60 still need a solution. Sometimes the solution for the 60 serves the 40 as well, and the mesh is no longer needed. It is the cheapest question on this page, and it is almost never in the proposal.

## Going in by slices, with proof at every step
If the sum and the three questions said "yes", you can go in so as to preserve the way back. The sequence belongs to this lesson, put together from the cases on this page:

| Step | What is switched on | Proof for going up | How to go back |
|---|---|---|---|
| 1. Measure | Nothing. Note today's delay, errors and machines | Two weeks of numbers, with the tail | There is nothing to undo |
| 2. A pair | Two services that may stop, identity and encryption only | 99th percentile delay within the slack; the helper disappears, and does the service survive? | Take both out |
| 3. Bridge | A whole group, in permissive mode | The list of those still calling without a certificate reaches zero | Switch off for the group |
| 4. Require | Strict mode for the group | A call without a certificate is **refused**, in a test repeated every week | Back to permissive, with a deadline |
| 5. L7 features | One at a time, with a written request | The problem behind the request has shrunk | Switch off that feature |

Step 3 has a trap: it works. Nothing breaks, the dashboard goes green, and the bridge becomes a home. Put a date on step 3 before climbing onto it.

Step 2 brings the question that is almost never tested: what happens to the service when the helper goes down? With a sidecar, the answer is usually "the service goes with it", because all its networking passes through there. Find that out with a service that may stop.

## The eve of strict mode: three requests to stay out
Step 4 is the first that says no to someone. Until then, a team running late was only in its own way. On the day strict mode begins, whoever hasn't come in stops being served. The motorway operator, the people and the numbers in this scene are fictional.

Firmina coordinates the platform. Strict mode starts on Monday 15 June, and the audit is on the 30th. Of the 29 services, 26 are ready. On Thursday afternoon, three requests arrive:

1. **Toll booths, from Genésio.** "With the helper, our 99th percentile went from 38 to 46 milliseconds. The barrier's limit is 50. On the public holiday on the 19th, three times as many cars come through."
2. **Lorry scales, from a supplier.** "The equipment is ours, and we don't accept a helper. The contract runs until December."
3. **Overnight settlement, from Deolinda.** "We ran out of time."

Before you go on, decide all three. Who stays out, until when, and what do you say to the people who lost sleep to meet the date?

### The request that looked the worst
The third one annoys Firmina. It is the shortest, and it comes from the team that had already missed two meetings. She looks through the history so as to answer firmly, and finds a message from Deolinda dated 22 January: "our job is born, works for 20 minutes and dies. The helper stays alive, and the job never finishes. What do we do?". Nobody had replied. By 15 June, 144 days will have gone by.

Deolinda's team had stopped at the one problem it couldn't solve alone. To her, asking again meant reminding the platform that the platform had let her down. "We ran out of time" was the polite way of not saying so.

Firmina has a reason of her own for wanting to say no. In January, the director promised the board 100%. And there is Clóvis, who cancelled a week of his team's leave to be in by May. If three stay out at no cost, he will have been made to look a fool.

### Three different answers, by the same criterion
She writes the criterion before the names: every exception has a reason that can be tested, protection in place of the encryption, an owner and an end date.

| Request | Answer | Who pays |
|---|---|---|
| Toll booths | Out until 13 July; delay measured every week | Genésio, with the measurements and an encrypted entry point |
| Scales | Out until December, behind an encrypted entry point; a requirement in the new contract | The supplier, and whoever negotiates with it |
| Settlement | Out until 13 July; someone from the platform works there for two weeks | Firmina |

The cost is public. The board gets 26 of 29, and not 100%. The audit will see three open rows, each with an owner. The platform loses a person for two weeks, in the very month of the audit.

### What is known about making it compulsory
Susan Brown and colleagues studied, in a bank, how people came to accept a technology whose use was compulsory. The relations that explain voluntary adoption did not repeat themselves in the same way [@brown2002]. It is a warning to anyone who plans the move into the mesh as if teams were customers making a choice.

Audrey Korsgaard, David Schweiger and Harry Sapienza ran an experiment with management teams that already worked together. When members' contributions were considered and influenced the decision, they saw the process as fairer, and with that came more commitment and more trust in the leader [@korsgaard1995]. We read the abstracts of both. Neither deals with a date already set. This lesson's inference is a narrow one: the question in January could still have had an influence, and the one in June, almost none.

::: exercicio Answer the one who complied
Clóvis writes: "I cancelled leave to meet the date. Next time I'll ask for an exception too". Reply in up to five sentences.
:::
::: solucao
One version: "You are right to raise it, and your team paid for a date that I held for some and moved for others. The three exceptions are written down, with reason, protection and date; the settlement one exists because I left a question unanswered since January. Had your team been in one of those situations, it would have been given the same. I can't give back the lost leave on my own: I've taken the request for compensation to the directors and will bring you their answer on Wednesday. For the next date, the list of open questions goes out every Friday, with my name against those that depend on me."

**Marking, from 0 to 5.** Acknowledges the cost without arguing with it (1). Explains the criterion, and not colleagues' private circumstances (1). Owns the platform's part (1). Doesn't promise what depends on someone else (1). Changes something in the process that follows (1). Nothing for "we appreciate your commitment" and no more.
:::

**One step up.** A principal reads the exceptions as a map of what the platform doesn't yet serve: a short job, a thin margin, someone else's equipment. Each becomes a line in the plan. Ariovaldo, the director, can look at his sentence from January. He announced 100% before asking 29 teams what would stop them. From then on, every honest doubt looked like lateness, and Deolinda's stayed silent for almost five months.

## Five proofs worth more than the dashboard
A dashboard shows what the mesh **believes** it is doing. These questions call for a test:

1. **Can a program without a certificate talk to the service?** Try it from inside the network.
2. **Can service A, which should not call C, do so?** Try it with A's identity.
3. **What does service C answer when the right person asks for the wrong account?** That refusal has to come from the service, with the mesh on or off.
4. **How many requests reach the last service when it fails?** Count them, and compare with the click that started it.
5. **If the control plane is away for an hour, what stops?** Do new copies start? Do certificates expire?

Keep the date and the result of each one. Together, they answer a security questionnaire better than the name of the product. Turning the first three into an automatic check is the subject of [aula:cincofitness].

# quebre
## A bank stopped because the shared piece could not read an empty answer
On 27 October 2017, payments at Monzo, a British digital bank, failed for about an hour and a half. The head of engineering published the account three days later, on the bank's own community forum [@monzo2017]. It deserves a full reading by anyone thinking of putting a mesh in a bank.

The architecture: hundreds of microservices on Kubernetes, the system that starts and supervises the copies, and Linkerd routing all the calls between them. Follow the sequence:

| Time | What happened |
|---|---|
| Two weeks before | Kubernetes' internal database is upgraded and enlarged, with no downtime |
| One day before | A team takes a new service down to zero copies, as a precaution. Its name stays registered |
| 2.10 pm | An ordinary release. Calls to the service begin to fail |
| 2.12 pm | The change is rolled back. The error continues |
| 2.26 pm | The team decides to restart all the hundreds of copies of Linkerd |
| 3.13 pm | All restarted. **No service receives traffic.** The partial failure becomes total |
| 3.31 pm | Someone deletes the record of the service with no copies. Everything comes back |

The cause had two parts. A defect meant that Linkerd stopped receiving the new addresses. And the version in use could not read an **empty** service. As long as the helpers did not restart, the second part slept. The restart woke them all at the same time, into the same error. The account calls the restart an unfortunate decision, which made the reach worse.

Notice what each piece did. The service at zero was quiet. The release at 2.10 pm was innocent. Rolling back, the usual remedy, did not work, because the defect was not in what had been released. **The mesh turned an empty record, of a service nobody used, into a stoppage of all the others.**

What to take away, in order of cost:
1. Restart a fraction of the helpers and wait. Never the whole fleet.
2. Test the combination of versions that is in production, and not each piece alone.
3. Ask what the helper does when it loses touch with whoever commands it. Carrying on with the last good rule is usually better than stopping.
4. Have a path that does not go through the mesh for what must not stop. Monzo had backup processes, and at the start of the incident most customers could still use their card.

The general problem of failures in which part of the system stays alive is in [aula:falhaparcial].

## One thousand orders cancelled by an inherited line
cure.fit, a fitness and food company, told in 2020 how it adopted Istio across more than a hundred services [@curefit2020]. The account is in favour of the mesh, and that is why the failures it tells are worth more.

Someone changed a line to test it in the staging environment. The base file was shared between environments, and several production services inherited the change at their next release. Calls began to go the long way round, through the front door. With that, the time limit the team had configured stopped applying, and the helper's default came in, 15 seconds. A service that needed longer began to time out without a break, for almost an hour. More than a thousand meal orders, in six kitchens, were cancelled to relieve the load.

Nobody got the code wrong. **A default that nobody chose came into force because a chosen setting stopped being read.** The defence is to list the mesh's defaults before switching it on: time limit, retries, encryption mode, queue size. For each one, write down whether it was accepted or changed, and by whom.

The account brings two more honest figures. The visibility that prompted the adoption arrived only nine months after the work began. And the conclusion is positive: the team says it was glad to have adopted, despite the learning curve. Both facts fit in the same decision. Whoever promises a return in the first quarter is promising what this company did not have.

## When the menu is bigger than the appetite
NAV, Norway's labour and welfare agency, went into Istio in 2018. It used almost nothing but mTLS and authorisation rules. In 2021 it changed mesh. The published reason is the complexity of features it did not use and that got in the way when configuring, maintaining and looking for faults [@nais2021]. The migration took a few hours, service by service, in groups that talked to one another. Then came the clearing up of leftovers in many places.

The lesson is not that one brand is better. It is a measurement: **list the features of the mesh you will use in the first year, and count how many come along with them.** Each feature switched on without use is configuration to get wrong and a door to defend. And notice that NAV managed to leave. Using little was also what made leaving cheap.

The opposite case exists too, and close to home. Jacyana Suassuna Nunes, in a dissertation defended at the Federal University of Rio Grande do Norte, in Brazil, installed Istio in a test environment for SigSaúde, the records system of the university's teaching clinics. Most of the eight observability requirements were met without changing a line of the services. The system then had two modules ready. The author herself writes that efficiency and performance still had to be studied before the solution could be considered viable in production [@nunes2019, p. 129-130]. That is the right order: a requirement written beforehand, a small pilot and a conclusion the size of the evidence. By this lesson's sum, two modules would hardly pay for the operation. The value lay in learning.

## Whoever changes the rule changes every conversation
The mesh gives one person, with one file, the power to alter every call in the company. That is what it was bought for. The same power serves mistakes.

Alibaba describes the scale of the movement underneath. Since any service may want to talk to any other, the common practice is to send the whole configuration to all the helpers. With $N$ copies, each one holds rules about all $N$, and a complete update moves something of the order of $N^2$. In clusters with 1,500 to 3,000 copies, the configuration changed 40 to 70 times **per minute** [@song2024, p. 862]. Most of these changes do not come from a person: they are copies being born and dying. The human change travels in the middle of them, along the same path.

Treat the mesh's rule as a program that runs everywhere at the same time:
1. **It has an owner and a review.** Two people look at any change that reaches more than one service. Whoever asks for access is not the one who approves it.
2. **It goes in gradually.** One group of services, then another, with waiting time between them. Environments do not share the base file: that is what caught cure.fit.
3. **It is tested by its effect.** A call that ought to be refused is attempted, and the refusal is checked.
4. **It goes back with one command**, and someone has already practised going back.
5. **It leaves a trail.** Who changed it, when and at whose request.

The fifth item is usually the one that convinces the audit. The second is the one that avoids the sleepless night.

## The mesh vanishes, changes hands or changes its rules
Whoever chooses a piece that everything passes through ought to look at its future as well. Four public facts, in three years:

| When | What changed | Who had to act |
|---|---|---|
| October 2023 | CNCF archived SMI, created to be the common interface between meshes [@smi2023] | Those who bet on it to change products without rewriting rules |
| February 2024 | The Linkerd project stopped publishing open stable releases. The company that maintains it began to offer them, free of charge to firms with fewer than 50 people [@buoyant2024] | Those who used the stable release and had 50 people or more |
| September 2024 | AWS announced the end of App Mesh, closed the door to new customers and gave two years [@aws2024] | Those who had chosen the managed mesh so as to operate nothing |
| 30 September 2026 | Final date of App Mesh [@aws2024] | Those who put it off |

The third fact touches the first pass, which named a managed service as something that reopens the decision. That is still true: it reduces the fixed hours. And it adds a risk that the sum of hours does not show. The replacement AWS suggested for part of its customers did not offer, at the time of the announcement, mTLS between the two sides [@aws2024]. For Banco Alameda, that would mean changing mesh **and** losing the requirement that justified it.

Linkerd is still open source, and those who maintain the project explained the reason candidly: billion-dollar companies were using the stable releases without contributing [@buoyant2024]. The change is legitimate. The point for whoever decides is another: **"it is open" does not mean "someone will package and fix it for me free of charge for ever".** The subject of dependence is in [aula:lockin].

To measure the way out, ask how many rules exist only in the mesh's language. Each one will have to be rewritten.

## The speed tests do not agree, and each has a reason
Compare what each source says about the mode with no sidecar:

| Source | What it measured | Result |
|---|---|---|
| Istio, documentation | Its own modes | 0.63 to 0.88 ms with a sidecar; 0.16 to 0.20 in ambient; 0.40 to 0.50 in the L7 helper [@istiomodos] |
| Bremler-Barr and colleagues, 2024 | mTLS, with no L7 helper in ambient | Ambient wins comfortably: 8% against 166% [@bremler2024, p. 2] |
| Linkerd ambassador, 2025 | Ambient **with** L7 | Linkerd, with a sidecar, comes 11.2 ms ahead of ambient at the 99th percentile [@taskai2025] |
| Song and colleagues, 2026 | L7 helper per pod, per machine and per cluster | Centralising did not lower latency; with a single one, it got worse [@song2026, p. 9-10] |
| Alibaba, 2024 | Its own system, remote | Throughput 12.3 times that of Istio and 2.3 that of ambient [@song2024, p. 861] |

Three of them come from those who make or promote one of the products. The two that compare themselves with a competitor beat it. That does not make them false. It makes it compulsory to read **what was switched on** in each test.

The largest contradiction dissolves with that reading. Ambient is far lighter when it does only L4. With L7, the advantage shrinks or disappears. And Alibaba reports that between 80% and 95% of its customers configure L7 rules [@song2024, p. 863]. The figure of 8%, then, describes a use that is a minority among those customers. If you need only encryption and identity, it is your number. If you are going to route by address, it is not.

A master's dissertation from Unicamp, in Brazil, by Arthur de Jesus Simas, shows that there is still something to gain in the layer below: a shortcut in the operating system reduced latency between services on the same machine by 42%. Processor use ranged from 29.2% more to 23.2% less [@simas2025]. We read the abstract. The improvement in one measure came with a mixed result in another, as almost always.

## Why the mesh comes in without anyone needing it
Jonas Fritzsch and colleagues asked 591 software professionals about trending technologies. Among those who hire, 60% said that trends influence the job offers. Among those who write software, 82% believed that using trending technology makes them more attractive to the market [@fritzsch2021]. Nobody there acts in bad faith. A person who learns a mesh at work improves their own career, and the company pays for the people on call.

In 1996 Eric Abrahamson described the other side of the counter. Consultancies, gurus, the press and schools compete to be first to point out what counts as progress in management. Those who fall behind lose their place [@abrahamson1996]. We read the abstract, and carrying it over to technology is this lesson's doing. It explains why material about meshes is plentiful on the side of "how" and scarce on the side of "whether".

The defence is not to forbid. It is to give another outlet to the legitimate wish to learn: a laboratory with an end date, on a service that may stop. And it is to ask that the proposal carry in writing the sentence "we do not need this if...".

## Who ends up on call
The mesh takes work from many teams and hands it to one. In the model of the first pass, it is 80 fixed hours of a team that has 160. Half. The rest of the platform, which serves the same teams, starts to wait longer. Three questions the spreadsheet does not ask:
- Who answers in the small hours, and did that person agree?
- How many people can read the configuration? If the answer is one, the mesh has a single point of failure with a name and holidays.
- Can the product teams see why their call failed, or do they have to raise a request?

CNCF's survey of 253 people asked what got in the way most, apart from the technology. The first answer was a shortage of people with experience, 47% [@cncf2022, p. 5]. The limit is usually that one, and it appears after the purchase.

## When not to adopt
- You have few services and one language. The library will do.
- The need is to know whether the **person** may see the account. That belongs to the service.
- The problem is a slow service. The mesh measures and does not speed up.
- Basic measurement is missing. Begin with it, since the mesh is not the only way.
- Nobody accepts being on call, or only one person can operate it.
- The requirement fits in one part. Put the mesh around one group of services, and leave the others in peace.

# agora
## Exercises
::: exercicio 1. Mesh, gateway or service?
Say who should look after each item, and why: (a) refusing a partner application that went over one thousand requests per minute; (b) stopping the advertising service from calling the balance service; (c) stopping Joana from seeing Caio's balance; (d) encrypting the conversation between payments and limits; (e) not charging twice when the network fails in the middle of a charge.
:::
::: solucao
**(a)** The gateway. The request comes from outside, and the rule is per partner. **(b)** The mesh, by service identity. **(c)** The balance service. The mesh knows that the caller is `application`, and not that the person is Joana. Some products read the person's badge, but the link between person and account is in the service's database. **(d)** The mesh or the library. **(e)** The charging service, by recognising the repeated request. The mesh can make it worse: if it tries again without knowing, it creates the second charge. The common mistake is to answer "mesh" in (c), because it has a screen called "authorisation".
:::

::: exercicio 2. Find the turning point
A company has 2 languages and 3 copies per service. The library costs 1.5 hours per service and 10 per language. The mesh costs 60 fixed hours and 0.3 per service. The helper costs 0.2 of an hour per copy. (a) From how many services does the mesh cost less? (b) And if the helper costs 0.45 of an hour? (c) What is the highest helper price at which the mesh can still pay?
:::
::: solucao
**(a)** $d = 1.5 - 0.3 - 3 \times 0.2 = 0.6$ and $D = 60 - 20 = 40$. The mesh pays when $S > 40 / 0.6 \approx 66.7$, that is, with 67 services. **(b)** $d = 1.2 - 1.35 = -0.15$, and $D$ is positive: never. **(c)** You need $d > 0$, so $1.2 - 3a > 0$ and $a < 0.4$ of an hour. Near that value, the turning point moves to a number of services the company will not have. The useful limit is lower than the limit of the sum.
:::

::: exercicio 3. Read a speed test
A supplier shows: "our mesh with no sidecar adds 8% latency; the competitor's, 166%". Write four questions to ask before using the number, and say which answer would change your reading.
:::
::: solucao
**What was switched on?** If only encryption and identity, the number does not hold for someone who is going to route by address. **Which percentile and what load?** An average at low load hides the queue. **What is the base of 100%?** In the study, the service took 200 ms by design. A percentage increase on a slow service looks small; on one of 5 ms, the same time is alarming. **Who measured, and on what machine?** Being a supplier does not invalidate it, and calls for a repeat. The best fifth question: "may I run your test with my own two services?". If the answer is no, use the number only to rule out the impossible.
:::

::: exercicio 4. Count the retries
The application tries twice. The gateway tries twice. The mesh makes 3 attempts on each of the 2 internal hops. The last service is down. (a) How many requests does it receive per click? (b) You may change only one layer. Which, and what does it come to?
:::
::: solucao
**(a)** $2 \times 2 \times 3 \times 3 = 36$. **(b)** Switching off the mesh's retries brings it to $2 \times 2 = 4$. Switching off the application's brings it to 18, and so does the gateway's. The mesh multiplies the most, because it acts on every hop. There is an argument against: the mesh's retry is the fastest and the closest to the passing failure. A defensible alternative is to keep it **only on the last hop**, only for operations that can be repeated, and switch off the others. The number falls to 3 if application and gateway stop trying, which changes two layers, and the question allowed one.
:::

::: exercicio 5. The value of not deciding today
Banco Alameda has 25 services. The team thinks there is a 40% chance of having 60 in two years, and a 60% chance of staying near 25. Use the sums of hours from the first pass, with 3 languages in both scenarios, without machines. Moving from library to mesh later costs 200 hours more than starting with it. Compare, per month and over 24 months, adopting now and waiting. Suppose that the growth, if it comes, happens at month 12.
:::
::: solucao
With 25 services, the library costs $50 + 36 = 86$ and the mesh, $80 + 10 = 90$. With 60, the library costs $120 + 36 = 156$ and the mesh, 104.

**Adopting now:** 12 months at 90 are 1,080. After that, a 40% chance of 12 months at 104 (1,248) and 60% of 12 months at 90 (1,080). Expected total: $1{,}080 + 0.4 \times 1{,}248 + 0.6 \times 1{,}080 = 2{,}227.2$ hours.

**Waiting and changing if it grows:** 12 months at 86 are 1,032. After that, 40% of $1{,}248 + 200 = 1{,}448$ and 60% of 1,032. Total: $1{,}032 + 579.2 + 619.2 = 2{,}230.4$ hours.

It is a tie: three hours in two years. The sum does not decide, and that is information. With machines in the sum, waiting wins comfortably. What weighs then is whatever was left out: if the future change would collide with a regulator's requirement, adopt earlier; if the team does not yet have anyone to operate it, wait. Whoever answered "the mesh, because we are going to grow" did not do the sum. The subject of paying to keep a choice open is in [aula:opcoes].
:::

## Banco Alameda's decision, rewritten
The first pass ended with a choice: library now, and a review at 30 services. After everything that came here, the record gains some lines. This is a completed model, with the fictional numbers of the case. How to write a full record is in [aula:adrmodelo].

| Field | Text |
|---|---|
| Requirement | Conversation between services encrypted and with identity on both sides. Origin: internal policy, supported by article 3 of Resolution CMN No. 4,893 |
| Reach | 22 of the 25 services. The bought product and two services on virtual machines stay outside, each with its own solution and a date |
| Decision | Library per language, with a version check in the pipeline |
| Sum | 86 hours against 90 per month, without machines. With a helper at 20, the turning point moves from 28 to 166 services |
| Most fragile guess | The 2 hours per service. Measure in the next quarter |
| Turned down | Mesh: the hours do not pay and only one person would know how to operate it. Internal network without encryption: fails the requirement |
| Proof | Every month, one call without a certificate to each service. The refusal is kept |
| What reopens it | Any of these: more than 3 services that nobody can alter; a fourth language; measured hours above 3 per service; the platform starting to offer a mesh with on-call cover included |
| Who answers | The platform team, by name, and the date of the next reading |

Compare it with the version in the first pass. The number 30 is no longer the only trigger, because it depends on a machine price that nobody had written down. And a better trigger appeared: **services that nobody can alter**. The library has no way into those, and the sum of hours loses its meaning. If the bought product becomes five bought products, the mesh returns to the table with an argument that is not fashion.

## A qualifying case
::: exercicio 6. The insurer that has already bought
Horizonte, a fictional insurer, has 48 services in 4 languages, with 3 copies each. The security director approved a mesh eight months ago. The facts today:
- 31 services are in the mesh, all in permissive mode; the dashboard shows 100% mTLS **among those that are in it**;
- 9 services are a bought product, with no access to the code, outside the mesh, and they hold policyholders' health data;
- 8 services left the mesh after the 99th percentile of a screen went from 180 to 310 ms;
- the platform team has 5 people; one can read the configuration, and has resigned;
- the version in use goes out of support in 7 weeks;
- the audit arrives in 4 months and asked for "evidence of encryption between services that handle sensitive data";
- the supplier offers a managed contract for 24 months.

Recommend what to do in 4 months. Say what you do not know, and what would change your mind.
:::
::: solucao
There is no single answer. This one can be defended.

**What the dashboard hides.** "100% among those that are in it" leaves out 17 of the 48. Among the 17 are the ones that matter most to the audit. And permissive means that the 31 still accept conversation in the clear. The real situation is this: no service **requires** encryption.

**First week: the person.** The knowledge leaves before the version does. Negotiate a handover period, with two people writing down what she knows and repeating the tasks in front of her. Without that, the other plans are fantasy.

**By week 6: the version.** Upgrade by slices, with the way back tested. Do not add a change of mode to the change of version.

**Weeks 4 to 12: the 9 bought ones.** They are the case in which the mesh beats the library: nobody can touch the code. They are also the largest risk. Begin with one that does not serve people in real time. If the product does not work with the helper, encrypt at a point right in front of it and write down that the last stretch is still in the clear.

**Weeks 8 to 14: requiring.** Strict mode first in the services that handle sensitive data, with the refusal test kept on file. Twelve services requiring it are worth more to the audit than 31 accepting it.

**The 8 that left.** Before insisting, find out what was switched on. A jump of 130 ms does not fit the cost of passing requests along, which is measured in tenths. It fits a queue. The suspects are limited machines, unnecessary L7 or many calls in sequence. If they need only encryption, an L4 mode may serve. They may stay outside if they handle no sensitive data, with the exception written and dated.

**The managed contract.** It helps with the shortage of people. Sign only after answering: does the bought product go in? How do you leave after 24 months? What happens if the service is closed down? A contract does not solve week 1.

**What I do not know.** Whether the 9 accept a helper; what "evidence" means to this audit; why the screen became slow; how many rules exist only in the mesh's language.

**What would change the recommendation.** The audit accepting encryption done another way in the 9 and putting off the rest. The cause of the slowness being the mesh itself, with no repair. Nobody accepting to be on call. In that case, shrinking the mesh to the sensitive services is better than keeping it whole and without an owner.

**Marking criteria.** Notices that permissive is not a requirement (2 marks). Notices the dashboard's denominator (1). Treats the person's departure as the first risk (2). Separates the change of version from the change of mode (1). Prioritises by sensitive data, and not by quantity (2). Investigates the 310 ms before concluding (1). Says what is not known (1). Whoever recommends switching off the mesh may earn a high mark, if they show how the audit will be met in 4 months.
:::

## A small study you can carry out
**Question.** Of the features a mesh offers, how many does a company use a year later, and how many were in the original request?

**Why it matters.** NAV says it used almost nothing of what it had. That is one account. We did not find in this search a study that compares request and use across several companies.

**Method.** A case study with four to six companies. In each one, obtain the document that approved the mesh and list the reasons. Read the configuration in use and list the features switched on. Classify each one: requested and used, requested and not used, used without having been requested, switched on without use. Interview the person who approved and the person who operates, separately.

**Data.** Decision document, configuration files, two interviews per company.

**Threats.** Companies that agree to take part tend to be satisfied. "Use" is hard to define: a rule may be on and never be triggered, and still be worth having. The original document may have been written to persuade. Whoever operates the tool has an interest in defending it or in dropping it. Report both sides.

# lembrar
## What is firm and what is a bet
**Demonstrated in this lesson.** If each new service saves nothing, the mesh never pays for itself in hours, at any size. Layers that retry multiply, and do not add up.

**Measured by other people, with limited reach.** Understanding a request costs far more than encrypting it [@bremler2024; @zhu2023]. Waiting in the helper's queue weighs more on the tail than on the average [@song2026]. Almost half of the public questions about meshes are about errors [@chen2023]. Many repositories that use Istio do not say that they require mTLS [@sonoda2026].

**Reported by companies.** That the visibility was worth it, after months. That unused features got in the way. That the shared piece once brought everything down.

**A bet.** That the mesh reduces incidents. It is the reason most often given in presentations. We did not find in this search a study that compares incidents before and after across several companies.

## The debate that goes on
**Inside the program or beside it?** Meta puts the library inside and saves machines [@saokar2023]. It controls the languages, the pace of releases and the tools. Those with a bought product and seven languages do not. The helper alongside buys independence and pays in machines. The right side depends on how much you command your own code.

**One helper per copy, per machine or far away?** Research still disagrees. Bremler-Barr and colleagues conclude that the mode with no sidecar has the advantage. Song and colleagues find that centralising does not help latency. Alibaba takes the mesh off the customer's machines and puts it in its own cloud. All three measure different things, and NIST points out that security changes too. Be wary of anyone who announces the end of the discussion.

**Will the mesh disappear into the platform?** The SlashData report raises the possibility that it is already being absorbed by other tools [@slashdata2025, p. 18]. If so, the question "adopt or not" becomes "which part came switched on, and who chose it?". It is worth putting that question to your platform today.

## Open problems
::: aberto Predicting the tail before installing
The method of Zhu and colleagues predicts the best case and declares that it does not predict the tail [@zhu2023, p. 4]. Song and colleagues explain where it comes from, by measuring a system already installed [@song2026]. **Question:** with the map of calls and the load, can the 99th percentile with the mesh be predicted, with an error below 20%? **Method:** a queueing model per helper, calibrated on two systems and tested on three others. **Threat:** the queues of neighbouring helpers are not independent, and real load comes in bursts.
:::
::: aberto Knowing what a rule does before switching it on
Chen and colleagues found a common repair for only 12 of the 54 symptoms, and ask for better error messages and configuration advice [@chen2023, p. 45-47]. **Question:** does a simulation that shows "these 14 calls from yesterday would be refused" reduce policy errors? **Method:** two groups solve the same tasks, with and without the simulation. **Data:** correctness, time and stated confidence. **Threat:** laboratory tasks are smaller than real ones, and yesterday's traffic does not contain the rare case.
:::

## On Monday
1. Write in one sentence the requirement that would lead you to a mesh. If it does not come, stop here.
2. Measure the hours the teams spend today on the communication library. It is the guess that changes the sum the most.
3. Add the machine **reserved**, and not the one used.
4. If you already have a mesh, try calling a service without a certificate. Note what happened.
5. Count how many layers repeat a request that failed. Switch one off.
6. Note the date on which your version goes out of support, and the name of whoever will upgrade it.
7. Write in the decision record the number that reopens the conversation, as the first pass did. Add an event to it: "or when a service cannot be altered".

## What would change this lesson's mind
A study across several companies, with before-and-after measurement, that showed fewer incidents and fewer hours in small companies with a mesh. It would also change if the mesh came ready in the platform, with the version upgraded by someone else, a clear exit rule and a cost near zero. Then the fixed cost, which carries almost the whole argument against, would no longer exist. While it does exist, the question is still how many services, how many languages, how many machines, and who wakes up.
