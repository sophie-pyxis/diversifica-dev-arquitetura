# ideia

## Quorums and consensus are two tools, and one doesn't replace the other

The first pass showed that two majorities overlap. That fact has its own name and its own history, separate from the history of consensus. It pays to keep the two apart before joining them.

::: definicao Quorum system
Let $U$ be a set of $n$ servers. A **quorum system** over $U$ is a collection $\mathcal{Q}$ of subsets of $U$ in which any two overlap: $Q \cap Q' \ne \emptyset$ for all $Q, Q' \in \mathcal{Q}$. A **read-write system** is a pair $(\mathcal{R}, \mathcal{W})$ in which every $R \in \mathcal{R}$ overlaps every $W \in \mathcal{W}$. Nothing is required between two reads.
:::

The definition as a pair with reads and writes is the one used by Whittaker and others, who note that part of the literature also requires two writes to overlap [@whittaker2021, p. 2]. The difference isn't a matter of taste. Without overlap between writes, two concurrent writes may finish with no machine having seen both, and something else has to decide the order, such as a clock.

::: definicao Consensus
Each process proposes a value. A **consensus** protocol guarantees three properties. **Agreement**: no two different values are decided. **Validity**: only a value that someone proposed is decided. **Termination**: every correct process eventually decides.
:::

Lamport writes the first two as safety requirements and, about the third, states that he won't try to specify it precisely [@lamport2001, p. 1]. That reservation has a reason, which the section on the inner workings proves: in the model with no time bound, with a single possible crash, all three can't be guaranteed together.

The distinction that organises the whole lesson is this. A quorum is a **property of sets**. Consensus is a **problem**, and quorums are one part of most solutions. With quorums and nothing else you can build a shared register, that is, a variable that is read and written. Attiya, Bar-Noy and Dolev showed that this is possible on a network with no time bound, as long as a majority of the processors works and stays connected [@attiya1995]. Consensus, in the same model, is impossible [@fischer1985]. So between "write to a replicated variable" and "choose one of two candidates" there is a step, and no choice of R and W climbs it.

The practical consequence appears in any operation of the form "write if still empty". It chooses a winner. It is consensus. A team that tries to do it with a quorum read followed by a quorum write ends up with two machines that both read "empty" and both write.

## The idea was born in databases, with votes, not in protocols with a leader

Two works came out in 1979. Thomas proposed a majority consensus algorithm to synchronise updates to databases with several copies, with distributed control and tolerance of communication and site outages [@thomas1979]. Gifford proposed giving **votes** to each copy and requiring the read quorum plus the write quorum to exceed the total number of votes [@gifford1979].

Gifford compares the two in his own paper, and the comparison anticipates today's discussions. He doesn't insist that a majority of the copies be updated. He also guarantees serial consistency for queries that only read, which, he says, Thomas's algorithm doesn't. And he uses weights, which Thomas doesn't [@gifford1979, p. 151]. A copy with zero votes is allowed too: it serves as a local cache and takes no part in the decision.

The weights look like a detail, and they aren't. Garcia-Molina and Barbara compared two ways of defining who may act: handing out votes and requiring a majority of them, or listing in advance the authorised groups, all of which overlap. They showed that the two **aren't equivalent in general** [@garciamolina1985]. There are valid lists of groups that no assignment of votes reproduces. The challenge section has one, with a proof, in a system of 7 servers.

The line of protocols with a leader came later. Howard's thesis relates that consensus emerged in the literature in the early 1980s, as a generalisation of the problem of committing transactions in distributed databases, and became well known through a proof of impossibility [@howard2019, p. 14]. Lamport's Paxos appeared in a journal in 1998 [@lamport1998]. Raft, from 2014, was designed with ease of understanding as a design criterion [@ongaro2014].

## The term number is a second idea, and it is what turns a quorum into a decision

The quorum guarantees that someone in common **was there**. It doesn't say what that someone should do. The server in common needs a rule, and the rule needs an order between attempts. The growing number supplies that order. It goes by different names: *ballot* or proposal number in Paxos, *term* in Raft, *epoch* in Howard's text.

There are two commitments, and both belong to the server, not the leader:

1. **Don't go back on the number.** After replying to number $n$, the server refuses requests with a lower number. That is line 6 of the lesson's program.
2. **Tell what you have already accepted.** When it replies to a new number, the server reports the highest-numbered proposal it has accepted. The lesson's program lacks this step, and the next section shows what is lost without it.

The first commitment contradicts the old leader. The second stops the new leader from erasing what the old one managed to write. A system with the first and without the second never has two leaders writing in the same term and still loses confirmed data.

## Authors disagree about which part is essential

::: debate What is the core of consensus?
**Ongaro and Ousterhout** put the leader at the centre. In Raft, entries only flow from the leader to the followers, and only a server that already has everything confirmed can become leader [@ongaro2014, p. 8]. Theirs is an engineering argument: fewer situations to understand and test.

**Lamport** derives the algorithm from the required properties, without a leader. The leader comes in later, as an optimisation and to guarantee progress [@lamport2001].

**Howard** attacks the premise the two share. The proof of Paxos doesn't use the full strength of "any two quorums overlap", so the requirement can be weakened: only quorums of different phases need to overlap [@howard2017, p. 5] and, in a more general version, only those of certain rounds and phases [@howard2019, p. 83].

The three positions are compatible as mathematics. They disagree about what to teach first and what to optimise. For someone who runs a finished product, Ongaro's helps in reading what the system does. For someone who chooses where to put the copies, Howard's changes the sums.
:::

## Neighbours that quorums are confused with

| Name | What it guarantees | What it doesn't guarantee |
|---|---|---|
| Read and write quorum | The read finds someone who saw the last finished write | Order between concurrent writes; the choice of a winner |
| Consensus | A single value decided, for ever | A reply within a fixed time when the network has no bound |
| Two-phase commit | All participants commit or all give up | Progress when the coordinator vanishes |
| Asynchronous replication | Copies end up equal if writes stop | Any bound on the delay |
| Leader election | A term has at most one leader | That the old leader knows it has lost |

The last row causes the most incidents. "At most one leader per term" doesn't mean "at most one machine that believes it is the leader now". In the lesson's program, the leader of term 1 remains convinced after term 2 has started. What the protocol guarantees is that it can't **confirm** anything.

# imagine

The analogy of the board of flats gets the essentials right: the person in common and the number of the minutes. It misleads in three places.

First, board members notice a contradiction. Servers notice nothing. A person who signed decision A would find decision B odd because of its content. The server only compares numbers, and accepts B without protest if the number is higher. The one who avoids the contradiction is the new leader, who asks first what has already been accepted.

Second, the board knows who is in the room. On a network, silence doesn't tell absence from slowness. The whole difficulty of consensus lives in that difference, and the scene of a meeting hides it.

Third, board members remember what they signed. A server that loses its disk forgets its own signature and may sign the opposite. The Google team that built a database on Paxos describes this case: a replica with a corrupted disk may renege on promises it has made, and that violates an assumption of the algorithm [@chandra2007, p. 6].

# preveja

## The commonest mistake is counting who replied, not who exists

People who get the lesson's prediction wrong usually answer "5 accept", because the old leader can now reach everyone. The intuition behind it is that power comes from reach. In the protocol it comes from the number, and reach only decides whether there are enough votes.

The twin mistake is working out the majority over the machines that are up. With 2 of 5 reachable, "2 out of 2" looks unanimous. If each side of the partition recalculated the majority over those present, both sides would have one. The group can only change size through a decision recorded by the group itself, a subject that the section on failures takes up again.

## Trained people stumble too

The study that comes with Raft gives a measure, to be read with care. It had 43 students from two universities in the United States. Each watched a recorded lecture on Raft and one on Paxos and took a quiz on each, worth 60 points. The mean was 25.7 for Raft and 20.8 for Paxos [@ongaro2014, p. 14]. The figure most often quoted is the difference of 4.9 points. The one less often quoted is the level: in both cases the mean was below half of the quiz, straight after the lecture.

This reading belongs to the lesson, not to the study: if computing students, with a fresh explanation, get less than half right, it is wise to distrust your own intuition about corner cases and check by machine. That is what the experiment in the next section does.

## Three predictions to test on yourself

Answer before you read the next section.

1. With 4 servers, can a write be confirmed with only 2 votes and remain safe?
2. Is a log entry that is on a majority of the servers confirmed?
3. Is it safe to change the group from 4 to 5 servers and, at the same time, from 4 to 3, one server at a time?

The answers are "yes, on one condition", "not always" and "no". All three go against the rule of thumb "a majority solves it".

# rodar

## The lesson's program has half of the protocol, and you can see what is missing

The program in the first pass refuses the old leader. The second commitment is missing: telling what has already been accepted. Imagine that the leader of term 1 wrote "pay" to 0, 1 and 2, confirmed it to the customer and crashed. The leader of term 2 reaches 2, 3 and 4. Server 2 accepts term 2, because the number is higher. If the new leader asks nothing, it writes "cancel" with 3 votes. Both writes had a majority. No rule of the program was broken, and the customer with the "pay" was misled.

The full protocol, for a single decision, has two phases [@lamport2001, p. 5]:

1. **Prepare.** The proposer chooses a number $n$ and asks a quorum. Each server promises not to accept a number lower than $n$ and returns the highest-numbered proposal it has accepted, if any.
2. **Accept.** If any reply brought a proposal, the proposer must repeat the value of the one with the highest number. Only if none did does it use its own value. Each server accepts unless it has promised a higher number.

Notice the reversal. Whoever arrives later doesn't impose a value: it adopts the one from the past. The higher number gives the right to carry on, not to rewrite.

## A small checker tests every possible order

Testing one case proves little, because the defect lives in a rare order of messages. The program below explores **every** order, for two competing rounds that want different values, A and B. The quorum size of each phase is a parameter.

```python rodar
from itertools import combinations


def explore(n, q1, q2):
    # server: (highest number promised, number accepted, value accepted)
    # promises[r][s]: what s replied to round r; proposal[r]: value chosen
    start = (((0, 0, ""),) * n, ((None,) * n,) * 2, ("", ""), frozenset())
    seen, queue = {start}, [start]
    while queue:
        serv, prom, prop, accepts = queue.pop()
        decided = {prop[r] for r in (0, 1) if sum(k == r for _, k in accepts) >= q2}
        if len(decided) == 2:
            return "two decisions"
        following = []
        for r in (0, 1):
            number = r + 1
            for s in range(n):
                highest, accepted, value = serv[s]
                if highest < number:  # promises
                    new = serv[:s] + ((number, accepted, value),) + serv[s + 1 :]
                    row = prom[r][:s] + ((accepted, value),) + prom[r][s + 1 :]
                    following.append((new, prom[:r] + (row,) + prom[r + 1 :], prop, accepts))
                if prop[r] and highest <= number and (s, r) not in accepts:  # accepts
                    new = serv[:s] + ((number, number, prop[r]),) + serv[s + 1 :]
                    following.append((new, prom, prop, accepts | {(s, r)}))
            replies = [p for p in prom[r] if p is not None]
            if not prop[r]:  # chooses the value to propose
                for group in combinations(replies, q1):
                    value = max(group)[1] or "AB"[r]
                    following.append((serv, prom, prop[:r] + (value,) + prop[r + 1 :], accepts))
        for state in following:
            if state not in seen:
                seen.add(state)
                queue.append(state)
    return f"at most one decision ({len(seen)} states)"


for n, q1, q2 in ((3, 2, 2), (3, 3, 1), (3, 1, 3), (3, 1, 2), (4, 3, 2), (4, 2, 2)):
    print(f"n={n} prepare={q1} accept={q2} sum={q1 + q2}:", explore(n, q1, q2))
```

Read the sum column. When prepare + accept exceeds $n$, no order produces two decisions. When it doesn't, the program finds one that does. The line `n=4 prepare=3 accept=2` answers the first prediction: with 4 servers, 2 votes confirm a write safely, **if** the change of leader consults 3.

::: limite What this exploration proves and what it doesn't
It proves the result for 3 and 4 servers and two rounds, in the model as written, in which messages are delayed or lost and servers don't forget. It proves nothing about 5 servers, three rounds, a corrupted disk or the code of a product. The generalisation comes from the proof in the section on the inner workings. The two complement each other: the machine catches errors of reasoning, and the proof covers the sizes the machine can't reach.
:::

Howard, Malkhi and Spiegelman published this weakening and checked it in TLA+, with a bounded exploration [@howard2017, p. 2]. They give the example of 10 servers: confirm with 3 and require 8 for the change of leader.

```svg alt="Two groups of four servers. In the first, the prepare phase covers three and the accept phase covers two, with one in common. In the second, each phase covers two, with no server in common" legenda="Four servers in each row. Blue line: who replied to the new leader's prepare. Yellow line: who accepted the old leader's write. At the top one server is in both; at the bottom none is, and the new leader never finds out."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="28" font-size="16" fill="#e6edf3" font-weight="700">prepare 3 + accept 2 &gt; 4</text><circle cx="60" cy="80" r="20" fill="#222c38"/><circle cx="150" cy="80" r="20" fill="#222c38"/><circle cx="240" cy="80" r="20" fill="#f472b6"/><circle cx="330" cy="80" r="20" fill="#222c38"/><rect x="28" y="44" width="244" height="72" rx="34" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="208" y="50" width="156" height="60" rx="30" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="240" y="86" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">saw</text><text x="16" y="138" font-size="15" fill="#34d399">the new leader finds the write</text><text x="16" y="172" font-size="16" fill="#e6edf3" font-weight="700">prepare 2 + accept 2 = 4</text><circle cx="60" cy="214" r="20" fill="#222c38"/><circle cx="150" cy="214" r="20" fill="#222c38"/><circle cx="240" cy="214" r="20" fill="#222c38"/><circle cx="330" cy="214" r="20" fill="#222c38"/><rect x="28" y="184" width="154" height="60" rx="30" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="208" y="184" width="156" height="60" rx="30" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="16" y="262" font-size="15" fill="#fb8b8b">nobody tells, and two decisions come out</text></svg>
```

## Without a stable leader, two proposals can trip each other up for ever

The checker showed that nothing wrong happens. It didn't show that anything happens. Two stubborn machines can alternate their prepares, and each one invalidates the other before it reaches the second phase.

```python rodar
def duel(steps, b_waits):
    promised, number, prepared = 0, {"A": 1, "B": 2}, {"A": False, "B": False}
    pause = {"A": 0, "B": 0}
    for step in range(steps):
        who = "AB"[step % 2]
        if pause[who] > 0:
            pause[who] -= 1
        elif prepared[who] and number[who] == promised:
            return f"{who} decided at step {step + 1}, with number {number[who]}"
        else:
            if prepared[who]:
                number[who] = promised + 1
                if who == "B" and b_waits:
                    pause[who], prepared[who] = b_waits, False
                    continue
            promised = max(promised, number[who])
            prepared[who] = True
    return f"no decision in {steps} steps, number already at {promised}"


print("no backing off:", duel(1000, b_waits=0))
print("B backs off:   ", duel(1000, b_waits=2))
```

A thousand steps, no message lost, no machine down and no decision. The number only grows. When one of the two backs off, the other finishes. Choosing a leader and drawing a random wait are ways of making someone back off. The program models the quorums as a single promised number, because here both sides reach every server.

The section on the inner workings shows that this behaviour isn't a defect of this protocol. Every deterministic protocol has a run like it, if the network offers no time bound.

## How much a majority improves availability, with sums

Suppose each server is down with probability $p$, independently. The group stops when fewer than $m = \lfloor n/2 \rfloor + 1$ remain:

$$ F(n,p) = \sum_{k=n-m+1}^{n} \binom{n}{k} p^k (1-p)^{n-k} $$

```python rodar
from math import comb


def stopped(n, p):
    majority = n // 2 + 1
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n - majority + 1, n + 1))


print("p     " + "".join(f"n={n:<9}" for n in (1, 3, 4, 5, 7)))
for p in (0.01, 0.1, 0.5, 0.6):
    print(f"{p:<6}" + "".join(f"{stopped(n, p):<11.2e}" for n in (1, 3, 4, 5, 7)))
```

Three readings. With $p = 0.01$, going from 1 to 3 servers cuts the stoppage by about 34 times, and from 3 to 5 by another 30. The group of 4 is **worse** than the group of 3 in every row: it survives the same single failure and has one more machine to fail. And with $p$ above 0.5, replication makes things worse. A majority amplifies the tendency already there, good or bad. Peleg and Wool treated the availability of quorum systems as a subject in its own right [@peleg1995].

The etcd documentation gives the same advice about 4, without the sums: one more member in an odd-sized group raises the quorum and doesn't raise the failures tolerated [@etcdfaq].

## Independence is the most fragile assumption

The formula above assumes independent failures. Servers in the same zone share power and network. Change the assumption: each zone fails with probability $z$ and takes everything in it down.

```python rodar
from itertools import product
from math import comb


def stopped(zones, p, z):
    n, total = sum(zones), 0.0
    majority = n // 2 + 1
    for down in product((0, 1), repeat=len(zones)):
        chance = 1.0
        for d in down:
            chance *= z if d else 1 - z
        alive = sum(size for size, d in zip(zones, down) if not d)
        works = sum(
            comb(alive, k) * (1 - p) ** k * p ** (alive - k) for k in range(majority, alive + 1)
        )
        total += chance * (1 - works)
    return total


for zones in ((5,), (3, 2), (1, 1, 1), (2, 2, 1)):
    print(zones, f"{stopped(zones, p=0.01, z=0.001):.1e}")
```

The values of $p$ and $z$ were made up for the lesson. What matters is the order. Five servers in a single zone, or in two, are stuck close to $z$: no number of machines makes up for the zone. Three servers in three zones are already better than five in two. The 2, 2 and 1 arrangement in the architecture decision is the best of the four. With two zones, one of them holds the majority, and losing it stops everything. That is why the third zone is worth more than the fourth and fifth machines.

## Waiting for the majority is an order statistic

The leader counts its own vote and waits for another $f = \lfloor n/2 \rfloor$ replies out of $n-1$. It doesn't wait for the slowest: it waits for the $f$-th fastest. If reply times were independent and exponential with mean 1, the average wait would be

$$ \mathbb{E}\left[X_{(f)}\right] = \sum_{i=n-f}^{n-1} \frac{1}{i} $$

The reason: with $i$ replies pending, the next one arrives on average $1/i$ later. For $n = 3$ the sum is 0.5; for $n = 5$, 0.583; for $n = 7$, 0.617; and it tends to $\ln 2 \approx 0.693$, the median of the exponential. The very last reply, by comparison, grows without limit as $n$ grows.

These sums explain two facts that seem to clash. Consensus copes well with **one** slow machine, because the majority doesn't wait for it: Ongaro and Ousterhout say that a slow follower doesn't affect performance [@ongaro2014, p. 8]. And consensus suffers when the **median** is slow, as in a group spread across continents, because then the reply that completes the majority crosses the ocean. Waiting for every reply, as in parallel calls, is the subject of the lesson on the tail.

Throughput has another limit. In the classic calculation, if each machine processes $\alpha$ commands per second, a majority system can't exceed $2\alpha$, whatever the number of machines [@whittaker2021, p. 1]. The proof is further on.

## The same sums decide where the leader should live

Go back to the architecture decision: 5 servers in 3 zones, 2 in A, 2 in B and 1 in C. Two things remain to be decided: which zone suits the leader best, and whether a smaller accept quorum is worth using, given that a change of leader is rare. The program answers both with round-trip times **made up for the lesson**.

```python rodar
round_trip = {("A", "A"): 0.5, ("B", "B"): 0.5, ("A", "B"): 1.2, ("A", "C"): 2.8, ("B", "C"): 2.5}
servers = ["A", "A", "B", "B", "C"]


def wait(leader_zone, accept):
    others = servers.copy()
    others.remove(leader_zone)
    times = sorted(round_trip[tuple(sorted((leader_zone, z)))] for z in others)
    return times[accept - 2]  # the leader already counts as one vote


def elects_without(zone, prepare):
    return sum(z != zone for z in servers) >= prepare


for prepare, accept in ((3, 3), (4, 2)):
    print(f"prepare {prepare}, accept {accept}")
    print("  wait by leader zone:         ", {z: wait(z, accept) for z in "ABC"})
    print("  elects a leader without zone:", {z: elects_without(z, prepare) for z in "ABC"})
```

With majorities, a leader in A or B waits 1.2 ms and in C, 2.5 ms: the zone on its own is the worst place. With an accept quorum of 2, the wait in A or B drops to 0.5 ms, because the neighbour in the same zone completes the count. It looks like pure gain until the second line. Without zone A, 3 servers are left, and the change of leader requires 4. The group stops in exactly the case that motivated the design. And there is something worse: if zone A is lost for good, a write confirmed only on two disks in A is lost with it.

The pair (4, 2) is still safe in the sense of the theorem. It violates Banco Alameda's constraint, which is to lose a zone and carry on. Safety of the protocol and fitness for the business are two checks, and the quorum calculation only does the first. An extra requirement, such as "the accept quorum must cover two zones", restores the protection of the data and brings back the wait of 1.2 ms.

## Election: chance breaks the tie, and chance has a price

In Raft, a follower with no news from the leader waits for a random time and then stands for election. The randomness is there so that one candidate gets ahead. If two start almost together, the votes may split and the round is lost.

How much randomness is needed? Suppose $s$ followers with a uniform wait in a window of width $W$, and a vote request that takes $L$ to reach the others. There is a risk of a contest when the second wait ends less than $L$ after the first. The chance is

$$ \Pr[\text{contest possible}] = 1 - \left(1 - \frac{L}{W}\right)^{s} $$

::: demonstracao
Call $g = L/W$ and take the waits as $s$ uniform points in $[0,1]$. We want $\Pr[X_{(2)} - X_{(1)} > g]$. Fix which point is the smallest ($s$ choices) and its value $x$. The other $s-1$ must fall above $x+g$, with probability $(1-x-g)^{s-1}$. Integrating, $s\int_0^{1-g}(1-x-g)^{s-1}\,dx = (1-g)^s$. The complement is the formula.
:::

For 4 followers, $L = 15$ ms and $W = 150$ ms, the chance is 34%. Doubling the window to 300 ms lowers it to 19%. The formula is the lesson's and gives an **upper bound**: a possible contest isn't a tie, because one of the candidates may still gather the majority.

The published measurement follows the same shape. With 5 servers and no randomness, the election took more than 10 seconds because of repeated ties. With 5 ms of randomness, the median time without a leader was 287 ms. With 50 ms, the worst of 1,000 trials was 513 ms [@ongaro2014, p. 15]. Cutting the wait too far has the opposite effect: the leader can't announce that it is alive before someone stands for election.

## Quorums smaller than a majority: how much is lost

Some databases allow R + W less than or equal to N, to reply faster. With a write applied to exactly $W$ random replicas and a read from $R$ random ones, the chance of the read missing the write is that of choosing $R$ only among the $N - W$ that didn't receive it. Bailis and others start from this calculation and extend it to the last $k$ versions, assuming independent writes [@bailis2012, p. 779]:

$$ p_k = \left[ \binom{N-W}{R} \Big/ \binom{N}{R} \right]^{k} $$

```python rodar
from math import comb

print("chance of reading one of the k newest versions")
for N, R, W in ((3, 1, 1), (3, 1, 2), (3, 2, 2)):
    miss = comb(N - W, R) / comb(N, R)
    print(f"N={N} R={R} W={W}:", {k: round(1 - miss**k, 3) for k in (1, 2, 3, 5, 10)})
```

With $N=3$ and $R=W=1$, the chance of seeing the newest is one third. The model is pessimistic, because in practice the write keeps reaching the other replicas after it is confirmed. That is why the authors also measure in time. In one of the production environments studied, 99.9% of reads were consistent after a wait of 45.5 ms with spinning disks and 1.85 ms with SSDs [@bailis2012, p. 777]. The delay depended on the mean and also on the variance of the write: an irregular write leaves the replicas out of step for longer. Predicting a stale read belongs to the lesson on replicas; here the point is that a "partial quorum" is a bet with odds you can calculate, not a weak version of consensus.

# linhas

## Why the count uses the size of the group

Line 9 of the program compares with `len(seen) // 2`. The theorem behind it has two halves: the majority works, and nothing smaller works if all servers are treated alike.

::: teorema Minimum size
Take a group of $n$ servers in which any set of $q$ servers counts as a quorum. Any two quorums overlap if, and only if, $q > n/2$. With different sizes per phase, $q_1$ and $q_2$, quorums of different phases overlap if, and only if, $q_1 + q_2 > n$.
:::

::: demonstracao
Prove the second statement; the first is the case $q_1 = q_2$. If $q_1 + q_2 > n$ and the sets were disjoint, their union would have $q_1 + q_2 > n$ servers, which is impossible. Conversely, if $q_1 + q_2 \le n$, take $q_1$ servers and then $q_2$ from the $n - q_1 \ge q_2$ left. The two sets are valid quorums and disjoint.
:::

::: teorema How many failures can be survived
No replicated register that uses messages with no time bound survives $f$ crashes with $n \le 2f$ servers while still replying and always reading the last finished write.
:::

::: demonstracao
Split the servers into two sides, $E$ and $D$, each with at most $f$. In the first run, the whole of $D$ crashes at the start. That is at most $f$ crashes, so a write of "x" must finish with $E$ alone. In the second run, the whole of $E$ crashes before the write, and a read must finish with $D$ alone, returning the initial value. In the third, nobody crashes, but messages between the sides, and between each client and the opposite side, are delayed. The write finishes talking to $E$, because to it everything looks like the first run. Then the read finishes talking to $D$, because to it everything looks like the second, and returns the old value. A finished write wasn't seen.
:::

This is the reason why "2 servers with automatic takeover" was turned down in the architecture decision. With $n = 2$ and $f = 1$, the sums don't work for any program, however well written. The argument of splitting the servers into sides that can't see each other is the same one that supports the theorem in the lesson on CAP.

## The safety proof, with different quorums per phase

The two-phase protocol keeps one statement true in every round. The proof below was written for the lesson. The result with majorities is Lamport's [@lamport2001, p. 3] and, with different quorums per phase, Howard, Malkhi and Spiegelman's [@howard2017, p. 9].

::: teorema A single decision
Suppose that every prepare quorum overlaps every accept quorum, that proposal numbers never repeat and that servers don't forget what they stored. If $v$ was decided with number $m$, every proposal with a number $n > m$ has value $v$.
:::

::: demonstracao
By induction on $n$. Suppose that every proposal numbered between $m$ and $n - 1$ has value $v$. Let $P$ be the quorum that replied to the prepare of $n$ and $A$ the quorum that accepted $(m, v)$. There is an $s \in P \cap A$.

Server $s$ accepted $m$ **before** promising $n$. Had it promised first, it would have refused $m$, which is lower, and wouldn't be in $A$.

So, when replying to $n$, $s$ reported an accepted proposal with a number at least $m$ and lower than $n$. Let $k$ be the highest number reported by any server in $P$. Then $m \le k < n$. By the induction hypothesis, or because it is $m$ itself, proposal $k$ has value $v$. The rule forces proposal $n$ to repeat the value of $k$. Therefore it has value $v$.
:::

Check where each hypothesis came in. The overlap gave $s$. The promise gave the order of the two events at $s$. The memory on disk gave $s$'s information. The unique number gave meaning to "proposal $k$". Two prepare majorities didn't need to overlap anywhere: that is the slack that the original Paxos leaves unused.

Line 7 of the program, `seen[server] = term`, is the promise. If it stays only in memory and the server restarts, the step "had it promised first, it would have refused" no longer holds. That is why the lesson's first comment says that the term is on disk.

## From one decision to a payment log

The protocol decides one value. A bank needs a sequence. The solution is to number positions and decide one at a time: position 1, position 2, and so on. Every copy applies the same operations in the same order and reaches the same state. The first phase can be done once for all future positions, and the leader then spends one round trip per write [@howard2017, p. 4]. That is what the "term" refers to: the period in which one prepare remains valid.

One precaution escapes many designs. If the leader confirms the payment and crashes before replying, the customer tries again, and the payment is decided **twice**, in two positions. Consensus worked both times. Ongaro and Ousterhout solve it with a serial number per command: the state machine remembers the last one from each client and returns the stored reply [@ongaro2014, p. 13]. Consensus guarantees a single order, not a single effect per intention. The intention needs an identity of its own.

## Raft swaps the question for a choice of who may be leader

Paxos lets any server lead and makes it ask what it missed. Raft requires the opposite: the candidate reports the term and index of the last entry in its log, and the server refuses its vote if its own log is more up to date. More up to date means a higher last term or, with equal terms, a longer log [@ongaro2014, p. 8]. So whoever wins already has everything confirmed, and entries flow in one direction only.

Howard and Mortier rewrote a Paxos with Raft's vocabulary to compare the two. They concluded that the difference lies only in the election: Raft restricts who can win, and Paxos allows anyone, provided it brings its log up to date afterwards [@howard2020, p. 1].

The restriction creates a trap, which answers the second prediction. The program recreates the situation described in figure 8 of the paper.

```python rodar
# each log is the list of the terms of its entries
logs = {"S1": [1, 2], "S2": [1, 2], "S3": [1, 2], "S4": [1], "S5": [1, 3]}


def elected(candidate, logs):
    own = logs[candidate]
    votes = [s for s, r in logs.items() if (own[-1], len(own)) >= (r[-1], len(r))]
    return votes, len(votes) > len(logs) // 2


copies = sum(len(r) > 1 and r[1] == 2 for r in logs.values())
print("the term 2 entry is on", copies, "of 5 servers")
print("S5 stands for election:", *elected("S5", logs))

for s in ("S1", "S2", "S3"):
    logs[s] = logs[s] + [4]
print("S1 confirms an entry of term 4 and crashes")
print("S5 stands for election:", *elected("S5", logs))
```

The term 2 entry is on 3 of 5 servers and, even so, S5 can win and erase it. The cause: the copying to the majority was done by a **later** leader (the S1 of term 4) without changing the entry's term, and the voting criterion looks at the term. Raft's rule is to count replicas only for entries of the current term. Earlier ones become confirmed along with them, as a consequence [@ongaro2014, p. 9].

```svg alt="Five rows, one per server. The term 2 entry appears on S1, S2 and S3; S5 has a term 3 entry in the same position. On the right, a term 4 entry on S1, S2 and S3" legenda="Each row is a server's log and the number is the term of the entry. With only the first two columns, S5 still wins the election. With the dashed column, of term 4, it loses."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="16" fill="#e6edf3" font-weight="700"><text x="16" y="60">S1</text><text x="16" y="104">S2</text><text x="16" y="148">S3</text><text x="16" y="192">S4</text><text x="16" y="236">S5</text></g><g fill="#222c38"><rect x="56" y="38" width="60" height="34" rx="5"/><rect x="56" y="82" width="60" height="34" rx="5"/><rect x="56" y="126" width="60" height="34" rx="5"/><rect x="56" y="170" width="60" height="34" rx="5"/><rect x="56" y="214" width="60" height="34" rx="5"/></g><g fill="#6aaeff"><rect x="124" y="38" width="60" height="34" rx="5"/><rect x="124" y="82" width="60" height="34" rx="5"/><rect x="124" y="126" width="60" height="34" rx="5"/></g><rect x="124" y="214" width="60" height="34" rx="5" fill="#fb8b8b"/><g fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 4"><rect x="192" y="38" width="60" height="34" rx="5"/><rect x="192" y="82" width="60" height="34" rx="5"/><rect x="192" y="126" width="60" height="34" rx="5"/></g><g font-size="17" text-anchor="middle" font-weight="700"><g fill="#a9b7c6"><text x="86" y="61">1</text><text x="86" y="105">1</text><text x="86" y="149">1</text><text x="86" y="193">1</text><text x="86" y="237">1</text></g><g fill="#14181d"><text x="154" y="61">2</text><text x="154" y="105">2</text><text x="154" y="149">2</text><text x="154" y="237">3</text></g><g fill="#34d399"><text x="222" y="61">4</text><text x="222" y="105">4</text><text x="222" y="149">4</text></g></g><text x="268" y="80" font-size="15" fill="#34d399">without the 4,</text><text x="268" y="100" font-size="15" fill="#34d399">S5 still wins</text><text x="268" y="226" font-size="15" fill="#fb8b8b">3 &gt; 2, so it</text><text x="268" y="246" font-size="15" fill="#fb8b8b">gets the vote</text></svg>
```

Paxos doesn't have this trap, because the new leader rewrites old entries with its own number. That is the trade-off Ongaro and Ousterhout discuss in the same passage: keeping the original term makes the log simpler to reason about and costs an extra commitment rule.

## The slack goes beyond the phases

The proof used the overlap only once: between the quorum that prepared $n$ and the one that accepted a **lower** number. Nothing was said about higher numbers. Howard explores this in her thesis: the prepare of round $e$ only needs to overlap the accept quorums of rounds before $e$, and each round may have its own quorums [@howard2019, p. 142].

The first consequence is curious. The lowest possible round has no round before it. So it needs no prepare at all, and whoever was given it can propose directly and decide in one round trip [@howard2019, p. 83]. The second is about design: the requirements grow with the round number, so the common path can be made cheap and the rare path expensive. The thesis presents a variant in which the first rounds ask everyone to reply in a single round trip, and the later ones fall back to the majority scheme in two [@howard2019, p. 143].

The author herself avoids promising too much: she says the generalised algorithm isn't a solution to everything, and that the trade-off between performance in the common case and in the failure case becomes a decision for each application [@howard2019, p. 143-145]. For an architect, that sentence is the useful part. The size of the quorum stops being a given of the product and becomes a parameter with an owner.

## Without a leader: order only matters between commands that interfere

The leader has three known costs: it concentrates work, it is far from some of the clients and it leaves a gap when it crashes. Moraru, Andersen and Kaminsky attack all three with Egalitarian Paxos. Any replica can lead a command. If two commands touch different objects, the order between them doesn't change the result, and the protocol spends no messages on agreeing it [@moraru2013, p. 1].

The price shows up in the size of the quorum. To confirm in one round trip, the replica leading the command needs $F + \lfloor (F+1)/2 \rfloor$ replicas, itself included, in a group of $2F+1$ [@moraru2013, p. 3]. If the replies differ about which commands interfere, there is a second round trip, with $F+1$.

| Failures tolerated $F$ | Group | Majority | Fast round trip |
|---|---|---|---|
| 1 | 3 | 2 | 2 |
| 2 | 5 | 3 | 3 |
| 3 | 7 | 4 | 5 |

Up to 5 replicas, the fast round trip costs the same as the majority. From 7 on, it costs more. And the whole advantage depends on commands interfering little. A payment log in which almost everything touches the same settlement account loses the benefit; one in which each payment touches different accounts keeps it. The protocol also charges a price in complexity, and the section on failures tells what that hid.

## The atomic register: why the read has to write

The fix in the first pass writes the newest version before replying. Now for the proof that this produces a **linearizable** variable, that is, one in which each operation seems to happen at one instant between the request and the reply [@herlihy1990].

::: teorema Read with write-back
With a single writer, growing versions, writes to a majority and reads that consult a majority, take the highest version and write it back to a majority before replying, the register is linearizable.
:::

::: demonstracao
Order the operations by the version they write or return. Within the same version, the write comes first and the reads after it, in order of start. It remains to show that this order respects real time: if operation $a$ finished before $b$ started, $a$ doesn't come after $b$.

*Write before read.* The write of version $v$ finished, so a majority has version at least $v$, and versions don't go down. The read consults another majority, overlaps the first and returns at least $v$.

*Read before read.* The first returned $v$ after writing it back to a majority. The second overlaps that majority and returns at least $v$. If they are equal, the order of start settles it.

*Read before write.* The read only returns a version whose write had already started. The later write has a higher version.

*Write before write.* There is a single writer and it uses growing versions.
:::

Remove the write-back and only the second case falls. It is exactly the case of Ana and Bento. With several writers, each first consults a majority to find the highest version and uses the next one, with its own name as a tie-breaker.

Notice what this proof **didn't** use: election, leader, timeout. The register replies whenever a majority is alive, even on a network with no time bound. Changing the verb from "write" to "write if empty" ruins everything, and the next section explains why.

## Consensus can't have guaranteed termination, and the proof fits on one page

Fischer, Lynch and Paterson showed that, with no time bound on messages and processes, no deterministic consensus protocol always terminates, not even with a single possible crash and a network that delivers everything exactly once [@fischer1985, p. 375]. Here is the idea of the proof, in the lesson's words.

Call the state of all processes plus the messages in transit a **configuration**. A configuration is **undecided** if, from it, it is still possible to end up deciding 0 and also possible to end up deciding 1. It is **committed** to 0 or to 1 if only one of the two remains.

::: lema There is an undecided beginning
Every protocol that survives one crash has at least one undecided initial configuration.
:::

::: demonstracao
Suppose not. List the initial configurations by changing the value of one process at a time, from "all 0" to "all 1". By validity, the first is committed to 0 and the last to 1. At some point there are two neighbours, one committed to 0 and the other to 1, that differ only in the value of a process $p$. Take a run in which $p$ is down from the start. It must decide, and it is identical in both. So both decide the same, a contradiction.
:::

::: lema Indecision can be prolonged
From an undecided configuration, given any pending event $e$ (the delivery of a message to a process $p$), there is a sequence that ends with $e$ and reaches another undecided configuration.
:::

::: demonstracao
Let $\mathcal{C}$ be the set of configurations reachable without using $e$. Suppose, for contradiction, that applying $e$ to any of them always gives a committed configuration. Both commitments appear, because the origin is undecided. Walking step by step inside $\mathcal{C}$, there are two neighbours $C_0$ and $C_1$, with $C_1$ obtained from $C_0$ by an event $e'$, such that $e$ takes $C_0$ to a commitment to 0 and $C_1$ to one to 1 (or the reverse, without changing the argument).

If $e'$ happens at another process, $e$ and $e'$ can swap order and the result is the same. Then from a configuration committed to 0 one reaches a configuration committed to 1, which is impossible.

If $e'$ happens at the same $p$, consider a run from $C_0$ in which $p$ takes no step. The protocol survives one crash, so the run decides, reaching a configuration $A$. The steps of this run don't involve $p$, so they can swap order with $e$ and with $e'$. From $A$, applying $e$ leads to a state committed to 0, and applying $e'$ and then $e$ leads to one committed to 1. So $A$ is undecided, yet it had already decided. A contradiction.
:::

::: teorema Impossibility
No deterministic consensus protocol, in a system with no time bound, guarantees termination if one process may crash.
:::

::: demonstracao
Start from the undecided configuration in the first lemma. Serve the processes in a queue, always choosing the oldest pending message of the next one. By the second lemma, each stage can end undecided. Every message is delivered, nobody crashes, and nothing is ever decided.
:::

The heart is in the second case of the second lemma. The others don't know whether $p$ crashed or is slow. If they wait for $p$, they may wait for ever. If they don't, $p$ may wake up with the information that changed the result. It is the same doubt as with the isolated leader.

The way out used by real protocols is to change the hypothesis. Dwork, Lynch and Stockmeyer defined the **partially synchronous** system: time bounds exist, but they aren't known, or they only hold from some unknown moment. In that model there is fault-tolerant consensus [@dwork1988]. The resulting design separates two promises. **Never being wrong** doesn't depend on time. **Replying** does. Raft states this as a requirement: safety must not depend on timing, and availability inevitably does [@ongaro2014, p. 10].

```svg alt="A horizontal line of time with an unstable stretch and a stable stretch. The safety band covers both; the reply band covers only the stable stretch" legenda="Time runs from left to right. The network settles at a moment nobody knows in advance. The green bar is what the protocol always guarantees; the blue one, what it guarantees only afterwards."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 60 L45 30 L70 72 L95 26 L120 66 L145 34 L170 60 L200 50 H380" fill="none" stroke="#facc15" stroke-width="3"/><text x="20" y="100" font-size="15" fill="#a9b7c6">unbounded delays</text><text x="220" y="100" font-size="15" fill="#a9b7c6">bounded delays</text><path d="M200 20V206" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="20" y="118" width="360" height="36" rx="6" fill="#34d399"/><text x="200" y="142" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">never two decisions</text><rect x="200" y="166" width="180" height="36" rx="6" fill="#6aaeff"/><text x="290" y="190" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">decides</text><text x="20" y="190" font-size="15" fill="#fb8b8b">may not reply</text></svg>
```

## How much work is left for the busiest machine

The **load** of a quorum system is the fraction of operations that go through the busiest machine, choosing the quorums in the best possible way. The **capacity** is its inverse [@naor1998].

::: teorema Lower bound on the load
If the smallest quorum has $c$ servers out of $n$, the load is at least $\max(1/c,\; c/n)$, which is never less than $1/\sqrt{n}$.
:::

::: demonstracao
Fix a way of drawing quorums and call $\ell(x)$ the chance of $x$ being used. Summing over all servers, $\sum_x \ell(x)$ is the average size of the quorum drawn, at least $c$. So some $\ell(x) \ge c/n$. Now sum only over a quorum $S$ of size $c$: $\sum_{x \in S} \ell(x)$ is the average size of the overlap with $S$, at least 1, because all of them overlap. So some $\ell(x) \ge 1/c$. If $c \ge \sqrt n$, the first bound gives $1/\sqrt n$; if $c \le \sqrt n$, the second does.
:::

For majorities, $c > n/2$, and the load exceeds one half. Hence the ceiling of $2\alpha$ quoted earlier. Naor and Wool built systems with load of the order of $1/\sqrt n$ and high availability, using paths in a grid [@naor1998].

Why does almost nobody use them? Whittaker and others answer with an experiment: the theory ignores differing machines, uneven load and latency, and systems that are optimal on paper often do worse in practice. In their case study, choosing the system with a tool gave twice the throughput, or a third of the latency, of ordinary majorities [@whittaker2021, p. 2]. It is a case study with a configuration chosen by the authors, not an average of production systems.

## When a server may lie

So far servers stop, but they don't lie. If up to $f$ of them may reply anything at all, one server in common isn't enough, because it may be one of the liars.

With data that verifies itself, for example signed data, at least one **correct** server is needed in the overlap, that is, $f + 1$ servers. With quorums of size $q$, the overlap has at least $2q - n$. And $q \le n - f$, because $f$ may not reply. Together: $2(n-f) - n \ge f + 1$, that is, $n \ge 3f + 1$. Without a signature, the correct ones in the overlap must outnumber the liars, the overlap rises to $2f + 1$ and the group to $n \ge 4f + 1$. Dantas's dissertation, at the Federal University of Santa Catarina in Brazil, derives both cases and compares algorithms of this family in a single evaluation environment [@dantas2006, p. 19-20].

| Failure tolerated | Overlap required | Servers for $f = 1$ |
|---|---|---|
| Stopping | 1 | 3 |
| Lying, with signed data | $f + 1$ | 4 |
| Lying, without a signature | $2f + 1$ | 5 |

For Banco Alameda's payment log, run by a single team, the stopping model is a choice, and it has to be stated. It assumes that disk, memory and program don't silently give wrong answers. The next section shows when that assumption breaks.

## Reading without writing costs a majority too

A leader that answers reads with what it has in memory may already have been replaced. Raft requires two precautions: confirming an empty entry at the start of the term, to know how far the confirmed part goes, and exchanging a round of messages with the majority before replying [@ongaro2014, p. 13]. Ongaro's thesis details the version that groups reads: the leader notes the confirmed index, confirms its leadership, waits until it has applied up to that index and replies [@ongaro2014tese, p. 73].

The alternative is a lease: while it is valid nobody else is elected, and the leader reads alone. The paper itself warns that being right then depends on timing. What happens when a lease expires at the wrong moment is the subject of the lesson on distributed locks.

# quebre

## The rule R + W > N fails in more ways than the write in progress

The lesson's broken program showed one way. There are four more, and each violates a different hypothesis of the proofs above.

**The sloppy quorum.** To keep accepting writes during failures, Dynamo uses the first $N$ **healthy** servers on the list, which may not be the $N$ responsible for the key. A stand-in keeps the data with a note saying whom it belongs to and hands it back later [@decandia2007, p. 8]. The write had $W$ confirmations, the read had $R$, the sum exceeded $N$, and the sets may not overlap, because they came from different groups. The theorem speaks of subsets of the **same** set.

**The clock as referee.** When two concurrent writes survive, someone chooses. The Dynamo paper mentions the "last write wins" rule as a policy available in the database itself, alongside merging by the application [@decandia2007, p. 4]. If "last" comes from a clock, the write from a machine running late loses, although a quorum confirmed it.

**The write that failed halfway.** A write that reached 1 of 3 replicas and returned an error wasn't undone. One read may see it, the next may not, and the write-back of a read may bring it back to life. To the client, "error" means "I don't know", as in the lesson on the reply that never came.

**The restored replica.** A server that comes back from an old backup confirmed version 9 and now knows only version 7. It breaks the sentence "versions don't go down", used in the proof of the register.

## A disk that forgets: the hypothesis most often violated

Alagappan and others examined what consensus systems do when a piece of the log is corrupted on disk. The commonest reaction looks safe and isn't: the server detects the error, cuts the log at that point and asks the leader for the rest. If it does so and then forms a majority with servers that are behind, a confirmed entry vanishes in silence. The authors found this violation in ZooKeeper and in LogCabin, the reference implementation of Raft [@alagappan2018].

The reasoning fits on one line: cutting the log is forgetting a vote. The authors separate two families of reaction. The one that ignores the protocol repairs the disk with what the server itself knows, and loses data. The one that uses the protocol tells what can be discarded, because it isn't confirmed, from what must come from the other copies. They also separate corruption from a write interrupted by a crash, which is normal, from a disk fault, which isn't. The operational lesson is shorter. A server that lost its disk isn't the same member coming back. It should join as a new member, with no right to vote until it catches up with the group.

## Changing the group is where even the author slipped

The proof uses quorums of the same group. Going from 3 to 5 servers creates two groups, and during the change each machine may believe in a different one. The Raft paper solves this with a transition phase that requires a majority in both groups [@ongaro2014, p. 10-11].

The thesis proposed something shorter: changing one server at a time. The argument seems watertight. If two groups differ by one server, a majority of one and a majority of the other always overlap.

::: demonstracao
Let $G$ have $n$ servers and $G' = G \cup \{x\}$ have $n+1$. A majority of $G$ has at least $\lfloor n/2 \rfloor + 1$ and one of $G'$ at least $\lfloor (n+1)/2 \rfloor + 1$. The sum is $n + 2$, because $\lfloor n/2 \rfloor + \lfloor (n+1)/2 \rfloor = n$. Both live inside $G'$, which has $n+1$. So they overlap.
:::

The proof is right, and the algorithm was wrong. In 2015, Ongaro published a counter-example found by Huanchen Zhang, in a class project with Brandon Amos at Carnegie Mellon. Two leaders, in different terms, each start **their own** change from the same group. Each change differs from the original by one server, but they differ from each other by two [@ongaro2015].

```python rodar
from itertools import combinations


def majorities(group):
    return [set(m) for m in combinations(sorted(group), len(group) // 2 + 1)]


def disjoint(g1, g2):
    return [(a, b) for a in majorities(g1) for b in majorities(g2) if not a & b]


base = {1, 2, 3, 4}
more, less = base | {5}, base - {1}
print("base and one more:   ", len(disjoint(base, more)), "pairs with no overlap")
print("base and one less:   ", len(disjoint(base, less)), "pairs with no overlap")
pairs = disjoint(more, less)
print("one against the other:", len(pairs), "pairs, for example", *map(sorted, pairs[0]))
```

This answers the third prediction. The proposed fix takes one line: the leader only starts a change after confirming an entry of its **own** term. That forces competing leaders to go through a common majority first. The transition phase in the paper doesn't have the problem [@ongaro2015].

The case teaches more than the error. The lemma was true. The flaw was in the unwritten sentence "and there is only one change in progress". The same kind of gap came back years later in another system: the team of the Confidential Consortium Framework, at Microsoft, found in its own protocol an election that counted votes over the **union** of the active groups, and not in each of them [@howard2024, p. 10].

## The protocol is right and the system goes down

**Cloudflare, November 2020.** A faulty switch cut the conversation between two of the three servers of an etcd cluster, while the third kept talking to both. According to the company's account, the server cut off from the leader stood for election repeatedly, the vote was tied, and the group couldn't write until the switch recovered, about six minutes later. The greater damage came in a chain: a database manager that depended on etcd promoted a standby database, and rebuilding the copies took hours. The partial unavailability lasted 6 hours and 33 minutes [@cloudflare2020].

::: debate What happened in the Cloudflare election?
The company's account explains the stoppage with the Raft model from the paper. **Jensen, Howard and Mortier** reproduced the same failure on an emulated etcd and observed behaviour different from that described, caused by etcd optimisations that the model lacks. They present a more complete model and judge that pre-voting, a step in which the candidate sounds out the others before raising the term, might have prevented the incident [@jensen2021].

The lesson is about method. Explaining an incident with the paper of the protocol, and not with the program that was running, leads to a cause that is plausible and wrong. Whoever writes the account of their own incident should reproduce the failure before publishing the cause.
:::

```svg alt="Three servers in a triangle. The links between A and B and between B and C work; the one between A and C is cut" legenda="Partial partition. The dashed line is the only link cut. B sees everyone, so there aren't two sides. A can't hear the leader C and stands for election, although the whole group is alive."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M200 56L80 180" stroke="#34d399" stroke-width="4"/><path d="M200 56L320 180" stroke="#34d399" stroke-width="4"/><path d="M80 180H320" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="10 8"/><circle cx="200" cy="52" r="30" fill="#6aaeff"/><circle cx="80" cy="180" r="30" fill="#facc15"/><circle cx="320" cy="180" r="30" fill="#f472b6"/><g font-size="19" font-weight="700" text-anchor="middle" fill="#14181d"><text x="200" y="59">B</text><text x="80" y="187">A</text><text x="320" y="187">C</text></g><text x="244" y="48" font-size="15" fill="#a9b7c6">talks to everyone</text><text x="80" y="230" font-size="15" fill="#facc15" text-anchor="middle">stands for election</text><text x="320" y="230" font-size="15" fill="#f472b6" text-anchor="middle">was the leader</text><text x="200" y="172" font-size="15" fill="#fb8b8b" text-anchor="middle">cut</text></svg>
```

**GitHub, October 2018.** The link between two data centres went down for 43 seconds. The database orchestrator used Raft and decided correctly: the nodes on the other side formed a quorum and elected new primaries on the west coast. The problem is that the **data** was replicated asynchronously. The east coast had writes that never reached the west. The service was degraded for 24 hours and 11 minutes, and one of the busiest clusters had 954 writes to reconcile [@github2018].

Consensus about **who is in charge** isn't consensus about **what was written**. Whenever a product says "uses Raft", ask what goes through the Raft log: the data, or only the name of the leader.

## The right plant, on the wrong side of the count
In the cases above, the majority decided and someone was left out. It is worth listening to whoever is left out, because that person's machine is in perfect order. The glass factory, the people and the numbers in this scene are fictional.

There are three plants, with one server in each. The batch register goes through consensus, and a batch without a number doesn't leave the yard: if a pane shatters in a car, it is the number that says which others to recall.

**2:14.** The link to Coast, the smallest of the three, drops. The server there is switched on and free of faults, and it is one against two. It stops confirming. The furnace pours four tonnes an hour, six batches, and every batch without a number goes to scrap.

**2:31.** Abner, the night manager at Coast, rings Suzana, who is on call. "The server here works. Tell it to carry on alone. I know there's a command, they used it last year."

There is. It tells a server that the group now has a single member. It is the rule "count who exists, and not who answered", switched off by hand.

### The answer that soothes and the one that is true
Suzana has a tempting way out: "the system won't let me". Research even explains the temptation. John Shaw, Eric Wild and Jason Colquitt brought together 54 samples on the effect of explaining decisions. Explaining helps a great deal, above all when the news is bad. And it helps more when it takes the form of an **excuse** ("it wasn't up to me") than of a **justification** ("it was up to me, and I chose this for this reason") [@shaw2003]. We read the abstract. The study measures the reaction of the listener, and not whether the excuse was true.

Here it would be false, and Abner knows about the command. Suzana picks the more expensive sentence: "The command exists and I'm not going to use it on my own. If I run it, the other two go on numbering, and you start repeating numbers. I'm going to call Heitor now, with you on the line."

**2:40.** Heitor, the industrial director, picks up. The three of them lay out the options:

- **Wait.** If the link comes back at 5:44, as the supplier promises, 14 tonnes are lost, £8,680.
- **Force it.** The furnace carries on, and 21 batches are born with numbers the other plants have also used. Undoing that takes a day. If one of them leaves the yard before then, a future recall may go after the wrong cars.
- **Produce in quarantine.** The glass goes to the yard with a paper label and gets a number when the network returns. It takes two people from packing, a yard that fills up in four hours, and legible handwriting.

Heitor chooses the third. It starts at 3:04, with five batches already lost. Of the 16 that follow, two reach the morning with an unreadable label and are broken up. The loss ends at £2,893. Abner lost nearly five tonnes and his night, and said that with the command he wouldn't have lost any. That is true, for that night.

### Who holds the key when the case is rare
Katherine Klein and colleagues studied leadership in a trauma centre: 33 interviews and about 175 patients' treatment observed. In routine work, the more experienced person steps back and lets the junior one lead. When the case is **urgent** or **new**, they take command again, and afterwards hand it back [@klein2006, p. 12, 13 and 26 of the manuscript]. The authors link that to a hierarchy of expertise that everyone recognises [@klein2006, p. 42 of the manuscript]. It is a single hospital, with people present in the same room, and carrying the idea over to a phone call in the small hours is our doing.

Out of it comes an agreement that was missing. Restarting a service is routine, and Suzana does it alone. Changing the count of the majority is rare and hard to undo: it takes two people, one of them with authority over all three plants, and a telephone that someone answers.

And the next cut? On each shift, every plant receives a block of 60 numbers, reserved through consensus while the network is healthy. Coast can last ten hours on its own, without repeating any. The price is gaps in the sequence, which the auditors didn't want and came to accept with one line of explanation per shift.

::: exercicio It is 2:31 and the phone has rung
You are on call. The isolated branch of a chain of laboratories asks you to force its server, so that it can go on numbering samples. Write what you say, in up to six sentences.
:::
::: solucao
One version: "I understand: the samples keep arriving and you can't number them. The command to force it exists, and I'm not going to use it now, because head office is still numbering and two people could end up with the same code. Meanwhile, take them in with a temporary label, name and time, and don't throw anything away. I'm bringing the technical director onto the line, because this change isn't mine alone. How many samples can you hold, and until what time? I'll ring back in fifteen minutes, with or without news."

**Marking, from 0 to 5.** Admits that the command exists (1). States the harm of forcing it in the users' terms, and not in the protocol's (1). Offers something the branch can do right away (1). Brings in whoever has authority over both sides (1). Asks about the other person's limit and sets a time to call back (1). "The system won't let me" loses the first two points.
:::

**One step up.** A principal notes that the design said "tolerates the loss of one plant" and nobody asked **what the lost plant does in the meantime**. Heitor, as director, heard from Suzana why she hesitated for nine minutes before ringing: last time, he had complained about being woken up. Those minutes cost a batch. Complaining about the phone call is an architecture decision too.

## What studies of failures say, and what they don't

Alquraan and others studied 136 failures caused by network partitions in 25 systems. Of those studied, 80% had a catastrophic effect, such as data loss, and 90% were silent. Leader election was the mechanism most affected, with 40%, and the commonest flaw was having two leaders at the same time. Isolating a single server reproduced 88% of the cases [@alquraan2018].

A second study by the same group looked only at partial partitions, like Cloudflare's: 51 failures in 12 systems. The techniques in use either patched one specific mechanism or shut the whole group down, even when the network had an alternative path [@alfatafta2020].

::: limite How to read these percentages
The sample is of reported failures, 88 of them from public issue trackers, 16 from Jepsen reports and 32 found by the authors' own tool [@alquraan2018, p. 53]. A failure with no visible effect rarely becomes a report. So "80% are catastrophic" describes **reported** failures, not the chance of a partition turning into a catastrophe. The authors list representativeness as a limitation. What the data does support well is the testing advice: isolating one server at a time, in a group of three, finds a great deal.
:::

## Proving the algorithm doesn't prove the program

Egalitarian Paxos, published in 2013 with a formal specification and code, had an error in both. Sutra showed that the protocol used one variable where it needed two to follow the rounds, and that replicas could diverge [@sutra2019, p. 1]. The specification existed, and so did the error.

Raft itself was published with one property proved by machine and the rest by informal argument, and the paper says so clearly [@ongaro2014, p. 14]. The flawed change of group was published in the thesis, in the same year.

A scale of confidence can be drawn from this, and it is the lesson's reading. A published and proved protocol is worth more than an invented one. An implementation used by many people and tested with injected failures is worth more than a new one. And neither removes the need for a failure test in your own setup. Jepsen evaluated etcd 3.4.3 and concluded that key-value operations appeared to be strict serializable. Years earlier, version 0.4.1 allowed stale reads by default, because of an optimisation that read from the leader without confirming its leadership [@kingsbury2020]. The Raft paper already called for that confirmation.

## The Raft comprehension study has limits that it states itself

The argument "Raft is more understandable" rests on the experiment with 43 students. Four limits weigh on it. The lectures were recorded by the Raft team itself. The quiz measures questions on paper, soon after a video. The participants may have known the hypothesis, which the authors acknowledge for the opinion questions. And the statistical model that estimates an advantage of 12.5 points doesn't match the 4.9 observed, a difference they attribute to prior experience with Paxos [@ongaro2014, p. 14].

A reviewer, quoted in the thesis, wanted another measure: asking students to implement both and comparing time, size and correctness [@ongaro2014tese, p. 108]. Howard and Mortier, after rewriting Paxos in the style of Raft, surmise that much of the clarity comes from the paper's presentation, not from the algorithm [@howard2020, p. 1]. It is an informed conjecture, with no experiment of its own.

# agora

The exercises go from a sum to a question that would fit in a qualifying examination. Write your answer before opening the solution.

::: exercicio Reading the configuration
A bank uses $N = 5$, $W = 3$ and $R = 2$. The team says: "every read sees the last write, and we survive 2 failures". Check both parts.
:::

::: solucao
The sum is 5, equal to $N$. So there is a write to $\{1,2,3\}$ and a read from $\{4,5\}$ with no overlap, and the first part is false. With 2 failures 3 servers are left, enough for $W = 3$ and for $R = 2$, so the second is true. For the first to hold, use $R = 3$. The 2 failures are still covered. The cost is waiting for the third fastest reply instead of the second. And even so "last write" means the last **finished** one.
:::

::: exercicio Four servers already bought
The company has 4 servers and won't have a fifth this year. With a two-phase protocol and flexible quorums, which pairs (prepare, accept) are safe? How many failures does each pair survive with a stable leader and during a change of leader?
:::

::: solucao
Safe means a sum greater than 4. The minimal pairs are (4,1), (3,2), (2,3) and (1,4). With a stable leader only accept matters: (4,1) survives 3 failures, (3,2) survives 2, (2,3) survives 1 and (1,4) none. During the change both phases have to be completed, so the larger one rules: 0, 1, 1 and 0.

The pair (3,2) beats the (3,3) of the ordinary majority: the same tolerance during the change and one more failure with a stable leader. Howard and others point out this gain for every even-sized group [@howard2017, p. 6]. The condition is that the product lets you configure the two phases separately. Changing a number in the configuration of a product that wasn't made for it breaks safety.
:::

::: exercicio The election that doesn't help
Prove that, in Raft, two servers can't be elected in the same term. Then explain why that proof doesn't prevent a read made at the leader from returning an old value.
:::

::: solucao
Each server gives at most one vote per term and stores the vote on disk. Two winners in term $t$ would each have a majority, and the majorities would have a server in common, which would have voted twice in $t$. A contradiction.

The proof speaks of one term. A stale read involves two. The leader of term 1, isolated, replies from its memory while that of term 2 has already confirmed another write. Each is the only one in its own term. To prevent it, the leader has to confirm with the majority that its term is still the highest, or rely on a lease.
:::

::: exercicio Sizing the randomness of the election
A group of 5 servers has vote messages that arrive in up to 20 ms. The team wants the chance of a possible contest on the first attempt to stay below 10%. What is the minimum window of randomness? What is lost with it?
:::

::: solucao
Four followers compete. Require $1 - (1 - 20/W)^4 \le 0.1$, that is, $1 - 20/W \ge 0.9^{1/4}$.

```python rodar
L, followers, target = 20, 4, 0.10
window = L / (1 - (1 - target) ** (1 / followers))
print(f"minimum window: {window:.0f} ms")
print(
    f"average wait until the first candidacy: {window / (followers + 1):.0f} ms beyond the minimum"
)
```

The second line uses the mean of the smallest of $s$ uniform points, $W/(s+1)$. The large window increases the time without a leader at every change, to avoid a contest that would often sort itself out. Since the formula is an upper bound, the 10% target is stricter than it looks. Measure before adopting it.
:::

::: exercicio Groups that no vote describes
On 7 servers, consider the 7 trios $\{1,2,3\}, \{1,4,5\}, \{1,6,7\}, \{2,4,6\}, \{2,5,7\}, \{3,4,7\}, \{3,5,6\}$. (a) Show that they form a quorum system. (b) Show that no assignment of votes gives each trio more than half of the votes. (c) Compare it with the majority of 7 in size, load and failures tolerated.
:::

::: solucao
```python rodar
from itertools import combinations

trios = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
print("all overlap:", all(a & b for a, b in combinations(trios, 2)))
print("trios per server:", [sum(s in t for t in trios) for s in range(1, 8)])


def survives(quorums, n):
    for failures in range(1, n + 1):
        for down in combinations(range(1, n + 1), failures):
            if not any(q.isdisjoint(down) for q in quorums):
                return failures - 1


majorities = [set(m) for m in combinations(range(1, 8), 4)]
print("failures survived: trios", survives(trios, 7), "| majority", survives(majorities, 7))
```

(b) Let $w_s$ be the weight of $s$ and $T$ the sum. If each trio had more than $T/2$, the sum of the 7 trios would exceed $7T/2$. But each server is in 3 trios, so that sum is exactly $3T$. Since $3 < 3.5$, it is impossible.

(c) The quorum drops from 4 to 3. Drawing the trios evenly, the load is $3/7 \approx 0.43$ against $4/7 \approx 0.57$, and the capacity goes from 1.75 to 2.33. In exchange, it survives any 2 failures instead of 3: taking down a whole trio blocks them all. This is a concrete example of Garcia-Molina and Barbara's result that groups and votes aren't equivalent [@garciamolina1985].
:::

::: exercicio Qualifying question
A system has $n = 2f + 1$ servers that may stop, on a network with no time bound. It offers the register with write-back, linearizable. A colleague proposes to build on top of it the operation "write if empty", correct, always terminating, for two processes, with up to $f$ server crashes and one process crash. Show that it is impossible. Then say what changes if each process can draw at random.
:::

::: solucao
Suppose it exists. Use it to solve consensus between the two processes. Each writes its proposal to a register of its own, calls "write if empty" with its own name and reads the winner. The winner decides its own proposal; the loser reads the winner's proposal, which was written before the call. Agreement holds because only one call wins, validity because a proposal that was made is decided, and termination because all the operations terminate.

The whole system, servers and processes, is then a deterministic protocol with no time bound that solves consensus and survives the crash of one process. That contradicts the impossibility theorem [@fischer1985]. One detail needs care: the theorem assumes that every participant has a proposal. Give the servers proposals that nobody uses and make them decide when they receive the decision. For the proof of impossibility, it is enough to require that **some** process decides.

With random draws, the hypothesis "deterministic" falls. The theorem doesn't apply, and it becomes possible to terminate with probability 1, with no fixed deadline. Safety remains absolute. It is the same separation as in the picture with the two bars: never being wrong doesn't depend on luck, replying does. Raft's random wait is a close relative, although it also counts on the network behaving.
:::

## Research plan: did the optimisation change the model?

A small study, which one person can do in four to six weeks on a single computer.

- **Question.** In a partial partition of a group of three, how long does etcd go without confirming writes, with and without pre-voting?
- **Why it matters.** Jensen and others showed that real behaviour differs from the paper's model [@jensen2021], and the product's version has changed since then.
- **Method.** Three local processes, network rules that cut one link at a time, a client writing at a fixed rate. Factors: pre-voting on or off, which link is cut, duration of the cut. Thirty repetitions per combination, in random order.
- **Measure.** Longest gap between two confirmed writes and number of term changes.
- **Threats.** A single machine lacks the disk delay and the variation of a real network. A cut made by a network rule is clean, and Cloudflare's came from equipment that dropped part of the traffic.
- **What to publish.** The script and the raw data, including when there is no difference.

# lembrar

## What is left standing after all this

Five sentences sum up what was proved in this lesson, each with its hypothesis.

1. Quorums of different phases must overlap. Those of the same phase needn't. *Hypothesis: the group is the same.*
2. Whoever arrives with a higher number adopts the value accepted before. *Hypothesis: servers remember.*
3. A linearizable register comes from majorities and write-back, with no leader and no timeout. *Hypothesis: a majority is alive.*
4. Choosing a winner doesn't follow from that. It needs time, luck or a stronger part.
5. Never being wrong and always replying are different promises, and only the first is unconditional.

## Where the research is now

Quorum theory is mature. What is moving is the distance between it and the products.

::: aberto Fast reads without losing availability
**The problem.** Confirming leadership at every read costs a round of messages. A leadership lease avoids the cost and creates another: after a crash, the new leader waits for the old one's lease to expire.

**The state of play.** Davis and others, from MongoDB, say that earlier descriptions of leases for Raft are vague and that known implementations have open bugs. They propose using the log itself as the lease. In one of their tests, the new leader could answer 99% of the reads at once [@davis2025, p. 1]. The paper has been accepted at a 2026 conference.

**Why it matters.** The same paper gives a rare measure of scale: about 200,000 groups in a public database service, half of them with at least one election a week, and half of those elections unplanned [@davis2025, p. 1]. A change of leader is routine.

**How to investigate.** Reproduce it with another workload, above all with heavily contended keys, since the gain depends on which keys were touched shortly before the crash. The central threat is the clock: part of the gain requires clocks with a known error. **What would change the conclusion:** showing that, with a realistic clock error outside the large providers, the fraction of reads allowed drops sharply.
:::

::: aberto Keeping proof and program together
**The problem.** Proved protocols become modified programs. The paper on the Confidential Consortium Framework relates that the changes to Raft, taken together, resulted in an algorithm with no proof.

**The state of play.** The team tied the specification to the code through execution traces, checked at every change, and found six bugs before they reached production [@howard2024, p. 1]. The method checks the runs that happened, not all possible ones.

**How to investigate.** Take an open project with consensus bugs already fixed, put each one back and measure how many the trace check finds, per hour of work, against testing with injected failures. **Threat:** known bugs may be less hard to find than unknown ones. **What would change the conclusion:** one method finding a class of bug that the other never finds, in more than one project.
:::

::: aberto Partial partition without shutting the group down
**The problem.** The known limits speak of separate sides. In a partial partition there is a path between everyone, through a third party.

**The state of play.** Alfatafta and others propose a layer that detours traffic along that path, and tested it with six systems [@alfatafta2020, p. 351]. Jensen and others point to adjustments in the protocol itself [@jensen2021].

**How to investigate.** Compare the two ways out on the same group, measuring the time without writes and the overload on the server that becomes the bridge. **Threat:** little public data says how often partial partitions happen. **What would change the conclusion:** a survey showing that they are rare enough not to justify one more layer.
:::

## Questions for your next architecture meeting

Use them with any product that claims "high availability with consensus".

1. What goes through the consensus log: the data, or only the name of the leader?
2. Does the default read confirm the leadership? If it uses a lease, what clock error does it tolerate?
3. What happens to a member that comes back with an empty disk?
4. How does the group change size, and can two changes be in progress?
5. Has anyone cut **one** link between two servers and measured how long the group went without writing?

The fifth is the one fewest teams can answer, and Alquraan's study suggests it is the cheapest to find out before the incident.
