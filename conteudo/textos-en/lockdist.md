# ideia

## A distributed lock promises three things, and one of them doesn't fit

Inside one program, a lock guarantees that only one thread goes through a stretch of code. Across several machines, the same name hides a different object.

::: definicao Mutual exclusion with crashes
Processes ask for a resource, use it and give it back. A lock service should guarantee: **exclusion**, there are never two holders at the same time; **progress**, if the holder crashes, another can get in; and **independence from time**, the previous two hold even if messages and processes are delayed without limit.
:::

All three together are impossible, and the reason fits in two sentences. The service can't tell a holder that crashed from a holder that is slow. If it hands the lock to another, it risks two holders; if it doesn't, it risks stopping for ever. Kingsbury sums up the usual choice: in a system with no time bound, lock services sacrifice correctness in order to keep going [@kingsbury2020]. The expiry is the concrete form of that sacrifice.

::: definicao Lease
A **lease** is a right that is valid for an agreed time and that nobody has to give back. When the time is up, the right is over, even if the holder doesn't know.
:::

Gray and Cheriton proposed leases in 1989 to keep copies of files coherent across machines. The abstract makes a precise promise: failures, other than machines that lie, affect performance and not correctness [@gray1989]. The promise seems to contradict this lesson. It doesn't, and the difference is instructive. In their design, whoever **receives the write** is the same server that **granted** the lease. It waits for the lease to expire before accepting the change. In a lock used to protect another system, one service grants and another receives the write, and the second knows nothing about the expiry. The guarantee was lost in the separation.

## Locks across machines are older than the cloud, and began without an expiry

In 1978, Lamport used mutual exclusion as an example in the paper that created logical clocks. The algorithm has no central server: each process announces its request to all and enters when its own is the oldest and everyone has replied. The text itself points out the limit: the failure of a single process halts the system. And it adds a remark that holds for this whole lesson: without physical time, there is no way to tell a process that failed from one that is pausing [@lamport1978, p. 562].

Ricart and Agrawala reduced the cost to $2(N-1)$ messages per entry and showed that no less is possible with symmetric, distributed control [@ricart1981]. The line continued in Brazil. Rodrigues's thesis, at the Federal University of Paraná, proposes algorithms in which up to $k$ processes enter together and which keep working with up to $n-1$ processes down, reorganising the message network by themselves, with proofs and simulation [@rodrigues2014].

Why does almost nobody use this family in business applications? Because it needs the participants to know each other and reply. Robots that are born and die all day long don't form a stable group. The practical solution was to move the problem to a small replicated service, which decides by consensus. Google's Chubby was presented in 2006 with that argument, and was designed for locks held for a long time, hours or days, as in electing a leader [@burrows2006, p. 3]. ZooKeeper followed a similar path, with its authors' caveat that it isn't a lock service but can be used to build locks [@hunt2010, p. 6].

## The question that decides everything is what the lock is for

Kleppmann separated two uses. A lock **for efficiency**: if it fails, someone repeats some work and pays a little more. A lock **for correctness**: if it fails, data is corrupted [@kleppmann2016]. The first accepts almost any mechanism. The second, he says, can't depend on the lock alone.

The distinction looks plain on paper and fails in practice for a reason of timing. The lock is born for efficiency. Months later someone removes a check from the database, because "the lock already guarantees it". Nobody changed the lock. What changed was the promise built on top of it. It is worth writing next to the code what happens if two holders exist for a minute.

::: debate Does order matter, or is identity enough?
**Kleppmann** defends the growing token: the destination refuses whoever arrives with a lower number. He criticises Redlock, a lock algorithm over several Redis servers, for not producing such a number and for depending on assumptions about time [@kleppmann2016].

**Sanfilippo**, the author of Redis, answers on three points. If the destination can already refuse old writes, the strong lock was unnecessary. A unique random value works too: mark the resource with it and write only if the mark is still the same. And many real resources can't compare anything [@antirez2016].

Both are right under different conditions. The lesson's experiment shows that a unique identity protects as well as order does **when the holder registers at the destination before reading**. Order is needed when the destination only sees the write. And Sanfilippo's third point, which he uses in favour of the lock, is the strongest one against it: if the destination compares nothing, no lock with an expiry guarantees exclusion.
:::

## Neighbours that a lock is confused with

| Mechanism | Who decides | Withstands a long pause? |
|---|---|---|
| Lock with an expiry | The lock service | No |
| Lock with an expiry and a checked token | The destination | Yes, at the destination that checks |
| Conditional write by version | The destination | Yes |
| Unique key | The destination | Yes, for repeats of the same operation |
| Row lock inside a transaction | The database, which also writes | Yes: losing the connection undoes everything |
| Elected leader | The consensus group | The election does; what the leader does outside it doesn't |

The last column has a pattern. What withstands is whatever decides **in the same place where the effect happens**. That is the sentence to take away from the lesson.

# imagine

The court gets it right by putting the decision at the gate, with the caretaker, and not in Teo's memory. It hides three things.

The court has a single gate. A report that writes to two files has two, with a caretaker at each, and they don't talk to each other. Ticket 33 may have gone through the first before 34 appeared.

The caretaker sees the person. The destination sees a message, which may have been sent while the ticket was still valid and arrived later. Not even a Teo who was awake and honest could prevent that.

And Teo, when stopped, knows what he didn't do. A robot stopped at the third of five steps leaves two steps done. The ticket prevents the next damage and doesn't undo the last.

# preveja

## Three common answers and what each one assumes

Those who answer that A's write "is accepted" imagine a lock like the one inside a program, where holding the lock and being able to write are the same thing. Those who answer that it "never arrives" imagine that the service warns A of the expiry in time. The warning is a message too, and A is frozen.

The third mistake appears in those who get it right: concluding that the lock protected the file. It only handed out numbers. If `write` ignored the token, the same lock, with the same numbers, would let A write.

## Experienced teams get this wrong in production

Tang and others studied 91 places where 8 popular open web applications coordinate database operations in their own code, with locks or validations made by hand. Every application had such places, and 71 of the 91 looked after critical parts. In 53 the researchers found correctness problems, and 33 were confirmed by the projects' maintainers [@tang2022].

The study covers every kind of coordination by hand, not only locks with an expiry, and the 8 applications were chosen for being popular, not at random. Even so, more than half is a number that changes the question in a code review. Instead of "is this lock right?", ask "why isn't the database doing this?".

## Before going on, predict one more

The lesson's program checks the token on the write. Suppose the report is a **sum**: each robot reads the total, adds its part and writes. A takes token 33 and reads. B takes 34 and reads. A writes with 33. B writes with 34. Is any part lost? Did the destination refuse anyone?

# rodar

## A token on the write isn't enough when the work starts with a read

The answer to the last prediction: A's part is lost, and the destination refused nobody. When 33 arrived, the highest token seen was lower than it. When 34 arrived, it was in order too. The writes obeyed the rule and the result is wrong, because B read **before** A wrote.

The program below tests every order in which the steps of A and B can reach the destination, for five designs. Each robot adds 1. An update is lost when the final value is lower than the number of writes accepted.

```python rodar
from itertools import combinations


def run(order, plan):
    target = {"value": 0, "version": 0, "guard": 0}
    robots = {"A": {"token": 33, "step": 0}, "B": {"token": 34, "step": 0}}
    accepted = 0
    for name in order:
        r = robots[name]
        action = plan[r["step"]]
        r["step"] += 1
        if action == "register higher":
            target["guard"] = max(target["guard"], r["token"])
        elif action == "register equal":
            target["guard"] = r["token"]
        elif action == "read":
            r["read"], r["version"] = target["value"], target["version"]
        else:
            allowed = {
                "write": True,
                "write if higher": r["token"] >= target["guard"],
                "write if equal": r["token"] == target["guard"],
                "write if version": r["version"] == target["version"],
            }[action]
            if allowed:
                target["value"] = r["read"] + 1
                target["version"] += 1
                accepted += 1
                if action == "write if higher":
                    target["guard"] = r["token"]
    return accepted - target["value"]


plans = {
    "no token": ("read", "write"),
    "token only on the write": ("read", "write if higher"),
    "register token, read, write": ("register higher", "read", "write if higher"),
    "register unique name, read, write": ("register equal", "read", "write if equal"),
    "version, no lock": ("read", "write if version"),
}


def check(name, plan):
    n = len(plan)
    orders = [["A" if i in a else "B" for i in range(2 * n)] for a in combinations(range(2 * n), n)]
    losing = sum(run(o, plan) > 0 for o in orders)
    return f"{name}: {losing} of {len(orders)} orders lose an update"


print("\n".join(check(name, plan) for name, plan in plans.items()))
```

Four readings.

1. Without a token, only the 2 orders in which one finishes before the other starts work out.
2. A token only on the write removes part of the problem. Two bad orders out of 6 remain: the two in which both read first and A writes before B.
3. Registering before reading brings the losses to zero, with a growing number **or** with a unique name. It is the basis of Sanfilippo's argument.
4. Writing by version brings them to zero too, and **uses no lock at all**.

::: limite What the experiment covers
There are two robots, one memory position and a destination that carries out each step in one go. The experiment doesn't model repeated messages or two files. Those two cases come back later, because they break designs that look perfect here. The general proof of the design with registration is in the section on the inner workings.
:::

```svg alt="Timeline with A at the top and B at the bottom. Both read the value 0; A writes 1 with token 33; B writes 1 with token 34. Both writes are accepted" legenda="Time runs to the right. Each box is a step reaching the destination. The destination sees 33 and then 34, in order, and accepts both. The final value is 1, and it should be 2."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="62" font-size="18" fill="#6aaeff" font-weight="700">A</text><text x="14" y="142" font-size="18" fill="#facc15" font-weight="700">B</text><path d="M36 56H390M36 136H390" stroke="#94a3b8" stroke-width="2"/><rect x="44" y="36" width="76" height="40" rx="6" fill="#6aaeff"/><rect x="204" y="36" width="86" height="40" rx="6" fill="#6aaeff"/><rect x="124" y="116" width="76" height="40" rx="6" fill="#facc15"/><rect x="296" y="116" width="86" height="40" rx="6" fill="#facc15"/><g font-size="16" text-anchor="middle" fill="#14181d" font-weight="700"><text x="82" y="61">reads 0</text><text x="247" y="61">writes 1</text><text x="162" y="141">reads 0</text><text x="339" y="141">writes 1</text></g><text x="247" y="96" font-size="15" fill="#34d399" text-anchor="middle">33: accepted</text><text x="335" y="176" font-size="15" fill="#34d399" text-anchor="middle">34: accepted</text><text x="200" y="214" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">final 1: A's part vanished</text></svg>
```

## How far the clock can be wrong before the lock is

An expiry is measured by two clocks: the service's, which decides when to hand the lock to another, and the holder's, which decides when to stop. The two don't run at the same speed. Suppose each advances between $1-\rho$ and $1+\rho$ seconds per true second.

::: teorema Margin of the expiry
The service grants for $L$ seconds of its own clock. The holder notes the instant at which it **sent** the request and considers itself the holder for $D$ seconds of its own clock. It always stops before the service releases the lock if

$$ D \le L \cdot \frac{1-\rho}{1+\rho} $$
:::

::: demonstracao
In the worst case the holder's clock is slow: $D$ of its seconds last $D/(1-\rho)$ true seconds. The service's is fast: $L$ of its seconds last $L/(1+\rho)$. The holder starts counting when it sends, which comes before the grant. So it stops at most $D/(1-\rho)$ after sending, and the service releases at least $L/(1+\rho)$ after the grant, which is later. The inequality guarantees the order.
:::

Two common errors show up in this calculation. The first is counting from the **receipt** of the reply: if it took 5 seconds on the network, the holder gains 5 seconds that the service didn't give. The second is using the wall clock, which may jump when it is adjusted. The Redis documentation warns that key expiry doesn't use a monotonic clock and that a shift may leave the lock with more than one holder [@redis2026].

With $\rho = 1\%$ and $L = 30$, the holder should stop at 29.4 s. The Kubernetes leader election library documents the same relationship as a ratio: to tolerate clocks that run up to twice as fast as others, use 60 seconds of lease and 30 of renewal [@kubernetes2026]. In the formula, the ratio $(1+\rho)/(1-\rho) = 2$ gives exactly $D = L/2$.

The same page carries a warning that many people don't read: the implementation **doesn't guarantee** that only one client acts as leader. The clock calculation protects the decision "am I still the holder?". It doesn't protect what comes after it.

```svg alt="Two bars of time. The holder's stops at 29 seconds and the service's releases at 30. After that, a message sent by the holder before stopping reaches the destination" legenda="Blue bar: the holder considers itself the holder. Grey bar: the service still reserves the lock. The margin between them covers the error of the clocks. The yellow arrow is a write sent in time that arrives late: no margin covers it."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="16" y="30" font-size="16" fill="#6aaeff" font-weight="700">holder</text><rect x="80" y="14" width="190" height="24" rx="5" fill="#6aaeff"/><text x="16" y="72" font-size="16" fill="#a9b7c6" font-weight="700">service</text><rect x="80" y="56" width="210" height="24" rx="5" fill="#4b5a6b"/><path d="M270 10V96M290 10V96" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="296" y="34" font-size="15" fill="#34d399">margin</text><text x="296" y="74" font-size="15" fill="#a9b7c6">free for B</text><text x="16" y="136" font-size="16" fill="#e6edf3" font-weight="700">destination</text><path d="M80 150H390" stroke="#94a3b8" stroke-width="2"/><path d="M250 40L348 142" stroke="#facc15" stroke-width="3"/><path d="M356 150L340 145L351 134Z" fill="#facc15"/><text x="200" y="196" font-size="16" fill="#facc15" text-anchor="middle">sent in time, arrives after B</text></svg>
```

## Short or long expiry: the calculation has a minimum

A long expiry makes the system wait longer after a crash. A short one hands over the lock while the holder is alive more often. The cost can be written down. Let there be $r$ crashes a day, each costing $C_w$ per second of waiting; $q$ uses of the lock a day; and a pause that exceeds $t$ seconds with probability $(m/t)^a$, a heavy tail, in which long pauses are rare but not negligible. Each undue handover costs $C_f$. The cost per day is

$$ C(L) = r\,C_w\,L + q\,C_f \left(\frac{m}{L}\right)^{a} $$

Differentiating and setting to zero, the best expiry is

$$ L^{*} = \left( \frac{a\,q\,C_f\,m^{a}}{r\,C_w} \right)^{1/(a+1)} $$

```python rodar
def cost(L, r=0.1, cw=1.0, q=1000, cf=50.0, m=0.05, a=1.5):
    handovers = q * (m / L) ** a
    return r * cw * L + cf * handovers, handovers


def best(r=0.1, cw=1.0, q=1000, cf=50.0, m=0.05, a=1.5):
    return (a * q * cf * m**a / (r * cw)) ** (1 / (a + 1))


print("expiry  cost/day  double holders per year")
for L in (5, 15, 30, best(), 120):
    c, handovers = cost(L)
    print(f"{L:5.0f}  {c:9.2f}  {handovers * 365:9.1f}")
print("best expiry if the undue handover costs 100 times more:", round(best(cf=5000.0)))
```

The numbers were made up for the lesson. The shape of the curve wasn't. Even at the best expiry, the last column **doesn't reach zero**: about 18 times a year there are two holders. Raising the expiry trades waiting for risk without removing either. If each undue handover costs a double payment, the way forward is to take $C_f$ out of the calculation, by making the destination refuse, and not to look for a better $L$. With $C_f$ close to zero, the expiry can be short, and the system comes back sooner after a crash. A destination that checks makes the lock **cheaper**, as well as safer.

# linhas

## Why registering the token before reading works

Line 11 of the program, `if token < file["highest"]`, is half of the protection. The other half is the order of the steps. The proof shows what each half does.

::: teorema Registering before reading
Suppose a destination that carries out one request at a time, stores the highest token seen $h$ and follows two rules: registering $t$ sets $h \leftarrow \max(h, t)$; a write with $t$ is accepted only if $t = h$ (and refused if $t < h$). If every holder has a different token and **registers, then reads, then writes**, then between the read and the accepted write of one holder no other holder had a write accepted.
:::

::: demonstracao
Let $t$ be the token of a holder whose write was accepted. At the moment of acceptance, $h = t$. Since $h$ never goes down and was at least $t$ from the registration on, $h = t$ throughout the interval between registration and acceptance. The read lies inside that interval. A write by another holder, with token $u \ne t$, would only be accepted with $h = u$, which didn't happen in the interval.
:::

A write with $t > h$ doesn't occur, because every holder registers first. In the lesson's program, which has no registration, `write` accepts $t \ge h$ and does both things at once. That protects whoever writes **without depending on what they read**, such as a whole report that replaces the previous one. It doesn't protect a sum. The same program is right for one case and wrong for the other.

In his book, Kleppmann describes the check at the moment of writing, with a file that two clients must not write together, and reports that HBase once had this defect [@kleppmann2017, p. 302-303]. For a file replaced whole, it is enough. The sum in the experiment is the case that passage doesn't discuss.

Registering first has a name in other systems. In Grove, a library for proofs about distributed systems, a change of group first **seals** a server from the old epoch: from then on it no longer changes its state, and only then is the copy of the state used to set up the new group [@sharma2023, p. 4]. It is the same idea: close the door on the past before looking at what is left.

## Without help from the destination, no lock with an expiry is enough

::: teorema Limit of the lock on its own
If the destination accepts every write it receives, and the lock service hands the lock to another holder after some time without news, then there is a run in which a write by the old holder is accepted after one by the new holder, however many checks the old one makes before sending.
:::

::: demonstracao
The old holder makes all its checks, all succeed, and it sends the write. The network delays that message longer than the service's waiting time. The service has no news and hands the lock to the new holder, which writes, and the write is accepted. Then the delayed message arrives. The destination accepts everything, so it accepts it.
:::

The delay isn't a textbook hypothesis. Kleppmann recalls an incident at GitHub in which packets spent about 90 seconds on the network [@kleppmann2016]. Notice that the proof used neither a memory pause nor a wrong clock. A perfect holder, with a perfect clock, produces the same result. Renewing the lock in the background doesn't change the proof either.

## The same token twice: the case that the less-than sign lets through

Line 11 refuses $33 < 34$ and accepts $33 = 33$. It has to, because the same holder writes several times. But imagine that A, a legitimate holder, sends "version 1", gets no reply, sends it again, then sends "version 2". A late copy of version 1 arrives last. The token is equal. The file goes back to version 1 without any other holder existing.

The token orders **holders**, not the messages of one holder. For that a second number is needed, which grows with every write, and the comparison becomes that of the pair (token, sequence):

```python rodar
file = {"seen": (0, 0), "text": ""}


def write(token, sequence, text):
    if (token, sequence) <= file["seen"]:
        return "ignored"
    file.update(seen=(token, sequence), text=text)
    return "accepted"


print("version 1:", write(33, 1, "version 1"))
print("version 2:", write(33, 2, "version 2"))
print("late copy of 1:", write(33, 1, "version 1"))
print("new holder:", write(34, 1, "by B"))
print("file:", file["text"])
```

If you know the lesson on quorums you will recognise the pair: it is Raft's term and index. A leader is a lock holder whose destination is the log.

## Where a number that never goes back comes from

The token is only useful if it never repeats or goes down, including when the service restarts. A counter in one machine's memory goes back to zero with it. A counter copied without coordination may give the same number to two holders. Kleppmann concludes that consensus is probably needed merely to generate the number [@kleppmann2016].

Theory confirms that a lock is stronger than a variable. Herlihy showed that read and write registers are at the bottom of a hierarchy: they can't build, without waiting, common objects such as one that tests and sets in a single step [@herlihy1991]. Winning a lock is testing and setting. That is why serious lock services have consensus inside, and also why the number comes almost free: the position in the log already grows.

| Service | Number that serves as a token | Source |
|---|---|---|
| Chubby | Generation number, inside the *sequencer* | [@burrows2006, p. 5] |
| ZooKeeper | Version of the node or transaction number | [@kleppmann2016; @kleppmann2017, p. 303] |
| etcd | Revision of the lock's key | [@kingsbury2020] |
| Redlock | None: the value is random | [@kleppmann2016] |

Chubby deserves a close reading. The holder asks for a *sequencer*, a byte string with the name of the lock, the mode and the generation, and passes it to the server that is going to use it. The server can check in two ways: by asking Chubby, or by comparing with the most recent one it has seen [@burrows2006, p. 5]. The second way is the lesson's program.

The token assumes honest holders. It stops whoever is mistaken, not whoever lies about their own number [@kleppmann2017, p. 304]. A defect can have the same effect as a lie, and this reckoning is the lesson's: if a robot sends 9,999 by mistake, the destination stores that value and starts refusing every legitimate holder. Exclusion still stands, and progress is over. Chubby's first way avoids this, because the destination confirms the number with whoever gave it.

For servers that can't be changed, there is an admitted patch: if the holder vanishes, the lock stays reserved for up to a minute before going to another. The paper calls this wait imperfect and says that it protects against everyday problems with delays and restarts [@burrows2006, p. 5]. It is an honest description of efficiency without a guarantee.

## The web standard already has a destination that compares

The destination that refuses latecomers doesn't have to be invented. It is in the HTTP protocol. Each response may carry a version tag (`ETag`). The client returns that tag in `If-Match` when it writes, and the server only applies the change if the current version is still that one. The standard says what it is for: preventing the "lost update", in which one client accidentally overwrites another's work done in parallel [@rfc9110, section 13].

It is the write by version from the experiment, the one that brought losses to zero without a lock. Read two of the standard's words with care. The tag has to be **strong**, that is, change whenever the content changes; a weak tag is no use for this [@rfc9110, section 8.8]. And the comparison has to be **indivisible** from the write, inside the server.

Object storage has adopted the same vocabulary. The Amazon S3 documentation describes writing with `If-None-Match`, which fails if the object already exists, and with `If-Match`, which fails if the tag has changed [@aws2026]. The first solves "only one robot creates today's report". The second solves "only whoever read the current version writes". A good deal of locking code around files becomes unnecessary.

The NFS 4.1 network file system standardises a close relative. Each set of locks of one holder has an identifier with a counter, which the server increases at every change. If the client sends a counter lower than the current one, the server is required to return an error of its own, for old state. Sending zero turns the check off, and the standard says that this is the common choice for reads and writes [@rfc8881, section 8.2]. Two details are instructive. The counter orders changes by the **same** holder, like the second number in the pair above, not different holders. And the protection exists, but whoever doesn't ask for it doesn't have it.

## When the one that grants is the one that receives the write

Azure's blob storage shows Gray and Cheriton's configuration in a current product. The lease is on the object itself, for 15 to 60 seconds or without end. While it is active, every write must bring the lease identifier, or it is refused with code 412 [@azure2026]. The identifier is unique and **not** growing.

Why is order not missed there? Because the destination knows who the current holder is. It doesn't need to deduce it by comparing numbers. Equality is enough, as in the fourth design of the experiment, and the registration step is the very act of taking the lease.

One detail in the documentation shows the care in the design: an expired lease can still be renewed, provided that the object hasn't been modified or leased to another in the meantime [@azure2026]. The expiry only frees the resource for others. If nobody wanted it, the late holder lost nothing. That is possible because the service sees both facts, the lease and the modification, in the same place.

One precaution remains for whoever uses it. The check holds "while the lease is active". If the holder sends a write **without** an identifier after the expiry, and nobody has taken the lease, the write goes through. Always send the identifier and the version tag. The first says who you are; the second, what you read.

## When the destination can't compare
Sanfilippo is right that many resources compare nothing. For files, Kleppmann suggests a workaround, putting the token in the name, and warns that some check is still needed [@kleppmann2017, p. 303]. It is worth seeing where the check goes; the analysis is the lesson's. B writes `report-34`. A wakes and writes `report-33`. Nothing was overwritten. The question "which one counts?" has moved to whoever reads, who has to choose the highest number. The screen that lists the folder and takes the most recent file by time chooses 33, which arrived last. If there is a pointer to the current version, it is the change of pointer that has to be conditional. The check has moved, and every reader now depends on it.

## In the database, checking and writing must be a single command

The comment on line 13 warns that comparing and writing must be indivisible. The classic mistake is to write two commands. With one, the database does the check and the change under the same protection:

```sql rodar
create table report (day date primary key, highest_token integer, text varchar);
insert into report values ('2026-12-26', 0, '');

update report set highest_token = 34, text = 'by B'
where day = '2026-12-26' and highest_token <= 34
returning 'B wrote' as result;

update report set highest_token = 33, text = 'by A'
where day = '2026-12-26' and highest_token <= 33
returning 'A wrote' as result;

select * from report;
```

The second `update` found no row and returned nothing. There was no error. The program **has to** look at how many rows changed: zero means "you lost your turn", and treating zero as success undoes all the protection.

## The queue: wake one up, not everyone

The ZooKeeper paper shows two locks. In the first, everyone interested tries to create the same node. When the holder leaves, they all wake up and only one wins, which the authors call the herd effect. In the second, each creates a numbered node and watches only the one immediately before its own [@hunt2010, p. 6].

A sum explains the gain. With $k$ waiting, the first generates $k$ notifications at the first exit, $k-1$ at the next, and so on: $k(k+1)/2$ in total. The second generates $k$. For 100 robots, 5,050 against 100. And the node vanishes by itself if the holder's session expires, so the queue has an expiry inside it too, with everything this lesson says about that. The node's number can be sent to the destination as a token.

## Giving it back is a race too

When it finishes, the holder deletes the lock. If the expiry has passed and the lock belongs to another, it deletes the **other's**, and a third gets in. The defence is to store a unique value when acquiring and to delete only if the value is still yours, in a single operation. The Redis documentation describes exactly this [@redis2026]. Notice the resemblance: it is another conditional write. The random value solves the giving back, because equality is enough there. It doesn't order holders.

## Locks by consensus, with the time inside the request

One line of research puts the expiry into consensus itself. Rezende's dissertation, at the Federal University of Uberlândia in Brazil, models the lease as a command with four fields: resource, process, start and end. Requests for different resources don't interfere and need no order between them; requests for the same resource join a queue, and a conflict postpones the start without shortening the duration [@rezende2017, p. 70]. The work uses a generalised consensus, which takes advantage of that freedom of order.

The model makes explicit an assumption that products tend to hide: the difference between the clocks of two processes has a limit, and no lease may be shorter than it [@rezende2017, p. 70]. A lock of 1 second on machines whose clocks differ by 2 isn't a short lock. It is nothing.

# quebre

## Checking again before writing, and three other defences that don't close the window

The lesson's broken program writes after a pause. The fixes that appear first in a code review are these.

| Defence | What it improves | Run that still fails |
|---|---|---|
| Checking the time right before writing | The window gets shorter | The pause falls between the check and the sending |
| Renewing the lock in the background | The work can be long | The renewal stops along with the frozen process |
| Raising the expiry | Undue handovers become rare | A longer pause; and recovery after a crash is slow |
| Using five lock servers | Survives the crash of a lock server | The holder freezes after receiving all five confirmations |

The last row is the most expensive and the most misleading. Replicating the lock service protects **the lock**. The pause happens in the holder.

## What happened when someone measured

Kingsbury tested the locks of etcd 3.4.3 in 2020. etcd uses Raft, and its key-value operations behaved well. The locks didn't. With leases of 1 to 3 seconds, exclusion failed after a few minutes of testing, **even in healthy clusters**. With leases of 2 seconds, five processes and a pause provoked every 5 seconds, about 18% of the confirmed updates were lost [@kingsbury2020].

Part of it was a defect: the server didn't check whether the lease was still valid after waiting its turn. The defect was pointed out and could be fixed. The other part can't, and the report says that violations of exclusion can't be eliminated altogether. What worked in the test was tying the write to the lock's key, in a transaction of etcd itself. The report also warns of the limit of that: a change in several steps may still stop halfway [@kingsbury2020].

::: limite How to use this number
The 18% comes from an aggressive scenario, set up to show the failure: a very short lease and frequent pauses. The number proves that the failure exists and can be reproduced. It doesn't estimate the rate in your production. For that, measure the distribution of your pauses and use the expiry calculation.
:::

On the other side, Chubby recorded what happens when the lock service vanishes. In a sample of its cells there were 61 outages in 700 cell-days, 52 of them under 30 seconds, and most applications weren't affected by the short ones [@burrows2006, p. 11]. The main cause of the long ones was network maintenance. It is one company's service, measured by its authors, in 2006. It serves as a reminder: the lock service joins the list of things your system depends on in order to work.

## The Redlock case: two questions that the discussion mixed up

Redlock takes the lock on five independent Redis servers and considers it won if it got the majority, with time to spare. It helps to split the debate into two questions.

**Does the algorithm give the lock to two clients?** Kleppmann shows a run: client 1 takes A, B and C; C's clock jumps and the lock expires there; client 2 takes C, D and E [@kleppmann2016]. Sanfilippo answers that clock jumps can be avoided by operations, that the algorithm only needs machines to count intervals with a bounded error, and that the client checks the time **after** gathering the majority, which discards slow replies [@antirez2016]. On that last point he is right: a pause during acquisition is noticed. On the clock, the two agree on the fact (a jump breaks it) and disagree about who should prevent it.

**Can the client that got it write safely?** Here Sanfilippo says that the problem is common to every lock with automatic release, and that is right too: it is the theorem on the limit of the lock on its own. But the argument doesn't defend Redlock. It says that none of these locks serves correctness without help from the destination.

The current Redis documentation carries both texts and recommends implementing tokens, especially for lengthy processes, noting that this holds for any distributed locking system [@redis2026]. Ten years on, the recommendation for those who need a guarantee has converged: the check is at the destination. For those who only want to save work, the disagreement about cost remains open. Kleppmann finds five servers excessive for that and suggests a single one, with the caveat written in the code [@kleppmann2016].

## Two destinations, one token, half an operation

The balance is written to the database and the receipt to object storage. A takes token 33, writes the balance and freezes. B takes 34 and writes both. A wakes up and tries the receipt: refused, because 34 has already been there. Good.

Now change one detail. B crashes after registering 34 at the database and before reaching the storage. A wakes up, and the storage has never seen 34. A's receipt is accepted, next to a balance that B changed. Each destination obeyed the rule. The pair is incoherent.

The token orders access to **one** destination. Coherence between two is another problem, with other tools: a single database with a transaction, publishing the fact in the same transaction, or a saga, which have lessons of their own. Anyone who uses a lock to "tie together" two systems is trying to make a distributed transaction without its protocol.

## The lock that part of the code doesn't check

Chubby chose **advisory** locks: the lock only conflicts with whoever asks for the same lock, and nothing stops another part of the system from touching the data [@burrows2006, p. 5]. Almost all distributed locks are like that. The risk appears over time. The nightly robot takes the lock; the manual correction screen, written two years later by another team, doesn't know it exists.

That is a design reason for preferring the rule at the destination. A unique key or a `where version = ...` holds for every path, including the one that hasn't been written yet. The lock holds for those who remembered it.

## "The lock never failed" and "I saved it"
The two sentences were said in the same meeting, about the same defect, and both were true. The foundation, the people and the numbers in this scene are fictional.

The foundation pays grants to 2,300 athletes. At 23:00, the robot belonging to Lorena's team takes the lock `payroll`, reads all the grants, calculates and writes until nearly one in the morning. Zuleide, in the office, corrects amounts on a screen that another team built two years later. The screen doesn't know that the lock exists.

At 23:40, Zuleide raises Miro's grant from £900 to £1,400. The screen says "saved". At 00:50, the robot writes the amount it had read at 23:05. Miro receives 900. On Monday, someone writes on the ticket: "office forgot to update". In eight months, that happened 17 times in 1,040 corrections. Zuleide took to photographing the screen.

### How the protection left without anyone noticing
Until March, the robot wrote only if the row's version was the same one it had read. A code review took the check out, with a comment from Caetano: "redundant, the lock already guarantees it". The documentation said "exclusive access to the payroll during closing". He read it, believed it and tidied up. The reviewer approved it in four minutes.

It is the story from the start of the lesson: the lock was born so that two robots wouldn't repeat work, and one day someone rested a larger promise on it. Looking for who was wrong leads to Caetano, who followed the text, or to Zuleide, who did her own job.

There is an experiment that helps to understand the slackening. Dietlind Cymek, Anna Truckenbrodt and Linda Onnasch asked 42 people to look for defects in images of circuit boards. Half received boards already checked by a robot. On the five defects the robot let through, those working alone found 4.2, on average, and those coming after it, 3.3 [@cymek2023, p. 7 and 8]. The detail that matters: people in both groups looked at nearly the whole board, for the same time, and said they felt equally responsible. **Nobody noticed that they were seeing less.**

It is a small study, with students, in a laboratory, and the authors ask for a repeat with more people [@cymek2023, p. 8]. A code reviewer isn't a board inspector. It stands as this lesson's hypothesis: "there's already a lock" may lower the attention of whoever is reviewing, without the person feeling it.

### Who pays for each repair
Lorena first proposed what was closest to her: the screen starts asking for the same lock. Zuleide asked what that meant. It meant spending from 23:00 to 01:00 unable to correct anything, on the very five days of the month when the office works until midnight. And the next screen, built by a third team, wouldn't know about the lock either.

Someone else suggested a notice: "do not correct after 23:00". It is free, and it moves the defect into Zuleide's memory.

What won was the check, back at the destination. The robot writes only if the version is the one it read, and it **counts the refusals**. The price fell on Lorena: three days of work and a list, at 07:00, of the rows the robot couldn't write. Someone has to recalculate them before 09:00, when the file goes to the bank. She asked, successfully, for a person from the office to help on those five days. The lock stayed where it was, with its sentence corrected: "prevents two robots at the same time; does not protect against the screen or any other program".

One message was missing. Lorena wrote to the same group that had received the 17 tickets: "The corrections had been saved. Our robot wrote over them. Zuleide told us in May, and we replied that the lock never failed."

::: exercicio The line that seems redundant
In a review, you see a version check being removed, with the reason "redundant, we already have the lock". The person proposing it has been on the team for two weeks. Write your comment, in up to six sentences.
:::
::: solucao
One version: "Good question, because the documentation really does suggest it's spare. The lock stops two robots at once, but it expires in 30 seconds and doesn't hold for the office screen, which writes to the same table. The check covers those two cases. Could you write a test in which the screen writes in the middle of the calculation? If it passes without this line, I'll approve the removal. Either way, let's correct the sentence in the documentation that led to this, and do put your name on the change."

**Marking, from 0 to 5.** Says **which** execution the line protects, and not only "it's safer" (2). Points out who else writes in the same place (1). Proposes a test that could prove the other person right (1). Repairs the source of the misunderstanding, without exposing whoever asked (1).
:::

**One step up.** A principal asks that every lock carry, on the same line, what it does **not** protect and who else writes to that data; and that removing a check require saying what takes its place. A director notices that the screen and the robot were born in two teams, paid for by two projects, on a table with no owner. She was the one who approved both budgets, a year apart, and neither form asked "who else writes here?".

## Replacing the lock with a fixed owner doesn't remove the lock

A common way out is not to compete: all the messages of account 17 go to the same consumer, which processes one at a time. No contention, no lock. It is a good design, and it reduces coordination a great deal.

This reading belongs to the lesson: the lock didn't vanish, it changed its name. Someone decides which consumer owns the partition, and changes that decision when it stops replying. That is a lease with an expiry. The old consumer may be frozen with half a message processed, and wake up after the change. The lesson's question comes back whole: who refuses its write? If the destination checks a unique key or a version, the change is safe. If the team trusted that "there is only one consumer", the defect is there, and is harder to see, because nobody wrote the word lock.

The real gain of a fixed owner is another: the change happens a few times a day, not at every operation. It reduces the frequency of the problem and the cost of coordination. It doesn't change what is needed at the destination.

# agora

The exercises climb from diagnosis to proof. Answer before opening the solution.

::: exercicio Efficiency or correctness
Classify each lock and say what would happen with two holders for a minute: (a) only one robot recalculates the cache of the home page; (b) only one robot sends the batch of charges to a partner company; (c) only one robot deletes temporary files more than 7 days old.
:::

::: solucao
(a) Efficiency. The cache is calculated twice, with the same result. A lock with an expiry will do.

(b) Correctness. Customers may be charged twice, and the effect is outside your database. The lock doesn't guarantee it. Give each charge an identity and ask the partner to refuse repeats. If they don't offer that, record the intention before sending and reconcile afterwards, because without help from the destination detection is what remains.

(c) Efficiency, for a reason worth noting: deleting what has already been deleted changes nothing. The operation is **idempotent**. Often, instead of protecting the operation with a lock, it can be rewritten until a repeat does no harm.
:::

::: exercicio The margin of the clock
A lease lasts 20 seconds at the service. The clocks vary by up to 2%. The service's reply may take up to 3 seconds. For how long can the holder consider itself the holder, counting from when it sent the request? And if a colleague counts from the receipt?
:::

::: solucao
From sending: $20 \cdot 0.98/1.02 \approx 19.2$ s. The delay of the reply is already inside that time, so a holder that waits 3 s for the reply has about 16 s of work.

From the receipt, with the same 19.2 s, it would stop about 22 s after sending, and the service may have released $20/1.02 \approx 19.6$ s after the grant. There would be more than 2 seconds with two holders, with no pause and no crash. The colleague would have to subtract the 3 s, which is only possible if that limit is guaranteed, and in practice it isn't.
:::

::: exercicio A lock in SQLite with a check at the destination
Write `acquire` and `write` with the database as the only judge. The token grows in the database, the write checks in a single command and the function says whether the holder lost its turn. Show A frozen, B taking over and A being refused. Time is a number passed to the function.
:::

::: solucao
```python rodar
import sqlite3

database = sqlite3.connect(":memory:")
database.executescript("""
    CREATE TABLE lock (name TEXT PRIMARY KEY, expires INTEGER, token INTEGER);
    CREATE TABLE report (day TEXT PRIMARY KEY, guard INTEGER, text TEXT);
    INSERT INTO lock VALUES ('nightly', 0, 32);
    INSERT INTO report VALUES ('2026-12-26', 0, '');
""")


def acquire(now, duration=30):
    with database:
        row = database.execute(
            "UPDATE lock SET expires = ?, token = token + 1 WHERE name = 'nightly' AND expires <= ? RETURNING token",
            (now + duration, now),
        ).fetchone()
    return row and row[0]


def register(token):
    with database:
        return (
            database.execute("UPDATE report SET guard = ? WHERE guard < ?", (token, token)).rowcount
            == 1
        )


def write(token, text):
    with database:
        return (
            database.execute("UPDATE report SET text = ? WHERE guard = ?", (text, token)).rowcount
            == 1
        )


a = acquire(now=0)
print("A:", a, register(a), "| B tries at 10 s:", acquire(now=10))
b = acquire(now=35)
print("B:", b, register(b), "writes:", write(b, "report by B"))
print("A wakes up and writes:", write(a, "report by A"))
print(database.execute("SELECT * FROM report").fetchone())
```

Three conditional commands do all the work, and each one returns whether it took effect. Since the lock and the report are in the **same** database, there is an honest question to ask: why not a single transaction, with no lock? If the calculation takes seconds, the transaction fits. The lock with an expiry is justified when the work takes minutes, and holding a transaction open for minutes would get in the way of the others.
:::

::: exercicio Two destinations
Show, with a sequence of at most six steps, that a token checked at each of two destinations doesn't guarantee that both end up with data from the same holder. Then propose a change that guarantees it, and say what it costs.
:::

::: solucao
(1) A takes 33. (2) A writes to destination X. (3) A freezes, B takes 34. (4) B writes to X and crashes. (5) A wakes up and writes to Y, which has never seen 34: accepted. (6) Nobody writes any more. X has data from B, and Y from A.

One change: B, before any write, registers 34 at **both** destinations, and only writes if both confirm. Then step 5 is refused. If B crashes after registering and before writing, X and Y are left with old data, perhaps from different holders, until a third holder completes the job. The cost is one more trip to each destination and the need for someone to finish the work. The guarantee obtained is "no old holder interferes", not "both change together". For that, a single record must be written that points to the versions of the two, and the pointer switched in one command.
:::

::: exercicio Qualifying question
Consider a destination that offers only "write" and "read", with no condition and no token, on a network with no time bound. A colleague proposes this protocol: the holder writes its name to a key, waits $\Delta$ seconds, reads the key and, if it still sees its own name, considers itself the holder. (a) Under what hypothesis about time does it guarantee exclusion on entry? (b) Show a run that breaks it without that hypothesis. (c) Relate it to Herlihy's hierarchy.
:::

::: solucao
(a) Suppose that every write is applied within $\Delta$ of the client having read the key as **empty**, and that only those who read it empty write. If A sees its own name after waiting $\Delta$, every write by someone who read the key empty before A's write has already been applied, and none beat A's. Whoever reads later will see the key taken and won't write. So only A enters. The hypothesis is a known bound for messages **and** pauses.

(b) B reads empty and freezes before writing. A reads empty, writes "A", waits $\Delta$, reads "A" and enters. B wakes up, writes "B", waits $\Delta$, reads "B" and enters. There are two holders. A's name was overwritten, and A has no reason to read again.

(c) The protocol tries to win a lock using only reads and writes. Herlihy shows that those registers are at the bottom of the hierarchy and can't build, without waiting, objects that test and set [@herlihy1991]. The way out in (a) escapes by buying a hypothesis about time. The other way out is a stronger destination, with a conditional write. They are the same two ways out as for the impossibility of consensus: more synchrony or a stronger object.
:::

## Research plan: do your pauses fit in your expiry?

A study of three to four weeks, with data that almost any team can produce.

- **Question.** In a real service, how often does the time between checking the lock and the destination applying the write exceed the time left on the expiry?
- **Method.** Record three instants on a monotonic clock: the sending of the lock request, the last check and the destination's confirmation. A helper process, which sleeps for 10 ms and measures how long it really slept, reveals pauses even with no lock in use.
- **Analysis.** Estimate the tail of the pauses and compare it with the model $(m/t)^a$ used in the expiry calculation. If the real tail is lighter, the risk was overestimated.
- **Threats.** Four weeks hold almost no rare events, which are the ones that matter. The helper process may be suspended differently from the main one. Test machines pause less.
- **Decision it changes.** If there is a single case above the expiry on a correctness lock, the check moves to the destination. If there is none, the conclusion is "not observed in $n$ uses", not "impossible". With zero cases in $n$ independent uses, the true rate may still be as high as about $3/n$ with 95% confidence, because $(1-3/n)^n \approx e^{-3} \approx 0.05$.

# lembrar

## What is left standing

1. The expiry trades the certainty of exclusion for the certainty of carrying on. No tuning undoes the trade.
2. The guarantee lives where the effect happens. Token, version and unique key are three ways for the destination to refuse.
3. A token only on the write protects those who **replace**. Those who read and then write must register first or write by version.
4. Order is needed when the destination only sees the write. Identity is enough when the holder registers first.
5. The token looks after one destination and one step. Several destinations and half-done work are other problems.

```svg alt="Staircase of four steps: nothing, lock with an expiry, token at the destination, conditional write with no lock. The last two are marked as a guarantee" legenda="Read from left to right. The height shows how much the result depends on luck with timing: the higher, the less luck. The steps with a white border are still right after a long pause."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="14" y="176" width="88" height="44" fill="#fb8b8b"/><rect x="108" y="136" width="88" height="84" fill="#facc15"/><rect x="202" y="92" width="88" height="128" fill="#34d399" stroke="#e6edf3" stroke-width="3"/><rect x="296" y="62" width="88" height="158" fill="#6aaeff" stroke="#e6edf3" stroke-width="3"/><g font-size="15" fill="#14181d" text-anchor="middle" font-weight="700"><text x="58" y="203">nothing</text><text x="152" y="166">lock with</text><text x="152" y="186">an expiry</text><text x="246" y="122">checked</text><text x="246" y="142">token</text><text x="340" y="92">version</text><text x="340" y="112">or key</text></g><text x="58" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle">repeats</text><text x="152" y="124" font-size="15" fill="#facc15" text-anchor="middle">saves work</text><text x="286" y="40" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">guarantee at destination</text></svg>
```

## What is still under discussion

::: aberto Correct leases without stopping the system
**The problem.** Leadership leases avoid consulting the majority at every read. Done badly, they allow stale reads.

**The state of play.** Davis and others report that known consensus implementations have lease bugs recorded since 2016 and still open in 2025, and propose a design in which the log itself serves as the lease [@davis2025, p. 1]. Another path is proof by machine: Grove, from 2023, presents itself as the first library of its kind to handle time-based leases together with crashes, changes of group and an unreliable network [@sharma2023, p. 1].

**How to investigate.** Choose an open lock library, write a model of it with clocks that run at different rates and search by machine for a run with two holders. **Threat:** the model may not be the code. **What would change the conclusion:** finding widely used implementations with no bug of this kind.
:::

::: aberto How much goes wrong in ordinary applications
**The problem.** We know that coordination made by hand goes wrong a great deal in open applications. We know less about the consequences in production.

**The state of play.** The study by Tang and others confirmed 33 problems with the projects' maintainers [@tang2022]. The abstract doesn't say how many caused anyone a loss.

**How to investigate.** Search public incident reports for those that mention an expired lock or two holders, and classify whether the lock was for efficiency or correctness and whether the destination checked. **Threat:** a discreet incident isn't published. **What would change the conclusion:** finding that most of the losses come from locks that stay **stuck**, not from doubled ones. That would support those who put progress first.
:::

::: limite What is the least information about failures
**The question.** If delays have no bound, exclusion with crashes requires some information about who failed. How much?

**What there is.** It is treated as theory by Delporte-Gallet and others in 2005, for messages [@delporte2005], and in 2021, for shared memory [@delporte2021]. In this research we only had access to the records of these works, so we don't summarise the results.

**How to investigate.** It is a topic for those who like proofs: read the two papers in order and ask what failure detector a cloud service actually offers. **What would change the practical conclusion:** a provider guaranteeing, by contract, that a machine declared dead sends nothing more. Switching off or isolating the old machine before handing over the lock seeks the same effect, and moves the problem to the guarantee of the isolation. Kleppmann warns of the opposite risk: badly designed, automatic shutdown can bring down both nodes [@kleppmann2017, p. 158].
:::

## Questions for reviewing a design with a lock

1. If two holders exist for a minute, what is lost? Write the answer next to the code.
2. Who refuses the latecomer: the lock service or the destination?
3. Does the work read before writing? Then where does the holder register?
4. Does the number go back to zero if the service restarts?
5. Does the program look at how many rows the write changed?
6. Can the lock be replaced by a unique key, a version or an operation that may repeat?

The sixth solves more cases than the other five, and removes a service from the list of dependencies.
