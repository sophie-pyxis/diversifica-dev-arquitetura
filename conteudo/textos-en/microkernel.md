# ideia
## The name came from operating systems, and the important word is "tolerate"
A laboratory that plugs in instruments and the system inside a phone seem distant subjects. The architectural idea is the same, and operating systems studied it first, with measurements.

Every operating system has a part that runs with full power over the machine. That part is the **kernel**. Whoever is inside it can read any memory and freeze everything. Whoever is outside reaches only what they were given. The design question is: what needs to live in there?

In 1995 Jochen Liedtke gave the answer that became known as the **minimality principle**: a concept is tolerated inside the kernel only if moving it out, allowing competing versions outside, would prevent the system from doing what it must [@liedtke1995, p. 2]. He wrote "tolerated". The normal place for any function is outside, and whoever wants to come in has to justify it. The criterion used is function, not performance.

::: definicao Microkernel, in this lesson
A core that contains only what is mandatory and the same for everyone, and a **contract** through which the variations connect to it. The variations do not know one another, and the core knows none of them by name.
:::

The definition is this lesson's and works in both worlds. Applied to the case: storing the test result stays inside; knowing that brand B writes back to front stays outside.

## The story begins in 1970, with a nucleus made to be extended
Per Brinch Hansen and colleagues built the RC 4000 system in Denmark. What bothered them was that each operating system came tied to one mode of use, and replacing it was almost impossible, because everything else depended on its conventions. The way out was to invert the problem. The main task stopped being to meet specific needs and became to supply a **nucleus that could be extended** with new systems, in an orderly manner [@brinchhansen1970, p. 2].

The result lists three properties that any product with plug-ins would like to advertise: new systems come in without modifying the nucleus, they can be replaced while the machine is running, and programs run under different systems provided there is agreement on how they talk [@brinchhansen1970, p. 9]. The word microkernel did not exist yet. Liedtke records that it appeared long after the thing itself [@liedtke1995, p. 1].

In the 1980s, Mach took the idea to Unix and made it famous, with the performance problems that the next part tells. In the 1990s, the L4 family showed that the problem was the construction. Today, according to Gernot Heiser and Kevin Elphinstone, versions of L4 are in mobile phone modems and in the security processor of Apple devices, with a distribution in the billions [@heiser2016, p. 3].

## From the system to the product: the same shape, a different protection
The passage to ordinary programs has a founding text that does not mention a kernel. In 1979, David Parnas treated extension as a case of designing for change. His path goes through identifying the **minimal subset** that is already useful and the **minimal extensions** on top of it, with attention to which part uses which [@parnas1979]. Change the names and you have a core and plug-ins.

Dorian Birsan described the next turn in 2005. The plug-in was born as an addition to a finished application. In some architectures, it became the material that the whole application is made of [@birsan2005]. Eclipse, a programming tool, is the classic example: a small manager and a set of plug-ins, in which even the central parts are plug-ins [@bolour2003].

One piece got lost along the way, though. What makes an operating system microkernel **safe** is the memory separation imposed by the processor. Most products with plug-ins copied the drawing and left the protection behind: the third-party piece runs inside the same program, with the same powers.

| | Operating system microkernel | Product with plug-ins |
|---|---|---|
| What is common | Memory, activities, messages | Product rules, storage, failure log |
| What varies | Files, network, devices | Brands, formats, screens, calculations |
| Who enforces the boundary | The processor | Usually, goodwill alone |
| If the piece freezes | The piece goes down | Often, the product goes down |
| Cost of the boundary | A context switch at each exchange | Almost none, if everything runs together |

The table is the map of this lesson. The last two rows are the price of each other, and almost every case ahead is someone who wanted one without paying for the other.

## What the core refuses to know
The sixth line of the sheet says that the core knows no brand. In operating systems, this is called separating **mechanism** from **policy**: the core offers a way of doing, and someone outside decides what to do.

Not even specialists achieve purity. Heiser and Elphinstone admit that no L4 designer claims to have a pure microkernel. All of them left inside the kernel a decision about who uses the processor first, because nobody found a general and cheap mechanism to take it out [@heiser2016, p. 6]. After twenty years, they call it the last major piece of policy still in there [@heiser2016, p. 26].

That is a comfort and a method. When a specific decision stays in your core, write down that it stayed, why, and what would allow it to leave.

## How big extension was at the start
It is worth looking inside the RC 4000, because it undoes the idea that extending requires a lot. The nucleus took 4,800 words of memory, of which only 2,400 were the basic operations. The rest looked after devices and descriptions. The basic operating system, which ran on top like any other extension, had 1,400 [@brinchhansen1970, p. 10].

Processes talked through four operations: send message, wait answer, wait message and send answer. Each took about half a millisecond, on a machine that spent four **micro**seconds per instruction [@brinchhansen1970, p. 9-10]. A complete conversation consumed the time of hundreds of instructions. The toll was born with the idea, and the article that introduced it already carried the measurement.

The most current detail is the justification. Brinch Hansen explains that plain locks were not enough in an environment where some processes may turn out to be faulty black boxes [@brinchhansen1970, p. 3]. The message was chosen because whoever is on the other side **is not trusted**. It is the same question that separates an in-house plug-in from a third-party one.

## Neighbours that get confused with it
| Neighbour | What it shares | What is different |
|---|---|---|
| Library | Other people's code with an interface | The program calls the library; the plug-in is called by the program |
| Layers | Fixed boundaries | The upper layer depends on the lower one; plug-ins are siblings; see [aula:camadas] |
| Ports and adapters | The centre defines the contract | The aim is to protect the rule; in a microkernel, it is to accept what does not exist yet; see [aula:hexagonal] |
| Modular monolith | One program, with parts | The parts are known and belong to the same team; see [aula:modular] |
| Configuration | Changes behaviour without touching the centre | It chooses among foreseen options; a plug-in brings an unforeseen one |

The last row separates more cases than it seems. If all the variations fit in a list of options you already know, a configuration file does the job with less risk. The style pays off when the next variation is a surprise.

::: limite What this lesson read and what it did not
The articles by Brinch Hansen, Liedtke, Härtig, Heiser, Klein and Biggs were read in copies offered by the authors or their universities. The original Mach article was not read, and what is said about it comes from those who measured it. The paid books that catalogue the microkernel as an architectural style were not opened either: the lesson does not summarise them.
:::

# imagine
## The drill is right about the fitting and hides the burnt motor
**Where it is right.** The size of the fitting was decided once and holds for bits that have not been invented yet. The bit maker does not ask the motor maker for permission. That is what an extension contract buys.

**Where it misleads.** A bad bit breaks on its own. A bad plug-in, inside the same program, is a bit that can reach the motor's wiring. The drill gets its separation for free, because steel does not pass through steel. In software, the separation has to be built, and it costs.

**What it hides.** Only one bit is used at a time. In a product, twenty plug-ins are connected together, and two of them may want the same thing. The analogy has nothing to say about the fight between the sander and the brush, and that fight is one of the largest sources of defects measured in real systems.

# preveja
## The prediction that ruled a decade: "separating is too slow"
Whenever someone proposes taking a piece out of the main program, someone else predicts slowness. In operating systems the prediction was taken seriously, measured and revised. It is worth following, because the mistakes on both sides are instructive.

The boundary charges a toll. In a traditional system, asking for a service costs two mode switches: entering the kernel and leaving it. With the service in a separate program, it takes four mode switches and two context switches [@biggs2018, p. 2].

```svg alt="On the left, a program calls the kernel and gets the answer, with two boundary crossings. On the right, the request goes through the kernel to the file service and back, with four crossings" legenda="Count the lines that cross the dashes. Separating the file service doubles the crossings. In exchange, its failure no longer reaches the kernel."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="94" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">single kernel</text><text x="294" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">microkernel</text><path d="M190 10V262" stroke="#475569" stroke-width="1.5"/><path d="M10 150H390" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="44" y="46" width="100" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="94" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Program</text><rect x="20" y="186" width="148" height="56" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="94" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kernel</text><text x="94" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">with files</text><path d="M80 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M80 90V184"/></circle><path d="M108 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M108 184V92"/></circle><rect x="202" y="46" width="88" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="246" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Program</text><rect x="302" y="46" width="86" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="345" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Files</text><rect x="212" y="186" width="168" height="56" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="296" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Kernel</text><text x="296" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">carries messages</text><path d="M234 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M234 90V184"/></circle><path d="M330 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.7s" repeatCount="indefinite" path="M330 184V92"/></circle><path d="M356 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.4s" repeatCount="indefinite" path="M356 90V184"/></circle><path d="M260 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-2.1s" repeatCount="indefinite" path="M260 184V92"/></circle><text x="94" y="276" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2 crossings</text><text x="296" y="276" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4 crossings</text><text x="200" y="302" font-size="15" text-anchor="middle" fill="#fb8b8b">dashed: protection boundary</text></svg>
```

The first numbers sided with the pessimists. In 1993 J. Bradley Chen and Brian Bershad compared Ultrix, a traditional system, with Mach accompanied by a Unix server. For the same work, the microkernel system executed substantially more system instructions, and each instruction cost more in memory access [@chen1993].

The conclusion many people drew was "microkernels are slow". Liedtke asked the missing question: slow because of **the idea** or because of **this kernel**? He re-examined Chen and Bershad's own data. The difference came almost entirely from cache misses caused by the system, and the remaining suspect was Mach, which took up too much cache [@liedtke1995, p. 8-9].

## The experiment that separated the idea from the build
An isolated measurement showed the size of the waste. On a 486 processor, entering and leaving the kernel cost at least 107 cycles. Mach spent 900. L3, Liedtke's own, stayed between 123 and 180 [@liedtke1995, p. 5]. A short message between programs cost 5,750 cycles on Mach and 250 on L3, on the same machine: 23 times fewer [@liedtke1995, p. 7].

It remained to be seen in a whole system. In 1997, a group in Dresden, with Liedtke among the authors, put the **same Linux** on two different kernels and compared it with plain Linux. A load test with many users gave this result.

```svg alt="Throughput bars: plain Linux 100%, Linux on L4 95%, on Mach inside the kernel 73%, on Mach separate 62%" legenda="Compare the second bar with the third. The well-built kernel, with protection, beat the other even without protection. Data from Härtig and others (1997), on a 133 MHz Pentium; drawing by this lesson."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">peak throughput, % of original</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3">Plain Linux</text><rect x="14" y="62" width="310" height="20" fill="#6aaeff"/><text x="332" y="78" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">100%</text><text x="14" y="110" font-size="15" text-anchor="start" fill="#e6edf3">Linux on L4</text><rect x="14" y="118" width="294.5" height="20" fill="#34d399"/><text x="316.5" y="134" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">95%</text><text x="14" y="166" font-size="15" text-anchor="start" fill="#e6edf3">on Mach, inside</text><text x="386" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">no protection</text><rect x="14" y="174" width="226.3" height="20" fill="#facc15"/><text x="248.3" y="190" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">73%</text><text x="14" y="222" font-size="15" text-anchor="start" fill="#e6edf3">on Mach, separate</text><rect x="14" y="230" width="192.2" height="20" fill="#fb8b8b"/><text x="214.2" y="246" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">62%</text></svg>
```

Linux on L4 reached 95% of the original's throughput. On Mach, 62%, and 73% when the server was placed inside the kernel to gain time [@hartig1997]. Read that last number slowly. **Giving up the protection yielded less than swapping the bad kernel for the good one.**

In tiny operations the price is still visible. The system's shortest call cost 223 cycles on plain Linux, 526 on L4 and 14,710 on Mach in separate mode [@hartig1997]. A program that did nothing else would be 2.4 times slower even in the best case. Real programs do other things between one call and the next.

::: exemplo Redo the prediction with your own sum
The right question is never "how much does it cost to cross the boundary?". It is "how much does a crossing cost, **times** how many crossings?". In the laboratory there are 200 tests a day. If each exchange with an isolated plug-in cost an extra hundredth of a second, the whole day would lose two seconds. The performance objection would be measuring the wrong thing.
:::

## A mistake that a sheet of paper would have avoided
The Dresden group left a rare and useful confession in the article. The first version of Linux on L4 imitated the original Linux: it mapped each program's memory inside the server, so that the processor would do the translations by itself. It looked faster, because it used the machine instead of calculation.

The design forced them to replicate the server, brought difficult synchronisation and was **slow**: the shortest call took 18 microseconds, against 4 in the version that replaced it. The authors write that an analysis, made before programming, would have shown that the first option could not win [@hartig1997]. The sum had two numbers: some 25 cycles for a translation done by the machine, in that situation, against 11 to 30 for a translation in software.

The lesson holds for architectural predictions in general. Copying a mechanism from one system to another, with boundaries in different places, brings the cost along and leaves the reason behind.

## Who paid dearly for predicting the opposite
Optimism has its bill too. In the 1990s, IBM tried to build, on a kernel derived from Mach, a system with several "personalities": each would imitate a different operating system, side by side. The project, called Workplace OS, is cited by Biggs and colleagues as a failure of 2 billion dollars [@biggs2018, p. 2]. We did not read the original case study, and the figure comes from that citation.

The case belongs in this part because the prediction resembled that of many internal platforms: a neutral core into which anything fits. A core that is too neutral pushes onto each piece the work of being a whole product. The missing question is the one at the start of the lesson, asked the other way round: what is **truly common** to all the variations? If the answer is "almost nothing", there is no core, there is a set of products sharing a building.

## Two other predictions that fail
**"It is only a plug-in, it will not bring anything down."** The next part does the sum. With fifty good-quality pieces inside the same program, a general crash stops being rare.

**"If it passed the contract test, it works with the others."** The contract speaks of the conversation between the piece and the core. It is usually silent about the conversation that should not exist, that of the pieces among themselves.

# rodar
## How much of the machine goes on the toll
The toll sum fits on one line: the share of the processor spent crossing the boundary is the number of round trips per second, times the cost of each, divided by the speed.

$$ \text{share} = \frac{f \cdot c}{F} $$

The program uses two round-trip costs worked out from Liedtke's table, double the one-way value: 500 cycles for L3 and 11,500 for Mach. The frequencies are averages measured by Huawei on devices with the HongMeng microkernel: 600 exchanges per second on routers, 7,000 in cars and 41,000 on phones [@chen2024, p. 467]. The speed of 2 GHz is this lesson's choice, and joining numbers from different periods serves only to give an order of magnitude.

```python rodar
CLOCK = 2_000_000_000
rates = [("router", 600), ("car", 7_000), ("phone", 41_000)]
costs = [("L3", 500), ("Mach", 11_500)]

for device, exchanges in rates:
    print(f"{device:9}", end="")
    for kernel, cycles in costs:
        share = 100 * exchanges * cycles / CLOCK
        print(f"  {kernel}: {share:6.3f}%", end="")
    print()
```

On a router, even the bad kernel goes unnoticed. On a phone, it would eat almost a quarter of the machine, and the good one would stay around 1%. The same architecture is cheap or expensive depending on the **frequency** of the conversation. That is why the argument "are microkernels slow?" never ends: people are thinking of different devices.

The HongMeng team adds a surprise from those who took this to tens of millions of devices. Even with very fast message exchange, cost was left in two places that nobody measured. Separate pieces kept **copies of the same state**, and access to protected objects required too many requests [@chen2024, p. 466-468]. Their way out was to rejoin the pieces that talked all the time, on devices that demand performance, and keep them apart where security rules.

## What the core's fence buys
On Monday at 8 am, plug-in C failed and the tests from A and B carried on. In the first version, the batch stopped. Compare the two versions with a sum.

::: teorema The fence trades "and" for "each one"
Suppose $n$ plug-ins, each with probability $p$ of failing on a given day, independently. Without isolation, the product works only if none fails, which has probability $(1-p)^n$. With perfect isolation, the expected fraction of work lost is $p$, for any $n$, if the work is divided equally.
:::

::: demonstracao
Without isolation, any failure brings everything down. The day is whole when the $n$ events "did not fail" occur together, and independence gives the product $(1-p)^n$. With isolation, plug-in $i$ loses its share $1/n$ when it fails. The expected loss is the sum of $n$ terms equal to $p/n$, which is $p$.
:::

```python rodar
def whole_day(pieces, failure):
    return (1 - failure) ** pieces


for pieces in (10, 50, 200):
    clear = 100 * whole_day(pieces, 0.001)
    down = 365 * (1 - clear / 100)
    pairs = pieces * (pieces - 1) // 2
    print(f"{pieces:3} pieces: {clear:5.1f}% of days", end="")
    print(f"  {down:5.1f} days with a crash  {pairs:5} pairs")
```

Each piece fails once in a thousand days, which is very good. With ten, there are fewer than four days a year with a general crash. With two hundred, there are sixty-six. **The quality of each piece did not change; what changed is how many share the same fate.** Products with plug-ins age like this: they become unstable through success.

The last column counts pairs of pieces. It grows with the square and is a reminder of what the fence does not solve. If two pieces compete for the same resource, the failure belongs to neither.

## The cause that hits them all on the same day
The sum above assumes that each piece fails on its own account. Updates, expired certificates and year ends do not respect that. Add a common cause, which on any given day brings down every piece with probability $q$.

::: teorema The fence does not protect from the common cause
If each plug-in fails on its own with probability $p$ and a common cause, independent of those, brings them all down with probability $q$, the expected loss **with** perfect isolation is $p + q - pq$, for any $n$. Without isolation, the chance of a whole day is $(1-q)(1-p)^n$.
:::

::: demonstracao
With isolation, piece $i$ works when the common cause does not occur and it does not fail alone, which has probability $(1-q)(1-p)$. Its expected loss is the complement, $p + q - pq$, times the share $1/n$. The sum of the $n$ equal terms is $p + q - pq$. Without isolation, the day is whole when neither the common cause nor any of the $n$ failures occurs, and independence gives the product.
:::

With 50 pieces, $p = 0.001$ and $q = 0.002$, the product without a fence would have some 18 or 19 days a year with a crash. With the fence, the expected loss is 0.3% of the work. The fence is still worth a great deal. But **two thirds of what remains come from the common cause**, and no wall between the pieces touches it. The remedy is a different one: do not deliver the same novelty to all of them on the same day. That is the reason for staged delivery, which returns in the 2024 case.

## Three fences, from curtain to wall
"Fencing the call" can mean very different things.

| Fence | Holds back | Does not hold back | Price |
|---|---|---|---|
| Handle the error and carry on | A refusal, such as instrument C's comma | Freezing, exhausted memory, reading others' data | Almost zero |
| Separate process, with a deadline | The piece freezing or crashing | A piece that sends a wrong, well-formed value | An exchange between programs, and someone to restart |
| Separate process with minimal powers | Also improper reading and writing | The damage that fits within the powers given | Designing each permission |

The laboratory uses the first, and the first pass already warns that it will not do for third-party pieces. Notice the middle column: no fence holds back a **plausible error**. If plug-in B swaps sample and value in a way that still looks valid, the two fields arrive right in form and wrong in meaning. Against that there is only checking the content, such as the possible range of each test and control samples.

Visual Studio Code shows the second row in a product that many people use. Extensions run in a host of their own, and the documentation says what it prevents: an extension delaying start-up, slowing down operations on the screen or modifying the interface [@vscode2026]. It is also a list of what extensions used to do.

## Three million faults on purpose
How far can the third fence be trusted? A group at the Vrije Universiteit, in Amsterdam, measured it in MINIX 3, the system it created itself. Jorrit Herder and colleagues damaged on purpose the code of network drivers while they ran: they changed a bit, an address, a comparison. In the main test there were 3.2 million faults across four set-ups. The drivers crashed 24,883 times, and no crash spread noticeably to the rest of the system [@herder2009, p. 8].

The handsome number hides the most useful part. It comes from the **final** test, after several rounds of repair. The earlier rounds found a dozen defects in the fence itself. Two of them teach any product something. The central service got stuck waiting for the reply of a silent driver, and every conversation with an untrusted piece came to be made without waiting. And a permission granted by mistake let a driver copy any memory, which corrupted the network service [@herder2009, p. 9].

The authors draw the lesson: some rare defects appeared only after **millions** of attempts, while earlier work stopped at a few thousand [@herder2009, p. 9]. They also report two limits. One network card sometimes ended up in a state that only a restart of the machine could clear, and another froze the whole computer with a permitted command. A software fence does not reach a fault in the device.

For the laboratory, this becomes a cheap habit. Before trusting the fence, damage the piece on purpose: a line cut in half, a reply that never comes, memory that keeps growing. If nobody has ever seen the fence hold, it is an assumption.

## The same product can have three fences at once
Choosing one fence for every piece is a coarse decision. HongMeng uses three classes of isolation and measures the price of each, in round-trip cycles, on the same board [@chen2024, p. 471].

| Conversation between | Cycles | Who stays in this class |
|---|---|---|
| Pieces inside the kernel, with no isolation | 18 | Only one, which imitates Linux's calls |
| Pieces in kernel space, with separate domains | 752 | Mature, verified and heavily called services |
| Pieces in separate programs | 1,439 | Large code that changes a lot, such as drivers |

The middle row is an invented compromise: it uses processor features to stop one piece from touching another's memory, without the full cost of changing program. The authors acknowledge that it opens new attack surfaces, because it starts to trust the separation mechanism.

The criterion for who goes where is what interests an ordinary product. They did not ask "is it important?". They asked three things: **is it mature and verified? is it called too often to pay the price? does it change a lot, or have too much code to check?** An important piece that changes every week goes outside, precisely because it is important.

In the laboratory, the table would become two classes. The in-house translators, short and stable, stay in the same program, with the error handled. A manufacturer's, which arrives finished and closed, runs apart, with a deadline. Write the class on the plug-in's sheet, and what would make the piece change class.

## The warning has to accuse the right piece
In the laboratory's first version, the screen talked about the comma, and the design problem was another. With many pieces, the question "who failed?" becomes hard for three reasons: the failure appears far from the cause, the guilty piece may have finished well, and the one that appears on the screen is the product, not the piece.

The core is the only one that sees every call, so it is the one that can tell the story. For each call, five pieces of data settle almost any investigation: which piece, in which version, which input (identified, and not copied, if there is patient data), how long it took and how it ended. With that, two questions are answered in minutes. "Which piece has failed most since Tuesday?" "What changed on Tuesday?"

There is a consequence for living together. If people blame the product for a piece's error, the core team receives calls it cannot solve, and answers with ill will. Showing "the translator for instrument C refused this line, version 1.3" takes the call to whoever repairs it. Give the name of the piece, not of the person who wrote it.

## Restarting works when the piece keeps nothing
Isolation gives the chance to restart only what failed. In MINIX 3, a "reincarnation" service brings up a fresh copy of a driver that crashed and can keep the image of the dead one for investigation [@tanenbaum2006]. In HongMeng, in a protected area of the phone, a driver comes back in hundreds of milliseconds, while the traditional design would need a complete restart [@chen2024, p. 477].

There is a condition that both teams let us see. The drivers in question are treated as **stateless**: starting again is enough. For services that keep state, the HongMeng team says that there is work still to do, and leaves it for the future [@chen2024, p. 477].

::: teorema When repeating after a restart is safe
Suppose a piece crashes at an unknown point while handling a request, and the core restarts the piece and repeats the request. The final result equals that of handling without a crash if the handling is **idempotent**: doing it once or more than once leaves the world in the same state.
:::

::: demonstracao
There are two cases. If the crash happened before any effect, the repetition is the first effective execution. If it happened after the effect, the repetition applies it again, and idempotence guarantees the same state. The case of a partial effect reduces to these two when the effect is recorded in one go, all or nothing. Without that last condition, the conclusion does not hold.
:::

The laboratory's instrument translator passes the test without effort: it reads a line and returns two fields, recording nothing. The core does the recording, and it can refuse a repeated sample. That is no coincidence. **Leaving every lasting effect in the core** is what makes the pieces disposable. If one day a plug-in needs to keep a counter, ask it to hand the counter to the core, as data, and receive it back on restart. Idempotence in distributed systems is in [aula:mensagens].

# linhas
## The first line is a two-way contract
"Every plug-in hands the core two fields" looks like a single rule. An extension contract has two halves, and they age in opposite ways.

The first half is what the piece **delivers** and the core receives. The second is what the core **offers** and the piece uses: the line read from the instrument, the clock, the failure log. Call $N_p$ what the piece needs from the core and $O_k$ what the core offers. Call $E_p$ what the piece can deliver and $X_k$ what the core demands.

::: teorema Fit, and what each change breaks
Piece $p$ fits core $k$ when $N_p \subseteq O_k$ and $X_k \subseteq E_p$, with the same meaning on both sides. If the core only **adds offers**, no piece that fitted stops fitting. If the core **adds demands**, it may break them all.
:::

::: demonstracao
Let $k'$ be the new version. If $O_k \subseteq O_{k'}$ and $X_{k'} = X_k$, then $N_p \subseteq O_k \subseteq O_{k'}$ and the second condition has not changed: the fit continues. If $X_{k'} = X_k \cup \{x\}$ with $x$ new, any piece written earlier, with $x \notin E_p$, violates $X_{k'} \subseteq E_p$.
:::

This asymmetry settles the challenge of the first pass. Version 3 of the contract **demands** a new field. It is of the breaking kind. If the same field were optional, with the default value "not given", it would become an offer to listen, and the old pieces would carry on.

Now read the lines of the sheet with the theorem in hand. "And nothing else", at the end of the first, closes a door: it stops the piece from sending a third field that someone begins to use without agreement. It is unfriendly and avoids the worst kind of contract, the one nobody wrote.

## The checker has to check against the core that is running
The sheet says that the core checks the two fields. There is a subtle way of getting this wrong, and it brought down Windows computers on 19 July 2024.

CrowdStrike's security product has a piece that runs inside the Windows kernel and frequently receives content files with new rules. The company's own report tells the sequence. The rule **type** was defined with 21 input fields. The code that called the interpreter supplied 20. The first contents accepted any value in field 21, so nobody read it. On that day, content arrived that used field 21. The interpreter went to fetch a value that did not exist, read outside the permitted area, and the system crashed [@crowdstrike2024, p. 2].

```svg alt="Two rows of squares. The definition has 21 fields. The kernel delivers 20, and the last one is empty. An arrow shows the new rule reading the field that does not exist" legenda="The top row is the paper. The bottom row is what happens. The checker looked at the top one. Based on the CrowdStrike report (2024), p. 2 and 5."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">what the definition promises: 21</text><rect x="16" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="33.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="51.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="68.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="86.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="104" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="121.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="156.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="174.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="192" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="209.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="227.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="244.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="262.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="297.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="315.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="332.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="350.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="368" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="14" y="92" font-size="15" text-anchor="start" fill="#a9b7c6">the checker compares here and approves</text><text x="14" y="134" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">what the kernel delivers: 20</text><rect x="16" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="33.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="51.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="68.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="86.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="104" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="121.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="139.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="156.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="174.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="192" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="209.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="227.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="244.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="262.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="280" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="297.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="315.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="350.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="368" y="146" width="14" height="24" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 3"/><path d="M375 238V178" stroke="#fb8b8b" stroke-width="3"/><path d="M375 174l-6 11h12z" fill="#fb8b8b"/><text x="386" y="258" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">the new rule reads field 21</text><text x="386" y="280" font-size="15" text-anchor="end" fill="#a9b7c6">out-of-bounds read, and the system crashes</text></svg>
```

There was a checker, and it approved. It compared the content with the definition, which said 21, and not with what the kernel really delivered, which was 20 [@crowdstrike2024, p. 5]. In the theorem's vocabulary: it verified $N_p \subseteq O$ with the $O$ **on paper**.

Three lessons are useful to Samira's laboratory.

1. **The check uses what the core declares while running**, not a document at its side. The number of fields must come from the program itself.
2. **The interpreter checks too.** A bounds check was missing at the time of use [@crowdstrike2024, p. 3]. Checking on entry does not replace checking on use.
3. **Data is a piece.** The report calls the content file configuration, not code [@crowdstrike2024, p. 8]. The effect was that of a plug-in. If a file changes what the program does, it deserves testing, a version and delivery in stages.

Staged delivery, in fact, came in as a correction after the incident [@crowdstrike2024, p. 6]. The report belongs to the company that caused the problem. The numbers of fields can be verified through the published correction; the judgement of its own responsibility calls for another source.

## What makes the core stay small, with a price that can be measured
Why so much insistence on size? Because some guarantees are possible only below a certain size. The laboratory knows it: validating the core costs three weeks.

The extreme case is seL4, a microkernel whose C code, with 8,700 lines, had its correctness **proved** with the help of a computer: what it does is what the specification says. The effort of the proof was around 20 person-years, of which 11 were specific to that kernel and the rest went into tools [@klein2009, p. 10]. Before the proof, tests and use had found 16 defects. The proof found another 144 [@klein2009, p. 11].

More useful to those who will not prove anything is what the team measured about **changing** afterwards. Joining existing calls into a new, independent operation cost less than one person-week of proof. Large features that crossed several parts took 1.5 to 2 person-years, 32% of the earlier effort. A small feature that touched central ideas, under 5% of the code, cost about one person-year, 17% of the original effort [@klein2009, p. 11].

::: exemplo The same ruler in the laboratory
The price of touching the core does not follow the number of lines. It follows how many **promises** the change touches. Adding a time stamp to the stored result is local. Allowing a test to have two values touches the contract, the check, the storage and all the pieces. Both changes may have ten lines. The question for Otto, in quality, is "which promises does this touch?", not "how many lines is it?".
:::

And does minimality hold up? The original L4 had 6,400 lines. seL4, twenty years later, some 10,200 [@heiser2016, p. 5]. The team calls that unusual in software. HongMeng, which runs phones, has 90,000 in the kernel and over a million in the pieces outside [@chen2024, p. 476]. The core grows with ambition, and what matters is the proportion.

The same team disagrees, in practice, that a complete proof suits everyone. With code that grows quickly and gains functions, it found one unsustainable, and settled for partial verification of the critical pieces and guided tests [@chen2024, p. 478]. There is no contradiction between the two groups. One chose the size in order to be able to prove. The other chose the functions and accepted a weaker guarantee. In the laboratory, that is the conversation between Otto and whoever asks for novelties in the core.

## Two rival ideas: let it in with a guard, or take almost everything out
The microkernel was not the only answer to the giant kernel. In the 1990s, two proposals went in opposite directions, and both have relatives in products.

**Let the extension in, after examining it.** The SPIN system accepted users' code **inside** the kernel. A trusted compiler guaranteed that this code would not violate protection. The gain is not crossing the boundary at each request. Liedtke recognised the idea and questioned the published measurements: in some of the cases, the cost was still far from ideal [@liedtke1995, p. 11]. In a product, the relative is the restricted language: instead of a program, the piece is a formula or a rule that the core knows how to examine.

**Take out even the abstractions.** The exokernel went further than the microkernel. The kernel only protects the machine's resources, and each application brings its own system library. In the MIT prototype, basic operations were 10 to 100 times faster than in Ultrix, according to the authors [@engler1995, p. 1]. The price is that each application carries decisions that used to be everyone's.

| Question | If the answer is yes, look at |
|---|---|
| Do the variations fit in short rules that can be examined? | A restricted language inside the core |
| Are they programs by people you do not trust? | A separate process |
| Are they in-house programs, with very intense conversation? | A module in the same program, with a contract |
| Does each client need different basic behaviour? | One library per client, and a minimal centre |

In the laboratory, each brand's translator always does the same thing: separate fields and put them in order. It would fit in the first row. A declared format, with a separator, an order and a type of number, would be safer than a program. Instrument C would have needed one word: "comma".

## How the piece announces itself
The main program does not know the plug-ins by name, so someone has to introduce them. There are three common ways.

- **A folder.** Whatever is in it is loaded. Direct, and dangerous: whoever can write to the folder controls the program.
- **A manifest.** A file that describes the piece without running it: name, version, what it offers, what it depends on. In Eclipse, it says which extension points the piece fills, and the code is loaded only when needed [@bolour2003].
- **An announcement on installation.** In Python, a package declares entry points with a group, a name and a reference. The standard warns that two packages may announce the same name, and that settling the conflict is up to the consumer [@entrypoints2026].

The manifest has an architectural advantage: the check happens **before** any line of the piece runs. It is what allows the new reader to be refused at the door. The last warning, about the repeated name, is usually discovered in production. Decide beforehand: refuse both, prefer the older one or ask someone. Choosing in silence the first to appear is the worst option, because the order may change from one machine to another.

## Who may depend on whom
Line 5 of the sheet notes that plug-in B does not know A. It is the rule that gets lost most with time. Someone notices that A already knows how to read dates, and B starts calling A.

Eclipse allows two relations between pieces: **depending** on another and **extending** another. A piece outside the centre is activated only if there is a path of these relations to a central piece; one with no path might as well not be installed [@bolour2003]. That turns the set of plug-ins into a graph, with graph questions.

- **Is there a cycle?** If A needs B and B needs A, neither can be connected before the other, nor updated alone. Parnas uses the "who uses whom" relation to keep useful subsets; with cycles, the smallest subset is the whole cycle. The careful definition of that relation is in [aula:inverter].
- **Who goes down together?** If 30 pieces depend on one, it has become core without going through the core's validation.
- **Who holds back the version?** If C needs version 1 of A and D needs version 2, the product has to accept both side by side or refuse one of the pieces.

A plain rule avoids most of this in the laboratory: pieces talk only to the core. When two need the same skill, it moves down into a library, copied into each piece, or up into the core, with validation. The copy looks like waste and buys independence. The limits of that trade appear in [aula:abstracao].

## When two pieces answer the same question
The translator contract has one piece per instrument, and the fight does not happen. Many extension points are different: several pieces listen to the same moment, such as "test stored". Then someone has to decide what to do with several answers, and it should be the contract that decides.

| Combination rule | Good for | What goes wrong |
|---|---|---|
| Only one piece allowed | Translation, official calculation | Nobody can add anything |
| All are notified, none answers | Logging, reminders, statistics | A slow piece delays the others, if they wait in line |
| All give an opinion, and one refusal wins | Safety checks | One faulty piece stops everything |
| Each passes the result to the next | Formatting, enriching | The order changes the result |

The fourth row is the most used and the most treacherous. If $f$ rounds and $g$ converts the unit, $f(g(x))$ and $g(f(x))$ give different numbers. The common way out is to give each piece a priority number, and it only postpones the problem: two authors choose the same number, or each chooses one lower than the other's.

Three decisions reduce the fighting. Prefer notifying to asking for an answer. When you need an answer, make the piece return a **request** ("add this note"), not a finished result, so that the core does the combining. And, if the order matters, declare it in one visible place, kept by whoever assembles the product. That is why execution order appears in 41% of the incompatibilities measured in WordPress, in this lesson's reading.

## What twenty years erased from a famous contract
Contracts age too, and L4's is one of the few whose history was published by the people responsible. Heiser and Elphinstone made a table of what stayed, what was replaced and what was abandoned [@heiser2016, p. 25]. Three abandonments apply to any extension contract.

**The feature nobody knew how to set.** Each message accepted four time limits, with values from one millisecond to weeks. There was no theory and no rule of thumb for choosing. In use, only two values appeared: zero and infinity [@heiser2016, p. 9]. They became a two-state flag. If your users only use the extremes of an option, it is a switch, not a dial.

**The complete and little-used feature.** Long messages avoided copies and covered every case. They brought so much complexity into the kernel that they were removed, because shared memory solved the same thing from outside [@heiser2016, p. 8].

**The control that became policy.** To watch over conversations, processes were organised in groups with a chief, who filtered what came in and went out. On paper the cost was tiny. In practice, the rigid hierarchy was, according to the authors, perhaps the feature most cursed by those building on L4, and everything degenerated into one chief per process [@heiser2016, p. 10]. The kernel had imposed **one way** of organising.

What stayed is short: few operations, drivers on the outside and obsessive attention to the cost of the conversation. There is also an amusing turn for those who like certainties. In 1995 Liedtke argued that these kernels were, by nature, impossible to port between processors [@liedtke1995, p. 9]. The family ended up adopting code that is almost entirely independent of the processor [@heiser2016, p. 25]. The principle outlived its author, and the certainty about the implementation did not.

## The sum that says whether the style pays off
The contract costs before it yields. Suppose, with invented numbers, that designing the contract and the check takes 10 weeks, that each plug-in takes 1 week and that touching the core costs the 3 weeks of our case.

$$ \text{with plug-ins: } 10 + n \qquad \text{directly in the core: } 3n $$

The two draw level at $n = 5$. With a new brand every two months, the laboratory passes that point with the sixth instrument, at the end of a year, and from then on gains two weeks per instrument. If one brand arrived each year, drawing level would take five years, long enough for the contract to be wrong already.

The sum assumes that the contract is right first time, which is optimistic. Designing the interface with **one** known variation produces a portrait of it. With two, what is accidental shows up. In our case, instrument A writes in the same order as the contract, and anyone who saw only A would swear that translation is unnecessary. Wait for the second variation before publishing, and preferably the third.

There is also the value of being able to decide later. A published fitting makes it possible to accept a brand that does not exist yet. That has value even if it never arrives, and it has a cost, which is keeping the promise. How to think about that value is in [aula:opcoes].

# quebre
## The 1992 debate, and what each side saw first
In January 1992, in an internet discussion group, Professor Andrew Tanenbaum declared Linux obsolete for being a single kernel, in the full age of microkernels. Among those who design systems, he wrote, the discussion was over [@composminix1992]. One participant answered with the sentence that has best stood the test of time: availability beats technical quality every time [@composminix1992].

Another raised a technical objection that would return thirty years later. To imitate everything Unix does, you end up writing an enormous server on top of the microkernel, and the monolith reappears under another name [@composminix1992]. HongMeng met exactly this when seeking compatibility with Linux.

The conversation came back in 2006. Tanenbaum summed up Linus Torvalds's criticism like this: microkernels require distributed algorithms, which are very hard, and shared data structures are a good idea. His reply: on a single machine, the worst problems of distributed systems do not appear, and sharing structures is the recipe for synchronisation errors [@tanenbaum2006]. We read Torvalds's argument in his opponent's voice, which calls for caution.

::: debate Who was right?
**About performance**, both sides. The microkernels of 1992 were slow, and the cause lay in their construction.

**About the personal computer market**, the defenders of the single kernel. Linux won, and it gained loadable modules, which are plug-ins without a wall.

**About security and embedded devices**, the defenders of the microkernel. That is where it is, by the billion.

**About what decides adoption**, neither was discussing it: compatibility with what already exists.
:::

Tanenbaum himself said something in 2006 that changes the tone of the quarrel. His interest was not the microkernel. It was a reliable system that would never need the reset button, and the microkernel was a good instrument for that [@tanenbaum2006]. It is worth taking to your next architecture discussion: ask which button each person wants to remove.

## How much separation would protect: the count and who made it
Simon Biggs, Damon Lee and Gernot Heiser examined the 115 critical Linux vulnerabilities recorded up to the end of 2017. For each one, they asked what would happen to a careful application if the same defect existed in a system with a microkernel [@biggs2018].

```svg alt="Bar divided into five parts: 33 flaws would vanish, 12 would vanish with proof, 19 would lose one service, 43 would still leak or alter data, 5 would not change" legenda="From left to right, best to worst. The green vanishes; the yellow, the largest part, shrinks and still hurts. Data from Biggs, Lee and Heiser (2018), p. 6; drawing by this lesson."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">112 critical Linux flaws</text><rect x="14" y="38" width="107.607" height="44" fill="#34d399"/><text x="68.8036" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">33</text><rect x="123.607" y="38" width="37.8571" height="44" fill="#5eead4"/><text x="143.536" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">12</text><rect x="163.464" y="38" width="61.1071" height="44" fill="#6aaeff"/><text x="195.018" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">19</text><rect x="226.571" y="38" width="140.821" height="44" fill="#facc15"/><text x="297.982" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">43</text><rect x="369.393" y="38" width="14.6071" height="44" fill="#fb8b8b"/><rect x="14" y="99" width="16" height="16" fill="#34d399"/><text x="40" y="112" font-size="15" text-anchor="start" fill="#e6edf3">would vanish</text><text x="386" y="112" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">29%</text><rect x="14" y="129" width="16" height="16" fill="#5eead4"/><text x="40" y="142" font-size="15" text-anchor="start" fill="#e6edf3">would vanish, with proof</text><text x="386" y="142" font-size="15" text-anchor="end" fill="#5eead4" font-weight="700">11%</text><rect x="14" y="159" width="16" height="16" fill="#6aaeff"/><text x="40" y="172" font-size="15" text-anchor="start" fill="#e6edf3">one service lost</text><text x="386" y="172" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">17%</text><rect x="14" y="189" width="16" height="16" fill="#facc15"/><text x="40" y="202" font-size="15" text-anchor="start" fill="#e6edf3">still leaks or alters</text><text x="386" y="202" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">38%</text><rect x="14" y="219" width="16" height="16" fill="#fb8b8b"/><text x="40" y="232" font-size="15" text-anchor="start" fill="#e6edf3">nothing changes</text><text x="386" y="232" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4%</text></svg>
```

Of the 112 that could be classified, 29% would cease to exist as a threat and another 11% would vanish if the kernel were proved correct. In 17%, the damage would be limited to losing one service. In 38%, data would still leak or be altered, without the whole system being taken. In 4%, nothing would change [@biggs2018, p. 6]. We redid the count from the published table, case by case: 33, 12, 19, 43 and 5 add up to 112, and the 3 without information complete the 115. With so few cases, the authors themselves estimate an uncertainty of some nine percentage points [@biggs2018, p. 7].

::: limite Three precautions before quoting "96%"
**The authors are an interested party.** Heiser leads the group that created seL4. The method is open, with two independent assessors and a third to break ties, and that helps.

**The system compared does not exist.** It is a hypothetical system, with every function of Linux, on seL4. And the application was designed to trust the services little, which the authors themselves call a best-case scenario [@biggs2018, p. 5].

**"No longer critical" is different from "no longer hurts".** The largest group, 38%, still loses confidentiality or integrity.
:::

The honest reading for products: isolation **reduces the reach** in almost every case and **eliminates** the flaw in fewer than half.

## The wall nobody wanted to pay for
If separation protects so much, why was the security product running in the kernel? CrowdStrike's report lists the reasons: seeing everything that happens in the system, stopping actions before they finish and starting early, before other programs [@crowdstrike2024, p. 7-8]. They are real reasons. A plug-in that watches the others needs a high place.

Ten days later, about 99% of the sensors were back online, by the company's own count [@crowdstrike2024, p. 1]. A machine that cannot start cannot receive a fix over the network either, and someone has to go to it. That is the difference between the laboratory's plug-in C, which failed and left a note, and a piece that brings down the place where the note would be written.

Apple chose to change the contract. Since macOS Catalina, network and security products can extend the system **without** access to the kernel, through extensions that run on the outside. The old ones, which ran inside, were deprecated, and those that use withdrawn interfaces stopped loading by default in Big Sur [@apple2026].

Note what made this possible. The platform's owner offered an alternative for each legitimate need **first**, and only then closed the door. Closing it first would have produced workarounds.

## The permission that looked small
Fencing a piece and giving it minimal powers requires knowing what each power reaches. One of the few cases in which the microkernel would **not** help, in the study of Linux flaws, is that of a touchscreen driver. To work, it needed access to an internal line of the phone. Through the same line, it was possible to rewrite the program that starts the device, which was not signed. Whoever controlled the screen driver controlled the machine before any kernel, even one proved correct [@biggs2018, p. 6].

"Access to the touch line" sounds harmless in a list of permissions. The equivalent in products appears every day. A reporting plug-in asks to "read the database", and the database holds passwords. A labelling plug-in asks for "access to the output folder", and another machine executes whatever lands in that folder.

The exercise that reveals this is to write each permission as its **worst use**, not as its purpose. Instead of "read tests in order to print them", write "copy every test to the outside, if it has a network". The answer is usually to split the permission, or to remove a second one that also looked innocent on its own.

## Linux refuses the contract, and explains why
The largest extension system in the world may well be that of Linux drivers, and it promises no stable interface. The official documentation defends the refusal. Internal interfaces change to fix errors, improve performance and close security holes. When they change, whoever changed them repairs every use at once. Keeping them stable would mean carrying the old, broken version, with extra work and no gain [@linuxabi2026].

The argument depends on a condition that the text makes clear: the driver has to be **inside** the source tree. Those who stay outside chase after it alone.

| Condition | Stable contract | Contract that changes |
|---|---|---|
| Who writes the extensions | Anyone, anywhere | People who accept moving into the same house |
| Who pays for the change | Every extension author, or the core, for ever | Whoever made the change, once |
| Closed or commercial extension | Viable | Painful |
| Cleaning the core | Slow | Fast |

Both policies are coherent. The mistake is to mix them: promising stability and changing anyway, or refusing the promise without offering a place to live.

## What really costs is compatibility
Those who argue for a new core usually budget for the core. HongMeng's experience shows where the rest of the bill is. For routers, fewer than 20 drivers were needed. For phones and cars, over 700. Rewriting them would take, by the team's estimate, more than 5,000 person-years [@chen2024, p. 468].

The way out was to build a piece that behaves like Linux for Linux's drivers and reuse the 700 without modifying them [@chen2024, p. 475]. The same went for applications: many arrive finished, without source code, and need to find what they expect. The order the team recommends is to be compatible first and migrate gradually to native interfaces [@chen2024, p. 478].

Translate this for a company that wants to turn its product into a platform. The new core is the exciting part. The work is in the thirty integrations that already exist, made by people who have left, with behaviour that nobody wrote down. An honest plan has a line for a **compatibility plug-in**, which makes the new contract look like the old one, with a date to leave. Without it, the elegant core waits on the shelf. It is a close relative of the layer covered in [aula:acl].

The authors come from the company that made the system and compared it with the Linux that the company itself tuned. The number of drivers is a fact of the project. The estimate of effort is an estimate.

## What has been measured in plug-in ecosystems
**WordPress.** Jiahuei Lin, Mohammed Sayagh and Ahmed Hassan studied the 500 plug-ins with the most published versions, out of a universe of 54,777. Incompatibility is the third largest cause of versions repaired in a hurry, in under a day. Of those incompatibilities, 32% are between plug-in and WordPress and 19% between plug-ins [@lin2023, p. 1 and 7].

The number that teaches most about contracts is the delay. Some plug-in authors use a new WordPress function one day after it comes out. To stop using one that has been **removed**, the median is 873 days [@lin2023, p. 3]. A new offer runs; a withdrawal notice walks. If your plan for change assumes that everyone will read the notice, it assumes something that does not happen.

There is a second pair of numbers, good for anyone who trusts manifests. Plug-ins declare themselves compatible with a new version of WordPress in 38 days, at the median. The code changes it asks for arrive in 431 [@lin2023, p. 9-10]. **The label travels faster than the repair.** A manifest says what the author believes. Tests say what the piece does.

**The fight between siblings.** The same study read 110 incompatibilities between plug-ins and found six disputed resources. The three largest: data altered by another piece, in 53% of the cases; execution order, in 41%; screen layout, in 32%. One fight may involve more than one. Then come libraries, names and temporary memory [@lin2023, p. 21]. The authors find it expected to share the screen and the order, and surprising to share data [@lin2023, p. 19]. An example: two plug-ins use the same style name for a text box, and one's code starts acting on the other's box [@lin2023, p. 21]. Both kept their contract with the core.

**Security.** Oslien Mesa Rodríguez's dissertation, at PUC-Rio, analysed 895 vulnerability bulletins about WordPress plug-ins. Three types known for years add up to 683 occurrences: a script injected into the page, a command injected into the database and a forged request [@mesa2019, p. 26]. In the 119 repairs examined, the median change touched one file. The defects had been in the code for a median of 470 days [@mesa2019, p. 29-30]. A small repair, a long stay. The text gives two different means for that time, which is why we quote only the median.

**Eclipse.** A large share of third-party plug-ins used internal interfaces that the contract told them not to use. The numbers and the reason are in [aula:ocultar]. The lesson here: if the official door does not offer what people need, they come in through the window, and the window becomes a contract.

## A Brazilian case: becoming a platform halfway through
UnBBayes is a program for reasoning under uncertainty made at the University of Brasília. In 2011, Shou Matsumoto's dissertation reorganised it around plug-ins, so that each line of research could add its model without touching the rest [@matsumoto2011, p. iii]. His list of requirements can be used as a model: manage dependencies, activate only when all are resolved, live with two versions of the same piece, allow plug-ins of plug-ins, reload without restarting and, if two pieces say they can open the same file, **ask the person** [@matsumoto2011, p. 61-62].

The work also tells the other side of the counter. It needed to use another program with plug-ins, Protégé, as if it were a library. The new version depended so much on its own plug-in infrastructure, with private parts, that using it from outside became quite difficult [@matsumoto2011, p. 59]. **A product open to extensions may be closed to being someone else's extension.** Whoever designs the core tends to imagine that it will always be the host.

And there is a clause that architects forget: the licence. As the UnBBayes core uses the GPL, its plug-ins need a compatible licence [@matsumoto2011, p. 61]. The extension contract is also a legal one, and that part calls for a qualified person.

## Power: whoever defines the fitting governs those who fit
An extension contract distributes work and also distributes power. The owner of the core decides what is possible, what is refused and when the rule changes. Whoever wrote the piece invested time in something that works only there.

Three questions show whether the arrangement is fair. **How much notice** do those who depend on the contract get before a change? **Who refuses** a piece, with what written reason and what right of appeal? **Does the owner compete** with the pieces, copying into the core the one that succeeds? In the laboratory, the maker of instrument C may want to write its own plug-in. On that day, the two-field contract becomes an agreement between companies, and questions of dependence come in; see [aula:lockin].

Someone does not appear in any of these sums: the person who maintains, alone, a free plug-in on which many depend. WordPress's 873 days of delay are also a portrait of people with no time and no pay. A plan for change that only knows how to press these people will fail, and will be unfair before that.

## One customer's extra, carried by 118 others
So far, power has been with whoever defines the fitting. Sometimes it is with whoever pays. The company, the people and the numbers in this scene are fictional.

A box office program serves 119 customers. One of them is the Ribalta Group, with cinemas in nine cities. The other 118 are independent cinemas, nearly all with a single screen.

| | Customers | Pay per month, added up | Share of revenue |
|---|---|---|---|
| Ribalta Group | 1 | £82,000 | 41% |
| Independent cinemas | 118 | £118,000 | 59% |

Ribalta wants loyalty points at the counter itself, in three weeks. Inside the core, that fits the date. As a separate piece, it is seven weeks, because the fitting does not exist yet.

Décio, from sales, sums it up: "whoever pays 41% does not wait". Tainá, who looks after the core, replies: "and whoever pays 59% does not even know this meeting exists".

### What each of them stands to lose
Marina, from Ribalta, has signed with a card company. If the points do not start on the 12th, there is a penalty of £30,000. She did not ask for "in the core". She asked for a date.

Décio loses commission if Ribalta leaves, and not only that. He was the one who held on to this customer in the year the company nearly closed. Tainá remembers the year after, when every release was late because of rules that belonged to one customer.

Nonato has a cinema with 90 seats and has paid on time for nine years. He is not in the meeting and nobody speaks for him. If the points go into the core, the next release will ask each cinema for an hour and a half of testing at the counter: 177 hours added up, for a feature that none of the 118 will use. And each release gains two days of validation. With ten releases a year, that is twenty days in which the fix Nonato is waiting for sits in the queue.

### Does following the large customer do harm?
The honest answer has three parts, and they do not agree with one another.

**It can.** Clayton Christensen and Joseph Bower studied the disk drive industry. The leading companies developed even radical technologies when their existing customers asked for them. They failed at simpler ones, useful at first only to new markets, because money and energy went to the projects of powerful customers [@christensenbower1996].

**It can pay.** Panos Patatoukas gathered three decades of data on suppliers and found the opposite of what is usually assumed: revenue more concentrated in a few customers went with **higher** profitability in the same period, and less expense per sale [@patatoukas2011].

**It depends on the age of the relationship.** Paul Irvine and colleagues found a negative link in the early years, when the supplier invests in something that serves only that customer, and a positive one as the relationship matures [@irvine2013].

We read the three abstracts. They cover disk drive makers and listed suppliers, and not a program with 119 customers. None measures what happens to the **small** customers, which is Nonato's question. They are enough to bring down two ready-made sentences: "the large customer always sinks you" and "whoever pays most decides".

### The question that opened a fourth way out
Tainá asked Marina: "does the contract require the points to appear at once?". She went and read it. It required them within 48 hours.

| Way out | Ribalta | The 118 cinemas | The company |
|---|---|---|---|
| In the core, in 3 weeks | everything on the date | 177 hours of testing, slower releases | twenty days a year |
| A piece, in 7 weeks | a penalty of £30,000 | nothing changes | an angry customer |
| Refuse | looks for another program | nothing changes for now | risk on 41% of revenue |
| A piece in 7 weeks, with a 4-week bridge | points the next day, for a month | nothing changes | two weeks of one person, thrown away |

The bridge is a nightly file of sales, calculated outside the product. It is ugly and has a day to die. Marina accepted, reluctantly: her counters will hear "where are my points?" for a month. Décio had to tell her that before Tainá started, and not after. And Tainá lost two weeks that she had already promised to a fix for the small cinemas. She wrote to all 118 saying which fix was late, and why, without naming the customer.

The points fitting was made public. If an association of cinemas ever wants a shared card, there is somewhere to attach it. It may never want one. Then the company will have paid for a door that serves a single visitor, and the price of the piece should say so to Ribalta.

::: exercicio Answer the request that weighs 35%
A program for car repair garages has one customer with 35% of the revenue. That customer wants, within a month, a report of its own inside the core. The other 80 garages will not use it. Write the reply to the salesperson, in up to seven sentences, and end with a question for the customer.
:::
::: solucao
One version: "I want this customer to have the report on their date. In the core, the other 80 would test something they do not use, and every release would be slower, including for them. I propose a separate piece, which takes six weeks. For the two weeks in between, I will send the finished report as a file every morning. That costs three days of one person and delays the parts screen, and I will tell the garages. The price of the piece goes into their contract. The question for them: what happens on the day the report does not arrive, and who reads it?"

**Marking, from 0 to 5.** Treats the date as legitimate (1). Says who carries the cost and is not in the conversation (1). Offers a path with its price stated (1). Says who pays for the piece (1). The question looks for the need behind the request (1). Take off 1 mark for treating sales as an opponent.
:::

**One step up.** A principal brings to meetings a chair for whoever did not come: "what would Nonato say about this?", with his number. A director looks at Décio's commission, which she approved. His bonus counts the contract signed and ignores the twenty days a year it may cost. While that lasts, Tainá will always be the person who gets in the way.

## When the separation is undone
Not every separation should last. The HongMeng team joined the file system and the memory manager on phones, because the division was costly and the two pieces were in-house and equally trusted. In cars and in the protected area, it kept everything apart [@chen2024, p. 476-477]. The code is the same, and the assembly is different.

File systems in separate programs tell a similar story. Bharath Vangoor, Vasily Tarasov and Erez Zadok measured the technique most used on Linux, in 45 workloads. Depending on the load and the disk, the loss went from imperceptible to 83%, even with optimisation [@vangoor2017, p. 59]. The average between "nothing" and "almost everything" would help nobody decide.

The criterion that joins the cases: separate by **trust** and by **pace of change**. Join by **frequency of conversation**, provided the trust is the same. A third-party piece that talks a lot is the hard case, and the path is to change the conversation, with larger and fewer requests, before taking down the wall.

# agora
## A script for Monday
Use it on a product that already accumulates conditions like "if it is client X".

1. **List the variations of the last two years.** For each one: who asked, how many places in the code changed, how much validation cost.
2. **Look for the common shape.** If three variations answer the same question with different answers, there is a fitting. If each one touches a place of its own, there is not one yet.
3. **Write the contract on half a page.** The model is below.
4. **Choose the fence by trust.** In-house piece: handle the error. Outside piece: a separate process, with a deadline and minimal powers.
5. **Make the core declare what it offers**, at run time, and refuse at the door whoever asks for more.
6. **Break it on purpose.** A piece that fails, one that freezes, one that consumes everything and one that lies politely.
7. **Count the names.** Look for names of brands and clients inside the core. The target is zero, and the count becomes an automatic test; see [aula:tiposfitness].

::: exemplo An extension contract, filled in
**Extension point:** instrument translator, version 2. **For whom:** the laboratory's team and invited manufacturers.
**The core delivers:** one line of text, up to 1,000 characters; the instrument's code. **The piece returns:** sample (text) and value (number), or a refusal with a reason.
**Deadline:** 1 second per line. After that, the piece is interrupted and the line goes to review.
**The piece may not:** write to disk, use the network, read other lines, keep patient data.
**Two translators for the same instrument:** the core refuses both and raises a warning.
**Change:** an optional field at any time; a mandatory field only in a new version, with the previous one accepted for 12 months.
**Who decides exceptions:** Otto and Samira, in writing.
:::

**When not to use it.** With variations that fit in configuration, with only one known variation, or when the pieces need to combine results among themselves. In that last case, what you have is a process, and its orchestration deserves a design of its own; see [aula:pipefilter].

## How to leave "if it is client X" behind without stopping the product
Few teams start from scratch. Most have a core that already knows everyone by name. A path in five steps, one extension point at a time:

1. **Group the conditions by the question they answer.** Two hundred conditions are usually ten or fifteen questions. "How does this client work out the deadline?" is a question; the client names are answers.
2. **Choose the question that changed most in the last year.** Not the ugliest. Touching conditions that have not changed for five years spends risk with no return.
3. **Create the fitting with the current answers, changing none.** The behaviour must be identical. Compare the old and new outputs with real stored data.
4. **Take one answer at a time outside.** The most isolated first. After each one, the product can be released.
5. **Forbid new names in the core.** A test that fails when a client's name appears prevents the return. The old conditions stay on a list that can only shrink.

Step 3 reveals differences that nobody remembered. Two clients with "the same rule" have different rounding, and one of them depends on it. Record it, ask, and only then unify. Replacing whole systems gradually uses the same idea, in [aula:strangler].

## A test kit for those who write pieces
The written contract says what is expected. A test kit handed to whoever writes the piece **shows** it. It changes the relationship: the manufacturer discovers the problem at its own desk, not at Yara's bench. Six tests cover the instrument translator.

| Test | What the kit does | What the piece should do |
|---|---|---|
| Common case | Sends ten real lines, with names changed | Return the ten right pairs |
| Comma and point | Sends "7,3" and "7.3" | Handle both or refuse with a reason |
| Broken line | Sends half a line | Refuse, without guessing |
| Huge line | Sends 1,000 characters | Answer within the deadline |
| Repetition | Sends the same line twice | Return the same result |
| Impossible value | Sends a number outside the test's range | Deliver it as it came; the core judges the range |

The last row is the one that starts a conversation. If the piece "repairs" a strange value, it hides a defect in the instrument, and nobody finds out. Saying whose judgement it is forms part of the contract.

Keep the tests with the contract version and run them **on the core's side** too, for each piece that arrives. A kit only on the author's side depends on goodwill. The health regulations of a real laboratory go beyond this lesson and call for whoever is technically responsible for it.

## How to answer "put it directly in the core, only this once"
The request will come, with real urgency. Three sentences that keep the conversation open, suggested by this lesson:

- "Which of the core's promises does this change touch?" If none, it may fit. If one, it is no longer small.
- "If another brand does the same, what do we copy?" It shows whether the exception belongs to the piece or to the contract.
- "Who takes it out, and on what day?" An exception with a date and a name is a debt. Without them, it is the new design.

Saying yes may be right. If so, record the reason as a decision; see [aula:adr].

## Exercises
::: exercicio 1. Inside or outside
In a scheduling application for clinics, decide what is core and what is a plug-in: (a) prevent two appointments at the same time in the same room; (b) send a reminder by message; (c) work out the price for each health plan; (d) record who changed an appointment; (e) import the city's public holidays.
:::

::: solucao
(a) Core: it holds for everyone, and the product makes no sense without it. (d) Core: a record that a piece can switch off is no use as evidence. (b) Plug-in: it changes by channel. (c) Plug-in: it changes by plan, very often. (e) It tends to look like a plug-in, and can be less than that: a file of dates does it, with no code. If a clinic asks for its own calculation of a movable holiday, come back to the question. Apply Liedtke's ruler: does taking (b) out prevent the system from doing what it promises? No.
:::

::: exercicio 2. Which change breaks
The laboratory's core is going to: (a) start offering the room temperature to the pieces; (b) demand the unit of measurement; (c) accept the unit, with "not given" as the default; (d) cut the deadline from 1 second to 100 milliseconds; (e) change the meaning of the value, from "measured" to "corrected for temperature", under the same name.
:::

::: solucao
(a) A new offer: it does not break. (b) A new demand: it breaks every old piece. (c) It does not break. (d) It breaks the slow pieces, and the field types did not even change: a deadline is part of the contract. (e) It is the worst. Every check of form passes, and the results change in silence. The theorem requires the same meaning on both sides, and here it fails. Give the new field a new name.
:::

::: exercicio 3. How much isolation to buy
A product has 40 plug-ins. Each fails with probability 0.002 a day. A general crash costs 5,000. Isolating them all costs 60,000 a year. Is it worth it? What if 5 of the 40, the third-party ones, fail at 0.01 and the other 35 at 0.0005?
:::

::: solucao
**Uniform case.** The chance of a day with a crash is $1 - 0.998^{40} \approx 7.7\%$, about 28 days a year. At 5,000 each, that is some 140,000. Isolating for 60,000 pays off.

**Unequal case.** Third-party pieces alone: $1 - 0.99^{5} \approx 4.9\%$, some 18 days. In-house pieces alone: $1 - 0.9995^{35} \approx 1.7\%$, some 6 days. Isolating only the five removes most of the loss. If the cost is proportional, 7,500 a year avoid close to 90,000.

**What is missing from the sum.** Simultaneous failures from one cause, such as an update, break the assumption of independence. And isolated does not mean free: the piece still fails, and someone still waits.
:::

::: exercicio 4. Prove a limit of the style
Show that, if two pieces write to the same shared resource without agreement, keeping the contract with the core does not guarantee the right result.
:::

::: solucao
One counterexample is enough. The contract says: "the piece receives the screen and may add a button in the free position". Piece $p$ reads the free position, 3, and puts its button in 3. Piece $q$ read the free position before $p$ wrote, also 3, and puts its own in 3. Both kept the contract. The button of $p$ has gone.

The property "each piece keeps its contract with the core" is about pairs (piece, core). The desired result, "both buttons appear", is about triples (piece, piece, core). No number of checks of the first kind implies the second. The repair is to take the decision away from the pieces: they **request** a button, and the core chooses the position.
:::

::: exercicio 5. Critical reading
A director quotes "96% of Linux's critical flaws would vanish with a microkernel" to defend rewriting the company's product as a core with isolated plug-ins. What is wrong with the sentence and with the leap?
:::

::: solucao
**The sentence.** The study says that 96% would no longer be **critical**. 29% would vanish, or 40% with a kernel proved correct.

**The leap.** The study deals with vulnerabilities in operating systems, with an attacker, and with an application that distrusts the services. The company's product may suffer more from wrong rules than from intrusion, and isolation does not repair a wrong rule.

**The authorship.** The group that did the sum created its main beneficiary.

**What to keep.** The method. Take the last 50 serious failures of **your** product and classify each one: would it vanish, shrink or stay the same with isolation? Two people separately, a third breaks ties. In a week, the decision has data of its own.
:::

::: exercicio 6. Qualifying question: the core of six hospitals
A fictional company sells a system to 6 hospitals. The core has 180,000 lines, with 214 conditions by hospital name. There are 31 "plug-ins", all in the same process, 9 made by hospitals. Last year: 11 general crashes, 7 caused by hospital pieces; 5 release delays from pieces that used internal parts; and 2 errors in which one piece altered another's data. One hospital, which accounts for 40% of revenue, demands that its piece stay inside the process, because it makes 20,000 calls a minute. The audit requires tracing who altered each piece of data. You have 12 months and 5 people. Propose the architecture and the plan.
:::

::: solucao
**One defensible answer.**

*What the data say.* Seven of the eleven crashes come from nine pieces: isolation should begin with them. The five delays are about the contract, and isolation does not solve them. The two errors between pieces are about a shared resource. The 214 conditions show that the core already knows too much.

*The large hospital's demand.* Twenty thousand calls a minute are 333 a second. With an extra 0.1 millisecond per call, a value **to be measured**, that would be 33 milliseconds per second, some 3% of a processor. The performance argument probably does not hold up, and trust counts too: offer a joint measurement, with a limit agreed beforehand. If it goes over the limit, change the conversation to batched requests before opening an exception.

*Plan.* Months 1 to 2: an inventory of internal uses and of the 214 conditions, grouped by question. Months 3 to 5: contract version 1 for the two most used fittings, with authorship recorded by the **core**. Months 5 to 8: a separate process for the nine hospital pieces, one at a time, from the least stable to the most. Months 8 to 12: an official offer for the three most common internal uses; 12 months' notice to close the rest.

*What I refuse.* Rewriting everything: 12 months and 5 people do not cover 180,000 validated lines. Isolating all 31 pieces: the 22 in-house ones cause fewer crashes and share the same trust.

*What would change my mind.* A measurement above the limit at the large hospital; or more than 3 of the 9 pieces impossible to separate because they use too much internal data.

**Another defensible answer.** Begin with the contract and the conditions, because the delays affect all six hospitals, and leave isolation for the second half of the year. It has to justify accepting more months of crashes.

**Marking criteria (10 points).** Links each type of failure to the right remedy: 3. Turns the hospital's demand into a number and proposes to measure it: 2. Puts the authorship trail in the core: 1. Deals with the fight between pieces, and not only with the boundary with the core: 1. Treats the hospital as part of the agreement, with notice and appeal: 1. Says what is refused, with a reason: 1. Gives a review condition with a number: 1.
:::

## A small and viable research project
**Question.** In a plug-in ecosystem, what proportion of incompatibilities could be refused at the door, by a manifest, and what proportion appears only in use?

**Method.** Choose an open product with a repository of pieces. Collect 150 incompatibility reports already solved. Two people classify each one, separately: missing offer, new demand, changed meaning, disputed resource or other cause. For the first two, check whether a manifest with versions would have refused the piece.

**Measure.** The fraction avoidable at the door, with a confidence interval, and the agreement between the two people.

**Threats.** There is a report only of what someone noticed and recorded. Abandoned pieces do not appear. The repair may hide the cause. And a single product does not represent the others.

# lembrar
## What is known, and how firmly
| Claim | Where the confidence comes from |
|---|---|
| The cost of the boundary depends on the kernel and the frequency, not only on the idea | Measurements repeated by different groups, from 1993 to 2024 |
| Isolation reduces the reach of almost every flaw and eliminates fewer than half | A study of 112 cases, by an interested party, with an open table |
| A well-tested fence holds almost every crash of a piece | One experiment with 3.2 million injected faults, on a single system, by those who created it |
| Pieces that keep the contract still fight one another | A short proof and a study of 110 cases |
| Notice is not enough for a withdrawn function to stop being used | A median of 873 days in 500 plug-ins of a single ecosystem |
| The core's owner gains power over those who extend it | This lesson's argument, with cases; no measure |

## Three design questions that sum up the lesson
**What can the core ignore?** Each proper name that appears in it is a variation that escaped.

**What is the fence against?** Refusal, freezing, intrusion and a plausible value call for different answers. The last one has no fence.

**Does the checker use the same contract as the runner?** If two places say how many fields exist, one of them will be wrong first.

## What is still open
**Time.** Heiser and Elphinstone point to the use of the processor as the last policy that no kernel in the family has managed to move outside satisfactorily [@heiser2016, p. 26]. In products, the equivalent is sharing time fairly among plug-ins. To investigate: measure each piece's wait when a neighbour overindulges. Threat: the result depends on the load chosen.

**The break nobody sees.** A 2026 systematic review, with 97 studies on changes that break those who depend on them, concludes that finding breaks of **form** is comparatively mature and that finding breaks of **behaviour**, at scale, is still open. It also describes the version number as an unreliable signal, because versions that promise compatibility often break it [@chen2026, p. 1 and 3]. It is a version not yet peer reviewed. For an extension contract, the consequence is practical: executable examples are worth more than the number.

**Compatibility as the real limit.** The HongMeng team reports that meeting the specification was not enough, because programs depend on any observable behaviour, and that only large-scale tests revealed the differences [@chen2024, p. 478]. How much of a contract is what is written, and how much is what the pieces have already discovered? We did not find, in this search, a measure of that in products with plug-ins.

## What would change this lesson's conclusion
If isolation came to cost almost nothing in any product, the middle column of the decisions would vanish, and the default should be the wall. The trend in the measurements goes that way: seL4's public page, read on 29 December 2026, shows a call to a server in another memory space at between 372 and 794 cycles, depending on the processor [@sel4perf2026]. At three billion cycles a second, that is under a third of a microsecond. The numbers come from the project itself and use its best configuration.

What would still stand is the part that does not belong to the machine: discovering the right contract, keeping the promise and living with those who depend on it.

## Take this with you
Before creating a fitting, wait for the second variation. Before accepting a piece, ask what it can damage. And, before changing the contract, count how many people outside will have to work because of it.
