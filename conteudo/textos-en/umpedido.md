# ideia
## Depth is a question about reasons, not a count
The first pass followed two requests and ended with an uncomfortable sum: three controls on the list, two in practice. This part takes that sentence seriously. What makes a stack of controls a **defence in depth**?

::: definicao Defence in depth, in this lesson
A set of controls has depth against a threat when three things hold:
1. **Sequence.** To do the damage, the threat has to beat more than one of them.
2. **Different reasons.** What makes one fail does not, by itself, make the other fail.
3. **Warning.** The defeat of one of them leaves a signal that somebody reads in time.
:::

The definition belongs to this lesson. Notice the words "against a threat". The same nine controls may have depth against a flood of requests and none against a stolen password. Asking "do we have defence in depth?" without saying against what has no answer.

NIST's catalogue of controls asks for something close. In the item on architecture, it says to **allocate** controls to places and layers and to make sure that they work in a coordinated way and reinforce each other. It explains the gain with two arguments: the attacker needs more work, and the chance of being seen goes up. And it gives a warning that is seldom quoted: controls in layers can get in each other's way, with system lockout and cascading alarms [@nist80053, p. 199-200].

The second argument, being seen, is the one that most often vanishes from presentations. A layer that refuses in silence makes work. A layer that refuses and **warns** makes time.

## The idea came from places where mistakes are expensive
"Defence in depth" is a military expression, and nuclear engineering was what turned it into a method. The international safety group of the International Atomic Energy Agency published a report on nothing else in 1996. It describes **five levels**: prevent the deviation, control the deviation, control the foreseen accident, limit the severe accident and protect the population if everything fails [@insag10, p. 8-12].

Three sentences from that report hold for a library service.

- **Independence between the levels is a key element.** The aim is that a failure at one level, or even at more than one, does not spread to the next [@insag10, p. 5].
- **Having several levels does not allow you to run without one of them.** A level under maintenance is not covered by the others by decree [@insag10, p. 5].
- **The last level does not excuse the first ones.** The response to an accident cannot serve as a justification for weak design [@insag10, p. 11].

Translated to renewing a loan, the five levels show a gap in the list of nine. The translation belongs to this lesson.

| Level | At the plant | At Cais |
|---|---|---|
| 1. Prevent | Design with margin, good materials | Strict format, minimal role, reviewed code |
| 2. Control the deviation | Instruments that correct | Request limit, identity |
| 3. Control the foreseen | Safety systems | Owner of the loan, repeated request, allowed exit |
| 4. Limit the severe | Containment | A log that somebody reads; the power to switch off an account |
| 5. Protect people | Emergency plan | Tell Hugo, undo the renewal, explain what happened |

The nine controls live almost entirely on the first three levels. The ninth, the log, only becomes level 4 when someone reads it and can act. Level 5 is not on the list: it is not a control on the request, it is a promise to whoever was affected. Who answers for it is in [aula:respostaseguranca].

## Redundancy, diversity and separation are three things
Bev Littlewood and Lorenzo Strigini, of City University in London, spent decades measuring why systems with repeated parts fail together. In 2004 they took the tools to security. The paper starts by cleaning up the vocabulary [@littlewood2004, p. 5-7 of the manuscript].

| Word | What it is | Example at Cais | What it helps against |
|---|---|---|---|
| Redundancy | More than one of the same | Two copies of the edge | One machine going down |
| Separation | Parts that share no causes | The edge's key kept far from the service's key | One loss that would take both |
| Forced diversity | Parts built in different ways | The edge checks the token, the service looks up the owner in the database | A mistake shared by whoever built both |
| Tailored diversity | Each part is strong where the other is weak | A minimal role behind a format check | The threats that most often get past the first |

The fourth row is the most demanding definition of depth we found: each layer should be **especially strong against what most often gets past the ones before** [@littlewood2004, p. 7 of the manuscript]. It changes the conversation when it is time to buy. The question stops being "is this product good?" and becomes "does it catch what the others let through?".

Two copies of the same lock, facing someone with the key, count as one. The authors record that this is the classic objection to redundancy in security, and answer calmly: it depends on the threat. Copying servers protects against fire. It does not protect against a flaw that is in every copy [@littlewood2004, p. 7-8 of the manuscript].

## Who disagrees, and why
**"Too many layers is the problem."** Charles Perrow argued that defences in depth also produce complexity and opacity, and the one who reminds us is the creator of the Swiss cheese model himself, when he tells the model's history [@reason2006, p. 4]. More parts, more interactions that nobody foresaw.

**"Security comes from the foundations."** One school prefers to eliminate the class of flaw rather than pile up protection against it. If the service can only read loans belonging to whoever asked, the ownership check stops depending on a programmer's memory. It is a good argument in favour of layer 1, and not against the others.

**"Depth becomes an excuse."** If there are nine controls, each team may think that care belongs to the other eight. This has been studied outside computing, and the section "Break it on purpose" returns to it with cases.

The three criticisms are right under different conditions, and none of them says to have a single control. They say to know **what each one adds**.

## What belongs to the neighbouring lessons
Finding the threats before choosing controls is [aula:ameaca]. Confidentiality, integrity and availability are [aula:cia]. Reducing a permission with proof of use is [aula:menorpriv]. Verifying identity and context at every request is [aula:zerotrust], and the care of keys is [aula:cripto]. What the edge should and should not decide, the request limit and the choice between open and closed when a control breaks are in [aula:gateway]. The part placed in front of an old system is [aula:fachada], and the one that takes extensions from outside is [aula:microkernel]. The sum for two copies that go down together is in [aula:c4din]. Here there is a single thread: follow one request and ask, at each stop, *for what reason does this one fail, and who else fails for the same reason?*

# imagine
## The hospital gets the sequence right and hides who is watching
The hospital visit shows three things well. The stops come in order. Each looks at something different. And the borrowed tag beats all the ones that look only at the tag.

It misleads in three places.

**The visitor walks slowly and is seen.** At the hospital, someone who tries the wrong door five times draws attention without anyone having planned it. A service refuses five thousand attempts a minute and looks the same as ever. The watchfulness a building gets for free has to be built into a system.

**The stops were put there by the same person.** In the building, reception and nursing have different managers. In a system, it is common for the same team, the same library and the same administration credential to hold up all nine stops. From outside there are nine. From inside, three or four.

**The attacker can come back tomorrow.** The visitor has one afternoon. Someone who wants to get into a system can try for months, learn from each refusal and choose the weakest stop. That changes the sum: the average of the whole hospital no longer matters, and what counts is the worst door.

The image also hides who is waiting outside. The grandmother with no document, the person whose name has changed, the one who cannot read the sign: each stop holds them up more than it holds up whoever came to deceive, because whoever came to deceive is prepared.

# preveja
## "Nine controls protect more than three"
They do if the reasons are different. Intuition counts layers, because layers appear in the drawing. Reasons do not.

John Knight and Nancy Leveson tested the most optimistic version of this idea in 1986, with programs written by separate teams. The failures coincided far more than independence would allow [@knight1986]. The experiment and its lesson for systems are told in [aula:bff]. What matters here is the deeper reason, which Littlewood and Strigini repeat: separate teams find the **same parts** of the problem hard. Separating the people does not separate the difficulty.

## "If each fails 1 time in 10, all three fail 1 time in a thousand"
The sum holds only with independence, and hardly anyone says so aloud. Littlewood and Strigini are blunt: claims of independent failure are hard to justify and rarely, if ever, correct [@littlewood2004, p. 5 of the manuscript].

Before reading the next section, risk a guess. Three controls fail 1 time in 10, 1 in 20 and 1 in 50. You **know nothing** about the link between them. What is the strongest claim about security you can honestly make: 1 in 10,000, 1 in 500 or 1 in 50?

## "A control that has never stopped anything is surplus"
It may be switched off, it may be unnecessary or it may sit behind another that stops everything first. All three situations produce the same report, with a zero. The short part suggested a wrong request on purpose, and the suggestion settles the doubt: with the ones in front switched on, the test measures the set; with them switched off in a rehearsal environment, it measures that control.

The opposite misleads too. The control that stops the most tends to be the first in line, and not the best. It receives everything. The last receives only what is left, and each of its refusals is news: it means the others failed.

## "A modern edge settles it"
The kind of failure that request B represents has a name, broken object level authorisation, and has led OWASP's list of API risks since 2019. A 2026 study gives an idea of how it shows up. Bandana Kaur, of a company in the field, started from the 200 most upvoted public reports on a bounty platform, classified 107 and confirmed the failure in 84 [@kaur2026, p. 1 and 4]. In 35 of them, 41.7%, the person **did** something to someone else's object: deleted, approved, transferred. In 31, 36.9%, they reached the object by swapping the identifier [@kaur2026, p. 10]. The difference between the two groups is within the margin of error, and the order reverses when each company counts equally. What stands is that acting on someone else's object is as common as reaching it.

Renewing Hugo's book belongs to the first group. The author warns that this family is under-represented in guidance for programmers [@kaur2026, p. 1]. Read it with two precautions. It is a text not yet peer reviewed, with classification helped by a language model. And the sample is not a random draw: it is the most upvoted reports, from companies that pay for reports, among which finance and health appear little [@kaur2026, p. 22].

One number from the same study brings down another short cut. Swapping the identifier `31` for a long random code makes guessing hard. Even so, 39.2% of the cases with a known format used identifiers that were not sequences: codes, usernames, emails [@kaur2026, p. 22]. Hiding the number does not check the owner.

# rodar
## Four requests, nine stops
The story in the first pass had two requests. Add two more, from the same afternoon. In **request C**, someone with Nara's password, on another device, renews her books and reads her history. In **request D**, the field "address for the receipt" arrives with the address of a machine inside the library. The cases and times are invented.

| Stop | A: her own | B: Hugo's | C: stolen password | D: internal address |
|---|---|---|---|---|
| 1. Connection | passes | passes | passes | passes |
| 2. Limit | passes | passes | passes | passes |
| 3. Identity | passes | passes | **passes**: the password is right | passes |
| 4. Format | passes | passes | passes | passes, if the rule only asks for "an address" |
| 5. Owner | passes | **stops**, 38 ms | passes: the owner is Nara | passes |
| 6. Repeated | passes | not reached | passes | passes |
| 7. Minimal role | writes | not reached | writes | writes |
| 8. Exit | passes | not reached | passes | **stops**, 71 ms |
| 9. Log | notes | notes the refusal | notes everything as normal | notes the refusal |

Read column C from top to bottom. Nine controls, no fault, and the wrong request reaches the end in 76 ms, with an impeccable line in the log. The only clue is the new device, and nobody looked for it. It is of this column that the question "do we have defence in depth?" has to be asked, and there the answer for Cais is no.

Column D brings another surprise. Control 8 worked, and it worked **after** the write. The renewal stood and the receipt did not go out. Nara will see an error for something that succeeded, and will probably try again. That is where control 6, designed for another problem, saves her from a double renewal. A late control has to say what happens to what has already been done.

## What can be claimed without knowing anything about the link
The challenge in the short part uses three controls that fail 1 time in 10, 1 in 20 and 1 in 50. With independence, 1 wrong request in 10,000 gets past all three. And assuming nothing?

::: teorema The honest range
Let $p_1, \dots, p_n$ be the chances of each control letting a wrong request through, and $P$ the chance of **all** letting it through. Then
$$ \max\Big(0,\ \sum_{i=1}^{n} p_i - (n-1)\Big)\ \le\ P\ \le\ \min_i p_i $$
and both extremes can happen.
:::

::: demonstracao
**From above.** If all let it through, the best of them did. So $P$ does not exceed the chance of the best. The limit is reached when the failures fit together: whenever the best fails, the others fail too.

**From below.** The chance of at least one stopping it is at most the sum of the chances of each stopping it, $\sum_i (1-p_i) = n - \sum_i p_i$. So $P \ge 1 - n + \sum_i p_i$, and no chance is negative. The limit of zero is reached when the failures avoid each other, which is possible if the sum of the $p_i$ is at most $n-1$ and the controls are well chosen.
:::

For the challenge, the range goes from zero to **1 in 50**. Someone who knows nothing about the link can claim that the three together are as good as the best of them. Only that. All the rest of the promise, from 1 in 50 to 1 in 10,000, comes from information that the team has to have and show.

| What the team knows | What it can claim |
|---|---|
| Nothing about the link | At most 1 in 50 |
| The first two go down together, 1 time in 10, as in the challenge, and the third has nothing in common with them | 1 in 500 |
| The three fail for unrelated reasons, and there is a test that shows it | 1 in 10,000 |
| The third is strong precisely on what gets past the others | Better than 1 in 10,000 |

The second row hides a decline. If the second control still failed 1 time in 20, the pair would let a request through at most 1 time in 20, by the theorem, and the set at most 1 in 1,000. The challenge assumes more: by sharing the credential, the better control starts to fail as often as the worse one. The dependence did not only remove a layer from the sum. It removed the better of the two.

The last row surprises those who learned that independence is the ideal. It is only halfway.

NIST's catalogue looks stricter than the theorem. It says that the conservative assumption is to trust a set as much as its **least** trustworthy part, and that piling up layers does not raise that trust [@nist80053, p. 261]. The theorem says that the set is worth at least its **best** part. The two sentences answer different questions, in this lesson's reading. The theorem's assumes that each control, when it fails, only stops blocking. NIST's covers the part that, when it fails, begins to work against the others: a hijacked filter that reads the traffic, an administration tool that switches off the rest. Before using the honest range, ask of each control: *if it is taken over, does it only stop helping, or does it start doing harm?*

## The link has a formula
To see where the difference comes from, we have to stop speaking of "a wrong request" and speak of **types** of wrong request. Some are easier to catch for any control. Others are hard for all.

::: teorema Two layers and the covariance
Let $x$ be a type of wrong request, drawn according to how often it appears. Let $a(x)$ and $b(x)$ be the chances of layers A and B letting $x$ through, with independent failures **for each fixed $x$**. Then the chance of a wrong request getting past both is
$$ P = \bar a\,\bar b + \operatorname{cov}(a, b) $$
where $\bar a$ and $\bar b$ are the averages of each layer.
:::

::: demonstracao
For fixed $x$, the chance of getting past both is $a(x)\,b(x)$. Over all types, it is the average $E[a\,b]$. By the definition of covariance, $\operatorname{cov}(a,b) = E[a\,b] - E[a]\,E[b]$. Isolating $E[a\,b]$ gives the result.
:::

The equation has been used for decades for repeated programs, and Littlewood and Strigini took it to attack detection [@littlewood2004, p. 11-12 of the manuscript]. It says three things.

**The same layer twice is worse than it looks.** If $b = a$, then $P = E[a^2]$, which is never smaller than $\bar a^2$, because variance is not negative. Equality holds only if all types are equally hard. This happens even with copies that fail by separate draws.

**Nor do separate teams bring the covariance to zero.** If what is hard for one is hard for the other, it is positive.

**The ideal is negative covariance.** Layer B catches what A lets through. It is tailored diversity written as a formula.

## The nine controls against six types of problem
The program puts invented numbers on the Cais list. The table `passes` holds the chance of a type of problem getting past each control; whatever is not written always passes. The log was left out because it stops nothing. At the end, it compares the true average with the sum that multiplies the averages.

```python rodar
from math import prod

share = {
    "listening in": 0.1,
    "flood": 0.3,
    "stolen password": 0.2,
    "other's book": 0.2,
    "odd field": 0.1,
    "repeat": 0.1,
}
passes = {
    "connection": {"listening in": 0.01},
    "limit": {"flood": 0.05, "stolen password": 0.9},
    "identity": {"stolen password": 0.6, "flood": 0.5},
    "format": {"odd field": 0.1},
    "owner": {"other's book": 0.02},
    "repeated": {"repeat": 0.05, "flood": 0.8},
    "role": {"odd field": 0.3, "stolen password": 0.9},
    "exit": {"odd field": 0.5},
}


def passes_all(attack):
    return prod(c.get(attack, 1) for c in passes.values())


def average(control):
    return sum(share[a] * control.get(a, 1) for a in share)


for attack in share:
    print(f"{attack:16}{passes_all(attack):7.1%}")
truth = sum(share[a] * passes_all(a) for a in share)
naive = prod(average(c) for c in passes.values())
print(f"{'true average':16}{truth:7.1%}")
print(f"{'multiplying':16}{naive:7.1%}")
```

The multiplication was wrong, and wrong on the side nobody expects: it forecast 25.8%, and the true average is 11.5%. The reason is a good one. The Cais controls are specialists, each strong where the others are not looking. The covariance works in our favour.

Now look at the line for the stolen password: **48.6%**. Almost half get through. The set has a respectable average and one open door. The average does not lie; it answers another question.

```svg alt="Bars with the chance of each type of problem getting past every control: listening in 1%, flood 2%, stolen password 49%, other's book 2%, odd field 1.5% and repeat 5%; a line marks the average of 11.5%" legenda="Five bars almost vanish and one dominates. The dashed line is the average, the number that usually goes to the meeting. An attacker looks at the longest bar."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">gets past every control</text><text x="140" y="61" font-size="15" text-anchor="end" fill="#e6edf3">listening in</text><rect x="150" y="45" width="3" height="22" rx="4" fill="#34d399"/><text x="388" y="62" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">1%</text><text x="140" y="97" font-size="15" text-anchor="end" fill="#e6edf3">flood</text><rect x="150" y="81" width="7" height="22" rx="4" fill="#34d399"/><text x="388" y="98" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2%</text><text x="140" y="133" font-size="15" text-anchor="end" fill="#e6edf3">stolen password</text><rect x="150" y="117" width="165" height="22" rx="4" fill="#fb8b8b"/><text x="388" y="134" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">48.6%</text><text x="140" y="169" font-size="15" text-anchor="end" fill="#e6edf3">other's book</text><rect x="150" y="153" width="7" height="22" rx="4" fill="#34d399"/><text x="388" y="170" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">2%</text><text x="140" y="205" font-size="15" text-anchor="end" fill="#e6edf3">odd field</text><rect x="150" y="189" width="5" height="22" rx="4" fill="#34d399"/><text x="388" y="206" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">1.5%</text><text x="140" y="241" font-size="15" text-anchor="end" fill="#e6edf3">repeat</text><rect x="150" y="225" width="17" height="22" rx="4" fill="#34d399"/><text x="388" y="242" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">5%</text><path d="M189 38V262" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="189.1" y="282" font-size="15" text-anchor="middle" fill="#facc15">average 11.5%</text></svg>
```

::: teorema Whoever chooses does not meet the average
If the attacker can choose the type $x$, the chance of getting through is $\max_x P(x)$, where $P(x)$ is the chance of $x$ getting past every control. It is always greater than or equal to the average, and equal only if all the types that appear get through with the same chance.
:::

::: demonstracao
The average is a sum of $P(x)$ with weights that add up to 1. A weighted average never exceeds the largest value. If some type with positive weight has $P(x)$ below the maximum, the average is strictly below it.
:::

From this comes the rule for spending the next pound. Improving the format from 1.5% to 0.1% changes the average by 0.14 points and changes nothing for whoever chooses. Improving identity so that the stolen password gets through half as often brings the worst door down from 48.6% to 24.3%. **Always start with the largest line, and not with the favourite control.** The average serves for unintended mistakes, such as the request repeated by a phone with no signal. The maximum serves for those who want to get in.

The model has a limit that must be kept in view. An attacker combines steps: steals the password, waits, changes the format. The types stop being separate boxes, and there threat modelling does better than the table.

## The order of the controls can be calculated too
The short part said that refusing early costs less. How early?

::: teorema The best queue of controls
Each control $i$ costs $c_i$ and refuses a fraction $r_i > 0$ of what reaches it, independently of the others. The average cost per request is as small as possible when the controls are in increasing order of $c_i / r_i$.
:::

::: demonstracao
Consider two neighbouring controls, $i$ and then $j$. For each request that reaches the pair, the cost is $c_i + (1-r_i)\,c_j$. In the swapped order, $c_j + (1-r_j)\,c_i$. The first is smaller or equal when $r_j\,c_i \le r_i\,c_j$, that is, $c_i/r_i \le c_j/r_j$. The fraction that leaves the pair, $(1-r_i)(1-r_j)$, is the same in both orders, so the swap does not change the cost of the rest of the queue. A queue out of order has two neighbours the wrong way round; swapping them does not increase the cost. Repeating this leads to the increasing order.
:::

The program checks the rule against the 24 possible queues of four controls, on an ordinary day and in the middle of a flood. The refusal fractions are invented; the costs are those of the short part.

```python rodar
from itertools import permutations

cost = {"limit": 2, "identity": 6, "format": 3, "owner": 9}


def expected(order, refuse):
    total, arrives = 0, 1
    for name in order:
        total += arrives * cost[name]
        arrives *= 1 - refuse[name]
    return total


days = {
    "ordinary day": {"limit": 0.01, "identity": 0.04, "format": 0.01, "owner": 0.02},
    "flood": {"limit": 0.90, "identity": 0.50, "format": 0.30, "owner": 0.02},
}


def summary(refuse):
    sums = {o: expected(o, refuse) for o in permutations(cost)}
    ratio = tuple(sorted(cost, key=lambda n: cost[n] / refuse[n]))
    best = min(sums, key=sums.get)
    return ratio, sums[best], max(sums.values()), best


for day, refuse in days.items():
    ratio, least, most, best = summary(refuse)
    print(day, "->", " > ".join(ratio))
    print(
        f"  least {least:.1f} ms, most {most:.1f} ms,",
        "rule right" if ratio == best else "rule failed",
    )
```

On an ordinary day, the best and the worst queue differ by less than half a millisecond, because almost everything that arrives is legitimate and goes through them all. Whoever argues about the order to save time on an ordinary day is optimising the wrong thing. On the day of the flood, the same choice is worth almost six times: 3 against 17 ms per request. **The order is a decision for the bad day.**

Two restrictions do not appear in the sum. The owner of the loan can only be checked after identity. And the assumption of independent refusals fails when two controls refuse the same requests. Babu and colleagues dealt with that case in databases, with a method that looks at refusal **conditional** on what has already passed and stays within a constant factor of the best [@babu2004, p. 1-3]. The practical translation: measure each control's refusals in the position where it stands.

## Each layer can also stop those in the right
So far the mistake was letting through. The other mistake is stopping someone who should get in, and it builds up in the opposite direction.

::: teorema The price of requiring all
If a legitimate request has to pass $n$ controls, and each refuses it by mistake with chance $f_i$, independently, the chance of it being refused is $1 - \prod_i (1 - f_i)$, which is never smaller than the largest $f_i$ and never exceeds their sum.
:::

::: demonstracao
The request passes when it passes all of them, with chance $\prod_i (1-f_i)$. Each factor is at most 1, so the product does not exceed the smallest of them, $1 - \max_i f_i$, and refusal is at least $\max_i f_i$. On the other side, the chance of at least one refusal happening is at most the sum of the chances of each.
:::

With nine controls that are wrong 2 times in a thousand, 1.8% of legitimate requests are refused. In 50,000 renewals a month, 893 requests. No team saw anything wrong with its own control.

The same sum holds for outages. If each control is up 99.9% of the time and the request depends on all of them, the set is up 99.1%: some 79 hours down a year, against 9 for a single one. Depth against intrusion and availability pull in opposite directions whenever the control, on going down, **closes**. Which should close and which should open is the choice discussed in [aula:gateway]. What this sum adds is the budget: each new control has to bring its rate of unfair refusal and its availability, or someone will find them out by telephone.

## Marisa's three proposals, read by threat
The decision in the first pass was to gain 16 milliseconds. With the table of the four requests in hand, the three proposals stop looking alike.

| Proposal | Someone else's object | Stolen password | Repetition | What changes place |
|---|---|---|---|---|
| Remove owner and repeated | from 1 layer to 0 | same | from 1 to 0 | The mistake is now found out by Hugo |
| Reuse the connection | same | same | same | A connection open for longer keeps the identity for longer |
| Answer before writing | same | same | same, if the key is checked before the answer | A failed write becomes a later notice |

The first meets the target by removing the **only** layers from two columns. The other two touch the time and leave the counts as they were, with one precaution each. The second needs a maximum life for the connection. The third needs controls 1 to 6 to come before "received", or else the person gets a promise about a request that will be refused.

The general rule fits on one line: **before removing a control to save time, count the layers left for each threat it caught**. If the answer is zero for any, the discussion is not about performance.

## What the next layer is worth
A new layer is worth the **extra** damage it prevents, and not what it would stop on its own. If $N$ is the number of attempts per year, $L$ the cost of each one that gets through, $P$ the chance of getting through today and $Q$ the chance with the new layer, the yearly value is $N\,L\,(P - Q)$.

For Cais, with invented numbers: 200 attempts a year with a stolen password, 500 with an odd field, and £90 of work to undo each case.

| Proposal | Before | After | Cases prevented per year | Value per year |
|---|---|---|---|---|
| Second proof on a new device | 48.6% | 24.3% | 48.6 | £4,374 |
| Another format filter | 1.5% | 0.1% | 7 | £630 |

The filter may be excellent. It arrives late, where there was little left to catch. The sum also shows what it does not know: £90 is the library's work, and not the shock of someone whose reading history was seen. When the harm falls on another person, the $L$ in the spreadsheet is too small, and the decision needs another ruler besides money.

## Time is what the warning buys
The third item of the definition is still missing. Suppose each failed attempt is noticed, by someone who acts, with chance $d$. The chance of making $k$ attempts without being noticed is $(1-d)^k$, and the average number of attempts until noticed is $1/d$.

| Chance of each refusal being noticed | Attempts until noticed, on average | Chance of 20 going unnoticed |
|---|---|---|
| 0% (a log nobody reads) | never | 100% |
| 1% | 100 | 82% |
| 10% | 10 | 12% |
| 30% | 3.3 | 0.08% |

Between the first and the second row there is no new technology. There is a person with time, a criterion and permission to act. The log that notes refusals, the correction in the short part, is the condition for leaving the first row. It is not the way out. The Singapore case, below, shows the gap between the two things in days.

# linhas
## Nine controls, nine reasons to fail
The short part said what each control does. The table says what each one does **not** see and what brings it down when it breaks. The last column is the most important in the lesson: where the same answer appears twice, there are fewer layers than the drawing shows.

| Control | Catches | Does not see | Falls together with |
|---|---|---|---|
| 1. Encrypted connection | Whoever listens or alters on the way | Whoever is at one of the ends | Certificate, clock, the authority that issued it |
| 2. Request limit | Volume and haste | One wrong request a day | Shared counter; see [aula:gateway] |
| 3. Identity | Those who cannot prove who they are | Those who prove it with a stolen password | The token issuer and its key |
| 4. Format | Crooked field, absurd size | A well-written wrong request | The parsing library; an out-of-date contract |
| 5. Owner of the loan | Someone else's object | The real owner, deceived | The database that says whose it is; the identity from step 3 |
| 6. Repeated request | The second copy of the same request | A new, improper request | The memory of keys already seen |
| 7. Minimal role | The reach of whoever got through | Misuse within what is allowed | The service's password; whoever administers the database |
| 8. Allowed exit | Talk with a strange destination | A leak through a destination on the list | The network rule; whoever edits it |
| 9. Log | Nothing, on its own | What was not written | The disk, the clock, whoever can delete |

The fifth control depends on the third. If the identity is wrong, the service checks the wrong owner to perfection. That is not a design fault; it is the limit of the design. Against a stolen password, controls 3 and 5 count as **one**.

## Three pairs that help each other, and one that gets in its own way
**Connection and repetition.** Version 1.3 of TLS has a mode in which the device sends data in its very first message, to save one round trip. The standard itself warns that, for that data, there is no guarantee against replay between connections [@rfc8446, p. 18]. Someone who captures the message can send it again. A saving of time in control 1 increases the work of control 6. A catalogue search tolerates that. A renewal does so only if the repetition key is working.

**Repetition and format.** The IETF draft for the idempotency header, from November 2026, provides for the service to keep a fingerprint of the content along with the key. If the same key arrives with other content, the request fails, and the old answer is not returned [@idempotencia2026, p. 4-5]. Without that, a key reused by mistake gives Nara the answer to another request. It is still a draft and may change.

**Exit and minimal role.** A service deceived by an address inside the request can make, in its own name, a call to where it should not. OWASP recommends a list of allowed destinations when they are known, in the application **and** on the network [@owaspssrf]. The two lists look like repetition. One lives in the code, the other in the infrastructure; whoever edits one does not edit the other. Those are different reasons.

**Log and all the others.** This is the pair that gets in its own way. The more the log keeps, the more it becomes a target. OWASP asks for failures of validation, sign-in and permission to be logged, and asks for passwords, tokens and sensitive personal data to be left out [@owasplog]. A control made to investigate leaks cannot be the next leak. How to treat Nara's identifier inside it is the subject of [aula:protecao].

## Line 5 can be written in three ways
"Checks whose book it is" looks like a single instruction. The three ways below pass the happy test, and only one survives a bad afternoon.

**Fetch and compare.** The service reads the loan by its number and compares the owner. It works as long as **each** new function remembers to compare. It is the most common form and the one that fails most through forgetting.

**Fetch with the owner already in.** The query asks for "loan 31 **belonging to Nara**". If there is none, it comes back empty, and the answer is "not found". There is no second step to forget.

**Let the database refuse.** A rule in the database itself shows only the rows of whoever is asking, whatever the query. It is the layer that stays standing when the code is wrong.

The first on its own is one layer. The second with the third makes two, and for different reasons: one lives in the service's code, the other in the database's configuration. A group of researchers published a variation for old systems in 2026: intercept the query as it leaves the program and add the condition on the owner. Their diagnosis agrees with this lesson's. Identity is checked in the upper layers, and the final query trusts the number alone [@idoracle2026, p. 1]. We read the abstract, which describes the design; the results were not examined here.

## A layer off the path is not a layer
The list of nine describes **one** path, the phone's. Cais has others. An overnight job renews loans for people who are travelling. The desk uses an old system that talks straight to the database. A schools partner calls the service from inside the network. For each one, cross out the controls it does not visit.

| Path | Controls visited | What is left standing against the wrong object |
|---|---|---|
| Phone | 1 to 9 | Owner, minimal role |
| Overnight job | 5 to 9 | Owner, if the job says on whose behalf it acts |
| Old desk system | 7 | Minimal role, with the permission of the whole desk |
| Schools partner | 3 to 9, with the school's identity | Owner, if the school names the person |

The desk has one layer. If someone reaches it, the other eight controls do not exist. An honest drawing shows all four paths, and the system's depth is that of the **worst** of them, for the same reason as in the theorem about whoever chooses. When two paths need the same protection, it should live on the stretch both of them cross. For the owner of the loan, that stretch is the database.

## When a control has to be switched off
It will happen: an update, a fault, a mass refusal of legitimate people at six in the evening. The nuclear report says that having several layers does not justify continuing to operate without one of them [@insag10, p. 5]. A library is not a reactor and can accept more risk. Even so, the rule becomes five questions that fit in one message.

1. Which threat is left with one layer fewer? How many remain for it?
2. What replaces the control in the meantime, even if it is worse? A lower limit, a manual review.
3. Who is watching the signals it used to give?
4. What time does it come back, and who switches it on again if the person who switched it off goes to bed?
5. How do you prove it is back? A wrong request, sent on purpose.

The fifth is the one people forget. A control switched back on and badly configured shows green on the dashboard and stops nothing. It is the same zero as the one that never stopped anything in a year.

## Line 9 is the only one that does not protect this request
The first eight act before the damage. The ninth acts for the **next** request. That is why it always loses the contest for time and money: remove it and nothing gets worse today.

NIST asks the organisation to choose the types of event to log and to give a **rationale** for why they are enough to investigate afterwards [@nist80053, p. 66]. The word "rationale" avoids both excesses. Logging everything fills the disk and hides the signal. Logging only success was the mistake in the short part.

Four questions test the Cais log in ten minutes:

1. Nara tries Hugo's book. Does the line appear? Does it say who, which object and the reason for the refusal?
2. Does anyone get a warning if she tries twenty books belonging to twenty people?
3. Can that person do something without asking someone else's permission?
4. Can whoever administers the service delete the line?

The third is the one that fails most.

## What Brazilian law asks, in terms of layers
The LGPD, Brazil's data protection law, does not speak of depth. It asks for security measures, **technical and administrative**, able to protect the data, and says they must be observed from the design of the service onwards [@lgpd, art. 46]. It also says that processing is irregular when it does not provide the security the person may expect, considering the manner, the risks and the techniques available at the time [@lgpd, art. 44]. The text is the one updated by the Chamber of Deputies, read on 29 December 2026.

Two words in article 46 help our list. "Administrative" means that the sentence about who acts on the first warning is a security measure, as much as the filter is. "Design" means that the ownership check cannot be a repair for later.

The Singapore authority, under another law, came close to the idea of layers when explaining what a reasonable arrangement is. It says there is no use in having strong barriers on the network and an administration password that can be guessed, because a single point of entry is all anyone needs. And it adds that the coverage need not be perfect, but reasonable in the circumstances [@sgpdpc2019, item 52]. Brazilian banks have rules of their own, and they are the subject of [aula:cmn5274]. How a real case is classified is work for the lawyers.

## How many tests hold up a strong sentence
"The three controls are independent" is a claim about the world, and it can be tested. How many wrong requests have to be sent?

If none of $n$ test requests gets through, the highest rate still compatible with the result, at 95% confidence, is $1 - 0.05^{1/n} \approx 3/n$. The sum and its precautions are in [aula:apetite]. To support 1 in 10,000 takes about **30,000** wrong requests with none getting through. And they have to represent the ones to come, which no test guarantees.

| Wrong test requests, none got through | What can be claimed |
|---|---|
| 50 | Fewer than 6 in 100 |
| 300 | Fewer than 1 in 100 |
| 30,000 | Fewer than 1 in 10,000 |

A penetration test with 50 attempts is useful: it finds open doors. It does not prove that there are none. When someone says "1 in 10,000", ask where the 30,000 came from.

## A checklist for counting real layers
The method belongs to this lesson and fits on one sheet. For each control, fill in six columns. Then count how many **different** answers there are in each.

| Column | Question | Sign of a repeated layer |
|---|---|---|
| Secret | Which credential or key holds it up? | The same one in two controls |
| Code | Which library or product decides? | The same version, updated on the same day |
| Data | Which database does it consult to decide? | Both read the same register |
| Person | Who can change it or switch it off? | One administrator for all |
| Place | Where does it run? | The same machine, account or network |
| Assumption | What does it assume another has already done? | "The edge has checked it" |

The United States nuclear commission has used a similar list since the 1990s. It separates six kinds of diversity: of people, design, software, function, signal and equipment [@nureg6303, p. 3-5]. The same guide defines the aim of the analysis in a sentence that serves here: find the points where a common failure is **not compensated** by either diversity or depth [@nureg6303, p. iii].

If the secret is the same in three rows, they count as one for whoever steals that secret, and as three for whoever gets the format wrong. The answer depends on the threat, as the definition asked from the start.

# quebre
## The log at the end of the queue, and the cause it reveals
The mistake in the short part looks small: the log was designed as the ninth stop, and whoever stops at the fifth never reaches it. It comes from a habit. The team drew the path of the request **that works**, and put each control on that path. The refusals stayed out of the drawing, and so they stayed out of the log.

The cases that follow have official reports. In each, the question is the one from the table of layers: what failed, with whom it shared the reason and who saw it.

## Singapore, 2018: the layer that held and the warning nobody acted on
Between 27 June and 4 July 2018, someone copied data on 1,495,364 patients of the public network SingHealth, and the medicine lists of 159,000 of them. The country's data protection authority published the decision with the facts admitted by the two organisations responsible [@sgpdpc2019, item 19]. It is worth reading as someone who follows a request.

1. **August 2017.** A workstation is infected, probably through a fake message [@sgpdpc2019, item 20].
2. **By May 2018.** Two forgotten accounts are taken over. One was a spare administration account, with a password that could be deduced. The other had full powers and nobody used it [@sgpdpc2019, item 21].
3. **Servers that should have gone.** The accounts open old servers, due to be switched off since the migration of June 2017, and still connected to the database [@sgpdpc2019, item 22].
4. **The database refuses.** The database credential was missing. From late May to mid-June, several attempts fail [@sgpdpc2019, item 23].
5. **11 to 13 June.** A database administrator notices the attempts. On the 13th it is clear to her that someone is trying to get in. A chat group is created [@sgpdpc2019, items 24 and 25].
6. **26 June.** A flaw in the application itself hands over the database credential [@sgpdpc2019, item 26].
7. **27 June to 4 July.** Bulk queries go out through the infected workstation. They stop when an analyst, looking at a **performance** monitor, finds the queries strange and, with colleagues, cuts them off [@sgpdpc2019, items 27 and 29].
8. **9 July.** Senior management finds out [@sgpdpc2019, item 31].

```svg alt="Timeline of June and July 2018: day 11, attempts noticed; day 13, clear suspicion; day 26, credential obtained; day 27, copying begins; 4 July, queries cut off; 9 July, management told" legenda="The yellow band is the 14 days between the clear suspicion and the start of the copying. The database layer held that time. The time was not used."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Singapore, 2018</text><path d="M110 52V302" stroke="#a9b7c6" stroke-width="3"/><rect x="103" y="96" width="14" height="116" fill="#facc15" fill-opacity="0.45"/><text x="94" y="61" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">11 Jun</text><circle cx="110" cy="56" r="7" fill="#facc15"/><text x="128" y="61" font-size="15" text-anchor="start" fill="#e6edf3">attempts noticed</text><text x="94" y="101" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">13 Jun</text><circle cx="110" cy="96" r="7" fill="#facc15"/><text x="128" y="101" font-size="15" text-anchor="start" fill="#e6edf3">clear suspicion</text><text x="94" y="181" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">26 Jun</text><circle cx="110" cy="176" r="7" fill="#fb8b8b"/><text x="128" y="181" font-size="15" text-anchor="start" fill="#e6edf3">credential obtained</text><text x="94" y="217" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">27 Jun</text><circle cx="110" cy="212" r="7" fill="#fb8b8b"/><text x="128" y="217" font-size="15" text-anchor="start" fill="#e6edf3">copying begins</text><text x="94" y="261" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">4 Jul</text><circle cx="110" cy="256" r="7" fill="#34d399"/><text x="128" y="261" font-size="15" text-anchor="start" fill="#e6edf3">queries cut off</text><text x="94" y="305" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">9 Jul</text><circle cx="110" cy="300" r="7" fill="#6aaeff"/><text x="128" y="305" font-size="15" text-anchor="start" fill="#e6edf3">management told</text><text x="128" y="140" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">14 days of warning</text></svg>
```

The database credential, our layer 7, **worked**. It held someone who had already got past all the others, and it produced the signal. Between the clear suspicion and the start of the copying, fourteen days went by. The decision records that the two people responsible for the response knew, that one of them waited passively for news, that the other was abroad until 18 June without leaving a deputy, and that the incident team was never formally activated [@sgpdpc2019, items 28 and 30].

No extra technical control would have had the same force as a sentence written beforehand: *"three attempts to enter the database with a non-existent user activate the team, and any administrator may do so"*. The reading belongs to this lesson.

Two details protect against the quick conclusion. The authority accepted that **not having** an alarm for bulk queries was not a failing, because the tool was uncommon in the health sector [@sgpdpc2019, item 118]. Reasonable and sufficient are different rulers. And the password-change rule existed: it was pushed to all servers, except those with a setting that refused it, among them the old ones [@sgpdpc2019, item 112]. The policy was in force everywhere except where it mattered.

The decision fined the network 250,000 Singapore dollars and the technology company 750,000 [@sgpdpc2019, items 136 and 137].

## One key, many doors
In 2023, a group got into the mailboxes of 22 organisations and more than 500 people, among them United States officials [@carta2024, p. 2]. It did not break each one's identity. It used a signing key, created by Microsoft in 2016 and described at the hearing as inactive, to **manufacture** valid passes [@audiencia2024, p. 35].

This is common cause in its pure state. Control 3 checks a pass: who issued it, for whom and until when. All of that is verified against the signature. Whoever has the signing key gets past every service that trusts it, and the service at step 5, on asking "is this the owner?", receives a perfect yes. Neither layer failed at what it did. Both trusted the same thing.

```svg alt="A key that signs the passes points at two boxes, identity and owner, which trust it and fall together; to one side, the outside log saw it" legenda="Two layers hanging from the same key count as one. The green box has no arrow: that is why it stayed standing."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><rect x="110" y="14" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="36" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">One key</text><text x="200" y="56" font-size="15" text-anchor="middle" fill="#e6edf3">signs the passes</text><rect x="10" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Identity</text><text x="68" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">trusts it</text><rect x="142" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Owner</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">trusts it</text><rect x="274" y="130" width="116" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="332" y="154" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Log</text><text x="332" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">outside</text><path d="M165 64L78 122M200 64V122" stroke="#fb8b8b" stroke-width="2.5"/><path d="M70 129l2 -13l11 8zM200 130l-7 -12h14z" fill="#fb8b8b"/><text x="134" y="216" font-size="15" text-anchor="middle" fill="#facc15">fall together</text><text x="332" y="216" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">saw it</text></svg>
```

At the hearing in June 2024, the congressman who opened for the minority said that it was still not known how the key was obtained, and that the explanations for it being active in 2023 and working for both personal and corporate accounts were not satisfactory [@audiencia2024, p. 40]. The company stated that it accepted responsibility and listed changes: keeping the keys in dedicated hardware, changing them often and automatically, and having detection signals everywhere a pass is validated [@audiencia2024, p. 46-47].

The one who discovered it was the State Department, a **customer** [@audiencia2024, p. 39]. According to a question at the same hearing, it was paying for more detailed logging, which not every customer had switched on. The executive answered that he wished the company had moved faster to offer it at no charge [@audiencia2024, p. 80-81].

For your own list: the layer that caught the problem was the ninth, it was in **another organisation** and it did not depend on the key. It was the only one with a different reason. The technical report behind the hearing is on the site of the American cybersecurity agency, which refused our automated reading. What is here comes from the official record of the House and from the letter of invitation, with the bias of a political debate.

## A real library
Cais is invented. The British Library is not, and it published its own account after the attack of October 2023. What it told about communication and risk is in [aula:aposincidente] and [aula:riscoarq]. What matters here is the stack.

**The second check covered almost everything.** It protected mail, meetings and documents in the cloud. Access to the internal network was left out in 2020, for practicality, cost and the effect on other projects, and the risk was noted [@bl2024, p. 6]. An attacker does not meet the average protection. An attacker meets the door that was missed.

**A real warning, investigated and closed.** In the early hours of 26 October, monitoring blocked a suspicious activity. The team extended the block, searched for flaws, read logs, found nothing clear, changed the password and released the account. Two days later, 440 gigabytes left the network [@bl2024, p. 5]. Nobody ignored the signal, as in Singapore. The lesson the library itself drew is to commission an in-depth review at even the smallest sign [@bl2024, p. 17].

**Diversity by accident.** One defence program stopped the encryption of data on desktops and laptops. The servers had another, older one, which did not resist [@bl2024, p. 6-7]. The same attack, on the same night, had two outcomes because the controls were different. That difference was not planned; it was age.

## What the Brazilian counts show
In 2022, Brazil's federal audit court, the TCU, examined the maturity of federal organisations in critical controls. Almost nine in ten, 88.1%, had some inventory of equipment, and only 44.3% **dealt with** the unauthorised items they found. Automatic patching of operating systems existed in 77.2%. And 57% had no process for managing vulnerabilities [@tcu2022].

The distance between 88 and 44 is the distance between having a layer and the layer working. These are the organisations' own answers to an audit, summarised in an official news item; the full ruling was not read here. The case of an American company in which an expired certificate blinded the monitoring for months is in [aula:catalogos], and what the TCU saw among federal bodies helps to explain why it is not exotic.

## When one more layer makes it worse
Scott Sagan, of Stanford, studied why increasing the guard at nuclear sites could reduce security. He found three routes, and all three reach Cais [@sagan2004, p. 937-942].

**The new layer brings its own failure.** Each control is also one more program, with flaws and with access. Ilir Gashi and colleagues show the same in embedded systems: redundancy can increase the attack surface and, with it, the total risk [@gashi2016, p. 1]. A traffic inspector that opens every connection is a layer, and it is the best place in the building for someone who wants to read everything.

**Each relies on the other.** Sagan describes the shooting down of two American helicopters by fighters of the same country, in Iraq, in 1994. On the control aircraft, nineteen people knew about the helicopters. The pilot announced over the radio that he could see two, and none of them told him. Asked who was responsible, the crew commander answered that everybody was [@sagan2004, p. 940]. At Cais this is called "the edge has already checked". The sentence appears when responsibility is divided without being shared out. The antidote is a name next to each control.

**Protection invites speed.** With better brakes, people drive faster. With nine controls, people release on a Friday night. The gain in security is spent on haste, and nobody records the spending.

## Why nobody wants to pay for the second layer
The carelessness that Sagan describes does not need careless people. It also appears when each team does the right sum for itself.

::: teorema The second layer that is worth it and nobody builds
Two teams each suffer a loss $v$ if an attack gets through. Each can build a layer, at cost $c$. The layers are independent and let an attack through with chance $p$. If
$$ v\,p(1-p) < c < 2v\,p(1-p) $$
building both is better for the whole, and neither team wants to build the second.
:::

::: demonstracao
With one layer, each team loses $p\,v$ on average. With two, $p^2 v$. The second layer saves each of them $p\,v - p^2 v = v\,p(1-p)$. Whoever builds it saves that and pays $c$, which is larger: they do not build. The whole saves double, $2v\,p(1-p)$, which is larger than $c$: it should build.
:::

With $v = 100$, $p = 0.1$ and $c = 15$, the second layer saves 9 for each team and 18 for the two. Nobody pays 15 to save 9.

Hal Varian studied the general version, and the answer depends on how the efforts combine [@varian2006, p. 1-3 of the PDF].

- **When the sum of the efforts counts, or only the largest**, whoever gains most per pound spent does everything and the others take a free ride. The result falls short of what would be good for all.
- **When the smallest effort counts**, the team for which protection pays least is in charge. With more teams that differ, the whole gets worse.

At Cais, the layers along one path resemble the first case. The parallel paths, phone, counter and partner, are the second: the worst decides. Two different remedies follow. For layers, add up the loss of both teams before deciding, and pay for the second from shared money. For paths, set a minimum that everyone meets, because rewarding the best does not change the worst. The article is theory, with no company data, and the step to the library is this lesson's.

## An approval that could never be a no is not a layer
Cais has a tenth control that does not appear on the request's path. It is a person: the one who approves. Olavo, from security, signs off every new connection to the library's systems. In two years, he has signed them all. The reason may be that they were all good. It may also be that saying no had become too expensive.

The new case arrived in a hurry. The state audit office wants to follow the payment of fines: date, amount and status of each, once a day. The fines system also holds addresses, identity documents and part of the card number. Tainá, who recommended the design, studied four paths.

| Path | What worries |
|---|---|
| Give access to the fines system and hide columns on the way out | The data has already left when protection begins |
| One exported file a day | A new program, with permission to read everything |
| Read a view with the three columns | The copying tool Cais uses reads tables, and not views |
| **Copy the three columns to a small database alongside, and connect the auditors only to that** | One more database and a daily job to watch |

She proposed the fourth. There, the absence of a new column is a cost and also a protection: nothing passes unless somebody asks.

The part that matters to this section is another. The first draft ended with "we await Security's approval by Friday, so as not to delay the audit". Read it as Olavo. If he says no, the delay is his, in front of Marisa, the director, and of the state. The sentence does not press him out of malice; it **puts the whole cost of refusing on one person**.

Research shows how much that weighs. Roseanna Sommers and Vanessa Bohns asked 103 people, in a laboratory, to unlock their phones and hand them over to be searched. A hundred did. Others, asked what a reasonable person would do, mostly thought that person would refuse [@sommers2019, p. 1962]. Those who ask do not notice how much pressure they apply.

The second experiment is the one that helps most when writing requests. The researchers told people that they had the right to refuse. The notice did not significantly reduce compliance, nor did it make people feel freer [@sommers2019, p. 1962]. The people in the first part were undergraduates, and the request was about their own phones, and not an approval process. Even at that distance, the suggestion is clear: writing "feel free to say no" at the end of the e-mail **is not enough**. You have to change what happens after the no.

That is what Tainá did. The request gained a part with its own heading.

::: exemplo If the answer is no
**What leaves the project:** the payments. The other two deliveries to the audit office keep the same date.
**What takes their place:** a total by branch and by month, which Cais already produces.
**Who tells the audit office:** Tainá, with the reason, on the same day.
**What would change the answer:** whichever part of the design Olavo points to, with a new date within ten days.
**If the answer is "yes, on a condition":** the condition goes into the design, with the name of whoever checks it.
:::

Olavo approved on one condition: the daily job's credential changes every thirty days. And he said that, in two years, it was the first request in which the no had been planned for. The sentence he used later became a house rule: "If I cannot refuse, my signature is decoration".

There is a cost. Writing the alternative took a day and weakened Tainá's argument for urgency: Marisa read the page and asked whether the payments were really needed now. It was a good question, and the project had to answer it. A plan that cannot stand being read next to its own alternative was already weak.

::: exercicio Rewrite the last line
A request ends like this: "We need the go-ahead by tomorrow, otherwise the quarter's delivery is at risk". Rewrite the ending in up to five lines. The date is real.
:::

::: solucao
"The deadline is tomorrow at 5 p.m., and it is real: the delivery closes on the 30th. If the answer is no, we deliver without the payments part, and I explain the reason to the directors. If you need more time, tell me today, and I will start that plan now. If it is yes on a condition, write the condition below."

**Criteria.** Does it keep the deadline, without pretending it does not exist? Does it say what happens after a no, and who breaks the news? Does it accept "I need more time" as an answer? Is the plan without the approval truly possible? If it was invented to sound kind, the pressure is still there, and now it is disguised.
:::

A principal includes the approval when counting layers and asks of each one: when was the last refusal, and what happened to the person who refused? A director answers for the second half of that question. The human layer lasts for as long as a no is cheap for the person who says it.

## Nine alarms and one person on duty
NIST listed cascading alarms among the unwanted effects of layers. The sum shows why. Suppose 50,000 requests a day at Cais, of which 10 are attacks. Each of the nine controls gives a false alarm on 1 legitimate request in a thousand, and an attack sets off at least one alarm 90% of the time. The numbers are invented.

- True alarms a day: $10 \times 0.9 = 9$.
- False alarms a day: about $50{,}000 \times 9 \times 0.001 = 450$.
- Chance of an alarm being true: $9/459 \approx 2\%$.

The person on duty learns fast. After fifty false alarms in a row, they look at the next one with the attention that fifty false alarms have taught. The name of this sum is base rate, and the full treatment is in [aula:taxabase].

The way out is not to have fewer controls. It is to separate **noting** from **waking someone up**. All nine note everything. Only a combination that is rare among the legitimate wakes someone: twenty ownership refusals in the same session, a service credential used from a new place, a refusal at the database. The deeper the control, the rarer the false alarm, because the ones in front have already filtered. In Singapore, the signal worth its weight in gold came from the deepest layer.

## At 2.40 a.m. Ícaro knows the rule and does not call
Cais wrote the rule the previous section asks for: twenty ownership refusals in the same session, and the person on duty telephones Tainá. This is the early hours of a Saturday, in an invented case.

- **2.40.** The dashboard shows 22 refusals in one session. Ícaro, on duty, reads the rule and picks up the telephone.
- **2.41.** He puts it down. He decides to look a little longer, so as to have something better to say.
- **3.05.** There are 90. He writes a summary and deletes it.
- **3.30.** There are 140. He calls. Tainá suspends the session in two minutes.

No book was renewed. Every refusal worked. Ícaro lost 50 minutes, and **nothing happened**. That is why the case deserves a section.

### What happened in April
In April he called at 3 a.m. There were 24 refusals, and it was a school class using one account for a piece of homework. Tainá woke up, called in Marisa, the director, and the cause appeared within half an hour. At Monday's meeting, Marisa opened with a smile: "Saved from Year 6". Everyone laughed, Ícaro included.

Marisa did not mean to reprimand anyone. She had slept three hours and presented the budget to the state at 8. The remark was her way of lightening the tiredness. Ícaro understood something else: next time, be certain.

Bill Shearer and colleagues found the same distance between knowing and calling in a place where it weighs more. In four hospitals of an Australian network, there was a written criterion for calling the emergency team when a patient got worse. On one day, 23 of 570 patient charts met the criterion. In 10 of them, nobody called. In the weeks that followed, the authors interviewed 91 professionals who had taken part in cases like these: 69% recognised that the criterion had been met, and 76% were worried. A frequent barrier was the feeling that they **ought to manage on their own**. Only one person claimed to be too junior to call [@shearer2012].

The study also shows why the habit persists. Of the 23 patients, only one had a serious event. Those who do not call are usually proved right, and learn from it. These are interviews in a single network, held after a bad outcome, and a hospital is not a library. The likeness that matters is at 2.41.

### What does a wrong call cost?
Ícaro thinks he needs certainty. Do the sum with him. A needless call occupies three people for half an hour: 1.5 hours of work. A real attack that runs 50 minutes longer costs, say, 40 hours of repair and of talking to readers. Calling pays off when the chance of its being real is above

$$ \frac{1.5}{40} = 3.75\% $$

With twenty refusals in the same session, the chance the team estimates is 1 in 8, or 12.5%. Calling is right, **and it will turn out wrong seven times in every eight**. The rule only works if the organisation accepts the seven.

Tainá takes the sum to Marisa, with two options that look better. The first is to let the program make the call by itself. It takes the weight off Ícaro and also takes away his eye, which on other nights has recognised a defect in seconds. The second is to ask a colleague's opinion first. That is one more person to feel embarrassed alongside him.

They keep the rule, and change what happens after it. The first call goes to Tainá alone. She answers with the same sentence, whatever it is: "Thank you, I will take it from here". Nobody asks why he called. And the month's report shows the calls with the expected number beside them: "5 calls, none was an attack; we expected about 7 needless ones for each real one".

The price fell on Tainá: five broken nights in a month. Cais began to give the hours back, and found another person to share the telephone.

::: exercicio The morning after
Someone on duty called at 4 a.m., following the rule, and it was a false alarm. Write the two sentences you would say at the morning meeting, in front of everyone, and the line you would add to the written rule.
:::
::: solucao
At the meeting: "The person on duty called at 4 with 21 refusals, as the rule says. It was a shared account, and the decision to call was right given what was known". In the rule: "Once the number is reached, call. There is no need to know the cause. Whoever answers takes over, and the call is not judged by what is found out later".

**Marking, from 0 to 5.** Judges the decision by what was known at the time (1). Says so in public, and not only in private (1). The rule does without certainty (1). Responsibility passes to whoever answers (1). Makes no joke and gives no exaggerated praise, which also singles out the caller (1).
:::

**One step up.** A principal follows two numbers: how many times the criterion was met and how many calls there were. The difference between them is the missing layer, and it appears in no diagram. For a director, the question is shorter: what did I say last time? Marisa paid for a warning system for a year and, with a remark that took four seconds, taught the person on duty to wait.

## The same supplier in three rows
Buying everything from the same maker has real advantages: one screen, one contract, one team that knows the tool well. NIST records the opposite argument in an enhancement to the architecture control: require **different** suppliers at chosen points, because products have different strengths and weaknesses and are updated at different times [@nist80053, p. 200].

The price is the part the catalogue does not work out for you. Each new product needs people who can configure it, and a diverse control badly configured loses to a repeated one well cared for. The rule this lesson proposes: diversify **where a failure of the maker would remove the last layer against a serious threat**, and standardise the rest. For Cais, the token issuer is a candidate. The format filter is not.

::: debate Does the Swiss cheese explain or decorate?
James Reason drew accidents as holes that line up in successive slices. In 2006, he, Erik Hollnagel and Jean Pariès reviewed the model for the European air traffic control agency. The verdict is balanced. As an image for **talking**, it is strong: it shows that nobody causes an accident alone. As a tool for **analysis**, it is valuable and incomplete [@reason2006, p. 17]. The report quotes Sidney Dekker's criticism: the layers are neither fixed nor independent, they can support or erode one another, and the picture does not say where the holes are, why they exist or how they line up [@reason2006, p. 12].

For this lesson, the criticism is a programme of work. The covariance says how the holes line up. The table of six columns says why.
:::

## What has been measured about layers in security
Little, for an idea so often repeated. Three measurements help to calibrate.

**Antivirus, in 2008.** Peter Bishop and colleagues ran 1,599 malicious programs through 32 products, over 178 days. None caught them all. Among the best 26, almost 25% of the pairs and more than 50% of the trios caught everything [@bishop2011, p. 2 and 9 of the PDF]. Diversity works. Notice the other side: three in four pairs did **not** catch everything, and on some date one single program fooled 14 products at once. The data is old and covers one kind of threat.

**Operating systems, from 1994 to 2011.** Miguel Garcia and colleagues counted published flaws that affected more than one system. In several combinations from different families the number was low, and between versions of the same family, high [@garcia2013, p. 12]. The authors warn that the database has gaps. Changing the maker buys more than changing the version. Caio Costa's dissertation, at the University of Brasília, shows the price on the other side: for copies of a service to run in different languages, you have to settle how they communicate and how the data is represented [@costa2019, p. vi].

**Depth as a measure.** Nathaniel Boggs devoted his thesis, at Columbia, to measuring the set and not the parts. He linked all the traces of the same attack, from the packet on the network to the file on the disk, and counted what each layer caught. He also observed that the effort to beat two layers can be **greater** than the sum of the efforts, when they reinforce each other [@boggs2015]. Peter Mell and colleagues, of NIST, looked for another measure, on a map of attack paths, and proved that calculating it exactly is an intractable problem in general [@mell2016]. Of both works we read the abstract.

::: limite What these cases do not prove
They are incidents that became reports. The attacks stopped by the second layer are almost never counted, and so depth seems to fail more than it does. Official documents have authors: the Singapore decision starts from admitted facts, the library writes about itself, the hearing is political. And no case allows us to say what would have happened with one more layer.
:::

# agora
## Forty-five minutes with one request on the wall
Choose a request that changes something: renew, pay, change address. Call in whoever looks after the edge, whoever writes the service, whoever looks after the database and whoever receives the alarms.

1. **Draw the path** of the right request, with the time of each stop, if you know it.
2. **Draw three wrong requests**: someone else's object, stolen password, repetition.
3. **Mark where each one stops** and what is written down when it does.
4. **Fill in the six columns**: secret, code, data, person, place, assumption.
5. **Cross out the repetitions.** How many layers are left for each wrong request?
6. **Find the worst line.** That is where the next effort goes.
7. **Choose one control** and agree a test, in a rehearsal environment, with it switched off.
8. **Write the sentence about the warning**: which signal, who receives it, what they can do without asking permission.

The Cais form, after the meeting:

| Field | Answer |
|---|---|
| Request | Renew a loan |
| Worst line | Stolen password: identity and owner trust the same proof |
| Real layers against it | One, plus the limit on renewals per day |
| Change chosen | Ask for a second proof when signing in on a new device |
| Who loses with the change | A reader with no phone of her own; alternative at the desk |
| Test agreed | Switch off the edge check in rehearsal and repeat request B |
| Sentence about the warning | Five ownership refusals in ten minutes alert the person on duty, who can suspend the session |
| Owner of the form and review | Tainá; in 90 days or when the token issuer changes |

The fifth row is part of security. A control that expels people with a right to be there creates a short cut, and the short cut passes no layer at all.

## Exercises
::: exercicio 1. How many layers?
A service has: (1) an edge that checks the token; (2) a service that checks the **same** token with the same library; (3) a database that accepts only the service's credential; (4) an alert for more than 100 refusals an hour. How many layers are there against (a) an expired token, (b) a flaw in the token library, (c) the service's credential stolen by an insider?
:::

::: solucao
(a) Two, edge and service, with a reservation: if both machines' clocks come from the same place and it is wrong, it is one.

(b) None before the database. The first two fail together. The database accepts, because the request arrives with the service's credential, which is legitimate. The alert does not go off: there was no refusal.

(c) None. Layers 1 and 2 are not visited, because the person talks straight to the database. The alert counts the service's refusals. A useful fourth layer would be for the database to accept that credential only from the service's address, and to warn when it comes from another.
:::

::: exercicio 2. The honest range
Four controls let through 20%, 10%, 10% and 5% of wrong requests. (a) What is the chance of getting past all four, if they are independent? (b) And the maximum, knowing nothing? (c) The second and third use the same product. Suppose they always fail together and the rest is independent. What does it come to? (d) The supplier says "there are four layers, 1 in 10,000". What do you answer?
:::

::: solucao
(a) $0.2 \times 0.1 \times 0.1 \times 0.05 = 0.0001$: 1 in 10,000.

(b) The smallest of them: 5%, or 1 in 20.

(c) $0.2 \times 0.1 \times 0.05 = 0.001$: 1 in 1,000.

(d) That the sum is right and the assumption is missing. Ask for the list of what the second and third share, and the test that supports the independence. Until then, the proposal is worth 1 in 1,000 on the best reading and 1 in 20 on the most cautious.
:::

::: exercicio 3. Which pair to buy?
Half the attacks are of type X and half of type Y. Control A lets through 10% of X and 50% of Y. B lets through 20% of X and 40% of Y. C lets through 60% of X and 10% of Y. (a) Rank the three by average. (b) Which pair is best? (c) And if the attacker chooses the type?
:::

::: solucao
(a) A: 30%. B: 30%. C: 35%. C is the worst on its own.

(b) A with B: $(0.1 \times 0.2 + 0.5 \times 0.4)/2 = (0.02 + 0.20)/2 = 11\%$. A with C: $(0.06 + 0.05)/2 = 5.5\%$. B with C: $(0.12 + 0.04)/2 = 8\%$. The best pair includes the worst product. The top two in a ranking are not the best couple, as Littlewood and Strigini warn [@littlewood2004, p. 11 of the manuscript].

(c) The largest counts: A with B gives 20%, A with C gives 6%, B with C gives 12%. A with C stays ahead, and the gap grows.
:::

::: exercicio 4. The order and the exception
Three controls cost 1, 4 and 10 ms and refuse 5%, 40% and 50% of what arrives on a bad day. (a) In what order do they go? (b) The 10 ms one is the only one that protects a sensitive piece of data. Does that change the order? (c) Prove that, if a control never refuses anything, it goes to the end of the queue.
:::

::: solucao
(a) The ratios are $1/0.05 = 20$, $4/0.4 = 10$ and $10/0.5 = 20$. The 4 ms one goes first; the other two tie and can go in either order. The cheapest is **not** the first.

(b) It does not change the order, because every request that gets through faces all three. It would if someone proposed skipping the last one in the name of time.

(c) As $r_i \to 0$, the ratio $c_i/r_i$ grows without limit and exceeds that of any control that refuses something. Directly: putting this control before another that refuses $r_j > 0$ makes every request pay $c_i$; putting it after, only the fraction $1 - r_j$ pays. That is why the log of **success** stays at the end, while the log of **refusal** goes with each exit.
:::

::: exercicio 5. Prove that copying does not diversify
A layer lets type $x$ through with chance $a(x)$. Two copies are installed, which fail by independent draws for each fixed $x$. (a) Show that the chance of getting past both is $\bar a^2 + \operatorname{var}(a)$. (b) A layer lets through everything of the rare type, which is 1% of cases, and nothing of the rest. What does the second copy add? (c) And a thousand copies?
:::

::: solucao
(a) It is the covariance theorem with $b = a$, and $\operatorname{cov}(a, a) = \operatorname{var}(a)$.

(b) $\bar a = 0.01$. $E[a^2] = 0.01 \times 1^2 = 0.01$. The chance is the same with one and with two. The independent sum would promise 1 in 10,000, and the truth is 1 in 100.

(c) $E[a^n] = 0.01$ for every $n$. Nothing. It is the case of a flaw present in every copy. Only a layer with a smaller $a(x)$ **on the rare type** helps.
:::

## A qualifying case: the audit and the deadline
::: exercicio Decide with facts that pull in different directions
The fictional low-cost pharmacy network Boa Hora has a service that releases medicine on prescription. An audit asked for "defence in depth" and the management wants to buy a third filter for the edge, at £380,000 a year. The facts:

1. The edge has two filters from different makers. Both buy the same list of known attacks.
2. The service checks who the assistant is and does **not** check whether the prescription belongs to the person being served. There is a comment in the code: "validated at the edge".
3. In a rehearsal, 40 wrong requests were sent and none got through. All had an invalid format.
4. The log keeps only releases. Refusals were switched off in 2024 to save disk.
5. The database credential is the same in all 212 shops, and changing it for all of them takes a night.
6. The average release time is 1.9 seconds. The shops ask for 2 at most.
7. In small shops, two people share the same user because the second account costs money.
8. The contract for the new filter has to be signed within 20 days, or the discount is lost.

Write a one-page recommendation: what to do in 20 days, what to do in six months, what to tell the audit and what would make you buy the filter.
:::

::: solucao
**There is no single answer.** A good answer counts layers by threat, finds the worst line and does not trade one for the other.

**What the facts say.** The new filter goes where there are already more layers. Against a malformed request, Boa Hora has two, with the same list behind them (item 1), and the rehearsal tested only that type (item 3). Forty tests with no failure say "fewer than 8 in 100", and only for format. Against someone else's prescription there are **zero**: the edge has no way of knowing, and the service assumes it does (item 2). Against a stolen credential, one compromised shop opens all 212 (item 5). And if something happens, nobody will see it (item 4).

**Twenty days, without buying.** Check the prescription in the service, with the query already made for the person being served, measuring the time: the slack is 0.1 seconds (item 6). Switch the log of refusals back on, with no health data, with a warning for repetition. Send 300 wrong requests of the missing type, in rehearsal.

**Six months.** One credential per shop, changed automatically. Pay for the second account (item 7): a shared user destroys the identity layer and the log layer at the same time, and probably costs less than the filter.

**To the audit.** Hand over the table of six columns by threat, and not the list of products. Say that there were zero layers against someone else's prescription, since when, and that it will be checked whether it was used.

**What would make you buy the filter.** A list of attacks that the current two let through and the new one catches, measured on the network's own traffic. Or a legal requirement, checked by the lawyers. The discount in item 8 is not a security argument.

**A rival answer, also good.** Buy **and** require in the contract the replacement of one of the current two, to pay for diversity with the money for the copy. It holds if the money can be spent only on this.

**A weak answer.** "Buy it, because one more layer does no harm." It does: it uses up the slack in item 6 and gives the management the impression that item 2 is settled.

**How to mark it.** Two points for counting layers by threat. Two for noticing that the rehearsal tested only one type. Two for linking the shared user to two lost layers. Two for looking after those who wait for the medicine, with the time measured. Two for saying what would change the decision.
:::

## A research project that fits in one term
**Question.** In public incident reports, how many of the layers that failed shared a cause, and what kind of cause?

**Method.** Gather 25 to 40 official reports, from regulators and from the organisations themselves. For each control mentioned, code the six columns of this lesson. Count nominal layers and real layers. Two people code separately, with their agreement reported.

**Analysis.** The spread of the ratio between real and nominal layers, and the column that repeats most. The lesson's hypothesis is that **secret** and **assumption** lead. It may be wrong.

**Threats to validity.** There is a report only when there was damage: the successes of the second layer do not appear. The report's author chooses what to tell. "Not mentioned" is not "did not exist".

**Ethics.** Use only what is public, do not name people and do not publish technical detail of a flaw that may still be open.

# lembrar
## What is firm, what is custom and what is a bet
| Claim | What kind of support it has |
|---|---|
| Without knowing the link, you can claim only the best of the controls | Proof |
| The joint chance is the product of the averages plus the covariance | Proof, with independent failures for each fixed type |
| Copies of the same layer do not help against what none catches | Proof and cases |
| Whoever chooses the attack meets the worst line, and not the average | Proof; the assumption of separate types is a simplification |
| Different products catch more together | Measured in antivirus and in published system flaws; data from 2008 to 2011 |
| More layers always protect more | False in general: they bring their own failures and carelessness |
| Nine is a good number | No support; it is the size of the example |

## Open problems
::: aberto Measuring the link between layers in production
Littlewood and Strigini noted that the functions describing what each layer lets through are, in practice, impossible to know in full, and proposed estimating by type of attack [@littlewood2004, p. 12-13 of the manuscript]. **How to investigate:** in a rehearsal environment, switch off one layer at a time and send the same labelled set of wrong requests. The difference between what gets through with and without each one estimates its contribution. **Threat:** the labelled set contains what is already known.
:::

::: aberto How much of the attacker's effort multiplies
Boggs's thesis describes pairs of controls in which beating both costs more than the sum [@boggs2015]. We did not find in this search a study that says how often this happens in ordinary systems. **How to investigate:** controlled exercises with volunteer teams and measured time, with the order of layers drawn at random. **Threat:** the team learns from one round to the next.
:::

::: aberto The cost of layers for those with a right to enter
The reports we read count who got in without permission. None counts who had it and did not get in. **How to investigate:** draw refusals at random, contact the people through the channel they chose and ask what they were trying to do. **Threat:** whoever gave up does not answer, and the contact may expose the person. Ask for ethical approval.
:::

## Take this to Monday
1. Count layers **by threat**, and not by product.
2. Look for the same secret, the same library and the same person in two rows.
3. Say the honest range before the handsome number.
4. Spend on the worst line.
5. Delete the sentence "validated at the edge" from the code, or prove it in the service.
6. Write down who can act on the first warning, without asking permission.
7. Switch off one layer in rehearsal and see what gets through.
8. Put a name next to each control.

**What would change this lesson.** Measurements of dependence between controls in real systems, and not only in antivirus. Reports that also count what the second layer stopped. Until then, Nara's request is still the best instrument: one request, from beginning to end, with the same question at each stop. *If this one fails, which is next, and why would it not fail too?*
