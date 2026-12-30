# ideia
## The promise holds for a session, not for the whole database
Requiring every read to see every write is expensive, as the lesson on replicas and lag shows. The way out in this lesson is to ask for less: each person sees a database that is coherent with **what they themselves did and saw**. Terry and others put it into words in 1994, in a mobile computing project at Xerox. They gave the name **session** to the sequence of reads and writes of an application and defined four guarantees that a session can ask for, each one separately [@terry1994, p. 140-141].

To state them precisely, we use two relations between operations. Write $a \to b$ when $a$ comes before $b$ in the same session. Write $a \Rightarrow r$ when read $r$ was answered by a copy that already had write $a$. Viotti and Vukolić restate the guarantees in this style when comparing dozens of consistency models [@viotti2016].

::: definicao The four session guarantees
- **Read your writes.** If $w \to r$, then $w \Rightarrow r$. What I wrote is visible to me.
- **Monotonic reads.** If $w \Rightarrow r_1$ and $r_1 \to r_2$, then $w \Rightarrow r_2$. What I have seen doesn't vanish.
- **Monotonic writes.** If $w_1 \to w_2$, every copy that has $w_2$ also has $w_1$, in that order.
- **Writes follow reads.** If $w_1 \Rightarrow r$ and $r \to w_2$, every copy that has $w_2$ also has $w_1$, in that order.
:::

**Notice who benefits.** The first two protect whoever is in the session. The last two protect everyone else: if Rosa corrects a record she has read, nobody will see the correction without the record. Terry and others stress this difference [@terry1994, p. 143].

None of the four promises the newest value. If Rosa's brother pays a bill at the same instant, she may not see it, and every guarantee is still being honoured.

## The token is a summary of what the session already knows
The number 8 returned in the example looks like a programming detail. It sums up a whole set. On a copy that applies changes in order, "I am at version 8" means "I have writes 1 to 8". Comparing two numbers amounts to asking whether one set contains the other. That is why the token fits in a few bytes.

::: teorema One number is enough when there is a leader and copies keep the order
Suppose a leader that numbers writes in order, and copies that apply that sequence with no gaps. The session keeps $m$, the largest among the numbers of its own writes and the positions of the copies that have answered it. A read is accepted only from a copy at position $p \ge m$, and afterwards $m$ becomes $p$. Then the session has all four guarantees.
:::
::: demonstracao
*Read your writes.* If the session wrote $w$ with number $n$, then $m \ge n$ from there on, because $m$ never decreases. The accepted copy is at $p \ge m \ge n$ and applies with no gaps, so it contains $w$.

*Monotonic reads.* The first read came from a copy at $p_1$, which contained exactly the writes up to $p_1$. After it, $m \ge p_1$. The second copy is at $p_2 \ge p_1$ and contains all of them.

*Monotonic writes.* The leader gives $w_2$ a higher number than $w_1$. A copy that has $w_2$ has all the earlier ones, $w_1$ included, and applied them in that order.

*Writes follow reads.* The copy that was read was at a position the leader had already reached, so $w_2$ gets a higher number than everything that was seen. The rest is as in the previous case.
:::

**The last two guarantees came for free.** They didn't use $m$: they came from the single leader and the order. In a system where any node accepts writes, all four take work, and the summary becomes a vector, with one number per node [@terry1994, p. 146]. This theorem is the lesson's own. It adapts to the single-leader case what Terry and others do with vectors.

```svg alt="Two boxes: in the first, I wrote 8 leads to reading from 8 on and I have seen 9 leads to reading from 9 on; in the second, writing 8 and then 9, or seeing 8 and writing 9, obliges every copy to have 8 before 9" legenda="On the left, what the session did. On the right, what must then hold. The two at the bottom apply on every copy, for everyone."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><rect x="8" y="30" width="384" height="108" rx="10" fill="none" stroke="#34d399" stroke-width="2" /><text x="20" y="22" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">protect you</text><rect x="8" y="176" width="384" height="108" rx="10" fill="none" stroke="#facc15" stroke-width="2" /><text x="20" y="168" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">protect everyone else</text><rect x="20" y="42" width="130" height="32" rx="6" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="85.0" y="63" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">I wrote 8</text><path d="M158 58H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 58l-9-6v12z" fill="#a9b7c6"/><text x="222" y="64" font-size="15" fill="#e6edf3" text-anchor="start">I read from 8 on</text><rect x="20" y="94" width="130" height="32" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="85.0" y="115" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">I have seen 9</text><path d="M158 110H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 110l-9-6v12z" fill="#a9b7c6"/><text x="222" y="116" font-size="15" fill="#e6edf3" text-anchor="start">I read from 9 on</text><rect x="20" y="188" width="130" height="32" rx="6" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="85.0" y="209" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">8, then 9</text><path d="M158 204H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 204l-9-6v12z" fill="#a9b7c6"/><text x="222" y="210" font-size="15" fill="#e6edf3" text-anchor="start">8 before 9</text><rect x="20" y="240" width="130" height="32" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="85.0" y="261" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">saw 8, write 9</text><path d="M158 256H206" stroke="#a9b7c6" stroke-width="3"/><path d="M212 256l-9-6v12z" fill="#a9b7c6"/><text x="222" y="262" font-size="15" fill="#e6edf3" text-anchor="start">8 before 9</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M158 58H206"/></circle></svg>
```

Together, the four guarantees amount to **causal consistency**: nobody sees an effect without seeing its cause. Viotti and Vukolić credit the result to Brzezinski, Sobaniec and Wawrzyniak [@viotti2016], and Bailis uses it to decide which guarantees survive a network partition [@bailis2015, p. 44]. The practical consequence is that returning and requiring one number, in a database with a single leader, buys one of the strongest forms of coherence that don't oblige you to wait for every copy.

## Thirty years of the same mechanism
The idea keeps coming back under different names, always because of the same annoyance.

- **1994.** Terry and others tell the case of Grapevine, a distributed mail system: people changed their password, tried to log in with the new one and sometimes heard "invalid password", because the server they reached hadn't received it yet [@terry1994, p. 142].
- **2006.** Daudjee and Salem call the defect a **transaction inversion**: the query made after the purchase sees the database from before the purchase. They propose guaranteeing the order within a session and not between sessions [@daudjee2006, p. 716].
- **2008.** PNUTS, at Yahoo, puts the mechanism in the interface: the write returns the version, and the "critical" read takes the lowest version accepted [@cooper2008]. It is this lesson's program, on a worldwide scale.
- **2019.** Zanzibar, at Google, uses an opaque token for permission decisions, and stores it next to the protected content [@pang2019, p. 35-36].
- **2020.** FlightTracker, at Facebook, turns the token into a set of writes per person, which travels with every query on a page [@shi2020, p. 407-408].
- **2026.** PostgreSQL 19 brings the `WAIT FOR LSN` command, which makes a copy wait until a given position in the log. The documentation mentions reading your own writes as a use for it [@pgwait].

## The authors disagree about what a session is
The guarantee holds "within the session". Everything depends on where the session begins and ends, and the authors answer in different ways.

| Authors | What the session is | Consequence |
|---|---|---|
| Terry and others, 1994 | an abstraction the application defines; in the password case it lasts as long as the account and survives logout and restart [@terry1994, p. 143] | someone has to keep the state for a long time |
| Vogels, 2009 | the context of access to storage; if it fails, another begins, and the guarantees don't carry over [@vogels2009] | a dropped connection wipes out the promise |
| Daudjee and Salem, 2006 | a label given to each transaction; one label for all gives the strong guarantee, one for each gives the weak one [@daudjee2006, p. 717] | the size of the session becomes a control to adjust |
| Shi and others, 2020 | the person, on any device; a read sees the writes of their requests that have **already finished** and those of the request itself [@shi2020, p. 409] | simultaneous requests from the same person don't see each other |

The last row deserves attention. The earlier definitions assume a sequence of operations, one after another. A real app fires off ten calls at once, on two devices. There is no "before" among them. Shi and others settled this by relaxing the promise to the point that developers already expected.

For Banco Alameda, the design question stops being "do we have read-your-writes?" and becomes "between what and what?". Between two screens on the same device, the app keeps the number. Between Rosa's phone and her laptop, someone on the server has to keep it.

## What doesn't replace the guarantee
- **A bound on age.** "Nothing older than 2 seconds is missing" still allows a payment made one second ago not to appear. Lyerly and others keep both promises together because neither contains the other [@lyerly2025, p. 189].
- **Idempotency.** It prevents the **same** intention from being carried out twice. A person misled by the screen creates a new intention.
- **Reading the newest value.** It contains the session's read guarantees, and costs the very wait you wanted to avoid.

# imagine
## What the club receipt teaches and what it hides
The story gets the central gesture right: whoever writes receives a number, and whoever reads shows it. The gatekeeper needn't ring anyone when his list has already gone past 8. Only doubt costs a phone call.

It hides three things. First, the gatekeeper compares numbers because there is **only one** office and it numbers in order. With two offices numbering on their own account, "8" wouldn't say whose it was. The receipt would have to carry both numbers.

Second, the story assumes that you keep the paper. If it stayed in another coat, the gatekeeper goes back to showing yesterday's list with complete confidence. In the system, the change of coat is the second device, the new tab, the reinstalled app.

Third, nobody asks what happens if the office burns down and reopens from the copy at the gate, which went up to 7. The next change will receive number 8, and your receipt will now point to someone else's change. The part that breaks on purpose returns to this case.

# preveja
## Four wrong predictions about your own write
**"With a second to spare, everyone can see it."** In 2010, on SimpleDB, the chance of reading the new value stayed around 33% until 450 milliseconds and passed 99% only after half a second. In 21 of the 258 measurement runs there were still stale reads after a whole second [@wada2011, p. 135-136]. The experiment used a single program that wrote and then read: exactly Rosa's case.

**"Whoever sees their own write doesn't go backwards either."** They are independent promises. The program below lists every history of a small session: one read, one write that receives number 2, and two more reads, each answered by a copy at any position. Someone else writes version 3.

```python rodar
from collections import Counter
from itertools import product

MINE = 2
tally = Counter()
for before, after, last in product((0, 1), range(4), range(4)):
    sees_own = after >= MINE and last >= MINE
    never_back = before <= after <= last
    tally[sees_own, never_back] += 1

for (own, forward), count in sorted(tally.items(), reverse=True):
    print(f"sees own write: {own!s:5}  never goes back: {forward!s:5}  {count:2} histories")
```

There are 2 histories in which Rosa sees her own payment in both reads and still sees time run backwards: first version 3, then version 2. Her payment is there, and her brother's deposit appeared and vanished. There are 10 in which time only moves forward and the payment is missing. A test that writes and reads once can't tell the four cases apart.

**"The same connection solves it."** It does for as long as the copy stays the same. TAO, at Facebook, relied on this: the write updated the caches on its way back, and each person was tied to one group of caches. The promise broke when the load balancer changed the route, when a cache went down before replication or when the query went to another system, such as a search index. With growth, each of those conditions became harder to maintain, and the design was replaced [@shi2020, p. 408].

**"It is too rare to matter."** That depends on what has already been done. In 12 days of requests to TAO, in 2015, only 0.00016% of the filtered vertex reads contradicted the person's own order [@lu2015, p. 8]. The system already protected whoever wrote. The rate measures what was left after the protection, and not what would happen without it.

# rodar
## What it costs to require the version
The program updated the copy on a line of our choosing. In production the change arrives when it arrives, and the policy decides who waits. Compare three: read without requiring anything, sleep for a fixed time, or require the version with a ceiling on the wait and divert to the write side when the ceiling runs out.

Let $X$ be the time the write takes to appear on the copy, and $s$ the time between writing and reading. Write $G(t) = \Pr[X > t]$ for the chance that the write is still missing $t$ seconds later. With ceiling $T$:
- requiring nothing, the chance of a stale read is $G(s)$;
- requiring the version, the chance of diverting to the write side is $G(s + T)$, and no read is stale;
- the wait is $X - s$, cut off at zero below and at $T$ above.

The mean of a variable between 0 and $T$ is the area under the curve of the chance that it exceeds each value. So
$$ E[\text{wait}] = \int_0^T \Pr[X - s > u]\,du = \int_s^{s+T} G(t)\,dt $$
The average wait is the area under the lag curve between the moment of the read and the ceiling. This form works for any distribution, including the one you measure.

The program uses an invented lag with a body and a tail: 98% of writes appear in 0.1 seconds on average, and 2% take 5 seconds on average. Rosa returns to the screen 0.2 seconds after paying.

```python rodar
import math

fast, slow, slow_share = 0.1, 5.0, 0.02


def still_missing(t):
    return (1 - slow_share) * math.exp(-t / fast) + slow_share * math.exp(-t / slow)


def average_wait(start, ceiling):
    body = (1 - slow_share) * fast * (math.exp(-start / fast) - math.exp(-(start + ceiling) / fast))
    tail = slow_share * slow * (math.exp(-start / slow) - math.exp(-(start + ceiling) / slow))
    return body + tail


start = 0.2
print(f"no version required: {still_missing(start):.1%} of reads are stale")
print(f"fixed pause of 1 s: 1000 ms of waiting, {still_missing(start + 1):.1%} stale")
for ceiling in (0.1, 0.3, 1.0):
    print(
        f"version, ceiling of {ceiling} s: {average_wait(start, ceiling) * 1000:4.1f} ms of waiting, "
        f"{still_missing(start + ceiling):.1%} go to the write side, 0 stale"
    )
```

```svg alt="Three policies: no version required, zero wait and 15.2% stale; fixed pause, 1000 milliseconds and 1.6% stale; version with a ceiling, 18.2 milliseconds and none stale" legenda="Blue bars, how long people wait. Red bars, how often they are misled. Only the third row keeps both short; its price is the 2.5% that divert to the write side."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="150" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">average wait</text><text x="280" y="24" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">stale reads</text><text x="12" y="66" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">no demand</text><text x="12" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">reads at once</text><rect x="150" y="48" width="3" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="86" font-size="15" fill="#6aaeff" text-anchor="start">0 ms</text><rect x="280" y="48" width="82.08" height="18" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="280" y="86" font-size="15" fill="#fb8b8b" text-anchor="start">15.2%</text><path d="M12 97H388" stroke="#2b3947" stroke-width="1.5"/><text x="12" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">fixed pause</text><text x="12" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">1 second</text><rect x="150" y="110" width="120.0" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="148" font-size="15" fill="#6aaeff" text-anchor="start">1000 ms</text><rect x="280" y="110" width="8.64" height="18" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="280" y="148" font-size="15" fill="#fb8b8b" text-anchor="start">1.6%</text><path d="M12 159H388" stroke="#2b3947" stroke-width="1.5"/><text x="12" y="190" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">version</text><text x="12" y="210" font-size="15" fill="#a9b7c6" text-anchor="start">0.3 s ceiling</text><rect x="150" y="172" width="3" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="150" y="210" font-size="15" fill="#6aaeff" text-anchor="start">18.2 ms</text><rect x="280" y="172" width="3" height="18" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="280" y="210" font-size="15" fill="#34d399" text-anchor="start">0%</text></svg>
```

Three readings of these numbers. The fixed pause costs everyone 1,000 milliseconds and still leaves 1.6% of stale reads: it pays the most and doesn't deliver the guarantee. Requiring the version with a ceiling of 0.3 seconds costs 18.2 milliseconds on average, because nearly everyone carries on as soon as the copy arrives. And raising the ceiling from 0.3 to 1 second only cuts the diversion from 2.5% to 1.6%, because what is left is tail, and a tail isn't beaten by waiting a little longer.

## How much work goes back to the write side
The diversion has to fit into the main database. The number of reads a second that go back is a product:
$$ \text{diverted} = R \times f \times G(s + T) $$
where $R$ is the read rate and $f$ the fraction made by people who have recently written. With 20,000 reads a second, 5% of them right after a write and the 2.5% from the table, 25 a second go back. On the day the copy stops, $G$ is 1, and all 1,000 go back. The second number is the one that sizes the limit on diversions.

There is a public measurement of these fractions. In FlightTracker, 0.2% of TAO reads carry a non-empty token, and 3% of those concern changes that haven't yet arrived through replication [@shi2020, p. 419]. Multiplied, about 6 reads in every 100 thousand need something beyond the local copy. This multiplication is the lesson's own. The value comes from a social network in which nearly every read is of what others wrote. In a bank, $f$ tends to be larger.

## The same program, now with a real database
PostgreSQL 19 brings both halves of the mechanism. The passage below is for reading and wasn't executed here: it needs a leader and a copy. The `LSN` is the position in the log, the number 8 of the story.

```sql
-- on the leader, after the payment has been committed
UPDATE account SET balance = balance - 40 WHERE id = 7;
SELECT pg_current_wal_insert_lsn();

-- on the copy, before the query
WAIT FOR LSN '0/0306EE20' WITH (TIMEOUT '300ms', NO_THROW);
SELECT balance FROM account WHERE id = 7;
```

The answer to `WAIT` is a text: `success`, `timeout` or `not in recovery`. With `NO_THROW`, an expired deadline does **not** become an error, and the program has to look at the answer before trusting the query that follows [@pgwait]. Whoever forgets this check goes back to the first row of the table, with an extra 0.3 seconds of delay.

# linhas
## The number has to be born in the right place
In the program, `write_side["version"] += 1` and the deduction from the balance look like two loose lines. The theorem in the first part holds only if they are a single thing. There are two classic failures here.

The first is to generate the number **before** committing. If the session receives the log position at an instant earlier than the commit, a copy may reach that position without having the payment. The read passes the test and comes back stale. PostgreSQL's documentation requires the stored position to be at the end of the commit or after it [@pgwait]. That is why the example asks for the position after the `UPDATE` has been committed.

The second is to treat the number as a time. Clocks on different machines disagree, and the comparison loses its meaning. A time only works as a token when the system controls the clock error. That is what Zanzibar does, relying on a global time service, and even so it hands its users an **opaque** value, so that nobody makes up times of their own [@pang2019, p. 36].

Hiding the content has another advantage. Whoever receives an opaque token can only give it back. The format can change from number to vector without any screen being rewritten. FlightTracker changed its format 22 times in production [@shi2020, p. 418].

## Per account, per part or for the whole database
The example uses one version per account. The log position is one version for the whole database. Both are correct, and they charge different prices.

| The number covers | Size of the token | When a copy is refused without need |
|---|---|---|
| one account | grows with the accounts touched | never |
| one part of the database (a shard) | one number per part touched | when something from **another** account in the same part is missing |
| the whole database | one number | when anything at all is missing, from anyone |

It is the difference between the copy's lag and the key's lag, seen in the lesson on replicas. If the copy is 10 seconds behind and Rosa changed only her address, a token for the whole database also refuses the statement query. Shi and others ruled out global numbers for this reason: with the copy a few seconds behind, no read could be served locally [@shi2020, p. 409].

With more than one part, the token is a list of pairs. Joining two tokens means keeping the higher number for each part, and a copy will do when it covers **all** the pairs required.

```js rodar
const join = (a, b) => {
  const r = { ...a };
  for (const [part, n] of Object.entries(b)) r[part] = Math.max(r[part] ?? 0, n);
  return r;
};
const covers = (copy, required) =>
  Object.entries(required).every(([part, n]) => (copy[part] ?? 0) >= n);

const phone = { accounts: 8, cards: 3 };
const laptop = { accounts: 6, limits: 2 };
const session = join(phone, laptop);
console.log("session:", session);

const copies = {
  A: { accounts: 9, cards: 2, limits: 5 },
  B: { accounts: 8, cards: 3, limits: 2 },
};
for (const [name, copy] of Object.entries(copies)) {
  console.log(name, "everything:", covers(copy, session), "| accounts only:", covers(copy, { accounts: session.accounts }));
}
```

Copy A has more news on accounts and is behind on cards, so it won't do for a screen that shows everything. For a screen with accounts only, it will. Cropping the token to what the query touches is what makes the scheme cheap [@shi2020, p. 415].

::: lema Joining tokens never loses a guarantee
Let $a \sqcup b$ be the token with the higher number for each part. A copy covers $a \sqcup b$ if and only if it covers $a$ and covers $b$. The order and repetition of joins don't change the result.
:::
::: demonstracao
In each part $i$, the copy is at $p_i$. Covering the join is $p_i \ge \max(a_i, b_i)$, which is the same as $p_i \ge a_i$ and $p_i \ge b_i$. Since this holds in every part, the first claim follows. The maximum is commutative, associative and unchanged by repeating a term, and this carries over to the join part by part.
:::

**This lemma is what lets you err on the safe side.** Messages out of order, repeated, from different devices: joining everything gives the same token. And a token that requires **too much** costs only waiting. One that requires too little breaks the promise.

## The read returns a number too
This lesson's program keeps only the version of the write. In order not to go backwards, the session also has to keep the position of the copy that answered. Terry and others show a shortcut and its price. Ideally the copy would return only the writes that influenced the answer. As that is hard to work out, it returns its own whole position. The guarantee holds, and the session becomes more demanding than it needed to be [@terry1994, p. 146].

The effect shows in use. Rosa reads once from the copy that is furthest ahead, and her token jumps to that copy's position. From then on, copies that are slightly behind are refused, although nothing in Rosa's account has changed. Someone who only reads begins to pay for waits caused by other people's writes. There are three answers, and none is universal: numbers per part, to limit the contagion; guaranteeing only your own writes, and accepting that the rest wavers; or preferring the same copy for as long as it answers, since the last copy used is always acceptable [@terry1994, p. 147].

## Where to keep the token
```svg alt="Four frames, one inside another: screen, app, session on the server and service per person, from smallest to largest" legenda="The further out the token is kept, the more places it covers, and the further it is from whoever asks."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="10" width="384" height="240" rx="12" fill="#17202c" stroke="#c084fc" stroke-width="2" /><text x="200" y="40" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">service, per person</text><rect x="30" y="60" width="340" height="178" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="200" y="90" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">session on the server</text><rect x="52" y="110" width="296" height="116" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="200" y="140" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">app: one device</text><rect x="74" y="160" width="252" height="54" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="200" y="190" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">screen: one tab</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M100 192V34"/></circle></svg>
```

| Place | Covers | Fails when |
|---|---|---|
| the screen's memory | one tab | the page is reloaded |
| cookie or app storage | one device | the person changes device |
| session on the server | the devices attached to it | the session expires or fails |
| dedicated service, per person | every device and internal service | the service goes down |

The dedicated service adds a decision about order. FlightTracker stores the person's token **before** confirming the write to them. If that step fails, the application receives an error, even though the data is already in the database. The authors call this an unacknowledged success and accept it because the promise holds only for writes the person knew had worked [@shi2020, p. 414].

::: limite Unacknowledged success and money
In a social network, a post that gave an error and turns up later is an annoyance. In a payment, it is the door to duplication: the person sees the error and tries again. At Banco Alameda, FlightTracker's design needs the idempotency key at its side. The repeated attempt carries the **same** key, because it is the same intention.
:::

The token also has to shrink, or it grows for ever. The trick is to combine two guarantees. If no copy more than 60 seconds behind answers reads, a write made 61 seconds ago is in all those that do, and can leave the token [@shi2020, p. 413].

::: teorema A bound on age allows you to forget
If every copy that answers contains the writes committed up to $t - L$, removing from the token the writes committed before $t - L$ doesn't break read-your-writes.
:::
::: demonstracao
Let $w$ be a write of the session, committed at $c$, and $r$ a read at instant $t$. If $c \le t - L$, the copy that answers contains $w$ by hypothesis, whether or not $w$ is in the token. If $c > t - L$, the write is still in the token, and the read is accepted only from a copy that contains it. With clocks that differ by up to $\varepsilon$, replace $L$ with $L + \varepsilon$ when forgetting.
:::

**The hypothesis is a strong one.** It obliges you to take out of rotation any copy that has gone past the limit, a decision from the lesson on replicas. The authors record that this part wasn't yet in all their systems and that, in the tail of the lag, the promise could fail [@shi2020, p. 419].

## Waiting on the copy has rules of its own
`WAIT FOR LSN` looks like a detail of syntax, but the documentation spends several paragraphs on one risk: the session waits for the copy to move forward, and the copy doesn't move because of that very session. An open query holds an old snapshot of the data, and that snapshot can block the replay of the log. So the command is refused inside a function, with an open snapshot, or while holding a lock if the position hasn't been reached. The recommendation is to issue it outside a transaction or as its first command [@pgwait].

The rule applies beyond PostgreSQL. **Wait first, then open whatever depends on the wait.** A service that takes a connection from the pool, opens a transaction and then waits for the copy can run out of connections exactly when the copy lags.

## The cache repeats the problem, with one more race
Between the screen and the copy there is usually a cache. Clearing the item when the data changes seems enough. The order of events can mislead: a slow read fetches the old value, the payment goes in and clears the cache, and only then does the slow read store what it had fetched.

```svg alt="Sequence: the slow read takes version 7 from the database; the database writes 8 and clears the cache; the slow read stores 7 in the cache, which goes out of date" legenda="Time runs from top to bottom. The clearing arrives before the value it should have cleared."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="8" y="8" width="116" height="30" rx="6" fill="#c084fc" stroke="none" stroke-width="2" /><text x="66" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">slow read</text><path d="M66 38V262" stroke="#c084fc" stroke-width="2" stroke-dasharray="4 5"/><rect x="142" y="8" width="116" height="30" rx="6" fill="#34d399" stroke="none" stroke-width="2" /><text x="200" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">database</text><path d="M200 38V262" stroke="#34d399" stroke-width="2" stroke-dasharray="4 5"/><rect x="276" y="8" width="116" height="30" rx="6" fill="#facc15" stroke="none" stroke-width="2" /><text x="334" y="28" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">cache</text><path d="M334 38V262" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><path d="M200 74H72" stroke="#c084fc" stroke-width="3"/><path d="M66 74l9-6v12z" fill="#c084fc"/><text x="133.0" y="65" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">reads 7</text><rect x="148" y="94" width="104" height="30" rx="6" fill="#1c3a30" stroke="#34d399" stroke-width="2" /><text x="200" y="114" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">writes 8</text><path d="M200 156H328" stroke="#34d399" stroke-width="3"/><path d="M334 156l-9-6v12z" fill="#34d399"/><text x="267.0" y="147" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">clears</text><path d="M66 206H328" stroke="#fb8b8b" stroke-width="3"/><path d="M334 206l-9-6v12z" fill="#fb8b8b"/><text x="133" y="197" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">stores 7</text><rect x="282" y="226" width="104" height="30" rx="6" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" /><text x="334" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">7, old</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M66 206H326"/></circle></svg>
```

```python rodar
database = {"version": 7, "balance": 100}
cache = {}


def slow_read():
    seen = dict(database)
    yield "read version " + str(seen["version"]) + " from the database"
    cache["plain"] = seen
    if seen["version"] >= cache.get("minimum", 0):
        cache["versioned"] = seen
    yield "stored in the cache"


reading = slow_read()
print(next(reading))
database.update(version=8, balance=60)
cache.pop("plain", None)
cache["minimum"] = 8
print("payment written and cache cleared")
print(next(reading))
print("plain cache:", cache.get("plain"))
print("versioned cache:", cache.get("versioned", "empty, the next read goes to the database"))
```

The plain cache was left with version 7 after being cleared, and will keep it until it expires. Nothing in the next clearing repairs this, because the clearing for this payment has already gone by. The cache with a minimum version refused the old value.

Nishtala and others describe the same defect in the use of memcached at Facebook, under the name of stale set, and the remedy by **lease**: whoever finds the cache empty receives a ticket, and clearing invalidates the tickets outstanding. Whoever returns with an expired ticket can't store anything [@nishtala2013, p. 388]. The lease uses one ticket per miss, and the minimum version uses one number per change. Both settle the race. Only the minimum version also answers the question "does this value already include my payment?".

There is a third question too, that of coherence between items: do the balance and the list of entries read from the cache belong to the same instant? Ports, in a doctoral thesis at MIT, built a cache that guarantees this, with snapshots that are slightly old and coherent, and measured performance within 5% of a cache without the guarantee [@ports2012]. Coherence between items and seeing your own payment are different purchases. A coherent snapshot from five seconds ago adds up correctly and doesn't have the payment.

The HTTP standard helps less than it seems. A cache must invalidate the target address when a write passes **through it** successfully, and whoever asks can suggest a maximum age, but caches aren't obliged to honour that request [@rfc9111]. The standard speaks of age and has no field for "this version or newer". In that case the token has to go in the address or in a header of the application's own.

# quebre
## Sleeping for a second is a bet; paying twice is the loss
The short part showed the stale read after the fixed wait. The damage comes later. Whoever sees the old balance makes a decision based on it. The idempotency key protects against repeating the same call, and not against a new decision taken in front of a wrong screen.

Schultz and others, explaining MongoDB's options, use a similar case in a social network: losing a short post is acceptable, because the person writes it again, but posting twice is bad. The recipe they suggest is to read with causal consistency, so that the person knows for certain whether the post went in [@schultz2019, p. 2074]. The reason is instructive: the guarantee is there so that people can **decide well**, more than to show a handsome number.

## The guarantee the network can take away
There is a limit that no design gets round.

::: teorema Read-your-writes doesn't go with always answering
If every reachable copy must answer reads and writes even when cut off from the others, and the person can move from one copy to another, then read-your-writes can't be guaranteed.
:::
::: demonstracao
Two copies, A and B, are separated by a network cut. Rosa reaches A and writes $w$. By hypothesis, A has to accept without talking to B. Then Rosa's network changes, and she reaches only B, which is still cut off from A. The read arrives at B, which doesn't have $w$ and has no way of knowing about it. If it answers, the guarantee is lost. If it waits, it no longer always answers.
:::

The argument comes from Bailis and others, who give the name **sticky availability** to the middle ground: the guarantee becomes possible again if the person can go on talking to the same copy [@bailis2013, section 5.1.3]. The token doesn't cancel the theorem. It changes what happens in the worst case: instead of answering wrongly in silence, copy B **knows** that it can't answer, and the screen shows "updating". Terry and others already said as much when defining "guarantee": either the system honours it, or it reports that it can't [@terry1994, p. 141].

Diverting to the write side doesn't escape either. If Rosa can't reach the leader, for her it doesn't exist.

## After a change of leader, 8 may be something else
The numbering assumes one leader. When it goes down and a copy takes over, the writes that hadn't arrived are lost, and the new leader **reuses** the numbers. Rosa's token now points to someone else's write.

```python rodar
leader = [(1, "transfer 10"), (2, "transfer 15"), (3, "Rosa pays 40")]
copy = leader[:2]
token = leader[-1][0]
print("Rosa received token", token)

leader = copy + [(3, "Davi pays 5")]
current = leader[-1][0]
print("number only:", "satisfied" if current >= token else "late", "|", leader[-1][1])

token_era, current_era = 1, 2
if current_era != token_era:
    print("with the era: the token belongs to another leader, check the write side")
```

```svg alt="Two logs that match up to position 2; in era 1 position 3 is Rosa's payment, dashed; in era 2 position 3 is Davi's payment" legenda="The first two positions were inherited. Rosa's token 3, compared by number alone, points to Davi's payment."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">era 1, old leader</text><text x="16" y="136" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">era 2, new leader</text><rect x="16" y="38" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="53" y="72" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="98" y="38" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="135" y="72" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">2</text><rect x="180" y="38" width="200" height="54" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="204" y="72" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><text x="296" y="71" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Rosa pays 40</text><rect x="16" y="148" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="53" y="182" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="98" y="148" width="74" height="54" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="135" y="182" font-size="20" fill="#14181d" text-anchor="middle" font-weight="700">2</text><rect x="180" y="148" width="200" height="54" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2" /><text x="204" y="182" font-size="20" fill="#c084fc" text-anchor="middle" font-weight="700">3</text><text x="296" y="181" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">Davi pays 5</text><path d="M172 34V206" stroke="#facc15" stroke-width="3"/><text x="172" y="228" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">cut: 2</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">same number, different writes</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M94 94V146"/></circle></svg>
```

The system answers "satisfied", and Rosa's payment isn't there. It is the worst failure in this lesson, because the protective mechanism states that all is well.

The documentation of `WAIT` gives explicit warning of this: the command compares only the number of the position and doesn't know which **timeline** it came from, and an application that needs that certainty has to check for itself [@pgwait]. The remedy is for the token to carry a pair, the leader's era and the position. Different eras can't be compared with "greater than": the old pair calls for a check on the write side. This is a good reason to confirm that the payment exists by its key, and not only by its position.

## The promise stops at the service boundary
Rosa's case has one person and one database. Three situations escape it.

**Someone else was told.** Rosa makes a transfer, and her brother receives a notification. He opens the screen, and his copy doesn't have the deposit yet. The token is with Rosa. In FlightTracker, the notification carries the token of whoever wrote, and without it 0.5% of these reads would be stale [@shi2020, p. 417-419].

**The permission changed before the content.** Rosa removes a former employee's access and then publishes a document in the folder. If the check uses the old list with the new document, that person reads what they shouldn't. The authors of Zanzibar call this the new enemy problem, and the solution is to store the token **next to the document**: whoever checks access requires a list at least as fresh as the content [@pang2019, p. 35-36]. Here the stale read is a security failure. TAO dealt with such cases by sending critical reads, such as those for authentication, to the main region [@bronson2013, p. 55].

**A background job carries on the task.** A request writes and schedules the sending of a receipt, which runs on another machine and reads from another copy. The Skybridge paper reports an outage in which asynchronous actions couldn't see the data of the original request, retried in bulk and clogged the queues [@lyerly2025, p. 187]. The token has to travel in the job's message.

## What practice revealed afterwards
Shi and others tell of two surprises that no theoretical paper had foreseen.

The first is **identity**. Knowing whose token it is was harder than they expected: there are calls before login, after logout, and people who manage business accounts [@shi2020, p. 419]. In a bank there is the person, the attorney, the joint account and the manager. To which session does a payment made by the attorney belong?

The second is that the guarantee became a **fault detector**. Before it, a stale read could always be passing lag. With it, a single stale read is a proven error. That is how permanent inconsistencies came to light in caches, indexes and even in the database's replication, hidden until then among the passing ones [@shi2020, p. 419].

::: limite What weighs against these studies
FlightTracker, Skybridge, TAO and Zanzibar were described by those who built them, in companies with thousands of machines and far more reads than writes. The authors themselves warn that the cost pays off only when one token serves many queries on the same page [@shi2020, p. 419]. Daudjee and Salem's result, that the guarantee per session costs almost the same as none, comes from **simulation**, with five runs per point and a synthetic workload [@daudjee2006, p. 722]. And nobody, among the works read for this lesson, measured the person: how many pay again on seeing the old balance, or what they understand by "updating".
:::

A similar question appears outside the large companies. Costa, in a master's dissertation at the University of Fortaleza, in Brazil, deals with replicated databases on mobile networks with intermittent connection, where people read and write at any copy, and proposes a protocol with no single point of failure that lets the person choose the isolation level [@costa2010]. It is the 1994 scenario with other equipment, and it is still current for anyone who pays on a bus with a poor signal.

## "It worked here": what five tests are able to say
A stale read only becomes a proven defect if somebody believes the person who saw it. The veterinary hospital, the people and the numbers in this scene are fictional.

The ticket goes round three times:

**Gislaine, night assistant:** I recorded Bidu's medicine at 2.10, opened the chart in the room next door and it was not there. I recorded it again. Now there are two doses on the chart, and I gave one.

**Ramiro, support:** Tested five times, saved and appeared every time. Not reproduced. Advise user not to click twice.

**Gislaine:** I did not click twice.

Ramiro was careful. He repeated the test five times, which many people do not do. What is missing is the question of what five passes prove. Use the invented delay law from the "Watch it run" part: 98% of writes appear in 0.1 seconds on average, and 2% take 5 seconds on average. The tester opens the chart about 2 seconds after saving.

```python rodar
from math import exp


def missing(t):
    return 0.98 * exp(-t / 0.1) + 0.02 * exp(-t / 5)


chance = missing(2)
print(f"one attempt sees the defect: {chance:.1%}")
print(f"five tests see nothing:      {(1 - chance) ** 5:.0%}")
visits = 400
print(f"cases a night in {visits}:         {visits * chance:.1f}")
```

With the defect **present**, five tests come out clean 93% of the time. And in 400 returns to a chart each night, it shows up about five times. Ramiro's test hardly tells the two worlds apart. What is more, he saved and read on the same computer, and Gislaine changed rooms. If the room next door reads from another copy, the two of them did not even run the same experiment.

Mona Erfani Joorabchi and colleagues gathered 32,000 reports marked as not reproducible, from six software repositories. They were 17% of all reports, on average. Of those that were eventually fixed, the authors looked at 120, and 66% had indeed been reproduced at some point [@joorabchi2014]. We read the abstract, and it deals with reports among developers, and not with support for a clinic. For this scene, we take a modest reading: **"not reproduced" describes the test, and not the person who reported it**.

### Who has to prove what
Gislaine answers for the dose. At 7 am, the morning vet saw two lines with her name and asked, in front of the dog's owner, whether she had given double. She had not. The chart said she had, and her word was worth less than the chart.

Ramiro closes 40 tickets a day and is measured on it. Last year, most of the doubled records really were double clicks. His hypothesis came from real cases.

Noêmia coordinates the clinic. Her fear is the night when somebody does **not** record again, trusts the empty chart and gives another dose. There is a grave precedent in human medicine. In the accidents with the Therac-25 radiotherapy machine, in the 1980s, a software error made the screen indicate that the dose had not been delivered. The operator repeated it, and the dose had already gone out [@elish2019, p. 51]. The cause was different, and so was the harm. The shape is the one in this lesson: the screen says it did not happen, and a responsible person acts accordingly.

### What to do until the guarantee arrives
The full guarantee, with the version returned by the command and required on every screen, takes six weeks. Until then, there are three possible answers.

- **Paper beside the computer.** It works tomorrow. It takes time from somebody who is already alone at night, and creates a third place to check.
- **Block a second identical dose within four hours.** It prevents the doubled line. And it stops the assistant on the day a second dose really is needed.
- **Ask instead of blocking.** Saving answers at once with the chart already updated. A second identical dose, checked against the write database, opens a question: "you recorded this dose at 2.10. Is this another one?".

Noêmia chose the third. It costs one more read on the write side per dose, and one more tap for whoever really is giving a second. And it leaves a gap, which she had written into the notice for the night shift: anyone who only **opens** the chart in another room may still see it out of date for a few seconds. The ticket was reopened, with a new field for support: "which computer saved, which one read, and how long afterwards?".

That left Bidu's chart. The second line was cancelled, with the reason: "record repeated because of screen delay; one dose given". And Ramiro wrote to Gislaine.

::: exercicio Reopen a ticket you closed wrongly
You answered "not reproduced" and now know that your test could not have seen the defect. Write the message to the person who reported it, in up to five sentences.
:::
::: solucao
One version: "Gislaine, I have reopened your ticket. What you reported was right: the room next door reads from a copy that is sometimes late, and I tested on the same computer. I also suggested you had clicked twice, with no way of knowing, and I take that back. Bidu's chart now shows a single dose. From today, the screen asks before saving a second one; if a chart looks empty again, send me the room and the time."

**Marking, from 0 to 5.** Says clearly that the report was right (1). Explains why the test did not see it (1). Takes back the assumption about the person, and not only the diagnosis (1). Repairs the record that stood against her (1). Asks for the data that helps next time, without handing her the work of proving it (1). Lose a mark for "we apologise for any inconvenience".
:::

**One step up.** A principal counts how many tickets were closed as "not reproduced" in the last three months and searches them for the words "vanished", "came back" and "doubled". It is a cheap measure of stale reads, and it has already been paid for. A director realises that a target of tickets closed per day taught the team to end a doubt at the very point where it gets expensive. What she measures in support decides whom the company believes.

# agora
## Exercises, from the app screen to the proof
Try them before opening the solution. The numbers are invented.

::: exercicio What the screen accepts
Rosa's app has written version 8 and has already shown version 9. Replies arrive in this order, with versions 7, 8, 9, 11 and 10. Which does the screen show? Which guarantee does each refusal protect?
:::
::: solucao
It shows 9 and 11. Version 7 fails both guarantees: it doesn't have her write and it is earlier than what she has seen. Version 8 has the write, and would be a step back from 9. Version 10 arrives after 11 and would also be a step back. The repeated 9 can be accepted, because the guarantee forbids going back and allows staying put.
:::

::: exercicio Sizing the wait and the diversion
The copy's lag is exponential with a mean of 80 milliseconds. People return to the screen 50 milliseconds after writing. The ceiling is 200 milliseconds. Work out the chance of a stale read with no token, the fraction diverted and the average wait. With 8,000 reads a second, 10% of them right after a write, how many are diverted a second? And with the copy stopped? The leader has room for 300.
:::
::: solucao
With $G(t) = e^{-t/80}$, in milliseconds: with no token, $G(50) = 53.5\%$ of the reads are stale. $G(250) = 4.4\%$ are diverted. The average wait is the area between 50 and 250, that is, $80\,(0.5353 - 0.0439) = 39.3$ milliseconds.

There are 800 reads a second right after a write. On a normal day 35 are diverted. With the copy stopped, all 800 are, and the leader only has room for 300. The limit on diversions has to exist and to be below 300. The other 500 receive "updating", with the payment confirmed on the screen, which doesn't depend on the balance.
:::

::: exercicio A history that breaks only one
Write the shortest history of a session that respects read-your-writes and violates monotonic reads. Then one that does the opposite. Use $w_n$ for the write with number $n$ and $r[p]$ for a read answered at position $p$.
:::
::: solucao
Violates only monotonic reads: $r[1],\, r[0]$. The session has no write, so there is nothing to demand of the first guarantee. Two reads are the fewest possible, because going back needs a before and an after. If the history has to contain a write: $w_2,\, r[3],\, r[2]$.

Violates only read-your-writes: $w_2,\, r[1]$. There is a single read, and with one alone nobody goes back. A test that makes one write and one read will never find the first defect.
:::

::: exercicio Choosing the place for the token
For each case, say where to keep the token and what happens if it is lost: (a) the balance screen right after the payment, on the same device; (b) Rosa pays on her phone and opens her laptop; (c) the manager opens Rosa's account at her request, over the phone; (d) the receipt sent by email, generated in the background.
:::
::: solucao
(a) In the app. If the app restarts, the first read may be stale; keeping it in the device's storage solves that. (b) On the server, per person. If the service fails, there are two choices: show the balance with the time of the data, or refuse. (c) The manager is in another session. Rosa can read out the payment number, and the manager's screen looks up **that payment** on the write side, instead of waiting for the copy's balance to be good enough. (d) In the message that schedules the job. If it is lost, the job should read from the write side: it runs once and has nobody waiting, so it can pay the price.
:::

::: exercicio Surviving a change of leader
The token becomes the pair (era, number). At each change, the new leader publishes the **cut**: the last position it inherited from the previous era. Define when a copy in the current era can answer "contained", "late" or "lost", and prove that no "contained" answer is false. Assume that cuts are never deleted and that every copy that answers has already discarded whatever went past the cut.
:::
::: solucao
Let the token be $(e, n)$, the current era $E$ and the cut of each era $i < E$ be $k_i$. If $n > k_i$ for some $i$ with $e \le i < E$, the answer is "lost". Otherwise it is "contained" when the position $p \ge n$, and "late" in the remaining cases.

*Proof.* Write $w$ was made in era $e$, at position $n$. I claim that, if $n \le k_i$ for every $i$ from $e$ to $E-1$, then $w$ occupies position $n$ in the sequence of era $E$. By induction: it holds in era $e$, by definition. If it holds in era $i$, the leader of era $i+1$ inherited exactly the positions up to $k_i$ of the sequence of era $i$, and since $n \le k_i$, it inherited $w$ at position $n$. Inherited positions aren't rewritten, so it holds in era $i+1$. A copy in era $E$ at $p \ge n$ has applied every position up to $p$, and $w$ among them.

*The other side.* If $n > k_i$ at the first change where this happens, $w$ existed in the sequence of era $i$ and wasn't inherited. Anything at position $n$ from then on is another write. "Lost" is true, unless someone has redone it under another number. That is why the message to the person comes from a search by the payment's key.

```python rodar
cuts = {1: 7, 2: 12}
CURRENT_ERA = 3


def status(era, number, position):
    for e in range(era, CURRENT_ERA):
        if number > cuts[e]:
            return "lost in the switch, tell the person"
    return "contained" if position >= number else "late, wait"


for token in ((1, 7), (1, 8), (2, 10), (3, 15), (3, 18)):
    print(token, status(*token, position=15))
```
:::

::: exercicio A checker of histories
Write a program that receives the record of a session's operations, with the version seen in each read, and points out violations of the two read guarantees. Use it to show that the answer depends on who the session is. What does a clean result prove?
:::
::: solucao
```python rodar
history = [
    ("phone", "write", 8),
    ("phone", "read", 8),
    ("laptop", "read", 7),
    ("laptop", "read", 9),
    ("phone", "read", 8),
]


def faults(history, session_of):
    wrote, saw, found = {}, {}, []
    for order, (device, action, version) in enumerate(history, 1):
        s = session_of(device)
        if action == "write":
            wrote[s] = max(wrote.get(s, 0), version)
            continue
        if version < wrote.get(s, 0):
            found.append(f"step {order}: missed its own write")
        if version < saw.get(s, 0):
            found.append(f"step {order}: went back in time")
        saw[s] = max(saw.get(s, 0), version)
    return found


for name, session_of in (("device", lambda d: d), ("person", lambda d: "Rosa")):
    print(f"session per {name}:", *(faults(history, session_of) or ["no fault"]), sep="\n  ")
```

The same record has no fault if the session is the device, and has three if the session is Rosa. The definition of the session has to be written down before the test.

A clean result proves that **that** history respected the guarantees. It doesn't prove that the system does. To look for faults, provoke them: stop the copy, change the leader, move the person to another copy between the write and the read. And use versions numbered by write, because two equal values (100, then 100 again) hide a step back.
:::

## A research plan: what people do when faced with an old balance
The works in this lesson measure reads. This plan measures decisions, on a small scale.

**Question.** After paying, does the way the screen handles lag change the chance that the person pays again?

**Design.** A prototype with no real money and three screens assigned at random among participants: old balance with no warning, old balance with the time of the data, and "paid, balance updating". Each person sees only one. The task is to pay a bill and say what they would do next.

**Size.** To tell 40% from 15% with 5% error and 80% power, the usual calculation asks for about 49 people per group. Both proportions are guesses. Run a pilot first.

**Analysis.** The difference between proportions with a confidence interval. Register the hypothesis and the stopping rule before collecting.

**Threats.** Paying in a prototype doesn't hurt, and people tend to answer what seems right. Those who agree to take part may have more practice with apps than the real clientele. Also recruit people who use screen readers and people with little digital experience, because a warning that appears only as a colour doesn't reach everyone.

**Ethics.** Consent, no bank data, and the ethics review that your institution requires for research with people.

**What would change the conclusion.** If the time of the data reduces repetition as much as "updating" does, the cheaper solution serves more screens than this lesson assumes.

# lembrar
## The debate: which promise should be the default?
Every author accepts that a purely eventual read is too little for someone using an app. They disagree about what to offer by default.

**Read your writes, per person.** Shi and others reject stronger guarantees because they would oblige a copy a few seconds behind to refuse almost everything, and reject a bound on age alone because it doesn't guarantee that people see what they did [@shi2020, p. 409]. It works when the main annoyance is people not recognising themselves on the screen.

**The two promises together.** Five years later, in the same company, Lyerly and others point to what was left out: writes by other people and by automatic processes, reads in another region, and the work of integrating each new service. The answer was to add a 2-second bound for everyone [@lyerly2025, p. 189]. It works when the task involves more than one person.

**No partial promise.** Yang and others prefer the copy always to read the current value, and give the reason this lesson knows: someone who has paid and sees the order still open [@yang2023, p. 3754]. It works inside a data centre.

A note in the 2020 paper already said that offering read-your-writes and a bound on age at the same time would be interesting and feasible [@shi2020, p. 409]. The path suggests a reading, which is this lesson's own: the guarantee per session is the first step because it is the one whose absence people can **notice for themselves**. The bound on age comes later, because the one who notices its absence is someone else.

## Which promise to make in each case
| Situation | Promise | How | If it can't be kept |
|---|---|---|---|
| Rosa returns to the balance after paying | her own write and no going back | version returned by the command, 300 ms ceiling | "paid, balance updating" |
| Rosa opens her laptop | the same, per person | token kept on the server | balance with the time of the data |
| Her brother is told of the deposit | seeing what the notice announces | token inside the notice | the notice shows the amount, without relying on the balance |
| The manager looks at the account | a bound on age | heartbeat and rotation, from the lesson on replicas | time of the data |
| The system decides a credit limit | current value | read from the leader | refuse |
| Someone loses access | a permission at least as fresh as the content | token stored with the content | deny |

The last two rows fail closed: without certainty, the answer is no. The first four fail by informing. The difference lies in the damage, and not in the technology.

## What is still open
::: aberto The person's session between regions
FlightTracker depends on keeping each person in one region. The authors planned to move the session along with them [@shi2020, p. 419]. The 2025 work records that, by default, the guarantee still holds only within the region, because fetching the token from another would add too much waiting to every page [@lyerly2025, p. 189].

**How to investigate.** Compare three designs in simulation with measured delays between regions: a token on the device, a token that moves house with the person, and a token copied to all of them.

**Data.** Records of region changes per person, without identification.

**Threat.** The frequency of changes varies a great deal between travellers, mobile networks and diversions due to failure, and the average hides all three.

**What would change the conclusion.** If nearly every change comes from a diversion due to failure, the rare case is also the worst moment, and the token on the device gains strength.
:::
::: aberto Repairing a total without recalculating everything
When the query returns a list, you can find the missing write and add it. When it returns only a count or a sum, the system detects that it is old and doesn't know what to add [@shi2020, p. 416-419]. The day's total on the dashboard is of this kind.

**How to investigate.** Store with each total the position up to which it was worked out, and apply on top the writes in the token that came later. Measure for which operations this gives the exact value.

**Threat.** Sums accept this repair. Maximums with removals and counts of distinct items don't.

**What would change the conclusion.** If most totals used on screens are sums or plain counts, the local repair covers almost everything.
:::
::: aberto Checking the guarantee in production
The guarantee per person turned stale reads into proven faults and revealed permanent inconsistencies [@shi2020, p. 419]. The method used in 2015 sampled objects, and so it doesn't reach guarantees that depend on several objects at once [@lu2015, p. 3].

**How to investigate.** Sample **people** instead of objects, keep all their operations for a short period and run the checker from the last exercise.

**Threat.** A sample per person stores individual behaviour. It is personal data, and needs a legal basis, a time limit and protection.

**What would change the conclusion.** If the violations concentrate on a few types of screen, protection can be aimed at them.
:::

## What to take to the next screen
Write the promise with a subject: **who** sees what, **after** what. Return the number in the command's reply, together with the leader's era. Join tokens by the highest, never by the last to arrive. Put one ceiling on the wait and another on the diversion. And when you can't keep the promise, say so on the screen, because people decide with what they see.
