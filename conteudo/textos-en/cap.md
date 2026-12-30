# ideia
## The theorem is smaller than its fame
In July 2000, Eric Brewer showed a slide with three terms on it: consistency, availability and tolerance to partitions. The slide said that a shared-data system can have at most two of them [@brewer2000]. Two years later, Seth Gilbert and Nancy Lynch gave each word a precise meaning and proved one version of the sentence [@gilbert2002]. What people call the CAP theorem is that version. It says less than the slide does, and the "less" is the part that helps you design.

::: definicao The three words, as the proof uses them
**Consistency**: the object is *linearizable*. There is a single order of all operations in which each one appears to happen at one instant, between the request and the response. A read that starts after a write has finished returns that write's value or a newer one.

**Availability**: every request received by a node that has not failed ends with a response. There is no limit on how long it takes.

**Partition tolerance**: the network may lose as many messages between nodes as it likes. The other two properties must hold all the same.
:::

All three definitions come from section 2 of the paper [@gilbert2002, section 2]. The first goes back to Herlihy and Wing, who gave the name linearizability to the illusion that every operation on a shared object takes effect instantly [@herlihy1990].

Look at what kind of thing each one is. Consistency is a *safety* property: it says that something bad never happens. Availability is a *liveness* property: it says that something good happens in the end. A partition isn't a property of your program at all. It is an assumption about the world the program runs in. The authors themselves read CAP this way ten years later: as one case of an older tension, that you can't guarantee both safety and liveness in a system prone to failures [@gilbert2012, sections 1 and 3].

That reading gives the first correction to the slogan. "Choosing C and A and giving up P" means choosing an assumption, not a behaviour. Kleppmann suggests changing the verb: an algorithm doesn't *provide* partition tolerance, it *assumes* that partitions may occur [@kleppmann2015, section 2.3]. If you assume they won't, and you're wrong, nothing is promised about what the program will do.

## The same letter means different things to different authors
Many arguments about CAP disappear once you ask whose definition is being used. The table puts four uses side by side.

| Letter | Fox and Brewer (1999) | Gilbert and Lynch (2002) | Brewer on Spanner (2017) | In operations |
|---|---|---|---|---|
| C | a single copy, with transactions | a linearizable object | serializability | "the data adds up" |
| A | a consumer can always reach some replica | every node that is up responds | 100% for reads and writes | share of requests served in time |
| P | the whole survives a split between replicas | messages may be lost without limit | tolerance to splits | a network incident |

The first column comes from [@foxbrewer1999, section 2], the second from [@gilbert2002, section 2] and the third from [@brewer2017, p. 1]. The last one sums up the usage that Kleppmann describes in engineering terms, availability as the observed share of requests that were served properly [@kleppmann2015, section 2.1].

The difference in the letter A changes conclusions. Picture three servers, two on one side of the partition and one on the other. For Fox and Brewer, if each person can still reach *some* replica that serves them, availability is high. For Gilbert and Lynch, the lone server has to respond as well. If it refuses, the system is unavailable, even if 99% of people notice nothing. The theorem was proved for the second definition. Using it to predict the percentage on an operations dashboard means applying a result outside its assumptions.

The letter C misleads too, because of the neighbouring acronym. In ACID, the C is about the rules of the database, such as "every order has a customer". In CAP, it is about the order of reads and writes on one object. Footnote 3 of the 2002 paper already warned that the two ideas differ [@gilbert2002, note 3].

## The tension was known in 1975
The idea wasn't born with the web. In January 1975, Johnson and Thomas described in RFC 677 how to keep copies of a user database across the ARPANET. When they come to locks in a divided network, they list three ways out: let both sides lock the same item, and break the discipline of the lock; make both wait, for a time that may be arbitrarily long; or give control to a centre that the others then depend on [@johnson1975]. Those are divergence, refusal and the side with the majority from our story, 25 years before the talk. The same text has a definition of consistency between copies that is very close to what we now call eventual: if changes stop, and enough time passes, the copies become the same.

In 1982, Fischer and Michael published a replicated dictionary that gives up serializability in order to keep serving over an unreliable network, and they said which applications it suits, such as calendars and mail [@fischer1982]. By 1985, Davidson, Garcia-Molina and Skeen were already surveying the strategies for processing transactions in partitioned databases, organised around the two competing goals: correctness and availability [@davidson1985].

What Brewer did was to give a known tension a name, an audience and some urgency. What Gilbert and Lynch did was to prove one extreme case of it. It is worth keeping the two achievements apart, because the name spread further than the statement.

## Outside the partition the bill is different, and it runs all day
In 2012, Daniel Abadi pointed out that many databases of the time relaxed consistency *all the time*, and that CAP doesn't explain this: without a partition, the theorem forbids nothing. His explanation is latency. To survive the loss of a data centre you have to copy the data far away. And with copies far away, either you wait for confirmation or you respond before it arrives [@abadi2012, pp. 38-39].

Hence PACELC: if there is a partition (P), the trade is between availability (A) and consistency (C); else (E), it is between latency (L) and consistency (C). The evidence that the argument fits real systems as they were is Yahoo's PNUTS. In a partition it *refused* writes on the isolated side, so it preferred consistency. On a normal day it served stale reads in order to be fast [@abadi2012, p. 41]. A system that chooses C when the network breaks and gives up C when it works can't be relaxing consistency because of CAP.

The argument holds even where there is no network to fail. Kleppmann points out that the memory of a computer with several cores isn't linearizable either: each core keeps writes close by, and another may read the old value. Nobody expects a core to carry on working cut off from the others, so the reason can only be speed. He extends the conclusion to many distributed databases [@kleppmann2017, p. 338].

The table shows how Abadi classified the *default versions of 2012*. It has aged as a description of products and is still good reading practice.

| System (2012) | In a partition | Outside it | Label |
|---|---|---|---|
| Dynamo, Cassandra, Riak | serve and diverge | respond fast | PA/EL |
| VoltDB/H-Store, Megastore, BigTable, HBase | refuse | wait | PC/EC |
| MongoDB | serves, with a manual repair later | waits | PA/EC |
| PNUTS | refuses writes on the isolated side | responds fast | PC/EL |

The classification is from [@abadi2012, p. 42]. The author himself warns that PC doesn't mean "fully consistent": it means that the system doesn't lower the consistency it already had when the network splits.

## Between linearizable and "equal one day" there are dozens of stops
CAP uses the strongest model there is for a single object. Viotti and Vukolić catalogued more than fifty notions of consistency in storage systems, counting only those without transactions, and ordered them by strength [@viotti2016]. The useful question becomes: how far up can you go without losing availability?

Bailis and colleagues answered it for databases with three bands, shown in the drawing below [@bailis2013, section 5 and table 3]. The middle band depends on a quiet condition: the person keeps talking to the *same* copy. They call this sticky availability. The repeatable read in the top band is the one in Adya's definition, which asks for more than the ANSI standard does.

```svg alt="Three stacked bands. At the top, unavailable in a partition: linearizable, serializable, snapshot and repeatable read. In the middle, available if the person stays with the same copy: causal and read your own writes. At the bottom, available on any copy: read committed, monotonic reads and writes made visible as a block." legenda="Read from the bottom up: the guarantee grows and the freedom to respond alone shrinks. The dashed line is the border that CAP reveals, and it runs well below linearizable."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="16" y="16" width="368" height="92" rx="9" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="40" font-size="16" fill="#fb8b8b" font-weight="700">Must talk: stops in a partition</text><text x="30" y="66" font-size="15" fill="#e6edf3">linearizable, serializable</text><text x="30" y="90" font-size="15" fill="#e6edf3">snapshot (SI), repeatable read</text><path d="M16 118H384" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><rect x="16" y="128" width="368" height="70" rx="9" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="30" y="152" font-size="16" fill="#6aaeff" font-weight="700">Responds, if you keep to one copy</text><text x="30" y="180" font-size="15" fill="#e6edf3">causal, read your own writes</text><rect x="16" y="210" width="368" height="76" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="30" y="234" font-size="16" fill="#34d399" font-weight="700">Responds on any copy</text><text x="30" y="258" font-size="15" fill="#e6edf3">read committed, monotonic</text><text x="30" y="277" font-size="15" fill="#e6edf3">reads, writes seen as a block</text></svg>
```

Two results put a name to the ceiling of the available band. Mahajan, Alvisi and Dahlin showed that no consistency stronger than a variant of causal, called real-time causal, fits in an always-available system whose connected copies converge, and that this variant does fit [@mahajan2011, theorem 3.1]. Attiya, Ellen and Morrison reached a similar ceiling, *observable* causal, for registers that return several values and under their own assumptions [@attiya2017]. The two sets of assumptions differ, so "close to causal" is more accurate than "exactly causal".

The practical consequence is large. Between "everyone sees the same value" and "anything goes" there is room for a guarantee that never shows the answer before the question, and that works while the network is split. How a stale copy behaves belongs to the lesson on replicas and lag; how majorities decide, to the lesson on quorums; how to merge versions, to the lessons on simultaneous editing. What matters here is knowing which side of the line your operation is on.

# imagine
## Where the box offices help and where they mislead
The story gets the essential part right: one box office doesn't know whether the other has sold, and no local cleverness can create that information. It is also right to show that refusing and taking the risk are the only ways out *at that moment*.

It misleads in three places. First, a dead line is plain to anyone holding the phone. A server doesn't hear the silence on the line: it only notices that the response hasn't come yet. From the inside, a partition and a slow response look the same, and that is part of the theorem, as the line-by-line section shows.

Second, the two box offices seem to carry equal weight. In real systems one side nearly always keeps the majority and carries on selling. The person at the isolated office can cross the road and buy at the other one. And if the fault that isolated the office also closed the road, nobody was there to hear the refusal. Brewer uses this reasoning for Spanner: what matters is *differential* availability, that is, how many people were up and noticed the failure [@brewer2017, p. 2].

Third, the story has one ticket. With a thousand tickets, and five hundred in each drawer, the offices sell all day without the phone, and they only miss the conversation at the end. The analogy hides the way out that practice uses most: agreeing *beforehand* what each side may do alone. The lesson's challenge goes that way.

# preveja
## The wrong predictions are nearly always the same four
**"The trade only exists during a failure."** People who learn CAP without PACELC tend to answer "nothing" to the prediction question. Abadi treats this omission as the main flaw in using CAP for design: the trade between latency and consistency is present in every operation, and the other one only in an event he describes as fairly rare [@abadi2012, p. 41].

**"A partition is a cut cable."** Of 136 failures in 25 systems attributed to partitions, 29% came from *partial* partitions, in which two groups can't talk to each other and a third can talk to both. Another 2% came from traffic that only got through in one direction [@alquraan2018, finding 6]. In those cases the servers disagree even about who is down.

**"With clients on one side only, there is no danger."** It sounds logical: if nobody writes on the other side, there is no conflict. In the same study, 64% of the failures needed no client access at all, or access to one side only [@alquraan2018, finding 5]. The program has work of its own, such as electing a leader, moving data and deleting old files, and that work goes on during the partition.

**"Redundancy fixes it."** A study of Microsoft's data centres found networks that were highly reliable overall and, at the same time, redundancy that cut the median impact of failures by only about 40% [@gill2011]. Both halves of the sentence matter: a partition is rare, and a second route doesn't eliminate it.

There is a fifth, subtler mistake, about the acronym itself. "Pick two out of three" lives on in academic work, although the debate that followed the talk concluded that the formula misleads [@kleppmann2015, section 2]. Two Brazilian master's dissertations that handle other subjects well, Porto's on scalability patterns [@porto2009, section 2.4] and Morceli's on the consistency levels of MongoDB [@morceli2024, section 2.2.4], present the theorem through that formula. They are two examples I came across, not a sample. Morceli does present PACELC too, and his experiments are a portrait of its second half, as the section on failure will show.

::: exemplo Test your intuition before you go on
A service with three copies loses contact with one of them for 45 minutes, six times a year. Each write with a majority costs an extra 40 ms. The service receives 4 million writes a day, and 30% of people are on the isolated side. What weighs more over a year: the refusals or the waiting? Write down a guess. The numbers are invented for the lesson, and the sum is in the next section.
:::
# rodar
## The partition costs little time; the waiting costs the whole year
The lesson's program shows four cases. What is missing is the weight of each. Call $p$ the fraction of time spent in a partition, $q$ the fraction of requests that reach the side without a majority, $n$ the number of writes in a year and $\delta$ the extra wait for a majority to confirm. Over a year, preferring consistency costs:

$$ R = n \, p \, q \quad \text{refusals} \qquad\qquad E = n \, (1-p) \, \delta \quad \text{of waiting in total} $$

With the invented numbers from the prediction, six partitions of 45 minutes give $p = 270 / 525{,}600 \approx 0.000514$. There are $4$ million writes a day, or $1.46$ billion a year. The refusals add up to about 225 thousand, 15 in every 100 thousand writes. The 40 ms wait adds up to about 44 hours *a day*, spread over everyone.

The model doesn't say which side weighs more. It says what you need to know in order to decide: what a refusal is worth and what a millisecond is worth *for this operation*. In a card payment nobody notices 40 ms, and a refusal is embarrassing. In a search that makes thirty reads in a row, 40 ms become 1.2 s on every screen, and the rare refusal is solved by trying again.

The model also assumes two things that can fail. Requests arrive evenly over time, and a partition at the busiest hour refuses many more. And $q$ doesn't depend on $p$, although the same fault may take down the internet connection of the people who were isolated, which *reduces* the requests that arrive.

## Where the leader sits decides who pays for the waiting
The latency in PACELC isn't a single number. It depends on where the person is, where the one who orders the writes is and how far away the majority is. The experiment uses mean round-trip times measured between regions of a public cloud and published in 2013: 163.4 ms between São Paulo and Virginia, 207.8 ms between São Paulo and Oregon and 82.9 ms between Virginia and Oregon [@bailis2013, table 1]. These are old measurements. Use them for their proportions, and measure your own network before you decide.

::: experimento Three copies and three places for the leader
The write goes from the person to the leader. The leader then waits for the copy that completes the majority; it counts as one itself. In each row, the three numbers are for people in São Paulo, Virginia and Oregon.

```python rodar
round_trip = {("SP", "VA"): 163.4, ("SP", "OR"): 207.8, ("VA", "OR"): 82.9}


def rtt(a, b):
    return 0 if a == b else round_trip.get((a, b)) or round_trip[(b, a)]


def write(client, leader, copies, synchronous):
    to_leader = rtt(client, leader)
    if not synchronous:
        return to_leader
    waits = sorted(rtt(leader, c) for c in copies)
    majority = len(copies) // 2 + 1
    return to_leader + waits[majority - 1]


copies = ["SP", "VA", "OR"]
for leader in copies:
    row = [f"{write(c, leader, copies, True):6.1f}" for c in copies]
    loose = [f"{write(c, leader, copies, False):6.1f}" for c in copies]
    print("leader in", leader, "| with a majority:", *row, "| without waiting:", *loose)
```
:::

Read the São Paulo column. With the leader at home, the write takes 163.4 ms, because the nearest copy is in Virginia. With the leader in Virginia it takes 246.3 ms: the request travels up to North America and the leader still has to confirm with Oregon. Now read the Virginia column: with the leader there, it is 82.9 ms.

There are two lessons. The first is that "without waiting" is only free for those who live near the leader. Those who live far away pay for the journey anyway, and the conversation between replicas is an addition. The second is that changing the *place* of the leader may be worth more than weakening the guarantee. Choosing where each person's data lives is the "user partitioning" that Gilbert and Lynch list among the ways of living with the theorem [@gilbert2012, section 4.4].

The floor of this sum is physical. Between São Paulo and Singapore, light would make the round trip in 106.7 ms, and the measured ping took 362.8 ms on average [@bailis2013, section 2.2]. Engineering can work on the difference between the two numbers. It can't touch the first.

## Measurements: what it really costs outside the partition
Bailis and colleagues compared a prototype in which every operation on a key goes to a master copy with versions that respond locally. Over long-distance networks, the first was 10 to 100 times slower, and it came close to 800 ms per transaction with five regions [@bailis2013, section 6.3]. It is a prototype, with one test workload, and the authors say that they meant to demonstrate the order of magnitude, not to assess products.

At the other end, Mauricio Diana's dissertation at the University of São Paulo compared the same geo-replicated system under two guarantees: eventual, and "timeline", in which a master copy orders the writes. Performance was *similar* when accesses had high locality [@diana2013]. The two studies don't contradict each other. In the first, the master copy is chosen at random, and the long journey is the rule. In the second, whoever uses the data is usually near the master. It is the column in the experiment above, measured by someone else.

Relaxed consistency has a measured price as well: the chance of reading something old. A model fed with real latencies from two companies estimated that, in one of the environments, giving up the quorum cut latency at the 99.9th percentile by 81.1%, in exchange for a window of 202 ms before 99.9% of reads were current [@bailis2012, section 1]. "Eventual" may mean a fifth of a second or an hour. Without measuring, nobody knows which of the two worlds they are in.

# linhas
## The whole proof fits in one sentence: side 2 sees the same thing in both worlds
Let us prove the theorem with care, because its limits are in its assumptions.

**Model.** There are at least two nodes. They communicate only by messages. Each node decides on the basis of what it has received and its own state. Messages may be lost. The object holds one value and accepts `write(v)` and `read()`. The initial value is $v_0$.

::: teorema CAP, in the model without clocks (Gilbert and Lynch, 2002)
No algorithm implements a read/write object that is, in every execution, including those in which messages are lost, both available and linearizable [@gilbert2002, theorem 1].
:::

::: demonstracao
Suppose there is such an algorithm. Split the nodes into two non-empty groups, $G_1$ and $G_2$, and lose every message between them.

**World A.** Nobody writes. Someone asks a node in $G_2$ for `read()`. By availability, the node responds at some point. By linearizability, the response is $v_0$, because no write has happened.

**World B.** Someone asks a node in $G_1$ for `write(v_1)`, with $v_1 \neq v_0$. By availability, the write finishes. *After* that, someone asks the same node in $G_2$ as in world A for `read()`, and once again it has to respond.

The nodes in $G_2$ receive nothing from $G_1$ in either world. What they see is identical in the two cases. Since they decide on the basis of what they see, they take the same steps and give the same response: $v_0$.

In world B, however, the read started after the write had finished. Linearizability demands $v_1$. The response $v_0$ is forbidden, and the algorithm does not exist. $\blacksquare$
:::

This is an *indistinguishability* argument, the tool used most in impossibility proofs in this field. Notice that it doesn't mention speed, programming language or how clever the program is. A smarter algorithm doesn't help, because the information never arrived.

```svg alt="Two worlds side by side. In world A only side 2 reads. In world B side 1 writes 1 and then side 2 reads. A band highlights that side 2's line is identical in both worlds, so the response is the same, zero." legenda="Compare the two yellow lines: they are the same. Side 2 can't tell which world it is in, so it responds the same in both. In world B that response is wrong."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">World A</text><text x="300" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">World B</text><path d="M200 12V278" stroke="#334155" stroke-width="2"/><text x="14" y="66" font-size="15" fill="#6aaeff">side 1</text><path d="M14 86H186M214 86H386" stroke="#6aaeff" stroke-width="3"/><text x="214" y="66" font-size="15" fill="#6aaeff">side 1</text><rect x="236" y="74" width="74" height="26" rx="6" fill="#6aaeff"/><text x="273" y="92" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">write 1</text><path d="M14 122H186M214 122H386" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"/><text x="100" y="144" font-size="15" fill="#fb8b8b" text-anchor="middle">nothing passes</text><text x="300" y="144" font-size="15" fill="#fb8b8b" text-anchor="middle">nothing passes</text><rect x="8" y="160" width="184" height="62" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><rect x="208" y="160" width="184" height="62" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="18" y="180" font-size="15" fill="#facc15">side 2</text><text x="218" y="180" font-size="15" fill="#facc15">side 2</text><path d="M18 202H182M218 202H382" stroke="#facc15" stroke-width="3"/><rect x="108" y="189" width="70" height="26" rx="6" fill="#facc15"/><rect x="308" y="189" width="70" height="26" rx="6" fill="#facc15"/><text x="143" y="207" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">read: 0</text><text x="343" y="207" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">read: 0</text><text x="100" y="252" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">right</text><text x="300" y="252" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">wrong: it was 1</text></svg>
```

The program below checks the core of the proof by brute force. It tries both possible responses of side 2 against both worlds, looking for a single order that respects real time.

```python rodar
from itertools import permutations


def linearizable(history, initial=0):
    """Each operation is (kind, value, start, end)."""
    for order in permutations(history):
        position = {op: i for i, op in enumerate(order)}
        respects_time = all(
            position[a] < position[b] for a in history for b in history if a[3] < b[2]
        )
        current, coherent = initial, True
        for kind, value, _, _ in order:
            if kind == "write":
                current = value
            elif value != current:
                coherent = False
        if respects_time and coherent:
            return True
    return False


for response in (0, 1):
    world_a = [("read", response, 5, 6)]
    world_b = [("write", 1, 1, 2), ("read", response, 5, 6)]
    print(
        "side 2 responds",
        response,
        "| nobody wrote:",
        linearizable(world_a),
        "| side 1 wrote 1:",
        linearizable(world_b),
    )
```

Each response is right in one world and wrong in the other. The way out that is missing from the table is not to respond.

## Without clocks, not even a good network saves you
The theorem has a corollary that is quoted less and is more uncomfortable. In the model without clocks, no always-available algorithm is linearizable *even if you only ask for it when no message is lost* [@gilbert2002, corollary 1.1].

The reason is in the proof. Take world B, wait for side 2 to give the wrong response and, only then, deliver all the delayed messages. In that execution nothing was lost, and the wrong response had already been given. Side 2 couldn't know whether the message was lost or on its way.

With clocks that measure intervals and a known limit on delay, the corollary falls, although the theorem still stands [@gilbert2002, section 4]. The node waits up to the limit; if nothing has come, it concludes that there was a loss. That is where every real system's *timeout* comes from. Its weakness comes from the same place: ordinary networks don't promise a limit on delay. The deadline you configure is a guess. When it is too short, slowness is treated as a partition, and the system chooses between refusing and diverging although the network never broke.

::: limite What the proof doesn't cover
Kleppmann examined the assumptions and found three gaps [@kleppmann2015, section 3]. (1) The proof needs partitions that may last *for ever*. If every partition ends, an algorithm can wait for its end and still be "available", because the definition sets no limit on the delay. (2) Only nodes that are up have to respond; an algorithm that switches off the smaller side satisfies the letter of the definition. (3) With an everlasting partition, not even eventual consistency is possible, so the theorem, read literally, doesn't separate "strong" from "eventual".

None of this makes the theorem false. It shows that the theorem speaks of an extreme case, and that practical intuition needs a deadline. That is why the author proposes discussing *sensitivity to delay*: does the operation wait for the network or not?
:::

## What is left is one side only, and you can tell which
The proof says what does not exist. It also points to the best that does.

::: teorema At most one side serves in full
For a linearizable object, let $G_1$ and $G_2$ be two sides that don't communicate. If $G_1$ completes writes, then $G_2$ can't complete even *reads*.
:::

::: demonstracao
Suppose a read finishes in $G_2$ with no write in the system. It returns $v_0$. Now have $G_1$ complete a write of $v_1$ before that read starts. For $G_2$ nothing has changed, so the read finishes in the same way and returns $v_0$, which is forbidden. Therefore, if $G_1$ completes writes, the read in $G_2$ can't finish in either case. $\blacksquare$
:::

The surprise is in the word *reads*. Many people refuse writes on the isolated side and let reads through, supposing that reading does no harm. It does, if the promise was a current value. You have to change what the screen promises, for instance by showing "balance as of 10:42", or refuse as well.

And which side is left? Attiya, Bar-Noy and Dolev showed that a linearizable register can be built out of messages alone, as long as a majority of the processes is up and connected [@attiya1995]. Two majorities don't fit on separate sides, which is why the majority rule picks at most one. The theorem above says that "one side" is the maximum; this one says that you can reach it.

## The half of PACELC that is a theorem
"Outside the partition, latency or consistency" has a proof too, and it is older than CAP. The result by Lipton and Sandberg, from 1988, holds even for a guarantee *weaker* than linearizability: sequential consistency. Under it, there is a single order that respects each process's own order, but nobody requires it to follow the clock on the wall.

::: teorema A read plus a write can't go below the network delay
Suppose every message takes at least $d$ to arrive. In a replicated memory with sequential consistency, if every write finishes within $w$ and every read within $r$, then $r + w \ge d$. The statement is by Lipton and Sandberg, as presented in [@kleppmann2015, section 4.2.2]; the proof that follows is this lesson's own.
:::

::: demonstracao
Suppose $r + w < d$. The initial values of $x$ and $y$ are 0. At instant 0, process $P$ writes 1 to $x$ and, when it finishes, reads $y$. At the same instant, process $Q$ writes 1 to $y$ and, when it finishes, reads $x$.

Both are done before $d$, that is, before any message sent from instant 0 onwards arrives. For $P$, everything happens as if $Q$ did not exist. In that world without $Q$, the only correct response to the read of $y$ is 0; so $P$ reads 0. For the same reason, $Q$ reads 0.

Is there a single order that explains the two zeros? For $P$ to read 0 in $y$, $P$'s read comes before $Q$'s write. For $Q$ to read 0 in $x$, $Q$'s read comes before $P$'s write. Adding each process's own order:

$$ P \text{ writes } x \to P \text{ reads } y \to Q \text{ writes } y \to Q \text{ reads } x \to P \text{ writes } x $$

This is a cycle, and an order has no cycles. Therefore $r + w \ge d$. $\blacksquare$
:::

Listing every case confirms that the pair of zeros appears in no order:

```python rodar
from itertools import permutations

P = ["P writes x", "P reads y"]
Q = ["Q writes y", "Q reads x"]


def outcome(order):
    memory, seen = {"x": 0, "y": 0}, {}
    for who, action, item in (step.split() for step in order):
        if action == "writes":
            memory[item] = 1
        else:
            seen[who] = memory[item]
    return seen["P"], seen["Q"]


count = {}
for order in permutations(P + Q):
    if order.index(P[0]) < order.index(P[1]) and order.index(Q[0]) < order.index(Q[1]):
        r = outcome(order)
        count[r] = count.get(r, 0) + 1
for r in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(
        "P read",
        r[0],
        "and Q read",
        r[1],
        "->",
        count.get(r, 0),
        "of",
        sum(count.values()),
        "orders",
    )
```

The inequality gives a freedom of design that the phrase "latency or consistency" hides: it is the sum that has a floor. You can leave reads instant and make writes pay for everything, or the reverse. For linearizable consistency that freedom ends, and both operations are tied to the delay. The table sums up the floors.

| Guarantee | Write | Read | What changes when the network gets worse |
|---|---|---|---|
| linearizable | grows with $d$ | grows with $d$ | everything slows down, then stops |
| sequential | grows with $d$ | can be local | you can choose which of the two waits |
| causal | local | local | nothing stops; the copies fall behind |

The table is from [@kleppmann2015, table 1], which gathers earlier results. It simplifies: in the linearizable case the exact floor depends on the *uncertainty* of the delay, the difference between the longest and the shortest, and the author approximates it by $d$ because in ordinary networks the longest is far longer than the shortest. One of those results is by Attiya and Welch: with clocks that are only roughly synchronised, linearizability costs more than sequential consistency; with perfect clocks, the two cost the same [@attiyawelch1994]. Shared time buys latency, and the next lesson starts from there. In 2018, Golab joined the dots and gave PACELC a formal treatment, built on the 2002 proof and on these latency floors [@golab2018].

## The question that decides per operation: can the merge break the rule?
CAP speaks of loose reads and writes. Your system has business rules. The bridge between the two is *invariant confluence*, the subject of Peter Bailis's doctoral thesis [@bailis2015, chapter 3].

::: definicao Confluence with respect to a rule
A set of operations is confluent with respect to a rule $I$ when, for any two valid states reached separately from the same valid state, merging the two also satisfies $I$.
:::

::: teorema When you can do without talking
It is possible to run a set of operations with guaranteed responses, without communication during the operation, with the copies converging and the rule $I$ always valid, if and only if the set is confluent with respect to $I$ [@bailis2014, theorem 1].
:::

One direction is the partition argument again. If there are two valid states whose merge breaks the rule, put one on each side of the cut network: each side, on its own, sees an operation that is allowed and accepts it. The other direction is a construction: each side checks the rule locally, accepts and merges later.

The "if and only if" is worth a great deal to a designer. CAP says that linearizable reads need a conversation. This one says that a *rule* needs one, or doesn't, and the answer changes with the operation. "Balance never negative" is confluent for deposits and not for withdrawals. "Unique number" is confluent if each side generates the number with its own prefix, and it isn't if the person chooses [@bailis2014, table 2].

In the TPC-C benchmark, which imitates a wholesaler, ten of the twelve rules are confluent. The exceptions involve sequential order numbers. With that number handled separately, the authors' prototype passed 12 million new orders per second on 200 servers [@bailis2014, section 1]. The number comes from a prototype in a laboratory, without all the duties of a commercial database. The share of rules that need no conversation is the more useful figure.

A close relative is the CALM theorem: a program has a consistent, distributed, coordination-free version if and only if it is monotonic, that is, if receiving more information never forces it to go back on what it said [@hellerstein2020, theorem 1]. "Is there a path between A and B?" is monotonic. "Is there none?" isn't, because a new link may contradict the answer. It works as a quick test: if your operation contains a "there is no", a "the last" or an "at most", be suspicious.

## A third way out: break the rule and apologise
Confluence says whether the rule can break. What remains is to ask how much it costs when it does. Kleppmann separates *timeliness*, seeing the recent value, from *integrity*, not losing or corrupting data. He observes that many businesses tolerate breaking a constraint for a while and mending it later, as long as no record is lost [@kleppmann2017, p. 524-527]. Coordinating reduces the apologies for inconsistency and may increase those for unavailability [@kleppmann2017, p. 528].

That becomes a sum, with invented numbers. A theatre is split, and the isolated side receives 200 requests. If it refuses, 60% of the people don't come back, and each sale is worth 80 pounds: it loses 9,600. If it accepts, six seats go out twice, and each apology costs 500: it loses 3,000. The turning point is near 19 repeated seats. The model requires both sides to keep every sale, because without that record nobody knows whom to apologise to. And it doesn't serve when the harm can't be undone, such as a dose of medicine given twice.

The book and Bailis's theorem answer different questions. The theorem says when the rule *always* holds without talking. The book asks whether it has to hold always. That question belongs to the business, and it comes first.

## "Designed by whom?"
In the theatre's sum, the one who decides and the one who loses are the same company. That is hardly ever so. The city, the people and the numbers in this scene are fictional.

A city's network of night shelters hands out beds through two centres, South and North. At 19:10 on a cold night, the link between them drops, with 52 beds free. North is left without a majority. Until 21:40, Iolanda's screen answers every request with "operation unavailable, try again later". She says that to 31 people. Nine leave and don't come back.

The next day Fábio, who maintains the system, writes in the report: "behaviour as designed; no bed was given out twice". Iolanda replies with one line: "designed by whom?".

The honest answer was: by nobody. The database came from the factory refusing on the side without a majority. Fábio kept the default, which does protect against two occupants for one bed. He never knew there was a decision to be made on Iolanda's behalf, and she never knew that someone could have asked.

### Accepting everything had a face too
Fábio replayed the night on paper. South gave out 21 beds during the cut. If North had served its 31 people blindly, choosing at random among the same 52, the average would have been $31 \times 21 / 52 \approx 12.5$ beds given twice. Twelve people would cross the city at ten at night to find the bed taken.

His fear was legitimate. A bed given twice has a photograph, a name and a culprit. The nine who left don't appear on any chart. But both endings are harm, and the second only looks neutral because the machine said "no" instead of a person saying it.

### Refusing looks like doing nothing
Siu Kit Yeung, Tijen Yay and Gilad Feldman brought together 21 samples from studies on this. On average, people judge harm by omission as less serious than the same harm caused by an action: a difference of 0.45 standard deviations, with an interval from 0.14 to 0.77. The effect is stronger in judging and blaming than in deciding [@yeung2021]. We read the abstract, and it carries its own caveats: few studies, signs of publication bias and an indication that the person's **role** changes the result.

The step from there to CAP is this lesson's. "When in doubt, refuse" sounds prudent in a code review because the refusal looks like an absence. For whoever holds the telephone at North, it is an act. The wide interval calls for care too: not every preference for refusing is a bias. For a cash withdrawal, the refusal usually is the lesser harm.

### A rule with an owner
Iolanda, Fábio and Regina, the city secretary in charge, sat down for an hour. This came out of it:

- every afternoon, 18 of the free beds, the ones closest to North, are set aside for it; with no link, North hands them out by itself;
- once those run out, Iolanda confirms bed by bed over the telephone, about four minutes each; that night it would have been 13 people and 52 minutes;
- at 22:00, link or no link, a phone call returns whatever is left to the other centre.

The cost showed up in the first week. On a quiet night at North, five beds stayed empty until 22:00, with people waiting at South. Regina had signed knowing that. The rule **doesn't remove** the bad night. It chooses who waits, for how long, and who answers for that choice.

::: exercicio Ask the question without saying CAP
Two coach stations lend out wheelchairs and use the same system. If the network drops, one of them can't confirm which are free. Write to the manager of the service the question she needs to answer, in up to six sentences.
:::
::: solucao
One version: "Lúcio, a few times a year the two stations will be unable to talk to each other, for minutes or hours. During that time, the smaller one won't know which chairs the other has already promised. If it stops lending, anyone arriving there goes without a chair, even with chairs in the store room. If it lends anyway, now and then two people will be promised the same one. We can set four chairs aside for it alone, and then the larger station will be four short on a busy day. Which of those three problems would your staff rather solve at the counter, and who signs for it?"

**Marking, from 0 to 5.** Describes the situation with no acronym and without blaming the network (1). Says what happens to a person under **each** answer, including the refusal (2). Offers a way out agreed beforehand, with its price (1). Asks for a decision with an owner, and not for an "I agree" (1).
:::

**One step up.** A principal searches the system for every "unavailable, try again later" and asks who says that sentence out loud, and to whom. Regina, in the director's chair, discovers her own part. After a newspaper story, she had asked for "zero beds given twice", and the dashboard she received every Monday showed only that. The refusals weren't counted. Whoever asks for a single zero teaches the system, and the people, to hide the rest.

# quebre
## Forty-three seconds without a network, twenty-four hours of repair
On 21 October 2018, at 22:52 UTC, maintenance on optical equipment cut the link between GitHub's main data centre on the east coast of the United States and the network hub in the same region. The link came back in 43 seconds. The service was degraded for 24 hours and 11 minutes [@warner2018].

The report the company published lets us rebuild the sequence. The program that chooses the leaders of the MySQL databases used consensus. During the cut, the nodes on the west coast and those in a cloud on the east coast formed a majority and promoted leaders in the west. The old east side had a brief period of writes that had not yet been copied. When the network returned, the applications started writing to the west. Each coast now had writes the other lacked, and there was no safe way back. One of the busiest clusters had 954 writes in that position. The west had been taking writes for nearly 40 minutes by the time the team weighed its options, and the decision was to preserve the data and accept a longer repair [@warner2018].

```svg alt="A timeline. At the top, the east coast writes until the cut and is left with a piece of uncopied writes. Below, the west coast starts writing after the change of leader. The two parts that only one side knows are highlighted. The cut lasts 43 seconds and the repair lasts 24 hours and 11 minutes." legenda="The pink blocks are writes that only one side knows about. With a block on each line, neither side is the right copy. The widths are not to scale."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="40" font-size="16" fill="#6aaeff" font-weight="700">east</text><rect x="70" y="24" width="82" height="26" rx="5" fill="#6aaeff"/><text x="111" y="42" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">copied</text><rect x="156" y="24" width="34" height="26" rx="5" fill="#f472b6"/><text x="196" y="42" font-size="15" fill="#f472b6">only in the east</text><text x="14" y="126" font-size="16" fill="#34d399" font-weight="700">west</text><rect x="70" y="110" width="82" height="26" rx="5" fill="#34d399"/><text x="111" y="128" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">copied</text><rect x="236" y="110" width="150" height="26" rx="5" fill="#f472b6"/><text x="311" y="128" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">only in the west</text><path d="M190 58V166M232 58V166" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><path d="M198 82l24 18m0-18l-24 18" stroke="#fb8b8b" stroke-width="4"/><text x="211" y="186" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">43 s cut</text><rect x="70" y="206" width="316" height="30" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="228" y="227" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">24 h 11 min of repair</text><text x="228" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">time to join the two histories</text></svg>
```

The case teaches because nobody mistyped a command. Consensus worked: the majority elected a single leader. The trouble was one layer below. The change of leader was decided by a majority, and the copying of the *data* wasn't: the old leader confirmed writes before the other coast had received them. Deciding who is in charge with strong consistency, and replicating their orders without it, opens exactly the window in the lesson's code.

::: experimento The same cut under two rules for confirming
Leader L1 receives 20 writes per second and copies them to L2 with a delay of 60 ms. The network goes down at $t=0$. After 30 seconds without contact, L2 takes over. What varies is the length of the cut and the rule: confirm alone, or only with the other copy. All the numbers are invented.

```python rodar
def simulate(cut, detects, lag, rule, rate=20, total=3000):
    """Time in seconds. Leader L1 replicates to L2 with `lag`; the network goes down at t=0."""
    only_l1, only_l2, refused = 0, 0, 0
    leader = "L1"
    for tick in range(-total, total):
        t = tick / rate
        connected = not 0 <= t < cut
        if leader == "L1":
            if connected:
                arrives_at = t + lag
                if 0 <= arrives_at < cut:
                    only_l1 += 1
            elif rule == "majority":
                refused += 1
            else:
                only_l1 += 1
        else:
            only_l2 += 1
        if not connected and t >= detects and leader == "L1":
            leader = "L2"
    return only_l1, only_l2, refused


for rule in ("confirms alone", "majority"):
    for cut in (10, 43):
        l1, l2, no = simulate(cut, 30, 0.06, rule)
        print(f"{rule}, cut of {cut} s: only in L1 {l1}, only in L2 {l2}, refused {no}")
```
:::

With a cut of 10 seconds, L1 is still the leader and copies what was missing when the network returns. There is no conflict: one side merely has *more*. With a cut of 43 seconds, the change happens, and there are 602 writes on one side and 2,399 on the other. Under the majority rule there is one write left in transit, which nobody confirmed to the client, and 601 people heard "no". Both endings have a price. The difference is when it is paid, and whether someone chose it.

GitHub announced that it would stop leaders from being promoted across regions [@warner2018]. In this lesson's terms, it decided that, in that case, stopping is better than crossing the country with an incomplete copy.

## What 136 real failures show
The broadest study I found gathered 136 failures linked to partitions in 25 systems, among them databases, queues, file systems and resource managers [@alquraan2018]. The numbers that matter most for design are these:

- 80% had a catastrophic impact, and data loss was the most common, at 27%;
- 90% were silent, with no error or useful warning to the user;
- 88% could be triggered by isolating a single node;
- 40% went through leader election, and the typical flaw was two leaders living side by side;
- 21% left damage that remained after the network came back.

These percentages call for care. The set combines 88 reports from public issue trackers, 16 from tests by the Jepsen project and 32 that the authors provoked themselves with their tool [@alquraan2018, section 3]. It is a sample of failures that were *reported or hunted down*, not of the partitions that happened in the world. It doesn't say that 80% of partitions cause a disaster. It says that when a system fails because of one, the failure tends to be serious and quiet.

The result that says most about CAP is a different one. Several of these systems promised strong consistency and used protocols with a theoretical basis, with adjustments of their own. The theorem says that one of the two things is possible, not that your program delivers either. Losing both is common.

The same group later studied 51 failures from *partial* partitions in 12 systems. Nearly three quarters were catastrophic, and 84.3% were silent. The authors point out that the known theoretical limit is about a complete split and doesn't apply here, since there is a path between all the nodes, through a third one [@alfatafta2020, section 1 and findings 1 and 2]. The response they propose is to route traffic through that third node. Here, the best reaction to the "partition" is neither to refuse nor to diverge: it is to notice that it hasn't separated anyone.

The program below reproduces in miniature one of the failures they describe: leadership that keeps changing hands without end. A and B can't talk to each other, and C can talk to both.

```python rodar
def rounds(links, checks, total=8):
    leader, term, history, changes = "A", 1, [], 0
    for _ in range(total):
        history.append(leader)
        for node in ("A", "B", "C"):
            no_contact = node != leader and frozenset((node, leader)) not in links
            if not no_contact:
                continue
            votes = [node]
            for other in ("A", "B", "C"):
                if other != node and frozenset((node, other)) in links:
                    hears_leader = other == leader or frozenset((other, leader)) in links
                    if not (checks and hears_leader):
                        votes.append(other)
            if len(votes) >= 2:
                leader, term, changes = node, term + 1, changes + 1
                break
    return " ".join(history), changes, term


partial = {frozenset("AC"), frozenset("BC")}
for checks in (False, True):
    history, changes, term = rounds(partial, checks)
    print("C checks before voting:", checks, "| leader per round:", history, "| changes:", changes)
```

Without the check, B can't hear A, asks C for a vote and wins. In the next round, A can't hear B, asks C for a vote and wins it back. The system spends its time electing leaders. The fix is for C to refuse its vote while it can still hear the current leader. It has a cost: B is left without service, although C is right next to it. The study describes this defence and its limitations in real systems [@alfatafta2020, section 5].

## There is data on choosing availability too
Amazon designed Dynamo for a shopping basket that always accepts writes, leaving the merging of versions for the read [@decandia2007, section 2.3]. Over 24 hours of measurements on the basket, 99.94% of reads saw a single version. The divergent versions came less from failures and more from simultaneous writes, many of them made by robots [@decandia2007, section 6.3].

The figure corrects a common picture. Divergence, in this case, was rare, and its main cause wasn't the partition. The figure also has an owner: one day, one service, one company, and authors who built the system. A field that many people edit at the same time would show a different proportion.

Fifteen years later, the same company described DynamoDB, a different system, with a leader for each group of copies. Writes are confirmed once a quorum has recorded them, and a read may be strong, through the leader, or eventual, from any copy [@elhemali2022, section 3]. The product as a whole doesn't fit a CP or AP label. The label belongs to the *operation*, as in this lesson's decision.

## The setting that looks strong and isn't
In Caio Morceli's master's dissertation at the Federal University of São Carlos, in Brazil, 21 combinations of MongoDB's consistency settings went through ten runs each, with a workload that simulates a closed economy: money moves between accounts, and the total can't change [@morceli2024, chapter 5]. The weaker combinations were faster and left the total wrong. So far, that is PACELC with numbers.

The useful finding is a different one. Combinations that waited for all three copies on writes *still* ended with inconsistency when the read went to a secondary copy. The author concludes that the guarantee on the write isn't enough on its own [@morceli2024, chapter 5]. The guarantee belongs to the pair of write and read. If you adjust one side and forget the other, you pay the latency and don't get the consistency. The study used a small cluster and a single workload; it doesn't support conclusions about other versions of the product.

## "Effectively CA" is a measurement, not an exception to the theorem
Eric Brewer wrote in 2017 that Spanner is, technically, a CP system, and that in practice people can treat it as if it were CA. The argument is about quantities: observed availability is above five nines, and only 7.6% of internal incidents came from the network [@brewer2017, pp. 1-3]. A related service, Chubby, had an average availability of 99.99958%, counting outages of 30 seconds or more [@brewer2017, p. 2]. That is about 2.2 minutes a year.

The author declares his own bias, since he works for the company. He also declares the condition that holds the number up: a private worldwide network, typically with at least three independent fibres per data centre, and years of operation [@brewer2017, pp. 1 and 3]. The text says in so many words that synchronised clocks are *not* what secures this availability. Whoever copies the database without copying the network gets the CP and not the "effectively".

::: debate Is it still worth using CAP?
**Kleppmann** thinks not: the definitions contradict each other, the version that was proved doesn't match intuition, and terms such as CP and AP should give way to sensitivity to delay [@kleppmann2015, sections 4 and 5]. In his 2017 book he is more generous to the history: he credits CAP with having encouraged new database designs, and still concludes that today it is best avoided [@kleppmann2017, p. 337-338].

**Brewer** defends its historical role: the aim was to make designers take the trade seriously, and it is only charged during the partition [@brewer2017, p. 1].

**Lee and colleagues** keep the idea and change the letters: they measure inconsistency and unavailability in units of time and obtain CAP as a limiting case [@lee2021].

**This lesson's reading, not the authors':** all three are right about different uses. As a *proof* that a promise is impossible, CAP is unbeatable: it settles in a minute the proposal of "an exact balance on both sides, always, without talking". As a *description* of products, it gets in the way. As a *sizing tool*, you need to move on to PACELC and its numbers.
:::

## The metric that hides the refusal
If the decision is to refuse on the isolated side, someone has to see the refusals. The success ratio, the most common metric, has two flaws that Hauer and colleagues demonstrated with data from Google. It gives more weight to those who use more, and the difference between people reached a thousandfold. And it assumes that nobody changes their behaviour during the failure, when many people give up and stop trying, which makes the problem look smaller [@hauer2020, section 1].

In a partition the two flaws add up. The isolated side is smaller, and the people on it give up. An average of 99.99% can live alongside a whole city without service. Measure per side and per person, not only the total.
# agora
## Exercises, from recognition to proof
::: exercicio Who needs to talk?
For each case, say whether the operation can be accepted on both sides of a partition without breaking the rule. (a) Recording a deposit, with the rule "balance never negative". (b) Selling the last seat, with the rule "one person per seat". (c) Liking a photo, with the rule "the total only grows". (d) Taking one of the two doctors off call, with the rule "there is always at least one on call". (e) Issuing an invoice whose number the system chooses, with the rule "numbers never repeat". (f) The same invoice, with the rule "no gaps in the numbers".
:::
::: solucao
(a) Yes: two valid deposits, added together, only raise the balance. (b) No: each side sells the same seat to a different person. (c) Yes. (d) No: each side takes one off call and sees the other still there; together, they end up with nobody. (e) Yes, if each side uses its own prefix or its own range. (f) No: to leave no gap you need to know how many invoices the other side has issued. Compare (e) and (f): one phrase in the rule, "no gaps", forces the system to talk on every invoice. It is worth asking the business whether it is really needed.
:::

::: exercicio The year's bill
A service receives 500 thousand writes a day. A majority costs an extra 25 ms per write. There are on average four partitions a year, 30 minutes each, with 20% of requests on the smaller side. (a) How many refusals a year? (b) How much waiting in total a year? (c) The business says that each refusal costs £6 in customer support. What would each second of waiting have to cost for the two options to break even?
:::
::: solucao
$n = 500{,}000 \times 365 = 182.5$ million; $p = 120 / 525{,}600 \approx 0.000228$. (a) $n\,p\,q \approx 182{,}500{,}000 \times 0.000228 \times 0.2 \approx 8{,}333$ refusals. (b) $n\,(1-p)\,\delta \approx 4.56$ million seconds, about 1,267 hours. (c) The question has a trap: refusals and waiting are costs of the *same* option, consistency. Added together, they are compared with the cost of the other option, which is undoing divergences. If you insist on the sum, the refusals cost about £50 thousand a year, and an equal cost in waiting would take £0.011 per second. The figure that decides is missing: how many divergent writes there would be and what it costs to repair each one.
:::

::: exercicio The relation between delay, inconsistency and unavailability
In the theorem by Lee and colleagues, the unavailability at node $i$ is $\bar{A}_i = \max(O_i, \max_j (L_{ij} - \bar{C}_{ij}))$, where $O_i$ is the node's own delay, $L_{ij}$ is the apparent latency from $j$ to $i$ and $\bar{C}_{ij}$ is the inconsistency tolerated, all in time [@lee2021, theorem 1]. A screen accepts data up to 200 ms old, and $O_i = 5$ ms. (a) What is the unavailability with $L = 40$ ms? (b) And with $L = 350$ ms? (c) And in a partition? (d) How do you get CAP out of this?
:::
::: solucao
(a) $\max(5, 40 - 200) = 5$ ms: the tolerance absorbs the delay, and the screen responds at once. (b) $\max(5, 350-200) = 150$ ms of waiting. (c) $L \to \infty$: the wait grows without limit, or the screen accepts an inconsistency without limit. (d) CAP is the case $L = \infty$ with $\bar{C} = 0$. The formula shows something CAP doesn't: *a small, declared tolerance removes nearly all the waiting on a normal day*. Notice too that $L$ includes the synchronisation error between the clocks. A bad clock behaves like a slow network [@lee2021, section 3.5].
:::

```svg alt="A chart of the wait against the network delay. Three lines: zero tolerance rises with the delay from the start; a tolerance of 100 milliseconds stays flat up to 100 and then rises; a tolerance of 200 stays flat up to 200 and then rises." legenda="Each line is a tolerance for stale reads. The flat part is a normal day, when nobody waits. To the right, the partition: all of them rise, because no finite tolerance beats an infinite delay."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 20V226H386" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="62" y="30" font-size="15" fill="#a9b7c6">wait for the caller</text><path d="M56 220L256 70" stroke="#fb8b8b" stroke-width="4" fill="none"/><path d="M56 220H146L346 70" stroke="#facc15" stroke-width="4" fill="none"/><path d="M56 220H236L380 112" stroke="#34d399" stroke-width="4" fill="none"/><text x="180" y="64" font-size="15" fill="#fb8b8b" font-weight="700">tolerates 0</text><text x="300" y="60" font-size="15" fill="#facc15" font-weight="700">100 ms</text><text x="336" y="106" font-size="15" fill="#34d399" font-weight="700">200 ms</text><path d="M146 220V230M236 220V230" stroke="#94a3b8" stroke-width="2"/><text x="146" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="236" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">200 ms</text><text x="386" y="268" font-size="15" fill="#a9b7c6" text-anchor="end">network delay, up to a partition</text></svg>
```

::: exercicio A hunter of counterexamples
Write a program that takes an initial state, operations, a rule and a merge function. It should look for two valid states, reached without talking, whose merge breaks the rule. Test it with a balance, with a limit on consumption and with unique numbers. What does the program prove when it finds nothing?
:::
::: solucao
```python rodar
from itertools import product


def search(start, operations, rule, merge):
    """Looks for two valid states, created without talking, whose merge breaks the rule."""
    reached = [((), start)]
    for size in (1, 2):
        for seq in product(operations, repeat=size):
            state, valid = start, True
            for name in seq:
                state = operations[name](state)
                valid = valid and rule(state)
            if valid:
                reached.append((seq, state))
    for (sa, a), (sb, b) in product(reached, repeat=2):
        if not rule(merge(start, a, b)):
            return f"must agree: {sa} on one side, {sb} on the other"
    return "no counterexample with up to 2 operations per side"


add_up = lambda start, a, b: a + b - start
not_negative = lambda balance: balance >= 0
ceiling = lambda used: used <= 100
print("balance >= 0, deposit:   ", search(100, {"+50": lambda s: s + 50}, not_negative, add_up))
print("balance >= 0, withdrawal:", search(100, {"-60": lambda s: s - 60}, not_negative, add_up))
print("usage <= 100, consumption:", search(0, {"+60": lambda s: s + 60}, ceiling, add_up))

union = lambda start, a, b: a | b
unique = lambda accounts: len({number for number, owner in accounts}) == len(accounts)
chooses = {"Ana wants 7": lambda c: c | {(7, "Ana")}, "Bia wants 7": lambda c: c | {(7, "Bia")}}
receives = {
    "SP gives SP-1": lambda c: c | {("SP-1", "Ana")},
    "RE gives RE-1": lambda c: c | {("RE-1", "Bia")},
}
print("unique number, the person chooses:", search(frozenset(), chooses, unique, union))
print("unique number, the side assigns:  ", search(frozenset(), receives, unique, union))
```

A counterexample is a proof: the operation needs coordination for that rule. Its absence isn't. The program only looked at up to two operations per side, from one state. It works as a cheap test in a design review, and the proof still takes pencil and paper.
:::

::: exercicio Quotas that top each other up, with a proof
The lesson's challenge split the balance into two fixed quotas. Now let the sides redistribute the quotas while the network is working. (a) Prove that the balance never goes negative, even if the message that transfers quota is lost. (b) Prove that duplicating that message breaks the rule, and fix it. (c) Show that no choice of quotas removes every unnecessary refusal.
:::
::: solucao
**Protocol.** Each side $i$ keeps a quota $c_i \ge 0$. A withdrawal of amount $v$ at $i$ is accepted only if $v \le c_i$, and it sets $c_i \leftarrow c_i - v$. To transfer $t \le c_i$, side $i$ first sets $c_i \leftarrow c_i - t$, records that, and only then sends "receive $t$". On receipt, side $j$ sets $c_j \leftarrow c_j + t$. Let $m$ be the sum of the amounts in transit or lost, and $S$ the true balance.

**(a)** The invariant is $c_1 + c_2 + m = S$, with $c_1, c_2, m \ge 0$. It holds at the start, with $m = 0$. A withdrawal lowers $c_i$ and $S$ by the same amount. Sending takes $t$ out of $c_i$ and puts it into $m$. Receiving takes it out of $m$ and puts it into $c_j$. A loss leaves the amount in $m$ for ever. In every case the sum is kept and no term goes negative. Hence $S \ge 0$. A lost message freezes money; it doesn't create any.

**(b)** If "receive $t$" is delivered twice, $c_j$ grows by $2t$ and $m$ falls by only $t$. That gives $c_1 + c_2 + m = S + t$, and it is possible to withdraw $t$ too much. The fix is to number each transfer and have $j$ ignore numbers it has already applied. With that, sending again becomes safe too, and the loss in item (a) has a cure: repeat until it is confirmed.

**(c)** Take a balance $S > 0$ and a partition. If $c_1 < S$, a request for $S$ on side 1 is refused, although the total balance would cover it. If $c_1 = S$, then $c_2 = 0$, and any request on side 2 is refused. There is no third option. This is CAP reappearing: always deciding correctly would require knowing the other side. $\blacksquare$

Setting aside part of an aggregate value in advance is the idea of the *escrow* method, by O'Neil, from 1986, made so that long transactions wouldn't hold on to a contested record [@oneil1986]. Balegas and colleagues generalised reservations to other rules and measured a prototype across regions: when the reservation was already in place, performance was similar to that of a causally consistent system [@balegas2015, sections 1 and 7].
:::

## The size of the quota matters more than having one
The program below simulates 320 withdrawals, with 80% of the demand in São Paulo and a network cut in the middle. Compare three quota policies with the policy of always asking, under which Recife has no majority during the cut.

```python rodar
import random


def simulate(requests, share_sp, tops_up, balance=1000, cut=(200, 260)):
    def split(total):
        in_sp = round(total * share_sp)
        return {"SP": in_sp, "RE": total - in_sp}

    quota, withdrawn, needless, trips = split(balance), 0, 0, 0
    for i, (side, amount) in enumerate(requests):
        network = not cut[0] <= i < cut[1]
        if quota[side] < amount and tops_up and network:
            trips += 1
            quota = split(sum(quota.values()))
        if quota[side] >= amount:
            quota[side] -= amount
            withdrawn += amount
        elif sum(quota.values()) >= amount:
            needless += 1
        assert min(quota.values()) >= 0
    return withdrawn, needless, trips


def draw(how_many, dice):
    return [(dice.choices(["SP", "RE"], [8, 2])[0], dice.randint(1, 5)) for _ in range(how_many)]


requests = draw(320, random.Random(7))
for share_sp, tops_up in ((0.5, False), (0.5, True), (0.8, True)):
    withdrawn, needless, trips = simulate(requests, share_sp, tops_up)
    print(
        f"SP with {share_sp:.0%}, tops up {tops_up}: withdrawn {withdrawn},",
        f"needless refusals {needless}, trips {trips}",
    )
sides, amounts = zip(*requests)
print("always ask: refusals in the cut", sides[200:260].count("RE"), "| trips", len(requests))
print("total requested:", sum(amounts))
```

The half-and-half quota with no topping up was the worst: 75 needless refusals, because São Paulo used up its half while money sat idle in Recife. With topping up it fell to 26, all during the cut. With a quota proportional to demand there were none, and one trip instead of 320.

Don't conclude that quotas always win. In this draw the balance covered every request, and the split of demand was known. Change the seed, lower the balance or reverse the demand during the cut, and the refusals come back, as item (c) guarantees. Majority leases, contracts with deadlines and demand forecasts are ways of being wrong less often.

## The plan for the cut fits on one page
Brewer sums up the 2012 position like this: those who handle partitions explicitly can reach some balance between the three properties [@brewer2012]. "Explicitly" means written down beforehand, per operation. The proposal below is this lesson's own, put together from the cases above. It has five questions, with the answers that Banco Alameda, a fictional bank, would give for withdrawals.

| Question | Answer for withdrawals |
|---|---|
| How do we notice the cut? | three checks in a row without a response within 500 ms |
| What happens if it is a false alarm? | Recife uses its quota for a few seconds; nothing is lost |
| What may each side promise alone? | withdrawals within the quota; the balance shows the time of the last check |
| When do we go back to normal? | when the quotas have been checked, not when the network responds |
| Who reviews what was done in between? | the day's reconciliation, with an owner and a deadline |

The second question is the one most often missing from designs. A short deadline detects the cut early and is wrong more often; a long one is wrong less often and keeps everyone waiting. If the reaction to the cut is cheap and reversible, such as using a quota, a short deadline makes sense. If it is expensive and hard to undo, such as promoting a leader in another region, it is worth waiting longer. GitHub detected correctly and reacted the expensive way.

The fourth has a story as well. In GitHub's case, the network was back in 43 seconds, and the service the next day. *The partition ends when the data has been reconciled*, not when the packets get through.

## A research plan that fits in a term
**Question.** In a real open-source system, what fraction of the business rules needs coordination, and what fraction of the code uses it?

**Method.** Choose three to five applications with a relational database. List the rules declared in the schema and those checked in the code. Classify each pair of rule and operation with the confluence table [@bailis2014, table 2], with two people classifying separately and a measure of agreement. Then record which isolation level each operation uses.

**Expected result.** Four groups. The two interesting ones are the operations that need coordination and lack it, which are defects, and those that have it and don't need it, which are wasted latency.

**Threats.** Open-source applications may not represent company systems. Rules that nobody wrote down don't show up. The classification assumes the merge you chose; with another one, the answer changes.

**Precedent.** Bailis's thesis made an analysis of this kind with Ruby on Rails applications [@bailis2015, section 6.4]. Repeating it in another ecosystem, including Brazilian projects, would already be a contribution.

# lembrar
## What is being debated today
**The border of what is possible has become sharper.** In 2025, Attiya, Enea and Román-Calvo published a result that includes CAP and goes beyond reads and writes: counters, sets, transactions, SQL. A specification admits an available implementation if and only if it doesn't need a *total tie-breaking order* between simultaneous operations to decide what a read sees [@attiya2025]. It is a text in an open archive, and I read the introduction and the examples, not the 63 pages of proof.

The authors' intuition matches the next lesson: by exchanging messages, copies can establish at most the *causal* order. Anything that requires choosing "who came first" between facts that didn't know about each other needs a conversation.

**Transactions have limits of their own.** Lu and colleagues proved that a read-only transaction can't have, all at once, strict serializability, no blocking, one response per server in a single trip and the ability to live alongside transactions that write in several places [@lu2016]. Didona and colleagues showed that fast reads are incompatible with transactions that write more than one object, even under the modest guarantee of causal consistency [@didona2019]. Both results hold *without* a partition. They belong to the family of the E in PACELC, for those who read data spread over many machines.

**Some want to change the assumption.** A 2026 text by Paul Borrill argues that the practical weight of CAP depends on a choice that is treated as a law: that silence on the network is ambiguous. If the link guaranteed an outcome in bounded time, most faults would be resolved below the application. The text itself says that the theorem isn't refuted and that complete cuts are still possible [@borrill2026, pp. 1-3]. It is the position of an author tied to a commercial proposal, in an open archive and without any peer review that I could find. Read it as a useful provocation about the assumptions, and wait for independent measurements.

## Open problems and how to attack them
::: aberto The theoretical limit of a partial partition
**Why it is open.** Alfatafta and colleagues state that the known limits for a complete partition don't apply to a partial one, and that the techniques in the systems they studied fall short [@alfatafta2020, sections 1 and 5].

**Question.** Given a graph of who can talk to whom, which guarantees are possible without forwarding messages through third parties, and how many extra trips does forwarding cost?

**Method.** Make the graph a formal part of the model, prove lower bounds by indistinguishability and compare them with a prototype under injected faults.

**Threat.** Laboratory graphs are static, and real ones change in the middle of a leader election.
:::

::: aberto How much of the trade is decided and how much is an accident
**Why it is open.** In the study of the 136 failures, the authors call for more research into design, testing and partition tolerance, because most of the failures could have been avoided in design reviews [@alquraan2018, sections 9 and 10].

**Question.** Do teams that record the choice per operation have fewer silent failures than teams that inherit the database's default?

**Method.** A study with several teams: read the decision records, inject complete and partial partitions in a test environment and count broken rules.

**Threat.** Teams that record decisions may be better at everything. You will need to control for experience and for the size of the system.
:::

::: aberto Measuring inconsistency in the unit of the business
**Why it is open.** Lee's formulation measures inconsistency in time and relates it to waiting [@lee2021]. A business doesn't lose milliseconds: it loses seats sold twice.

**Question.** What is the relation between the delay tolerated and the expected number of violations, for a given rule and a given rate of requests?

**Method.** A model of arrivals to predict violations as a function of the delay, checked against the records of a real system. The probabilistic prediction of stale reads is a good starting point [@bailis2012].

**Threat.** Demand reacts: during a sale, requests arrive together, at the very moment when a model of independent arrivals goes wrong.
:::

## What would make this lesson change its conclusion
The advice to choose per operation rests on three facts that you can check. If the copies come to sit 1 ms apart, the waiting column nearly disappears and consistency for everything becomes reasonable again. If the business accepts a limit on losses, refusal stops being the only safe way out. And if nearly all the rules in your system are confluent, the default can be to accept, with coordination as the exception.

What engineering doesn't change is the proof. Until the information arrives, nobody can respond as if it had. The work of architecture is to decide, before the cut, what each side is authorised to promise alone.
