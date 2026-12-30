# ideia
## "Gateway" names three jobs, and the sources do not agree on which
The first pass gave the gateway three tasks: identify, limit and route. Anyone who opens the documentation and the papers finds longer lists. The difference between them is the subject of this lesson.

| Who describes it | What they put at the entrance |
|---|---|
| Taibi, Lenarduzzi and Pahl, 2018 | Routing, calling several services, joining the results, a tailored API for each client, authentication and limits [@taibi2018, p. 223] |
| Chris Richardson, read in 2026 | Plain routing or calls to several services; one gateway per kind of client is the variation he calls BFF [@richardson2026] |
| Microsoft, read in 2026 | Three separate uses: routing, aggregating and offloading shared tasks [@msgateway2026] |
| Thoughtworks, 2015 to 2017 | Authentication and limits, yes; transforming data and processing rules, no [@radar2017] |
| NIST, updated in 2026 | It depends on the pattern: everything at the centre, part of it at the centre, or everything beside each application [@nist228, p. 31] |

The first two rows mix what is the same for everybody with what is made for one client. The fourth forbids the mixture. The fifth forbids nothing and shows the price of each choice. When somebody says "that goes in the gateway", ask **which** of the three jobs is on the table: checking, routing or composing an answer.

::: definicao Shared policy, channel need and business rule, in this lesson
A decision is **shared policy** when it passes three tests:

1. **Information.** It can be decided with what came in the request and with what the entrance itself keeps, such as keys and counters.
2. **Sameness.** The way of deciding is the same for every service. The values may differ.
3. **Passage.** Every path that the decision has to protect goes through the entrance.

It is a **channel need** when it exists for one screen or one kind of client, and nobody loses money, rights or safety if another channel does it differently. Everything else is a **business rule**.
:::

The definition is the lesson's own. Shared policy goes to the gateway. A channel need goes to the BFF. A business rule stays in the service that answers for it. The Luz Comum discount failed the first test and the third: it depended on knowing who is a member, and the emails did not go past the front desk.

## Two security rules from the 1970s pull in opposite directions
The argument about "checking in one place or in every service" is older than services.

In 1972, James Anderson wrote a security plan for shared computers for the United States Air Force. He proposed a **reference monitor**, a piece that validates every access. And he set three conditions: nobody can tamper with it, it is **always** invoked, and it is small enough to be analysed and tested until it earns trust [@anderson1972, p. 17].

It is the best defence of the gateway there is, and also the best criticism of it. A gateway that some paths go around fails the second condition. A gateway with three hundred rules from five teams fails the third.

Three years later, Jerome Saltzer and Michael Schroeder listed eight protection principles. One of them asks for every access to every object to be checked. Another, called **least common mechanism**, asks for the opposite of what a gateway is: to minimise what is shared by everyone and depended on by everyone. Their reason has two sides. A piece that serves everybody has to satisfy everybody. And whoever has their own copy is not harmed by a mistake in someone else's [@saltzer1975].

Both texts are right at once. What is shared becomes convenient to check and dangerous to get wrong. Hence the size this lesson argues for: **the gateway should be as large as the shared check requires, and as small as the fear of failing everyone recommends.**

## Separating "how" from "how much"
There is a way out of part of the conflict, and it is also from 1975. The team behind the Hydra operating system separated **mechanism** from **policy**: the kernel knew how to do things, and programs outside it said what was wanted. The paper's abstract says that the decisions left in the kernel existed to arbitrate conflicting requests for the same physical resources, and only as far as guaranteeing fairness [@levin1975].

Translated to the front desk: the gateway knows how to count requests, measure time and return a 429. How many requests each route can bear is known by the team that owns the service. The mechanism is shared. The number has an owner.

Keep the last part of their sentence. What has to stay at the centre is whatever **competes for the same resource**. The gateway's own connection slots are such a resource. A team cannot choose alone how many it occupies.

## The economics of government asks the same question
What should central government decide, and what should be left to each city? Wallace Oates answered in 1972 with a theorem that still organises the field. We read it here through Ron Shani and Yaniv Reingewertz, who restate it: other things being equal, local government serves local preferences better. The centre wins when there are economies of scale or when what one city does spills over to its neighbours. The theorem assumes that the centre offers the same thing to everybody [@shani2024, p. 4].

Swap city for service. Identity has scale: nobody wants to write the certificate check fifteen times. Pace spills over: a service that accepts everything brings down the database others use. A time limit varies a great deal from one to the next, and a single number serves nearly all of them badly. "Watch it run" turns this into a sum.

## What belongs to the neighbouring lessons
**[aula:bff]** shows how a screen's server stops repeating rules. **[aula:bff13]** deals with the other reason to have one: keeping the token away from the browser. **[aula:comporapi]** teaches how to join answers with a time limit and a partial result. **[aula:mesh]** decides whether it is worth moving the check beside each service.

**[aula:soa]** tells the story of the bus, the ancestor that grew too much. **[aula:breaker]** deals with no longer calling something that is down, and **[aula:descarte]** with choosing whom to refuse when capacity is short.

This lesson keeps the border: what goes in at the front desk, what does not, and what happens when it gets something wrong.

# imagine
## The front desk does not see the car park
The picture gets two things right. The check is the same for everybody, and the person at the desk does not deal with your matter.

**Where it misleads.** The building seems to have one door. Buildings have a car park, service stairs and a window that somebody left open for the internet cable. Systems have the same: the overnight job, the old address nobody switched off, the service that calls its neighbour directly. The gate protects against those who go through the gate. For the rest, the office needs a lock.

**What it hides.** The desk reads the badge its own way, and the office reads it the office's way. If the badge says "3-A" and the desk understands third floor while the office understands block 3, the person has gone where they should not, and nobody lied. Two readers of the same request are a real source of failure, and the lesson comes back to them.

**Who does not appear.** Whoever was stopped by mistake. The badge expired yesterday, the system does not recognise the new name, the queue was long and the appointment passed. The desk counts who came in. It hardly ever counts who gave up on the pavement.

# preveja
## "The limit is 100 a minute, so nobody gets past 100 a minute"
The solution to this lesson's challenge warned about the flaw: two requests at the end of one minute and two at the start of the next go through together. The common guess is that this is a detail. It is double the limit. "Watch it run" proves that double is the worst case, and that changing the algorithm without choosing the right size gives the same double back.

## "With four copies of the gateway, the limit still holds"
**Which** limit still holds? If each copy counts alone and uses the whole number, the partner gets up to four times what was agreed. If each one uses a quarter, a partner that respects the agreement is refused through bad luck in the draw. The sentence "we have a limit of 100" changes meaning when the front desk gets a second gate.

## "The gateway has already checked, so the service can trust it"
Murilo Góes de Almeida reviewed 24 studies on authentication and authorisation in microservices, in a master's dissertation at the University of Brasília. The gateway appears in 14 of them as a protection mechanism. One goes as far as saying that the gateway removes every security concern, because every interaction goes through it [@almeida2022, p. 32, 34 and 36]. In the same review, four studies name **bypassing** the gateway as a problem [@almeida2022, p. 45].

NIST, the United States standards body, took a side back in 2019. If the gateway is the only one checking, any well-placed piece on the internal network can call the services without identifying itself [@nist204, p. 19]. The same guide warns about a belief: developers must not be left with the impression that the gateway will look after all of the security [@nist204, p. 15].

The word "because" in the optimistic study is the weak point. "Every interaction goes through it" is not a property of the gateway. It is a promise about the rest of the network, and somebody has to keep it.

## "A gatekeeper only saves"
Medicine has long experience of gatekeepers. In several countries, a person has to see a general practitioner before reaching a specialist. Shivani Sripa and colleagues gathered 25 studies of this arrangement. With the gatekeeper there were fewer hospital admissions, less use of specialists and lower spending. Referrals were more appropriate. People were **less satisfied**. One of the studies found lower survival among patients with cancer where there was a gatekeeper, and the review raises doubts about the accuracy of the diagnoses made at the entrance [@sripa2019].

Most of the studies are from the United States, hardly any assigned participants at random, and the authors warn that it is difficult to put the differences down to the gatekeeper alone. The cancer study compares countries, and countries differ in many ways.

The bridge to software is the lesson's own, and is worth having as a question. Every gatekeeper makes two kinds of mistake: letting in those who should not come in, and stopping those who should. The first becomes an incident and a report. The second tends to look like **savings**: fewer requests, less load, a handsome chart. If your dashboard shows how many 401s and 429s went out and does not show how many went to legitimate people, you are measuring half of the gatekeeper.

## What has been measured about gateways is little
The mapping study by Taibi and colleagues found ten works that implemented the pattern. The reported advantages are evolving services without breaking clients and adding features with less effort. The disadvantages are a bottleneck at the entrance, more complexity, care when reusing APIs made for different clients, and difficult routing when services multiply [@taibi2018, p. 224]. These are reports by the people who built them, and not measurements with a comparison group.

André Luiz Lourenço de Andrade set up three arrangements in a master's dissertation at the University of Brasília: checking in each service, checking in the gateway and checking in a cloud service. For the gateway he points to coarse authorisation, a single point of failure and one more hop on the network [@andrade2024, p. 49 and 51]. The order of performance the work gives comes from reasoning about network hops, and the text says so [@andrade2024, p. 50].

We did not find, in this search, a study comparing the same organisation with and without a gateway. What we have are sums you can redo, standards that explain the trade-offs, and incidents told by those who lived through them. The lesson uses all three and says which is which.

# rodar
The programs in this part run on your machine, without a network, with invented numbers. They show the shape of the sum, and not the performance of a product.

## A limit per minute lets double through
The first pass's gateway resets its count from time to time. That is called a **fixed window**. The other family of counters is the **token bucket**: each request spends a token, tokens come back at a steady pace, and the bucket has a maximum size.

::: teorema The worst case of each counter
Let $L$ be the limit per minute.

1. With a fixed window, 60 seconds in a row can contain up to $2L$ accepted requests, and never more than that.
2. With a bucket of size $b$ that refills $r$ tokens a second, an interval of $t$ seconds accepts at most $b + rt$ requests.
:::

::: demonstracao
**Fixed window.** A 60-second interval touches at most two minutes of the clock. Each accepts up to $L$, which gives the ceiling $2L$. The ceiling is reached when $L$ requests arrive in the last second of one minute and $L$ in the first second of the next.

**Bucket.** At the start of the interval there are at most $b$ tokens. During it, at most $rt$ come in. Each accepted request spends one, and the count of tokens does not go negative. So the accepted requests do not exceed $b + rt$.
:::

```python rodar
LIMIT = 100  # requests per minute


def fixed_window(requests):
    uses, passed = {}, []
    for s in requests:
        minute = s // 60
        if uses.get(minute, 0) < LIMIT:
            uses[minute] = uses.get(minute, 0) + 1
            passed.append(s)
    return passed


def bucket(requests, size):
    tokens, before, passed = size, 0, []
    for s in requests:
        gain = (s - before) * LIMIT / 60
        tokens, before = min(size, tokens + gain), s
        if tokens >= 1:
            tokens -= 1
            passed.append(s)
    return passed


def worst_minute(passed):
    """Most requests accepted in 60 seconds in a row."""
    most = start = 0
    for end, s in enumerate(passed):
        while passed[start] <= s - 60:
            start += 1
        most = max(most, end - start + 1)
    return most


burst = [59] * 300 + [60] * 300
print("fixed window: ", worst_minute(fixed_window(burst)))
for size in (10, 50, 100):
    # 120 tries a second, for two minutes
    stubborn = sorted(list(range(120)) * 120)
    worst = worst_minute(bucket(stubborn, size))
    print(f"bucket of {size:>3}: ", worst)
```

Look at the last line. A bucket of 100 tokens that refills 100 a minute lets nearly 200 through, like the window. Changing the algorithm fixed nothing, because the bucket's size stayed equal to the limit. **The bucket has two numbers, and both are decisions.** The pace $r$ says how much the service can bear all day. The size $b$ says what shock it can bear at once. Whoever fills in only the first field accepts the factory setting for the second.

```svg alt="Timeline of two minutes; a hundred requests at the end of the first and a hundred at the start of the second fit in the same sixty seconds" legenda="The count resets at the dashed line. The yellow bracket measures a minute that starts midway through the first: both blocks fit in it."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">two limits of 100, back to back</text><path d="M20 170H384" stroke="#a9b7c6" stroke-width="2"/><path d="M202 58V182" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="164" y="82" width="34" height="88" rx="3" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="206" y="82" width="34" height="88" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="156" y="110" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">100</text><text x="156" y="130" font-size="15" text-anchor="end" fill="#6aaeff">at the end</text><text x="248" y="110" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">100</text><text x="248" y="130" font-size="15" text-anchor="start" fill="#34d399">at the start</text><text x="100" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">minute 1</text><text x="304" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">minute 2</text><path d="M112 206V214H292V206" stroke="#facc15" stroke-width="2.5" fill="none"/><text x="202" y="238" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">60 seconds in a row: 200</text><text x="202" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">the clock turns</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 170H384"/></circle></svg>
```

The ceiling for someone who needs "at most $M$ in any minute" comes straight from the formula: choose $b + 60r \le M$. If the service can bear 120 a minute and the agreement is 100, the bucket should not exceed 20.

## Two gates do not add up to one limit
A single gateway is a single point of failure, and the usual answer is to run copies. But the count lives somewhere. If each copy counts what it saw, there are two poor ways out.

::: teorema The price of splitting the quota
The limit is $L$ a minute and there are $N$ copies, which do not talk to one another. Each request lands on a copy by lot.

1. If each copy applies $L$, the total can reach $N L$.
2. If each copy applies $L/N$, the total never exceeds $L$, and a client that sends exactly $L$ has refused, on average, a share close to
$$ \sqrt{\frac{N - 1}{2 \pi L}} . $$
:::

::: demonstracao
The first sentence and the ceiling in the second are sums. For the refused share, let $X$ be the number of requests that land on one copy. It has mean $L/N$ and variance $L \frac{1}{N}\left(1 - \frac{1}{N}\right) = L(N-1)/N^2$. The copy refuses the excess over the mean. For large $L/N$, $X$ is almost normal, and the mean excess of a normal over its own mean is $\sigma/\sqrt{2\pi}$. Adding up the $N$ copies:
$$ N \cdot \frac{\sqrt{L(N-1)}}{N \sqrt{2\pi}} = \sqrt{\frac{L(N-1)}{2\pi}} . $$
Divide by $L$.
:::

```python rodar
import random
from math import pi, sqrt

LIMIT = 100


def refused(copies, minutes=400):
    """A correct client: sends 100, and all should pass."""
    draw, out = random.Random(7), 0
    for _ in range(minutes):
        uses = [0] * copies
        for _ in range(LIMIT):
            uses[draw.randrange(copies)] += 1
        out += sum(max(0, u - LIMIT // copies) for u in uses)
    return out / (minutes * LIMIT)


print("copies | split refuses | formula | full accepts")
for n in (1, 2, 4, 10):
    f = sqrt((n - 1) / (2 * pi * LIMIT))
    r = refused(n)
    print(f"{n:>6} | {r:>13.1%} | {f:>7.1%} | up to {n * LIMIT}")
```

With four copies, a partner that keeps to the letter of the contract gets a 429 on 7% of its requests. It will open a ticket, and your dashboard will show that it "hit the limit". Both sides are right.

The formula says how to improve. The error falls with the square root of $L$: large limits suffer little, small limits suffer a lot. It assumes a draw for every request. If the partner uses a single connection, everything lands on the same copy, and it gets $L/N$ of what was agreed.

The problem has a literature. Roch Guérin proved that splitting a bucket into smaller buckets, with the same total, always increases the total wait of those waiting for a token, whatever the arrivals and the split [@guerin2019, p. 1]. Barath Raghavan and colleagues built limiters that talk to one another to enforce a global limit, and let the operator choose between spending more on communication and being more exact [@raghavan2007, p. 337]. That is the trade-off that remains: **a central counter, exact and one more dependency; separate counters, independent and inexact.** If in doubt, agree the tolerance with the partner, and write "100 a minute, give or take 10%" rather than feigning precision.

## One slow service fills the whole front desk
A gateway's capacity test usually measures requests per second. The most treacherous failure appears with the **same** number of requests. The bills service starts to answer in 5 seconds. Each of its requests spends 5 seconds holding one of the gateway's slots. The usage service is still in excellent shape, and its requests start to be refused.

::: teorema Shared slots, shared fate
Service $i$ receives $\lambda_i$ requests a second and each one holds a slot for $T_i$ seconds. The gateway has $C$ shared slots, keeps no queue and refuses the same share $B$ of everybody. Let $A = \sum_i \lambda_i T_i$. Then
$$ B \ge 1 - \frac{C}{A} . $$
:::

::: demonstracao
By Little's law, the slots held by service $i$ are, on average, its accepted requests per second times the length of each: $(1 - B)\lambda_i T_i$. The sum is $(1 - B)A$ and does not exceed $C$. Solve for $B$.
:::

Little's law is in [aula:little]. The floor holds for any pattern of arrivals. With Poisson arrivals, Erlang's formula gives the exact value, and it is the one the program uses.

```python rodar
def refusal(load, slots):
    """Erlang's formula: share refused when nothing waits."""
    b = 1.0
    for v in range(1, slots + 1):
        b = load * b / (v + load * b)
    return b


SLOTS = 100
usage = 200 * 0.05  # 200 requests/s of 50 ms
cases = {"normal day": 0.1, "bills in 5 s": 5, "1 s limit": 1}
print("situation      | slots wanted | usage refused")
for name, time in cases.items():
    bills = 40 * time  # 40 requests a second
    b = refusal(usage + bills, SLOTS)
    print(f"{name:<14} | {usage + bills:>12.0f} | {b:.1%}")
print("with 30 slots for bills alone, still at 5 s:")
print(f"  usage refused: {refusal(usage, 70):.1%}")
print(f"  bills refused: {refusal(200, 30):.0%}")
```

The healthy service lost **half** of its requests because its neighbour became slow. Nothing in it changed. Its health check is green.

The two repairs act in different places. A **time limit per route** shortens how long a slot is held: with 1 second, the load falls from 210 to 50 slots. The bill requests still fail, because the service takes 5, and they fail quickly and on their own. A **reservation of slots per route** contains the damage even without a time limit: 85% of the bill requests are refused and usage carries on whole. Use both. The time limit depends on somebody having chosen the right number, and the reservation covers the day when nobody did.

```svg alt="Two grids of slots: on the left, bills fill nearly everything and usage almost vanishes; on the right, bills stay in one part and slots are left over" legenda="Each square is two slots. On the left, the slow bills take what belonged to everyone. On the right, they stop at their own share, and usage carries on."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="97" y="28" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">shared slots</text><text x="303" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">reserved slots</text><path d="M200 14V206" stroke="#475569" stroke-width="1.5" stroke-dasharray="6 5"/><rect x="18" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="76" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="162" y="92" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="18" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="34" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="50" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="66" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="82" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="98" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="114" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="130" y="108" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="146" y="108" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="162" y="108" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="224" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="240" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="256" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="272" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="288" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="304" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="320" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="336" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="352" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="368" y="44" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="224" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="240" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="256" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="272" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="288" y="60" width="13" height="13" rx="2" fill="#fb8b8b"/><rect x="304" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="320" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="336" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="352" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="368" y="60" width="13" height="13" rx="2" fill="#6aaeff"/><rect x="225" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="77" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="225" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="93" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="225" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="241" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="257" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="273" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="289" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="305" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="321" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="337" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="353" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><rect x="369" y="109" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="97" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">full</text><text x="303" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">room to spare</text><text x="97" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">usage loses</text><text x="97" y="196" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">53%</text><text x="303" y="176" font-size="15" text-anchor="middle" fill="#6aaeff">usage loses</text><text x="303" y="196" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">0%</text><rect x="60" y="218" width="13" height="13" rx="2" fill="#fb8b8b"/><text x="80" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">bills</text><rect x="164" y="218" width="13" height="13" rx="2" fill="#6aaeff"/><text x="184" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">usage</text><rect x="277" y="219" width="11" height="11" rx="2" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="296" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">free</text></svg>
```

Notice who owns each decision. The bills team knows which time limit makes sense. How many slots it may hold is everyone's business, because the resource is contested. It is Hydra's separation, with two numbers and two owners.

## Where to put each rule: a sum with three homes
Oates's intuition becomes a criterion. There are $n$ services, and the best value of a rule for service $i$ is $x_i$: a time limit, a maximum size, a pace. Being wrong by $e$ costs $a e^2$.

::: teorema Centre, edge, or centre with a value per route
Let $\sigma^2$ be the variance of the $x_i$, and $c$ the cost, per service, of keeping its own version of the rule, with the mistakes and lapses that brings. Let $m$ be the cost, per service, of telling its own value to a central rule. Then:

1. the best single value is the mean, and the cost per service is $a\sigma^2$;
2. a single value at the centre beats a rule in each service when $a\sigma^2 < c$;
3. a central rule with a value per route beats both when $m < \min(a\sigma^2, c)$.
:::

::: demonstracao
The total cost of a single value $x$ is $a\sum_i (x - x_i)^2 = a\,n\,(x - \bar{x})^2 + a\,n\,\sigma^2$. The first term vanishes at $x = \bar{x}$, and $a\sigma^2$ per service remains. In the other two homes each service uses its own $x_i$, there is no error in the value, and the cost is $c$ or $m$. Compare the three.
:::

The model is the lesson's own and has a deliberate flaw: it ignores what spills over. If one service's choice hurts the others, add that harm to $c$. With it, three families appear.

| Rule | Do services disagree? | Are copies dear? | Home |
|---|---|---|---|
| Checking certificate and identity | No: $\sigma^2$ close to zero | Very | Centre, the same for all |
| Time limit, pace, maximum size | Quite a lot | Yes | Centre, with a value per route and a shared ceiling |
| Who may see this bill | Each has its own | It is not even the same rule | Service |

The middle row is where most mistakes happen. Teams argue "in the gateway or in the service?" and forget the third home. A single time limit of 30 seconds for fourteen routes is the average of numbers that nobody wanted.

::: limite What the sums leave out
Steady arrivals, one slow dependency at a time, a cost that grows with the square of the error. In real life, refused clients try again and raise $\lambda$ at the worst moment. The slot sum also assumes that refusing is free, and refusing takes processor time. Use the results to choose **where** to measure, and then measure.
:::

# linhas
## Line 6 decides with little, and so it fits at the entrance
`if key not in limits` needs a text and a list. It asks nobody anything. Line 8 needs a counter that the gateway itself keeps. Line 11, a map of routes. All three pass the information test.

Now try to write there "only the owner of the bill may see it". What is missing is whose bill 31 is. To answer, the gateway would have to ask the bills service, or keep a copy of its records. Either way it has come to depend on the business. **When a rule asks for a lookup, it is asking to move house.**

The test separates cases that look the same:

| Rule | What it needs to know | Home |
|---|---|---|
| Refuse an unknown key | The request and the list of keys | Gateway |
| Refuse a request larger than 1 MB | The request | Gateway, with a value per route |
| Send `/bills` to the new version of the service | The path | Gateway, on a route with an owner |
| Join usage and bill on the home screen | The design of the screen | The app's BFF |
| Send the date in words to the phone | The screen | The app's BFF |
| Translate the partner's old format | The partner's model | A separate translator, in [aula:acl] |
| The members' discount | The membership records | Bills service |
| At most three duplicate bills a month | The person's history | Bills service |

The last row is the trap. It speaks of "at most three", and the hand goes by itself to the gateway's limiter. The gateway's limit exists to protect **capacity**. This one exists through a decision by the co-operative, has exceptions and will change at a members' meeting. A limit on pace and a limit on entitlement use the same word and have different owners.

## When two screens ask for different things
The map of this lesson promises to separate the gateway from the BFF, and the channel test does it with one question: **if the app and the website do it differently, does anyone have good reason to complain?**

- "The app shows three months of usage and the website shows twelve." Nobody complains. It belongs to the channel.
- "The app accepts a badge that expired ten minutes ago and the website does not." Somebody complains. It is shared policy.
- "The app gives a 10% discount and the website does not." Somebody complains, unless the business decided so. It belongs to the service, which receives the channel as data.

The two stack without conflict. The request goes through the shared check, reaches the screen's BFF, and the BFF calls the services. What must not happen is the BFF becoming a second gateway, with its own version of the check, or the gateway becoming a BFF for every screen. Netflix appears in the literature as an example of the second case done on purpose: its gateway ran adapter code written for each client [@richardson2026]. It is a possible choice for those with the people to sustain it. Its proper name is "several BFFs inside one shared piece", with the risk that brings: one adapter's mistake lives in the same process that serves everybody.

A dangerous shortcut deserves a name. When the gateway starts joining answers, it has to decide what to do if one of them is missing. Show the screen without the usage? Return an error? That answer belongs to the product, and is no longer shared policy. The subject continues in [aula:comporapi].

## Three ways to set up the front desk
In 2025 NIST published, and in March 2026 corrected, a guide to protecting APIs that describes three patterns. It states that all three can apply every control in the guide, and that one organisation may use more than one [@nist228, p. 31]. What changes is what each one charges.

```svg alt="Three diagrams: in the central one, a box checks everything before services A and B; in the hybrid one, a shared check sits above and a fine one at each service; in the distributed one, each service has its own check" legenda="The blue boxes are the services. Follow where the checking sits: all at the top, split, or all beside each service."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="66" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">central</text><rect x="12" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="36" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="72" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="96" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M66 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 70l-6-9h12z" fill="#a9b7c6"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">hybrid</text><rect x="146" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="170" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="206" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="230" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M200 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 70l-6-9h12z" fill="#a9b7c6"/><text x="334" y="28" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">distributed</text><rect x="280" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="304" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">A</text><rect x="340" y="164" width="48" height="40" rx="6" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="364" y="189" font-size="15" text-anchor="middle" fill="#e6edf3">B</text><path d="M334 44V62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M334 70l-6-9h12z" fill="#a9b7c6"/><rect x="18" y="74" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="66" y="102" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">all</text><rect x="152" y="74" width="96" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="96" font-size="15" text-anchor="middle" fill="#facc15">shared</text><rect x="286" y="74" width="96" height="28" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="334" y="93" font-size="15" text-anchor="middle" fill="#a9b7c6">route only</text><path d="M51 120L36 158" stroke="#a9b7c6" stroke-width="2"/><path d="M81 120L96 158" stroke="#a9b7c6" stroke-width="2"/><path d="M185 108L170 132" stroke="#a9b7c6" stroke-width="2"/><path d="M215 108L230 132" stroke="#a9b7c6" stroke-width="2"/><path d="M319 102L304 132" stroke="#a9b7c6" stroke-width="2"/><path d="M349 102L364 132" stroke="#a9b7c6" stroke-width="2"/><rect x="146" y="134" width="48" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="170" y="152" font-size="15" text-anchor="middle" fill="#34d399">fine</text><rect x="206" y="134" width="48" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="230" y="152" font-size="15" text-anchor="middle" fill="#34d399">fine</text><rect x="280" y="134" width="48" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="304" y="152" font-size="15" text-anchor="middle" fill="#c084fc">all</text><rect x="340" y="134" width="48" height="26" rx="5" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="364" y="152" font-size="15" text-anchor="middle" fill="#c084fc">all</text><text x="66" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">one error,</text><text x="66" y="250" font-size="15" text-anchor="middle" fill="#fb8b8b">all stop</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">smaller</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#34d399">centre</text><text x="334" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">each team</text><text x="334" y="250" font-size="15" text-anchor="middle" fill="#c084fc">checks</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M66 44V97L36 158"/></circle></svg>
```

| | Central | Hybrid | Distributed |
|---|---|---|---|
| Who checks | One piece for every API | Identity and pace at the centre; permission and format in each application | One piece beside each application |
| At its best | One place to audit; little work for each team | Takes out of the centre what breaks most; changes move | One team does not bring down another |
| At its worst | Shared outage, noisy neighbour, slow changes, a cost nobody can apportion | Checking that everyone applies their part | More checks, more work for the teams, scattered auditing |
| Can it be bypassed? | Yes, from inside the network | Yes | Much less |

The table summarises pages 32 to 38 of the guide [@nist228, p. 32 to 38]. Two remarks in the text deserve attention.

The first: in a central pattern, slow change is often an **effect** of the precautions created to avoid the shared outage [@nist228, p. 33]. The front desk team is not slow out of laziness. It is slow because its mistakes reach everybody. Demanding speed without reducing the reach of a mistake is asking for an accident.

The second: against bypassing, the guide names two defences. One is the network rule by which a service accepts only those who come from the gateway. The other is a proof attached to the request, which lets the service confirm that it went through the check [@nist228, p. 33]. The second is better than a header with the person's name. Anybody can write a header.

Luz Comum, with two services, stays with the hybrid pattern: identity and pace at the entrance, permission for each bill in the service. The distributed one starts to pay when there are many teams, and the piece that makes it manageable is the subject of [aula:mesh].

In 1999, Steven Bellovin had already proposed this separation for firewalls: the policy is still written in one place, and each endpoint enforces it [@bellovin1999, p. 37 to 39]. He also recognised what the single door does well. It protects old programs that cannot defend themselves. If your company has a system from 1998 behind the gateway, the door is not laziness. It is what that system has.

## The Pix limit knows the business, and rightly so
There is a public Brazilian example that challenges the sentence "a limit is shared policy". The DICT is the directory of keys for Pix, Brazil's instant payment system, run by the Central Bank. An institution asks "whose key is this?" before a payment. The danger is somebody asking about millions of telephone numbers to build a list of names.

The documentation says that control uses a token bucket, with one policy per operation. For lookups of email and telephone keys made on behalf of a private person, the bucket has 100 tokens and refills 2 a minute. What changes everything is the **counting rule** [@bcbdict, section on rate limiting]:

- a lookup that finds the key spends 1 token;
- a lookup that does **not** find it spends 20;
- a payment order sent gives 1 token back;
- an error by the DICT itself, in the 500 family, spends nothing.

The first pass's counter looked only at the arrival of the request. This one looks at the **outcome** of the answer and at a fact from elsewhere, the payment. Whoever looks up and pays travels free. Whoever guesses pays twenty times more.

```python rodar
SIZE, REFILL = 100, 2  # private person; tokens a minute


def day(cost, back, per_minute):
    """Lookups accepted in 24 h for someone who never stops."""
    tokens, accepted = SIZE, 0
    for minute in range(1440):
        tokens = min(SIZE, tokens + (REFILL if minute else 0))
        for _ in range(per_minute):
            if tokens < cost:
                break
            tokens = min(SIZE, tokens - cost + back)
            accepted += 1
    return accepted


print("looks up and pays:   ", day(1, 1, 3))
print("looks up, never pays:", day(1, 0, 3))
print("guesses keys (404):  ", day(20, 0, 3))
years = 1_000_000 / (REFILL / 20) / 60 / 24 / 365
print(f"a million guesses: {years:.0f} years")
```

The program simplifies the official rule: here a request goes through only if there are tokens to pay for all of it, and each lookup counts once. There is also a second policy, per institution, which the program does not show.

An ordinary person never sees the limit. Someone guessing gets 148 attempts on the first day, and a million guesses by a single user would take 19 years. Compare that with a blind limit of 3 lookups a minute: it would treat both the same way.

The lesson for your architecture has two halves. The **mechanism** is shared: bucket, token, 429. The **counting** is a security rule of the product, written by people who understand fraud. A gateway that receives the counting as configuration, from its owner, is still in its place. A gateway whose team has to understand fraud in order to change a number has already left it.

Look also at the last rule on the list. Not charging a token when the house is at fault is a decision about fairness that fits on one line. Many limiters do charge, and the partner loses its quota trying to get through **your** outage.

## Saying no without making the queue worse
The first pass returned `Retry-After`. RFC 6585 defines the 429 and leaves it optional to say how long to wait [@rfc6585, section 4]. An IETF draft, at version 12 and still without an RFC number on 29 December 2026, proposes saying more: what the policy is, how much is left and when the quota comes back. It carries a warning for readers: the quota shown is **not a promise** of service, and the server may refuse before it runs out [@polli2026, section 9.3].

The same draft recalls that a quota has a **unit**. It defines three: requests, bytes of content and simultaneous requests [@polli2026, section 2.1.2]. The first pass counted requests, as nearly everybody does. The slot sum showed that, for the gateway itself, what runs short is something else: people taking up room at the same time. Two partners with 100 requests a minute weigh very differently if one asks for a line and the other asks for a report. Choose the unit by the resource that runs out first. With language models, the difference between one request and another is so large that counting requests hardly protects at all, and [aula:gatewayllm] starts from there.

Why does informing people well matter to architecture? Because those who were refused come back. Behrooz Farkiani and colleagues studied independent clients that share one quota without seeing one another. In their emulations, with up to 100 clients, strategies that use the server's reply to estimate congestion cut 429s by up to 97.3%, compared with a wait that doubles on each attempt. The price was a modest increase in the time to finish [@farkiani2025]. We read the abstract. The number is the best case of an emulation. The direction is useful: a gateway that informs well receives fewer pointless requests.

Separate also a refusal for **your excess** from a refusal for **my shortage**. The 429 says "you went past what we agreed". The 503 says "I am not coping". Whoever mixes the two sends the partner hunting for a defect in its own program during your outage.

## The gateway knows who you are. It does not know whose it is
The number one failure on OWASP's list of API risks, in the 2023 edition, is broken authorisation at the level of the object. A person signs in with their own account, swaps `31` for `32` in the address and receives the neighbour's bill. The text explains why the front desk does not solve it: the person **should** indeed have access to that function. The violation is in the object. And it warns that comparing the identifier in the badge with the one in the request covers only a small part of the cases [@owasp2023a].

NIST's 2019 guide divides the work by grain. Coarse permission, "this client may call this function", stays in the gateway. The fine kind, tied to the service's rules, stays close to it or inside it [@nist204, p. 35].

The 2025 guide complicates the story in a useful way. It accepts that the gateway may **enforce** permission per object, provided it asks an authorisation system whether that person may do that to that resource, and provided the permissions are described by whoever made the API [@nist228, p. 26]. The gateway becomes the arm, and the decision lives elsewhere. The same text recalls that, outside the distributed pattern, a check at the edge can be bypassed [@nist228, p. 26, note 2]. And going down to the field of the answer multiplies the lookups, to the point of paying off only in high-risk situations [@nist228, p. 27].

Putting the two together: enforcing at the gateway is one more layer, and not a licence to remove the check from the service. If the overnight job calls the service from inside, only the lock on the office reaches it.

## What the front desk hands to the office
If the service is to check again, it has to receive **something that can be checked**. Here lives a seldom remembered reason why companies stop at the edge. The app presents a certificate, the partner sends a key, the internal system uses a third format. Understanding them all is hard for each team, and many organisations end up authenticating only at the gateway because of it, according to NIST [@nist228, p. 12].

The guide's way out is for the front desk to **exchange badges**. Whatever document the person brought, what goes inside is always a badge of the same model, issued by a trusted service. The office learns to read a single one. The guide asks for two names on that badge: the **person's** and that of the **program** calling on their behalf [@nist228, p. 12 to 16].

The distinction settles the overnight job. Luz Comum's bill mailing acts for no particular person, and the temptation is to make an exception: "if it comes from the mailing, let it in". The guide advises against it, because each special case is a chance for wrong authorisation. It suggests giving the program a service account, with permissions of its own, that goes through the same check as everybody [@nist228, p. 12 and 13].

Exchanging badges creates a new risk, which has a name: the **confused deputy**. The piece that holds many credentials can be tricked into using one party's credential for the benefit of another [@nist228, p. 15]. It is the digital version of the front desk that hands over the key to room 302 to whoever says firmly enough that they work there. The more credentials the piece holds, the larger the prize. The guide recommends dividing it, ideally into one per application. The least common mechanism again, now with a concrete reason.

One test fits in five minutes. Ask the service's team: "show me how you know who called". If the answer is "a header comes with the name", ask who else can write that header.

## The extra hop weighs little at the door and a lot in the corridor
The gateway adds a stop to the journey. How much does that cost? The sources seem to contradict each other. Richardson considers the cost insignificant for most applications [@richardson2026]. Andrade considers it a problem to send the calls **between services** through it [@andrade2024, p. 49].

They speak of different places, and a sum with invented numbers shows it. The stop costs 2 milliseconds. A screen that takes 200 and goes through the door once becomes 1% slower. Nobody notices. Now the screen sets off 30 internal calls, one after another, and each goes back to the front desk. That is 60 milliseconds, 30% more, and 30 times more work for the piece everybody depends on.

Time is the smaller part. If internal conversation goes through the street door, losing the door also stops what was happening inside the house. **Traffic from outside comes in through the front desk. Conversation in the corridor calls for a check at the office**, and how to do that without repeating code is the subject of [aula:mesh]. Before deciding by milliseconds, measure your own, and look at the slowest requests, not at the average. The reason is in [aula:cauda].

## Two readers of the same request
Every check at the entrance assumes that the gateway and the service **understand the same thing** when they read the request. That assumption fails more often than it seems.

```python rodar
from posixpath import normpath
from urllib.parse import unquote


def gate(path):
    """The gateway's rule: the text must not start like this."""
    return not path.startswith("/internal")


def service(path):
    """The service decodes and tidies before looking it up."""
    return normpath(unquote(path)).replace("//", "/")


requests = [
    "/bills/31",
    "/internal/settings",
    "//internal/settings",
    "/bills/../internal/settings",
    "/%69nternal/settings",
]
print("the gate   | the service opens")
for p in requests:
    passed = "lets it by" if gate(p) else "stops it"
    print(f"{passed:<10} | {service(p) if gate(p) else '-'}")
fixed = [gate(service(p)) for p in requests]
print("reading alike, let by:", sum(fixed), "of", len(requests))
```

The front desk's rule is "does not start with `/internal`". The service, before looking up the page, decodes `%69` as `i` and resolves the `..`. There are five spellings for two addresses. The desk stopped one, and three reached the internal office. Neither piece is faulty when looked at alone.

```svg alt="The same address written with a code is read in two ways: the gate does not recognise the internal area and lets it through; the service decodes it and opens the internal area" legenda="The text at the top is a single one. The gate compares letters, and the service turns %69 into i before looking it up."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><rect x="60" y="14" width="280" height="40" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="40" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">/%69nternal/settings</text><path d="M130 58L106.0 85.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M100 92L110.1 88.9L101.8 81.6z" fill="#a9b7c6"/><path d="M270 58L294.0 85.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M300 92L298.2 81.6L289.9 88.9z" fill="#a9b7c6"/><rect x="14" y="96" width="168" height="96" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="98" y="120" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the gate reads</text><text x="98" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">“starts with /%69”</text><text x="98" y="174" font-size="15" text-anchor="middle" fill="#34d399">let it through</text><rect x="218" y="96" width="168" height="96" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="302" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the service reads</text><text x="302" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">“/internal”</text><text x="302" y="174" font-size="15" text-anchor="middle" fill="#fb8b8b">opens the room</text><path d="M184 144L207.0 144.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M216 144L207.0 138.5L207.0 149.5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M184 144L216 144"/></circle><text x="200" y="222" font-size="15" text-anchor="middle" fill="#facc15">nobody lied, and the rule failed</text></svg>
```

The phenomenon has been measured at scale. Seyed Ali Akhavani and colleagues looked for differences in reading between security filters and web programs, without hiding the attack, changing only the packaging of the request. They confirmed 1,207 bypasses in five well-known filters, from large suppliers. They also observed that more than 90% of the websites examined accept two form formats as equivalent [@akhavani2025]. The way out they propose is a piece that lets through only requests written according to the standard.

The HTTP/1.1 standard deals with the gravest case, in which the two sides disagree about **where a request ends**. When a message carries two length fields that contradict each other, it ought to be handled as an error. If the intermediary decides to forward it, it must first remove the field that lost [@rfc9112, section 6.3].

The program's repair follows the same idea: tidy first, check afterwards, and **forward the tidied form**. Forwarding the original text after checking the tidied version recreates the problem. The short rule: nobody checks one thing and hands over another.

## A route has an owner too
Line 2 of the first pass is a dictionary that anybody can edit. With fifteen teams, the question becomes political: who may publish a path, and who stops one team from taking another's?

The Gateway API project, from Kubernetes, answers with three objects and three roles. Whoever looks after the infrastructure defines the class of gateway. Whoever operates the cluster creates the gateway. Whoever develops the application writes the **routes**. For a route in one namespace to attach to a gateway in another, the gateway's owner has to allow it explicitly. The project calls this a handshake [@k8sgw2026].

The same page describes a failure worth knowing. Two teams may ask for the same website name, and the custom is that whoever created the route first wins. If the owner of the older route later **adds** the name that belonged to the other, they take the traffic, because their creation date is earlier [@k8sgw2026]. Nobody broke in. The tie-break looked at the age of the route, and not at the age of the request for the name. The recommendation is to bind each name to the namespace that may use it.

Help yourself to the design even without Kubernetes: one routes file per team, one owner per prefix, an automated test that refuses a repeated prefix and a shared ceiling that no team changes alone. It is the theorem's "third home" in the form of a folder in Git.

## Gateway rules that a machine can watch
Configuration is text, and text can be tested. The five checks below run before publication and keep what the lesson decided. The selection is the lesson's own; how to write rules like these is in [aula:cincofitness].

1. **Every route has an owner, a time limit and a share of the slots.** If a field is missing, the change does not go through.
2. **The reservations add up to no more than the slots.** If each team asks for 40 and there are five, somebody has promised 200 seats in a cinema of 100.
3. **No prefix belongs to two teams.** And no route accepts "anything" without an exception with a date.
4. **No rule mentions a business word.** A short list, such as discount, plan, overdue bill, lights a warning. A warning, and not a ban: the route's name may contain the word.
5. **The service refuses anyone arriving without proof of identity.** This test calls the service **from inside**, without going through the gateway. It is the only one of the five that looks at the car park.

The fourth check errs in both directions, and serves to start a conversation. The fifth is the one that finds the most surprises, because it tests the assumption that all the rest takes for granted.

## The front desk also serves for moving house
There is a use of the gateway that does not appear among the three tasks and weighs in the decision. As the client knows a single address, the route lets you change who answers without the client noticing. This is how an old system is retired little by little, diverting one path at a time. The plan for that retirement is in [aula:strangler], and the risk of the façade becoming a permanent part of the works, in [aula:fachada].

Two cautions belong here. The gateway routes by what it sees in the request: path, key, header. If the diversion depends on knowing whether **that account** has been migrated, the lookup into the business is back, and the decision calls for a piece of its own, with a date to disappear. And a route that sends part of the traffic to the new version has to send the **same person** always to the same side. Otherwise they watch the bill change every time the screen is refreshed.

# quebre
## The quota check that brought down dozens of products
On 12 June 2025, dozens of Google Cloud products began to answer with errors. The company's public report describes the piece that failed, and it is an old acquaintance of this lesson. Every request to the house's APIs goes through a layer that checks authorisation, policy and **quota**. The central program of that check read a policy with blank fields and crashed. It restarted, read it again and crashed again [@googlecloud2025].

The report lets us separate four decisions, and none of them is "somebody typed it wrong":

1. **The code had arrived with care, and without being exercised.** The new version was installed region by region two weeks earlier. The faulty passage ran only with a kind of policy that did not yet exist. The gradual installation tested nothing.
2. **The data did not get the same care.** The policy was copied to the whole world within seconds, because quota is global.
3. **There was no switch to turn on gradually** that passage.
4. **Coming back was slower than the repair.** The emergency switch-off finished rolling out in about 40 minutes. In one large region, the copies restarting together overloaded the database they depended on, and full recovery there took up to 2 hours and 40 minutes.

There is a bitter detail. The page that informs customers was also down, for the same reason, and the first notice went out about an hour later. When the front desk closes, check that the front desk's telephone is not on the inside.

## The small change that goes everywhere within seconds
Six months later, on 5 December 2025, Cloudflare had an incident of about 25 minutes that hit around 28% of the traffic it serves [@cloudflare2025dez]. The team was making two changes to protect customers. The first followed the gradual process. The second, switching off an internal testing tool, went through the global configuration system, which has no stages. It met an error that had been sitting quietly in the code for years.

It was not the first time. On 2 July 2019, a new rule in the same company's filter used an expression that consumed too much processor time, and traffic fell worldwide. The process allowed, on purpose, rules to be published everywhere at once, so as to react quickly to attacks. Every other program in the house went out in stages [@cloudflare2019]. The case of 18 November 2025, from the same family, is in [aula:explicito] and [aula:primeirahora].

The haste has a legitimate reason: an attack does not wait. What the cases show is that the **fast lane** ends up being used for what was in no hurry. The testing tool could wait.

A sum helps the conversation. The expected time lost in a year is
$$ \text{changes} \times \text{chance of being bad} \times \text{share reached} \times \text{duration} . $$
Suppose 100 changes a year, 1% of them bad, and 40 minutes to undo one. All at once: 40 minutes a year. That is three quarters of what a 99.99% service may be out, which is 53 minutes [@treynor2017, p. 54]. Now start with 1% of the traffic, for 10 minutes, and suppose that stage catches 8 in every 10 bad changes. It gives $0.8 \times 0.01 \times 10 + 0.2 \times 40 \approx 8.1$ minutes. Nearly all of the remainder comes from the two that slipped past. **The value of the stage lies in noticing, and not in going slowly.** A stage with nobody watching repeats Google's mistake: slow and blind.

The numbers are invented. The order of magnitude of the cause has a basis. At Facebook, over three months of serious incidents, 16% were linked to configuration, and in 22% of those the configuration was valid and **revealed** a defect in the code [@tang2015, p. 339]. Among public outages of 32 services with a known cause, configuration accounts for 10%. In 355 of the 597, the cause was not even disclosed [@gunawi2016, p. 6].

## More copies do not buy this
"Run several copies in different zones" is the right advice against the loss of a machine. It does not protect against what hits every copy at the same time, and configuration is the perfect example.

Split the time out of service into two parts. Part $q$ belongs to each copy: disk, machine, zone. Part $k$ is common: configuration, a certificate that expires, the version of the program. If the separate failures are independent and there are $N$ copies, the whole gateway is out for close to
$$ k + q^N . $$

Put $q = 1\%$ and $k = 0.05\%$. With one copy, 1.05%. With two, 0.06%. With three, 0.0501%. With ten, the same 0.05%. The second copy is worth a lot. From the third onwards, you are paying for capacity, and not for availability. What remains is the common part: close to 4 hours and 20 minutes a year. It falls in only three ways: publishing in stages, keeping groups of copies that do **not** receive the same change on the same day, or taking things out of the gateway.

Google's extra-nine rule tightens the ring. A critical dependency should be ten times more reliable than whoever uses it [@treynor2017, p. 52]. The gateway is a critical dependency of **every** route. If a single service behind it promises 99.99%, the gateway would need 99.999%, which is about 5 minutes a year. That is a lot for a small team to sustain, in this lesson's reading. It is better to tell the service the truth and adjust its promise, the subject of [aula:sla].

## When the check breaks, does it open or close?
The gateway could not look up the quota. Does it let the request through or refuse it? Google promised to separate the functions of the piece and make it **fail open**: if one check breaks, requests are still served [@googlecloud2025]. Saltzer and Schroeder teach the opposite. The default should be to deny, because a mistake that denies shows up at once and a mistake that permits may go unnoticed [@saltzer1975].

Both are right, about different checks. The question that decides is what costs more **while the check is blind**.

| Check | Without it, for 30 minutes | On failure |
|---|---|---|
| Who you are | Anybody gets in | Closes |
| This address is internal | Anybody gets in | Closes |
| The partner's quota | Somebody goes past the agreement | Opens, with a rough local ceiling |
| The access record | A line is missing from the report | It depends: for convenience, opens; for a legal duty, ask your legal team |
| Filter against a known attack | The risk from before the filter returns | Choose beforehand, per route |

The right-hand column has to be written **before** the bad day. Whoever does not choose has also chosen: what counts is whatever the library does when it receives an error, and nobody in the room knows what that is.

## The door nobody used
Between 17 and 20 September 2022, customer data from the Australian telephone company Optus was accessed by somebody outside. The sector's regulator took the company to court. According to the trade press that read the filing, the accusation is as follows. There was an access control on the API, weakened by a coding error. The company noticed the error about three years later and fixed it **on the main website**. The same defect remained at another address, exposed to the internet and unused for a long time [@itnews2024].

These are allegations in a court case. The company confirmed the vulnerability, said it would defend itself and would correct the record where necessary. We read neither the filing nor any judgment.

The mechanism, though, is Anderson's second condition: *always invoked*. A correct check on one door says nothing about the door beside it. The inventory of entrances is part of the gateway. A route with no traffic for 90 days should have a date to go, and a security fix should end with the question "where else does this exist?".

## The gateway that wants to help too much
From 2015 to 2017, the Thoughtworks radar kept ambitious gateways in its caution ring. The complaint was that products competing for customers added features until the gateway became a place that was hard to test and to publish, with data transformation and rules far from those who know the subject [@radar2017]. It is the same illness as the bus, told in [aula:soa].

There is serious disagreement. NIST's guide recommends validating the **content** of fields, and gives as an example "the amount must be positive and less than 2 million". It says the gateway can do this, from the description each API publishes, and argues that this is safer than letting each application improvise [@nist228, p. 26].

Who is right about the 2 million? It depends on who wrote the number. If it comes from the contract published by the service's team, and the service checks too, the gateway is applying a copy **with an origin**. If somebody typed the number into the gateway's screen, an orphan rule was born, and on the day the ceiling rises to 3 million the app will refuse what the email accepts. The lesson's test: **delete the rule from the gateway. Does the system become wrong, or only slower and more exposed?** If it becomes wrong, the rule did not belong to the gateway.

## The front desk's records know too much
Recording every request is one of the tasks that suit the entrance best. It is also the one that gathers the most personal data without anybody having decided it.

In Brazil there is a duty and a limit. The *Marco Civil da Internet*, the country's internet law, requires a company that offers an application in an organised, professional way and for profit to keep **access records** for 6 months, in confidence and in a controlled environment [@marcocivil2014, art. 15]. The same law defines what that record is: the date and time an application was used from an IP address [@marcocivil2014, art. 5, VIII].

Compare that with what a gateway records out of the box: the whole path, with everything after the `?`, and sometimes headers and body. An address such as `/bills?cpf=...` puts the person's taxpayer number in a file the whole team consults. The HTTP standard warns that addresses are made to be shared and turn up on screens and in logs, and so are no place for sensitive data [@rfc9110, section 17.9].

Three decisions fit in one meeting: which fields to record, who reads them and on what day to delete them. Data the business needs under another law stays in the service, with its owner. What data protection law asks of whoever handles these records is in [aula:lgpd], and deciding how your case is classified is work for your legal team. The text we read is the original publication; check the wording in force.

## The queue at the front desk
Every request for change goes through the central team. It settles 20 a week and receives 18. That looks comfortable. In a simple queue, with variable arrivals and durations, the mean wait is $1/(\mu - \lambda)$, that is, half a week: two and a half working days for one line of routing. At 19 a week, the wait doubles to 5 days.

Now give each team the file with its own routes, with an automated test, and leave to the centre the 4 changes that touch what is shared. The wait for those falls to $1/16$ of a week, less than half a day. Nobody worked faster. What left the queue was what did not need to be in it. The formula and its assumptions are in [aula:littleproc].

The sign that comes before the problem is social. Teams start asking for "a generic route, that accepts everything after `/v1/`", so as not to go back to the queue. The generic route erases the front desk without switching it off.

## Eleven days of waiting, thirty-five minutes of work
The formula shows the size of the queue. It doesn't show why sensible people build one. The chain of petrol stations in this scene, its people and its numbers do not exist.

Request 311 has one line: "publish `/refuellings` for the fleet card". This is its history, in working days.

| Day | What happened | Hands on the request |
|---|---|---|
| 0 | Salete, from the fleet card team, opens the request | 5 min |
| 4 | The front desk team reads it and asks: "what time limit, and who calls it?" | 5 min |
| 5 | Salete answers | 5 min |
| 9 | Someone writes the route, someone else reviews it | 20 min |
| 11 | The route goes out, in the weekly window | 0 |

That is 35 minutes of work in 88 office hours. Salete has told this to anyone who would listen. The front desk, with three people, serves eleven teams. In the corridors its nickname is "the registry office".

### What the nickname leaves out
Nicanor coordinates the front desk and knows the nickname. In August a team was in a hurry, he obliged, and the new route swallowed the path used by the pumps. For 40 minutes nobody could pay by card at any station. The report carried his name. The name of whoever had asked him to hurry went into a footnote. Since then, every request goes through him. To Salete, that is clinging to control. From his chair, it is the only defence of someone who pays alone for the mistakes of eleven.

There is a second reason, which Nicanor admits only to Corina, on his own team. He has asked for two new posts next year, and the case for them is the length of the queue. If the queue shrinks, the request shrinks with it.

Corina does what nobody had done: she reads the quarter's 132 requests. In 96, the change touched only the service of whoever was asking. The team that knew the answer was the one waiting. The other 36 touched something shared, such as identity, slots or a disputed name. In those, the front desk knew more.

### When a gatekeeper helps, and when it delays
Michael Tushman and Ralph Katz studied "gatekeepers" of another kind: people who brought outside information to research and development groups, in a single organisation. They compared projects with and without them. The go-between helped when the task was local, full of the house's own vocabulary. When the task spoke a universal language, direct contact worked better [@tushman1980]. We read the abstract. The bridge to routes is this lesson's, and it agrees with Corina's count: a go-between is worth having where it translates something the other side doesn't know.

On approving changes, the DORA research programme reports that review by people outside the team goes along with worse delivery, with no evidence of fewer failures [@dora2026]. These are associations drawn from surveys, and the people who publish them also recommend a way of working. The finding weakens the sentence "it's slow, but it's safe". It doesn't prove that taking the review away would leave everything else the same in Nicanor's chain.

### Two ways out, and both hurt
**Hire two people.** It brings relief in about four months, and a single pair of eyes still sees everything. The cause of the queue stays where it is.

**Hand back the 96.** Each team writes its own routes, and an automated test refuses a repeated prefix, a route with no owner and a time limit above the ceiling. The front desk keeps the 36 and promises an answer in two days. The price: building the tests takes five weeks from the same three people, and in that time the wait rises to about 15 days. Afterwards, some bad route will get through, and the team that wrote it is the one that gets woken up. Salete wanted speed. She will get a pager as well.

Nicanor chooses the second, with four teams first. And he rewrites his request for posts: one person instead of two, to look after the tests. It is a weaker request, and a truer one.

::: exercicio Announce that it will get worse
Write Nicanor's message to the eleven teams, in up to six sentences. The wait goes from 11 to 15 days for five weeks, and nobody's share of the blame needs to appear.
:::
::: solucao
One version: "Of the quarter's 132 requests, 96 touched only the service of the team that asked, and you waited 11 days for something you knew better than we did. From 5 May, four teams will write their own routes, with a test in place of our reading. To build that, the wait goes up to about 15 days until then. A request that protects customers or money jumps the queue: write 'urgent' and the reason. The route comes with its alarm, and I'd like to hear now from anyone who has no way of answering it. On Friday at 10 am I'll show the 36 cases that stay with us, and why."

**Marking, from 0 to 5.** Says it will get worse, with a number and an end date (2). Shows the count that justifies the change (1). Tells the teams what they gain **and** what they will carry (1). Opens a path for the urgent, or for those who can't manage (1). Anyone who uses August as a defence loses a point.
:::

**One step up.** A principal sorts the requests with one question: who already knew the answer? Radamés, the director, has more to look back on. After August he wanted to know "who let it through?", and the target he gave the front desk was "no incidents". He got it. In the annual report, the incidents row shows a zero, and no row counts the days. He bought caution, and the bill reached the eleven teams without his name on it.

## Who is left outside
A limit per internet address seems neutral. It treats as one person everybody who goes out through the same connection: the school, the library, the health centre, the neighbourhood served by a small provider. Those with a connection of their own never see the 429. Those who share one do see it, and read on the screen that **they** are misusing the service.

The same goes for a small partner, without a team to write a client that reads headers and waits its turn. And for anyone who uses a screen reader or an old browser that the filter takes for a robot. These are the lesson's inferences, and not findings from a study. You can check them in your own system: split the 401s, 403s and 429s by kind of client and by network, and look for groups in which refusals are far higher. Limit by identified person whenever there is one. And write, in the refusal message, a path with people at the other end.

## When not to have a gateway
- **One service, one client.** A library or the server itself does the job.
- **Conversation only inside, between one team's services.** The extra hop costs and protects nobody new.
- **Nobody to look after it at night.** It is on the path of everything. It needs a name on the rota.
- **The hope that it will replace the check in the service.** Then it makes security worse, because it invites people to remove the lock.

::: limite Where these cases come from
Google and Cloudflare told their own incidents, with an interest in showing control. The Optus case arrives through the press and through one side of the litigation. All three explain **how** the failure happens. None says how often, or how many times a gateway prevented something worse. That second number is not usually published.
:::

# agora
## Forty-five minutes with the gateway's configuration open
Call whoever looks after the gateway, whoever looks after one service and whoever deals with customers. Open the real configuration.

1. **List the rules** of one busy route. All of them, including those nobody remembers writing.
2. **Apply the three tests** to each: information, sameness, passage. Mark the right home.
3. **Write down who owns the number.** Who can change this time limit without asking permission?
4. **Look for the car park.** From where can the service be reached without going through the gateway?
5. **Fill in "opens or closes"** for each check.
6. **Ask how far a change goes** in the first 10 minutes, and who would be watching.
7. **Ask customer support** for three cases of people stopped by mistake in the last month.

The result fits on one card per route, kept beside the configuration:

| Field | Example from Luz Comum, fictional |
|---|---|
| Route and owner | `/bills`, bills team |
| Who may call | App and partner, with a key |
| Pace and shock | Partner: 100 a minute, bucket of 20 |
| Time limit and slots | 1 second; up to 30 of the 100 slots |
| If the check fails | Identity closes; quota opens with a local ceiling |
| What the service checks again | Whether the bill is that person's |
| Who calls from inside | The email job, with its own identity |
| Review | A route unused for 90 days goes |

## Exercises
::: exercicio 1. Which home?
Say whether each rule goes to the gateway, the BFF or the service, and which test decided: (a) refuse a request without a certificate; (b) hide the chart when the screen is narrow; (c) block the duplicate bill for anyone who has already asked for three this month; (d) a 2-second time limit for `/usage`; (e) show the amount with a decimal comma in Brazil; (f) stop the partner from seeing members' names.
:::

::: solucao
(a) Gateway. The request brings everything that is needed, and it holds for all.

(b) BFF, or the screen itself. It exists because of the channel.

(c) Service. It depends on the person's history: it fails the information test.

(d) Gateway, with a value chosen by the usage team and a shared ceiling.

(e) Screen or BFF. It is presentation. The service sends the number and the currency.

(f) Service, which receives who is asking and decides what to return. If only the gateway cuts the field, any internal path that serves the partner hands it over. The gateway may cut it **as well**, as a second layer.
:::

::: exercicio 2. The size of the shock
A service can bear at most 80 requests in any 60 seconds. The contract with the partner is for 60 a minute. (a) Will a fixed window of 60 do? (b) Which bucket will do? (c) And if the contract were for 75?
:::

::: solucao
(a) No. The worst case is 120.

(b) $b + 60 \le 80$, so $b \le 20$, refilling 1 a second.

(c) $b \le 5$. The partner would have to spread its requests well, because six at once already hit the limit. Tell them before signing. A contract for 75 with a bucket of 5 looks more generous than one for 60 with a bucket of 20, and for anyone who sends in bursts it is worse.
:::

::: exercicio 3. Who took the slots?
The gateway has 80 slots. Search receives 100 requests a second of 0.1 seconds. The report receives 5 a second and has started to take 30 seconds. (a) What is the floor on refusals? (b) Which time limit for the report keeps total use at half of the slots? (c) The report really does need 30 seconds. What do you propose?
:::

::: solucao
(a) $A = 10 + 150 = 160$, and $1 - 80/160 = 50\%$ for everybody, search included.

(b) $10 + 5T \le 40$, so $T \le 6$ seconds.

(c) A time limit of 6 seconds would kill every report. It should not hold a slot at all: accept the request, return a receipt with an address and notify when it finishes. It is the decision in [aula:sincassinc]. Until that is ready, reserve a small number of slots for the route.
:::

::: exercicio 4. The partner that swears it is right
The limit is 1,000 a minute, split equally among 5 copies. The partner sends exactly 1,000. (a) What share is refused with a draw for every request? (b) And if it uses a single connection, tied to one copy? (c) What should the contract say?
:::

::: solucao
(a) $\sqrt{4/(2\pi \cdot 1000)} \approx 2.5\%$.

(b) That copy accepts 200. The other 800 are refused, or 80%.

(c) The agreed number, how it is counted, the slack to expect and how connections behave. Or a shared counter, if the partner cannot tolerate the 2.5%. It charges one more lookup per request and one more piece that can fail.
:::

::: exercicio 5. Prove when the two readers agree
Let $g$ be the function with which the gateway tidies a request $x$, and $s$ the function with which the service reads what it receives. The gateway applies a rule $P$ to $g(x)$ and forwards $g(x)$. (a) Show that, if $s(y) = y$ for every $y$ that comes out of $g$, the service opens only what $P$ approved. (b) Give an example in which the condition fails even with the two functions equal.
:::

::: solucao
(a) The service receives $y = g(x)$ and opens $s(y) = y$. The rule was applied to that same $y$. So what is opened is what was approved.

(b) Let $g = s$ be decoding done **once**, and $x$ = `/%2569nternal`. Decoding once gives `/%69nternal`, and the rule approves, because the text does not start with `/internal`. The service decodes again and opens `/internal`. The condition asks that tidying what is already tidy changes nothing, and here it does. Two ways out: refuse requests that still contain `%` after tidying, or decode on one side only.
:::

## A qualifying case: fourteen services and a radical proposal
::: exercicio Decide with facts that pull in different directions
Luz Comum has grown. It has 14 services, 5 teams, an app, a website and 3 partners. All the numbers are invented. You have been given seven facts.

1. Changing a route takes 9 working days. The gateway team says the work itself takes 2 hours.
2. Last year there were three general outages. Two came from gateway configuration published to every copy at the same time, lasting 35 and 50 minutes. The third was the cloud provider's.
3. An audit found 2 services that answer from inside without asking who is calling.
4. The app team wants the gateway to join six calls for the home screen. It says it is "faster in the gateway".
5. The largest partner complains of 429s on about 7% of its requests and swears it respects the limit of 100 a minute. The gateway runs 4 copies.
6. The legal team requires a single record of who accessed usage data.
7. The board proposes ending the gateway and letting each service protect itself, "as large companies do".

Propose a decision, say what you would do in the first month and what would make you change your mind.
:::

::: solucao
**What the facts say when read together.** Fact 1 is a queue: 2 hours of work and 9 days of waiting. More people help little while every route goes through the centre. Fact 2 adds up to 85 minutes in the year, above the 53 that a 99.99% target would allow. What the two outages share is the **reach** of the publication, and not the existence of the gateway. Fact 5 has an explanation without culprits: a quota split in four, a draw, and the formula gives 6.9% for a client that sends all 100. Before replying to the partner, check how the copies count.

**One defensible decision: the hybrid pattern, with a smaller gateway.** Identity, pace, records and the ceiling on slots stay at the centre. Routes and time limits go to the teams, in files with an owner and an automated test. Permission for each bill stays in the service. The home screen gets a BFF from the app team: joining six calls is the need of one screen, and the gain in speed comes from joining **close to the services**, which a BFF does too.

**Why turn down proposal 7 now.** The distributed pattern solves the reach of a mistake and the queue. It requires 5 teams to look after 14 checks, and somebody to prove that all of them are switched on. Fact 3 shows that two do not even exist. Fact 6 becomes harder. A company that forgets 2 in 14 with a central place would forget more with fourteen. The proposal can return when there is a platform that installs the same check everywhere.

**The first month, in order of risk.** First, the 2 open services: they start to require identity. Second, publication in stages, starting with one copy, with somebody watching and an automatic way back. Third, a routes file per team. Fourth, settling the count with the partner.

**Another defensible decision** is having two gateways, one for partners and one for the house's own channels. It halves the reach and separates who can delay whom. It costs keeping two configurations equal in the shared part, and you have to show how to stop them drifting apart.

**What would change my mind.** If configuration outages continue after the stages. If the single record can be put together from the services. If there are more than 15 teams.

**Marking criteria.** (a) Recognises the queue in fact 1. (b) Attributes fact 2 to the reach of the publication. (c) Works out the 6.9% or asks how the copies count, before blaming the partner. (d) Treats fact 3 as the most urgent. (e) Separates the home screen from shared policy. (f) Does not answer fact 7 with authority ("large companies") or with fear, and says under what condition it would be the right choice. (g) Says what to measure to know whether it worked. Anyone who proposes deleting or keeping the gateway without touching (b) and (d) does not pass.
:::

## A research project that fits in one semester
**Question.** How often does a business rule leak into the gateway's configuration, and does the leak grow with the age of the repository?

**Method.** Choose 40 to 60 public repositories with gateway configuration and at least two years of history. For each rule, two people apply this lesson's three tests without seeing each other's answer. Measure agreement before discussing the cases in which they differ. If it is low, the first finding is that the tests are ambiguous, and that is already a result.

**Analysis.** The share of business rules per repository, over time, with a model that treats each repository as a group.

**Threats.** A public repository differs from what companies use. Tutorial examples inflate the sample: define beforehand how to exclude them. The name of a route misleads whoever classifies it. And the definition is this lesson's, so the study tests the definition together with the phenomenon.

**What it would change.** If leaks are rare, the warning against ambitious gateways has aged, and the effort should go to the reach of changes.

# lembrar
## What is firm, what is custom and what is a bet
**Proven.** A fixed window lets up to double through. A bucket accepts at most its size plus the refill. Splitting a quota among copies refuses those who keep the agreement. Shared slots spread one service's slowness to all. These are results of simple models, and hold within their assumptions.

**Documented, with limits.** A configuration change at the entrance, published everywhere at once, has brought down enormous services more than once. Filters and programs read the same request in different ways, and this has been confirmed more than a thousand times in the laboratory.

**Custom.** "The gateway looks after security." "Microservices need a gateway." "No rules at all in the gateway." All three sentences cut the conversation off where it ought to begin.

## The debate: check at the centre or at every edge?
::: debate Two inheritances that still compete for the design
**At the centre.** Anderson asks for a small piece that nobody goes around and that can be tested [@anderson1972, p. 17]. NIST's guide recognises in the central pattern a single point of enforcement, simple to watch and audit [@nist228, p. 32].

**At every edge.** Saltzer and Schroeder ask for the minimum of common mechanism [@saltzer1975]. Bellovin proposes writing the policy in one place and enforcing it on each machine, because the single door assumes that everybody inside deserves trust [@bellovin1999, p. 37]. Andrade comes close to this when he points out that checking in the service allows finer rules and isolates outages better [@andrade2024, p. 51].

**Under what condition each side is right.** The centre wins with few services, small teams, old systems that cannot defend themselves and a duty to show a record. The edge wins with many teams, heavy internal traffic and a platform that installs the same check everywhere. Without that platform, "everyone checks" tends to mean that some forgot. This lesson's position: **a coarse check at the centre, a fine check in the service, numbers with owners, and the smallest possible reach for each change.**
:::

## Open problems
::: aberto Making everyone read the same request
Akhavani and colleagues worked with HTTP/1.1 and leave HTTP/2 and other sets of programs to future research [@akhavani2025]. **How to investigate:** generate pairs of real pieces, gateway and service, and look for requests that both accept and understand differently. **Data:** public versions of the most widely used programs. **Threat:** what appears in the laboratory depends on configuration, and real configuration is rarely the factory one.
:::

::: aberto Proving that a scattered check is switched on
NIST records that auditing the distributed pattern can be challenging, because enforcement is spread over every copy [@nist228, p. 38]. **How to investigate:** plant, in a test system, services without the check, and measure how long each auditing method takes to find them. **Threat:** whoever plants them knows where to look. Another team has to do the search.
:::

::: aberto Measuring who was stopped without deserving it
We did not find in this search a study that estimates the share of unfair refusals in production gateways, or how it is spread among groups of clients. **How to investigate:** draw refusals by lot, contact the person or the partner and ask what they were trying to do. **Threat:** those who gave up do not reply, and the record of refusals may hold too much personal data. Ask for ethical approval.
:::

## Take this to Monday
1. Choose one route and apply the three tests to its rules.
2. Give every number an owner: time limit, pace, bucket size, slots.
3. Find out whether there is a path to the service that does not go through the gateway.
4. Send the next change to a single copy, with somebody watching.
5. Write "opens" or "closes" beside each check.
6. Count the refusals of legitimate people, and not only the refusals.
7. When you are asked to join answers in the gateway, offer a BFF with an owner.

**What would change this lesson.** A study comparing organisations before and after they changed pattern. Or evidence that rules generated from the service's contract stay in the gateway for years without drifting from their origin. Until then, the front desk checks badges, gives directions and keeps a record. The one who settles the matter is the office.
