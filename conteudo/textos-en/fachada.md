# ideia
## The building trade already knows what a temporary piece asks for
The first pass compared the facade to a bridge on floats. The comparison can be taken seriously, because a whole craft exists for structures that are born to be taken down. They are scaffolds, props, the moulds that hold wet concrete. The trade calls them *temporary works*.

The British health and safety regulator answers people who ask whether they deserve less care. It says that design and assembly need the **same degree of attention** as the permanent work. And it names the mistake: because they stay for a short while, there is a tendency to assume they matter less. "This is incorrect", it writes [@hse2026a]. Three of its recommendations serve, word for word, anyone about to put a facade in front of an old system.

| What the trade requires | What the facade usually has |
|---|---|
| Someone who authorises **loading** and someone who authorises **removal** [@hse2026a] | A go-live date, and no leaving date |
| A structure used only for the purpose it was designed for [@hse2026b] | A new rule every month, because "everything goes through there anyway" |
| A coordinator with the authority to stop the work [@hse2026b] | A platform team that finds out about the rule after it is live |

The regulator adds a technical remark. Failures often come from underestimated loads, and in particular from loads that arrive **from the side** [@hse2026a]. A prop is designed for the weight coming from above. The facade is designed for requests per second. What brings it down, as you will see in six incidents, is hardly ever the extra request. It is the rule that came in from the side.

## Three different pieces answer to the same name
"Facade" has become the name of anything that stands in front. To talk about risk, you have to separate them by what they **do** to the request.

::: definicao Facade, route and translation
Let $r$ be a request. A **facade** $F$ is a piece that receives every $r$ from a set of clients and applies two functions:
- the **route** $\rho(r)$, which chooses a destination between the old system $V$ and the new one $N$;
- the **translation** $\tau$, which changes the request on the way in or the answer on the way out.

The facade is **transparent** when $\tau$ changes nothing: the answer a person receives is the one the destination gave.
:::

The definition belongs to this lesson. Three pieces come out of it:

- **Pure diversion.** It only has a route. The table says that `/statement` goes to the new system, and the rest goes to the old one.
- **Diversion with translation.** It has a route and a change of format: the old system answers in one format, the app expects another.
- **A facade that decides.** The translation depends on the state of the business: it works out a fare, applies a discount, fills in a missing field.

People who inherit a facade seldom know which of the three they were given. The answer decides whether the piece leaves in an afternoon or in a year.

::: lema When the facade can leave
Suppose a facade is transparent and that, for every request, the route points to the same destination $N$. Then sending clients straight to $N$ gives each request the same answer it would get through the facade.

If the facade is not transparent, there is at least one request whose answer changes on the day it is removed.
:::

::: demonstracao
First part. With the facade, the answer to $r$ is $\tau(\rho(r)(r))$. Since the route is always $N$, that is $\tau(N(r))$. Since $\tau$ changes nothing, it is $N(r)$. Without the facade, the answer is $N(r)$. The two are equal.

Second part. If $\tau$ changes something, there is an $r$ with $\tau(N(r)) \ne N(r)$. Without the facade, that $r$ receives $N(r)$, which is a different answer. ∎
:::

The proof is short, and it is very useful. It says that **removal has two conditions, and only one of them shows on the traffic dashboard**. "A hundred per cent already goes to the new one" meets the condition on the route. The one on translation stays hidden until the day someone switches the piece off and a field disappears. The lemma speaks of the content of the answer. It does not promise the same time, nor the same caller identity, and both of those need checking too.

## The daily work and the change of rules are two systems
The facade has two services inside it. One forwards requests, all the time. The other changes the table, now and then. Network people call the first the **data plane** and the second the **control plane**.

Mike Furr, of AWS, explains why to keep them apart. The control plane has more moving parts, so it is more likely to fail. The data plane is what people use. The design he argues for is called **static stability**: when control goes down, data carries on with the last information it had. News does not arrive, and everything that worked goes on working [@furr2019].

```svg alt="A rules console connects by a dashed arrow to a facade copy, which keeps the table in memory and on disk. Two solid arrows leave the copy, to the old and to the new system" legenda="The dashed arrow is the control plane, used now and then. The solid ones are the data plane, used by every request. The solid path has to work with the dashed one cut."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="10" y="14" width="166" height="62" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="93" y="40" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Rules console</text><text x="93" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">changes the table</text><path d="M93 76V113" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M93 122l-7 -12h14z" fill="#a9b7c6"/><text x="106" y="103" font-size="15" text-anchor="start" fill="#facc15">if it fails, nothing changes</text><rect x="10" y="122" width="166" height="84" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="93" y="147" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Facade copy</text><text x="93" y="169" font-size="15" text-anchor="middle" fill="#e6edf3">table in memory</text><text x="93" y="190" font-size="15" text-anchor="middle" fill="#e6edf3">and on disk</text><path d="M176 146H262M176 182H262" stroke="#a9b7c6" stroke-width="2.5"/><path d="M272 146l-12 -7v14zM272 182l-12 -7v14z" fill="#a9b7c6"/><rect x="272" y="122" width="118" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="331" y="147" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Old system</text><rect x="272" y="168" width="118" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="331" y="193" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">New system</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M176 182H262"/></circle></svg>
```

Applied to the facade, the principle becomes a question you can ask in five minutes: *if the rules console is down and a copy restarts, does it know where to send requests?* When the table exists only in the console, the answer is no. The copy comes back empty. A piece that had one dependency now has two.

## "Single point of failure" means three things
The first pass brought the interview question: isn't the facade one more single point of failure? The phrase bundles three risks, and each has a remedy that does not serve the others.

| Reading | What there is only one of | Remedy | What the remedy does not cover |
|---|---|---|---|
| Physical | The machine or the building | Copies in separate zones | An identical mistake in all of them |
| Logical | The table, the version, the certificate | Changes in waves, a quick way back | The loss of a building |
| Organisational | The team that approves each rule | An owner per route, short rules | The previous two |

The AWS documentation warns that the diverting layer can become a single point of failure or a bottleneck. It then says that using AWS's own gateway product **mitigates** the risk, because it runs across several zones [@awssf]. That is true for the first row of the table. The product has no means of looking after the other two, since the wrong rule is written by its customer.

The same page gives an unintended example of another dependency. The guide suggests a service called Refactor Spaces to set up the facade, and a note says it stopped taking new customers on 7 November 2025 [@awssf]. The temporary piece also has a supplier, a contract and an end of line.

## What belongs to the neighbouring lessons
The whole pattern is in [aula:strangler]. Which policies fit at the entrance is the subject of [aula:gateway], and the server behind each screen, of [aula:bff]. Translating the old model without letting it in is the work of [aula:acl]. The circuit breaker and the sharing out of connections have their own lesson, [aula:breaker], and the outage that feeds itself is in [aula:cascata]. Choosing **who** changes first belongs to [aula:coorte].

This lesson keeps the piece itself: how much it has to take, how it goes down, what piles up inside it and how to take it out.

# imagine
## The sign shows the weight, and the danger is often whoever assembles it
The bridge on floats gets three things right: everyone crosses it, it has a limit, and it has a date.

It misleads about the cause of the fall. Anyone looking at the bridge thinks of the heavy lorry. In the public incidents this lesson reads, traffic was normal. What changed was the bridge itself: someone swapped a part with the cars on top, and swapped it on every bridge in town in the same minute. On a real bridge that is impossible. In software, it is a button.

It misleads about size as well. Two temporary bridges side by side give more safety. Two copies of the facade that read the same table are, for a wrong line, a single bridge.

And the picture hides a person. While the bridge exists, someone checks the floats before dawn. When the works end and the bridge stays, that person is still there. Their name is not on the town plan.

# preveja
## "There are several copies, so it is not a single point"
A master's dissertation defended at the University of Brasília in 2021 proposed a method for taking old systems to microservices and assessed it, by simulation, on a real application. The text treats the entry piece with care. Even though it centralises, it says, it cannot be considered a single point of failure, because it **has the ability** to run as several instances [@lopes2021, p. 135]. Two pages later comes the command that creates it. One of the options is `--replicas 1` [@lopes2021, p. 137].

It was a study environment, and one copy was enough for the author's purpose. The value of the example is that it shows, in the same document, two states that every project confuses: *being able* to have several copies and *having* several copies. The sentence in the design is about the technology. The command is about Tuesday.

Even with nine real copies, the prediction is still half wrong. Nuclear engineering has studied this ever since it noticed that backup pumps failed together. A guide from the United States regulator separates two ingredients of every collective failure: the **susceptibility** of each part and the **coupling factor**, the thing that makes the same cause reach several. The example is two relief valves that do not open because the same wrong procedure calibrated both [@mosleh1998, p. 6]. The guide adds that improving each part does not by itself reduce the **fraction** of failures that comes from a common cause.

Replace "calibration procedure" with "routing table". Nine copies of the same facade have the same program, the same version, the same table and the same certificate, expiring in the same minute. That is four coupling factors straight from the factory.

## "It is temporary, so it can be plainer"
The second prediction is wrong about time. Xhevahire Tërnava measured how long feature toggles last, another object that is born to be removed. She rebuilt the history of two large open projects. In Kubernetes, half of the toggles stayed active for at least **734 days**. In GitLab, for 185 [@ternava2026, p. 10 and 11]. Eight toggles in the first and 25 in the second have already outlived the longest-lived one that anybody managed to remove. The author calls them permanent in practice.

A toggle is not a facade, and these are only two projects. The comparison serves to calibrate the guess. When the team says "about three months", experience with the most studied temporary object in software answers with figures between six months and two years, in projects that have a cleaning routine.

## "It only forwards, so it is the piece that worries us least"
The third prediction looks at the size of the code. Amazon describes the front-end fleet of Kinesis, its service for carrying streams of data, with a sentence that would fit any facade: its job is small but important. It checks who is calling, limits the volume and forwards to the right group of servers [@aws2020]. On 25 November 2020, that piece with a small job left the service with errors for about 17 hours in the Virginia region, and took other services with it. You will see why in "Break it on purpose". Here is the part that goes against intuition: the trigger was an **increase** in capacity.

The size of the job does not measure the size of the damage. The damage is measured by who is waiting on the other side, and on the other side of the facade is everybody.

# rodar
The five programs use ViaSul from the first pass. They run on your machine, with no network. The failure rates are invented: they show **which term rules the sum**, and do not predict the next bank holiday.

## The zone sum has a formula, and it does not move in a straight line
The first pass reached nine copies by trying six, eight and nine. You can get there directly. If one copy serves $c$ requests per second and the peak is $P$, you need $m = \lceil P/c \rceil$ live copies. The symbols $\lceil\ \rceil$ mean round up. With $z$ equal zones and a promise to survive losing one, each zone carries

$$ k = \left\lceil \frac{m}{z-1} \right\rceil \quad\text{copies, and the total is}\quad n = z\,k. $$

```python rodar
from math import ceil

peak, per_copy = 1400, 250
alive = ceil(peak / per_copy)
print("zones  per zone  total  spare without one zone")
for zones in range(2, 7):
    per_zone = ceil(alive / (zones - 1))
    total = zones * per_zone
    spare = (zones - 1) * per_zone * per_copy - peak
    print(f"{zones:5}  {per_zone:8}  {total:5}  {spare:22}")
```

Read the total column: 12, 9, 8, 10, 12. Spreading over more zones saves money at first, because each lost zone takes a smaller slice. Then it costs more, because there is no such thing as half a copy. The best number depends on the peak, and changes when the peak does.

With three zones, the rule amounts to having half as much again as you need. It is the same proportion AWS describes for its own services: 50% of extra capacity, with each zone working at 66% of the level at which it was tested [@furr2019].

The formula assumes that requests split evenly. They do not. The team behind Maglev, Google's load balancer, compared ways of sharing connections among a thousand servers. With the smaller table, two classic methods forced you to buy 29.7% and 49.5% of extra capacity to cover the unevenness alone [@eisenbud2016, p. 533]. At ViaSul, with one zone out, six copies serve 1,500 against a peak of 1,400. If one of them receives a little over 7% above the average, it is already past its limit. The margin of 100 requests is smaller than it looks on the sheet.

## For the first half of the journey, the facade makes the service worse
This is the sum missing from most plans. The facade is in series with both systems: if it stops, both stop for anyone outside. It adds downtime from day one. The new system gives something back only when it receives requests.

::: teorema The point where the facade pays for itself
Let $A_V$, $A_N$ and $A_F$ be the availabilities of the old system, the new one and the facade, with independent failures and $A_N > A_V$. Let $s$ be the share of requests that already goes to the new one. The average availability for those who come through the facade is greater than or equal to that of the old system alone if, and only if,

$$ s \;\ge\; s^{*} = \frac{A_V\,(1-A_F)}{A_F\,(A_N-A_V)}. $$
:::

::: demonstracao
A request succeeds when the facade and its destination are both up. With independent failures, the average is $A(s) = A_F\,[(1-s)A_V + sA_N] = A_F\,[A_V + s(A_N-A_V)]$. The condition $A(s) \ge A_V$ becomes $A_F A_V + sA_F(A_N-A_V) \ge A_V$. Move $A_F A_V$ to the other side: $sA_F(A_N-A_V) \ge A_V(1-A_F)$. Since $A_F$ and $A_N-A_V$ are positive, dividing by them keeps the direction of the inequality. ∎
:::

Two consequences follow with no further sums. If $s^{*}$ is above 1, the facade **never** pays for itself in availability, however far the migration goes. And, since $s^*$ grows with $1-A_F$, each improvement to the facade brings forward the day when the service is as good as it used to be.

```python rodar
old, facade, new = 0.9990, 0.9995, 0.9997
minutes = 30 * 24 * 60


def down(availability):
    return (1 - availability) * minutes


print(f"old only: {down(old):.1f} minutes in 30 days")
for share in (0, 0.25, 0.5, 0.75, 1):
    destination = (1 - share) * old + share * new
    total = down(facade * destination)
    print(f"{share:4.0%} on the new: {total:.1f}")
cut = old * (1 - facade) / (facade * (new - old))
print(f"the facade pays for itself from {cut:.0%}")
```

```svg alt="Five bars with the minutes down: 65, 57, 50, 42 and 35, for zero, 25, 50, 75 and 100% of requests on the new system. A dashed line at 43 marks the old system without a facade; the first three bars rise above it" legenda="The line is what existed before the migration. Halfway through, people still have a worse service than before. The facade pays for itself near the end."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Minutes down in 30 days</text><rect x="22" y="48.0" width="54" height="162.0" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="49" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">65</text><text x="49" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><rect x="96" y="67.0" width="54" height="143.0" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="123" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">57</text><text x="123" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><rect x="170" y="85.8" width="54" height="124.2" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2.5"/><text x="197" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">50</text><text x="197" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><rect x="244" y="104.8" width="54" height="105.2" rx="5" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="271" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42</text><text x="271" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">75%</text><rect x="318" y="123.5" width="54" height="86.5" rx="5" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2.5"/><text x="345" y="204" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">35</text><text x="345" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M12 102.0H388" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="388" y="94.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">old system only: 43</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">share of requests on the new one</text></svg>
```

With these figures, a person buying a ticket gets back the service they had only when 71% of requests have moved. Change the new system to 0.9995 and the cut rises to 99.95%: the facade eats the whole gain.

The conclusion is not to give up. The facade buys something else: the chance to go back in minutes. That is worth a great deal, and it does not show on the availability graph. What the theorem forbids is promising the board that "the migration improves stability" and keeping quiet about the first months. The right promise has two sentences: *it will get slightly worse until such a share; in exchange, every step has a way back.*

The assumption of independence deserves a look too. If the old system and the facade go down together, because they are in the same building, the price of the facade is lower than the sum shows. If the new system depends on something only the facade supplies, it is higher.

## What it buys is the way back, and you can put a price on that
If the facade makes availability worse at first, why pay for it? Because a wave that goes wrong ends in minutes, and not in hours. You can estimate that value with four numbers: how many waves there will be ($w$), the chance of trouble in each ($q$), the share of customers affected ($a$) and how much time you gain by going back quickly ($\Delta t$). If a minute of stopped sales costs $m$, the expected value of the way back is

$$ G = w\,q\,a\,\Delta t\,m. $$

Suppose eight waves, a 15% chance of trouble in each, 12.5% of customers affected and a return in 5 minutes in place of 120. That is $8 \times 0.15 \times 0.125 \times 115 = 17.25$ minutes of full sales saved. The facade costs 80 thousand up to month 10. It pays for itself through the way back when a minute of stopped sales is worth more than $80/17.25 \approx 4.6$ thousand.

The number is not what matters. What matters is **what makes it change**. With smaller waves, $a$ falls and the quick return is worth less per wave. After the last wave, $w$ is zero, and so is $G$. It is the shortest demonstration that the facade of a finished migration only costs. And, if the way back was never rehearsed, the 5 minutes are a guess, and the whole sum rests on it.

## More copies stop helping when the cause is shared
How much do you gain by going from nine to twelve copies? It depends on which failure you count. The program adds up three: a copy that breaks on its own, a zone that goes down and a common cause, which takes all of them at once.

```python rodar
from math import comb

COPY, ZONE, SHARED = 0.01, 0.001, 0.0002
YEAR = 365 * 24 * 60


def binomial(n, k, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def short(copies, minimum=6):
    if copies < minimum:
        return 1.0
    lost = range(copies - minimum + 1, copies + 1)
    return sum(binomial(copies, k, COPY) for k in lost)


def with_zones(per_zone):
    return sum(binomial(3, z, ZONE) * short(per_zone * (3 - z)) for z in range(4))


print("copies  copies only  with zones  with a common cause")
for per_zone in (3, 4, 5):
    a = short(3 * per_zone) * YEAR
    b = with_zones(per_zone) * YEAR
    c = (SHARED + (1 - SHARED) * with_zones(per_zone)) * YEAR
    print(f"{3 * per_zone:6}  {a:11.1f}  {b:10.1f}  {c:19.1f}")
print("minutes a year with fewer than six live copies")
```

The row for nine copies tells the story in three numbers. Anyone looking only at copies expects **less than one** bad minute a year. Anyone who includes the zones expects 94, because with one zone out exactly six are left, and any one that stumbles takes the service with it. Anyone who includes the common cause expects almost 200.

Now go down to twelve. The middle column collapses, from 94 to 1.7. The last falls from 199 to 107 and stops there. With fifteen, it is still 107. **From then on, buying copies is buying peace of mind.** The money has to go to the common cause: changes in waves, a validated table, a rehearsed way back.

The result also adds a shade to the first pass. Nine copies keep the promise that was made, which was to lose **one zone**. They do not keep "one zone and one copy at the same time". If the board wants that second promise, the number is twelve, and now there is a reason for it.

```svg alt="Two panels with nine copies in three zones. On the left, zone A is down and six copies are still up. On the right, a bad rule reached all nine and none is left" legenda="Compare what the zones separate. They contain the loss of a building. They do not contain a rule delivered to all nine copies at once."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A zone goes down</text><text x="300" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A bad rule ships</text><rect x="16" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="24" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="24" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="24" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="42" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><rect x="74" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="82" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 73l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="82" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 119l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="82" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M91 165l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><text x="100" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">B</text><rect x="132" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="140" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 73l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="140" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 119l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><rect x="140" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M149 165l7 7l12 -14" stroke="#34d399" stroke-width="3" fill="none"/><text x="158" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">C</text><rect x="216" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="224" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="224" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="224" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M234 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="242" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">A</text><rect x="274" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="282" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="282" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="282" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M292 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="300" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">B</text><rect x="332" y="46" width="52" height="150" rx="8" fill="none" stroke="#3b4a5c" stroke-width="2"/><rect x="340" y="54" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 64l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="340" y="100" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 110l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><rect x="340" y="146" width="36" height="36" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M350 156l16 16m0 -16l-16 16" stroke="#fb8b8b" stroke-width="3"/><text x="358" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">C</text><text x="100" y="244" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">6 of 9 left</text><text x="300" y="244" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0 of 9 left</text></svg>
```

## Changing in waves buys time to see
A new rule can go to every copy in seconds or to one part at a time. The damage is the share affected times the time until someone notices and undoes it. Suppose noticing takes 4 minutes and undoing, 3.

```python rodar
peak = 1400
notice, undo = 4, 3
damage = peak * 60 * (notice + undo)
print(f"all at once:    {damage} requests in error")
print(f"stopping at 1%: {damage // 100}")

print("\nchance of the defect showing in 10 minutes of each wave")
print("   one in    1%    10%    50%")
for rare in (1_000, 10_000, 100_000):
    line = f"{rare:9}"
    for share in (1, 10, 50):
        requests = peak * 60 * 10 * share // 100
        line += f"  {1 - (1 - 1 / rare) ** requests:5.0%}"
    print(line)
```

The first part is the usual argument: a hundred times fewer errors. The second part is the small print. A defect that appears only with a rare type of request, one in a hundred thousand, has an 8% chance of showing itself in the 1% wave. The wave goes green, and the team speeds up with confidence.

This changes how you choose the first wave. Ten minutes with 1% of **randomly drawn requests** exercise the common path. For the rare path, you have to **send** the rare request: a collection of known cases, one per rule, run against the new copy before it receives people. The Google case, further on, is exactly a change that went through every region, one by one, with nobody exercising the faulty stretch.

## The temporary thing nobody schedules has a deadline of its own
What does it cost not to schedule the removal? Suppose that, once month 10 has passed, the chance of someone doing the work is the same every month. The number of extra months follows a geometric distribution, with mean $(1-p)/p$.

```python rodar
from math import ceil, log

COST = 8
print("chance  extra months  extra cost  one in ten passes")
for p in (0.50, 0.25, 0.10, 0.028):
    mean = (1 - p) / p
    late = ceil(log(0.10) / log(1 - p)) - 1
    money = f"{mean * COST:.0f}k"
    when = f"{late} months"
    print(f"{p:6.1%}  {mean:12.1f}  {money:>10}  {when:>17}")
```

The last row uses a number taken from the research on toggles: if half survive 734 days, and if the chance were constant, it would be 2.8% a month. The assumption of a constant chance belongs to this lesson. The author of the study says the opposite, that the chance of removal **falls** after a certain time [@ternava2026, p. 11]. So the real picture is worse than the last row.

Compare it with ViaSul's minutes: in month 9, Elis brings the list and the board chooses between removing and taking ownership. Her role is to swap a 2.8% chance for a decision with a date. It is the cheapest line in the project.

# linhas
## "Each copy serves 250" has to have been seen happening
The second line of the sheet holds up all the others. Where did the 250 come from?

David Yanacek, of AWS, proposes an uncomfortable test. If you have not yet pushed the service to the point where it breaks, **and far beyond that point**, assume it will fail in the worst possible way [@yanacek2019]. The test measures goodput: answers that are right and in time. The result you want is a line that rises, goes flat and stays flat with twice the requests. The usual result is a line that rises and collapses.

The difference changes what the sheet means. If the copy stays flat, 1,500 requests against a capacity of 1,400 mean 100 people turned away. If it collapses, they mean almost everyone turned away. The number 250 is the same in both cases.

Testing a facade has four requirements of its own:
1. **With the production table.** Each rule costs processor time. In 2019, a single rule filled every processor in a worldwide network.
2. **With slow destinations.** A facade in front of a simulator that answers at once never builds up open connections.
3. **With large requests.** A piece that keeps the body of the request in memory to inspect it has a limit that does not show up in requests per second.
4. **With a zone switched off during the peak**, not before it. Moving the requests of one zone to the others is an event, with new connections and encryption to negotiate.

Yanacek's advice for doing this without a giant load generator is elegant: keep the load and go on **removing** copies [@yanacek2019].

## The hop has a price, and the price depends on what gets read
"It is one more hop" is often said as if it were a fixed number. Xiangfeng Zhu and colleagues measured intermediaries in a service mesh, in a study we read as a preprint. In the test applications, response time went up by 30% to 185%, and processor use by 41% to 92%. The main cause varied with the configuration. When the intermediary read the HTTP protocol, **the reading alone** accounted for 62% to 73% of the extra cost [@zhu2022, p. 2].

The study deals with a helper process beside each service, where every call crosses two. A facade at the entrance is crossed once. The percentages do not transfer. The order does: forwarding bytes is cheap, understanding the request is expensive, changing the body is more expensive still. A facade that chooses the destination from the address pays little. One that opens the body, swaps three fields and closes it again pays on every request, including those that did not need it.

Geography charges too. Furr works through a sum that fits the facade. If a piece in three zones calls another piece in three zones, with no care about where each one is, the chance of a request avoiding the sick zone is $2/3 \times 2/3 = 4/9$, less than half. If each copy calls only neighbours in its own zone, the chance stays at $2/3$, however many pieces lie on the path [@furr2019]. Putting a facade that scatters requests across zones in front of systems that also scatter them makes the worst day worse for nothing.

## Who said "no"?
On the bank holiday in the first pass, Rui looked at the sales errors and concluded that sales were faulty. He read what was on his screen correctly. What was missing from the screen was the author of the refusal.

The HTTP protocol gives hints. Code 502 says that the piece in the middle received an invalid answer from the destination. Code 504 says that it did not receive an answer in time [@rfc9110, sections 15.6.3 and 15.6.5]. A 503 may have come from anyone. The specification of a field called `Proxy-Status`, published in 2022, starts from this complaint: those codes help, and experience has shown that more information is needed to find out what happened [@rfc9209, section 1]. The field lets each intermediary sign what it did:

```http
HTTP/1.1 504 Gateway Timeout
Proxy-Status: facade-viasul; error=http_response_timeout; next-hop=old-statements
```

The example is for reading and is not run here. It says three things Rui needed: the facade was the one that answered, the reason was too long a wait, the destination was statements. The standard itself warns that the field can show an attacker what the house looks like inside [@rfc9209, section 4]. One way out is to send it to the internal log and strip it from the public answer.

Without this, every outage near the facade starts with the same meeting: three teams proving it was not them.

## Retrying in the middle creates double purchases
Sales did not answer. Does the facade try again? It depends on what the request does.

The HTTP standard calls a request **idempotent** when repeating it has the same effect as sending it once. Asking for a statement is. Buying a ticket is not. For anyone in the middle, the rule leaves no room: an intermediary **must not** automatically retry requests that are not idempotent [@rfc9110, section 9.2.2]. In the vocabulary of the standard, that is a prohibition, not advice.

The reason lies in the position of the piece. The facade sees that the answer did not arrive. It does not see whether the purchase happened. The client may know, because it can ask. The service knows. The one in the middle is the one with the least information and the most opportunity to repeat. In a migration there is an aggravating factor: by the second attempt, the route may have changed, and the same request goes to **another** system. That makes two tickets, one in each database.

The deadline follows the same logic. If the app gives up after 5 seconds and the facade waits for 8, it spends three seconds working for nobody. Mike Ulrich, in Google's reliability book, shows how far this goes. A service with a thousand places and a deadline of 100 seconds receives 5% of requests that never finish. They alone would ask for five thousand places. The result is an 80.4% error rate, caused by 5% of the requests [@ulrich2016]. The facade's deadline has to be **shorter** than that of whoever calls and **longer** than that of whoever answers. As the old and the new systems have different times, there is one deadline per route, not one for the house.

## Behind the facade, everybody has the same address
On the day the facade goes in, the old system starts receiving every connection from the same source: the facade. Three things that had worked for ten years break in silence.

- **The limit per source.** The old system refused anyone making a hundred requests a minute from the same address. Now the whole town is a single address.
- **The record of who did it.** The old system's audit trail kept the source. Now it keeps the facade.
- **Trust in the network.** The old system accepted, without asking, anything that came from inside. The facade is inside, and brings in people from outside.

The usual repair is for the facade to say, in a field of the request, who the client was. Microsoft's documentation points to two precautions. A field that is forwarded and not verified **is not proof of identity**. And the systems behind have to accept requests only through the intended path, or else someone talks to them directly, writes whatever they like in the field and skips the check [@msoffload2026].

Notice the clash with removal. The fourth step of the route, further on, asks for a share of clients to go around. If the new system trusts only the facade, it will refuse that share, or accept it unchecked. **Identity is the translation that hardly anyone puts on the list.** Settle it in the new system before the first 1% goes around.

## What to do with what it does not know
Every routing table has a line nobody discusses: the default destination. During the migration, it is usually the old system. That is sensible at the start. At the end, it is what keeps the old system alive without anyone deciding so, because every forgotten address lands there.

An idea of this lesson: let the default change its role over time.

| Phase | Default destination | Why |
|---|---|---|
| Start | Old system | The unknown already worked there |
| Middle | Old system, recording each case | The unknown becomes a list |
| End | An explicit refusal, with a notice and a telephone number | The unknown shows up while there is still a way back |

The second decision is what to do when the facade itself cannot complete a check: the usage limit does not answer, the rule arrived corrupted. **Failing open** means letting the request through. **Failing closed** means refusing it.

After two outages in 2025, Cloudflare announced that it would swap refusing for letting through in critical pieces, when the configuration is corrupted [@cloudflare2025b]. Google promised the same for its quota check [@google2025]. Both cases deal with accessory checks. For "may this person see this statement?", letting through is a leak. The choice is made rule by rule, and the question is: *what is worse, for whoever is on the other side, refusing a hundred right people or accepting one wrong one?*

## Five measures, and the question each one answers
The usual facade dashboard shows requests and errors. What decides whether it stays is missing.

| Measure | Question it answers | Alarm |
|---|---|---|
| Time spent **inside** the piece, apart from the destination | Is the hop expensive? | It grows with the same traffic: a heavy rule came in |
| Open connections per route | Who is holding places? | One route with more than half |
| Age of the table in each copy | Do they all have the same version? | A copy that lags decides with an old rule |
| Requests on the default destination, by address | What did nobody list? | A new address on the list |
| Rules that do more than forward | Can it still leave? | The number went up this month |

The third is the least remembered. With nine copies and one lagging, one request in nine follows the old rule. For the person, the statement appears, vanishes and comes back. Whoever investigates opens the screen, sees everything in order and closes the ticket.

The fifth is the one Elis takes to the board. A chart with that single line, month by month, says more about the future of the facade than the percentage of traffic.

## The routing table is a program without tests
A table with forty lines decides the destination of every request. It has conditions, order, exceptions and a default. It is a program. It tends to live in a console, with no owner per line and no date.

The program below does the review that Elis has to bring to the board in month 9. Each rule states what it does, who answers for it and until when it holds.

```python rodar
rules = [
    ("/sales", "new", "forwards", "Rui", 10),
    ("/statement", "new", "forwards", "Elis", 9),
    ("/statement/pdf", "old", "forwards", None, None),
    ("/fare", "new", "calculates", "Rui", 10),
    ("/boarding", "new", "translates", "Cida", 12),
    ("*", "old", "forwards", None, None),
]
MONTH = 10


def blocks(rule):
    path, destination, action, owner, expires = rule
    reasons = []
    if destination == "old":
        reasons.append("still uses the old system")
    if action != "forwards":
        reasons.append(f"{action}: needs another home")
    if owner is None:
        reasons.append("no owner")
    elif expires < MONTH:
        reasons.append("past its date")
    return reasons


stuck = 0
for rule in rules:
    reasons = blocks(rule)
    stuck += bool(reasons)
    print(f"{rule[0]:15}", "; ".join(reasons) or "free")
print(f"{stuck} of {len(rules)} rules block the removal")
```

The traffic count for this facade would say "almost everything on the new one". The review says that five of the six lines still hold it in place. The first two conditions come from the lemma in the opening part: route and translation. The others are about people. A rule with no owner does not leave, because nobody can say that it no longer serves.

Tërnava's study recommends, for toggles, the same trio: an explicit expiry date, automated cleaning and regular review [@ternava2026, p. 11]. One step further is to put the review on the path to publication: a table with an expired rule is not accepted. Then the date stops depending on somebody's memory.

# quebre
The first pass broke the facade with slow statements. Sharing out connections, opening a circuit breaker and avoiding the outage that feeds itself have their own lessons, [aula:breaker] and [aula:cascata]. Here are the failures born **inside the piece at the front**.

All the accounts in this part were written by the companies that went down. That has value and it has bias. They know what happened inside, and they choose what to tell. And the ones that publish are large, sell to many people and need to explain themselves. The list shows **mechanisms**. It does not show frequency.

## The small rule that filled the world
On 2 July 2019, at 13:42 UTC, a small change to the rules of Cloudflare's security filter was published. One of them had a search expression that, with certain texts, made the computer try too many combinations. Within minutes, the processors that serve pages were busy all over the world, and the network's traffic fell by 80%. The service came back 27 minutes after the start [@cloudflare2019].

Four details in the account matter more than the expression:
- The rule went out in **simulation** mode, blocking nobody. But simulating also means executing.
- Programs at that company went through stages before reaching the world. **Rules did not**, because threats call for speed. Distribution took a little over 2 seconds.
- A protection against excessive processor use had been removed by mistake weeks earlier, in a rework meant to use **less** processor.
- The team was slow to press the emergency button because the internal console sat behind the very network that had gone down.

The last detail is the one plans forget most. **The emergency exit of the facade cannot go through the facade.** Neither can the console, the error log or the channel where the team talks. The people doing the repair were locked out as well.

## The file that doubled in size, and the two facades that failed differently
On 18 November 2025, the same company had its worst outage since that one. A component that scores robots read a file of features, renewed every few minutes. A change of permissions in a database made the query that builds the file return repeated rows. The component had a cap of 200 features, well above the 60 or so in use. The file went over the cap, and the program stopped with an error. Most traffic came back at 14:30, three hours later, and the rest at 17:06 [@cloudflare2025a].

For a lesson on migration, the most valuable part is in a paragraph in the middle. The company was **replacing its own facade**: some customers already went through the new proxy, some still through the old one. Both received the same bad file. The new one returned an error. The old one gave no error at all: it started giving everyone a score of zero, and those who blocked robots by score began to turn people away [@cloudflare2025a].

Which of the two failed better? The error in the new one was seen within minutes. The one in the old looked like normal operation. In a migration facade, the second type of failure is the one that sends requests to the wrong system with a code 200.

Seventeen days later, the story was reversed. On 5 December, an internal test tool was turned off through the global configuration system, which takes effect for everyone in seconds. The act of turning it off met a defect that had been in the program **for many years**. This time only the old proxy went down, and for 25 minutes about 28% of traffic was affected. In the new one, written in another language, the defect did not exist [@cloudflare2025b].

The account contains a rare admission. After November, the company had planned changes that, in its view, would have helped. There was no time to finish them.

Three lessons for anyone running two versions of the piece at the front:
1. Two versions give diversity: each fails in different places. It is a real gain against common causes.
2. Two versions that read the same configuration are still coupled by it.
3. The off button is code too, and nobody has tested it in every position.

## The red button that took forty minutes
On 12 June 2025, Google Cloud's interfaces started refusing requests all over the world. The piece that checks quotas and permissions for each call had received a new feature on 29 May. The release went region by region, as the manual says. The faulty stretch, though, ran only when it met a certain type of policy, and none existed yet. Two weeks later, someone recorded one, with blank fields. The data spread across the planet in seconds, and the copies entered a crash loop [@google2025].

The cause was found in 10 minutes. The button to turn that stretch off existed, and took about 40 minutes to reach everyone. In the large regions there was a second problem. The copies came back at the same time and buried the database they depended on. Recovery there took more than two and a half hours.

The change to the **program** was careful. The change to the **data** was instant. The facade treated the two as different things, and to the processor they are the same: a new instruction.

## A valid configuration, from a single customer
On 8 June 2021, a Fastly customer changed its own configuration. The change was valid. It set off a defect that had come in with a version of 12 May, and 85% of the network started returning errors. The company noticed within a minute and had 95% of the network back to normal in 49 [@fastly2021].

The case answers those who believe they validate everything on the way in. The configuration was **right**. The mistake was in what read it. At Facebook, a three-month analysis of serious incidents put 16% of them down to configuration management. Within that group, 22% were correct changes that exposed a defect in the program. The authors say this number surprised them [@tang2015, section 6.4].

For a shared facade, the consequence is about neighbours. Statements change their route, with every right to do so, and bring sales down.

## More servers, less service
The Kinesis case goes against the reflex of anyone on call. Each server in the front-end fleet kept a thread for **each one of the others**. With many thousands of servers, that meant many thousands of threads on each machine. In the early hours of 25 November 2020, the team added a small number of servers. All the existing ones opened more threads, and all of them went over the operating system's maximum together. Without the threads, they could not build the map of destinations. Without the map, they received requests and did not know where to send them [@aws2020].

The sum is that of anything connected to everyone. With $n$ copies, each one holds $n-1$ connections, and the set holds $n(n-1)$. Doubling the fleet doubles the weight on each machine and quadruples the total. The limit gives no warning: copy number $n$ works, and copy number $n+1$ brings them all down.

Switching back on also took time. Copies could return only at a few hundred per hour, because building the map competed for the same machine as the requests. From the first failures to the end, it took about 17 hours. The public status page was late, because the tool that updates it depended on a service that depended on Kinesis [@aws2020].

ViaSul's facade has nine copies and is far from this. The question holds all the same: **what does each copy need to know about the others, and what happens to that knowledge when the fleet doubles on the eve of the bank holiday?**

## What the six have in common, and what that does not prove

| Case | What changed | Tried in parts? | Time to relief |
|---|---|---|---|
| Cloudflare, July 2019 | A rule | No | 27 minutes |
| AWS Kinesis, November 2020 | Capacity | Does not apply | About 17 hours |
| Fastly, June 2021 | One customer's configuration | The program, not the combination | 49 minutes for 95% |
| Google Cloud, June 2025 | Policy data | The program yes, the data no | 40 minutes; over 2 h 30 in large regions |
| Cloudflare, November 2025 | A generated file | No | About 3 hours |
| Cloudflare, December 2025 | A tool turned off | No | 25 minutes |

None began with too many customers. In all of them, the piece at the front received something new and applied it everywhere. Google writes that, in its experience, most incidents are triggered by releasing a program or a configuration [@warner2018].

Mind the leap. Six cases chosen because they are famous do not say that overload is rare. Overload at a small company does not become an article. A survey of outages that sustain themselves, built on public accounts, puts 45% of triggers down to engineering mistakes and 35% to load spikes [@huang2022, p. 74]. Both exist. What the six cases allow us to say is more modest, and sufficient: **spare capacity does not protect you from your own hand.**

## The rule nobody decided to put there
Outages have a date. Accumulation has none. It comes in one line at a time, and each line has a good reason.

The story is a familiar one. In many companies, a bus stood at the centre of integration and absorbed transformation, orchestration and rules. James Lewis and Martin Fowler, when they described microservices in 2014, started from that criticism and took the opposite path: intelligence stays at the endpoints, and the middle serves to carry messages [@lewis2014]. The following year their consultancy began to warn that gateway products were repeating the mistake. The warning stood at **hold** from November 2015 to May 2018, with the same complaint: business rules in the middle of the path are hard to test, hard to release and concentrate scaling and control in one point [@thoughtworks2018]. This is the opinion of a consultancy, with an interest in selling its own way of working. The documentation from Microsoft, which sells a gateway, gives the same advice in one line: never offload business logic to it [@msoffload2026].

If everybody agrees, why does it happen? One explanation, from this lesson, uses plain economics. Putting a rule in the facade costs little **to the person asking**: one line, one approval, no touching the old system and no waiting for the new one. The cost of taking it out is paid later, by **another** team, and grows with the number of rules, because they come to depend on each other's order. When whoever decides does not pay, the quantity goes too far. No individual was careless.

Two cases show the size of this. Stefan Strobl followed large European migrations in his doctorate. At an insurer, during the period of coexistence, three systems had to exchange the same customer records, and two of them were still writing. The piece in between became very complex to build and to run. It could not guarantee that the data matched: it detected the conflict and told a person, who settled it by hand. **A whole team spent more than a year** fixing errors and edge cases. Relief came only when writing was concentrated in one system [@strobl2019, p. 88]. The remedy was not to improve the piece. It was to take the decision away from it. That is the idea of [aula:fonteverdade].

At the airport in the same study, the piece at the front deliberately repeated the old system's validation rules. The author says why: if it were stricter, functions would be missing. If it were laxer, the call would break further in. The copy had to be exact [@strobl2019, p. 58]. Here the rule in the facade was a decision, with a reason, in a step planned to end. It is the counterexample this lesson needed: **a rule in the middle is not always a mistake. A rule in the middle with no plan for leaving is.**

It is worth remembering who warned first. In the 1990s, Michael Brodie and Michael Stonebraker already recommended migrating little by little with *gateways* between the old and the new. They admitted themselves that keeping the two sides consistent has no general solution, and that each piece would have to be made by hand. The criticism that followed was that building these pieces is so complex that, often, it is not feasible in practice [@strobl2019, p. 14 and 18]. We read this debate through the thesis, not in the original works.

## Who waits in the facade's queue
A piece that everything goes through gives power to whoever runs it. Usually nobody wanted that power. The platform team receives route requests from eight teams, has two people and becomes the bottleneck the design promised to avoid. Microsoft includes this among the cases where the pattern does not fit: if the central team's release cycle is slower than everyone else's, centralising delays them all [@msoffload2026].

In a Chilean case, a small company assessed the replacement of a twenty-year-old payroll system. The group had eight people and used a formal method of comparison. For the single entry point, it recorded flexibility as the gain and, as the price, the effort of maintaining one more piece. In the field for risk, it wrote something else: that new door could expose the data of its clients' workers. In the field for "non-risks", it left a dash [@cruz2018, p. 6].

The dash is honest. And the sentence about the workers does what few minutes do: it names who loses if things go wrong, and that person was not in the room. The address, the salary and the travel destination of people who have never heard of it all pass through a facade. Whoever reads that piece's logs reads everything. The list of who may see them is part of the design, not a detail of operations.

There is also the work it creates and nobody sees. Someone wakes up when the certificate expires. Someone explains, to each new person, why statements go through there. The University of Brasília, when it adopted a bus to integrate old systems, noted that more than one instance would be needed to avoid a single point of failure, and left the load test in real conditions as **future work** [@agilar2016, p. 64 and 93]. The study is honest in saying so. In many places, the future work is discovered by whoever is on call.

### Thirty requests, two ways of waiting
Go back to the platform team, with two people and eight teams at the door. Let us see it from the inside, in a composite, fictional case with invented numbers: a network of charging points for electric cars, which is replacing its station system behind a facade.

::: exercicio What the average does not tell
In one quarter, Joana and Téo dealt with 30 route requests. The board received one number: "average wait of 12.6 days". Twelve requests arrived by conversation, in the corridor or by message, and waited 3 days. Eighteen came through the form. (a) How long did the ones on the form wait? (b) Who tends to use each path? (c) Write the sentence you would put in place of the average.
:::
::: solucao
(a) $30 \times 12.6 = 378$ days in all. The conversations add up to $12 \times 3 = 36$. That leaves 342 for 18 requests: **19 days** each. (b) Conversation is used by those who sit nearby, hold a senior post or know someone on the team. The form is used by those who are far away or have recently arrived. It is a hypothesis, and the list can check it. (c) "Those who talk to Joana wait 3 days; those who fill in the form wait 19."

**Marking, from 0 to 5.** The sum adds up (2). The hypothesis about who waits is stated as a hypothesis, with a way to check it (1). The sentence shows both groups (1). No line accuses Joana or Téo (1).
:::

Mirela looks after charging in blocks of flats, with one other person. Her request, a route for the visitor's code, has been on the form for 34 days. Afonso, from the app, got three routes in the same month. "You only have to go over and ask," he explains, wanting to help.

Joana does not know she does this. When someone stops beside her with an urgent problem, solving it is the kind thing to do. The form has no face. And she carries something nobody sees from outside: the wrong rule that brings down charging in an entire city at 7 p.m. wakes **her**. Asking for patience, to Joana, is care. To Mirela, it is a door that opens for others.

### Where a power nobody asked for comes from
In 1971, David Hickson and colleagues proposed an explanation that does not depend on anyone's personality. A department's power would come from three things: coping with other people's uncertainty, being central to their work and being hard to replace [@hickson1971]. The facade hands all three to whoever runs it. Everything goes through it, its failures land on everybody, and only two people know how to change it.

The same group went on to test the idea in seven organisations, with four departments in each [@hinings1974]. That is 28 departments, decades ago. The order of importance among the factors is presented as tentative. We read the abstract of both. The use made of them here is the lesson's: if the power comes from the place, swapping Joana for someone friendlier does not shorten Mirela's queue.

### Open the door without taking off the lock
Joana goes through the list of 30 requests with Mirela and Téo. In 21 of them, the rule only changed a destination. Nine did something else: they translated, calculated or touched identity.

The decision separates the two kinds. A change of destination is now made by the team that needs it, with an automatic test, approval by a second person and the same release in waves that every rule goes through. The other nine stay with Joana and Téo, in a queue **visible to all eight teams**, with the date of entry. Anyone who wants to go ahead writes the reason there, in full view.

The price appeared in three weeks. One team pointed a route at the wrong address, and 1% of fleet charges failed for 14 minutes. Téo would have seen the mistake. Joana lost the conversations that kept her in touch with everything, and said she missed being sought out. Afonso now waits like everybody else, and complained. The other way out, hiring a third person for the platform team, would keep an experienced eye on each rule. It would cost a salary and leave the path through the corridor untouched.

**One step up.** A principal measures the wait by way in, and not only in total, and treats "talk to Joana" as a defect in the design. Whoever leads has often created the queue without noticing. The board put two people on a piece that eight teams go through, called it a saving and praised Joana, in public, for "sorting everything out on the spot". The praise was deserved, and it taught the company to go by the corridor.

## The piece that stayed
The last way of failing makes no noise. The migration ends, and the facade carries on. All the sources agree that it should leave, and differ on how hard they insist.

Microsoft draws four phases, and the fourth is removal, with clients reconfigured to talk straight to the new system. It says this marks the end of the migration. Right after that it opens a door: you can **keep it** as an adapter for older clients [@msstrangler2026]. Ian Cartwright, Rob Horn and James Lewis are firmer. A temporary piece must be removed, and one that nobody uses gets in the way of those who come later. They suggest spending a little more **while building** so that it comes out with less effort [@cartwright2022]. The same group describes a project in which removing the old piece brought savings in licences, support and hosting. In the same project, important reports stopped adding up after the switch, because they read an internal table nobody had listed, and **more** temporary pieces had to be created [@cartwright2021].

The two positions meet in one question: *does the piece that stays have the budget, the owner and the service level of a permanent piece?* If it does, it has changed its role, and all is well. If it does not, it is a scaffold with people living on top.

## When not to put up a facade
- **When the request cannot be intercepted.** Reports that read the database directly, files exchanged at night and screens wired to a terminal go around it. The facade will show 100% on the new system, and the old one will still be in use.
- **When the system is small.** If the switch fits in a weekend with a rehearsal and a way back, the piece costs more than it protects.
- **When something can already divert.** A load balancer, a gateway in use or the app itself with a remote toggle can do the pure diversion. Reusing one avoids the removal, and means cleaning up the rule afterwards.
- **When the availability you need does not fit.** If the theorem gives $s^{*}$ above 1 and nobody accepts the price, the path is another one: improve the facade first, or divert closer to the client.
- **When nobody signs the date.** With no owner and no leaving month, what is being approved is a permanent piece. Approve it under that name.

# agora
## The facade sheet, on one page
Take it filled in to the meeting that approves the piece. Each line is there because of a failure in this lesson.

| Question | ViaSul's answer |
|---|---|
| What promise does it keep? | Losing one zone at the bank holiday peak |
| How many copies, and where did the sum come from? | Nine; 250 per copy, in a test on 12 March, with the real table |
| Does it only forward? | Yes, with one date translation until month 12 |
| How does a new rule reach the copies? | Known cases, then 1%, 10%, 50% and 100%, with ten minutes in each |
| How does the rule go back, and who has done it? | Previous version in 3 minutes; Rui, in the April rehearsal |
| Does the emergency button go through it? | No: another network, with access tested every month |
| And if the console is down and a copy restarts? | It uses the last table kept on disk |
| Who answered the error? | The facade signs in the internal log |
| Who can read what goes through it? | Four people, by name |
| When does it leave, and who decides? | Month 10; the board, in month 9, with Elis's list |

The dates, the names and the numbers belong to the fictional case.

## How to take it out without guessing
```svg alt="Six steps going down: no new rules, routes with one destination, rules returned to owners, 1% goes around it, 100% around with the piece still running, switch off and stop paying. An upward arrow says back" legenda="Go down one step at a time. Up to the fifth, going back is a configuration change. The sixth comes only after a whole cycle on the fifth."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="8" y="12" width="284" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="150" y="34" font-size="15" text-anchor="middle" fill="#e6edf3">1. No new rules</text><rect x="28" y="54" width="284" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="170" y="76" font-size="15" text-anchor="middle" fill="#6aaeff">2. Routes with one destination</text><rect x="48" y="96" width="284" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="190" y="118" font-size="15" text-anchor="middle" fill="#6aaeff">3. Rules returned to owners</text><rect x="68" y="138" width="284" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="210" y="160" font-size="15" text-anchor="middle" fill="#facc15">4. 1% goes around it</text><rect x="88" y="180" width="284" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="230" y="202" font-size="15" text-anchor="middle" fill="#facc15">5. 100% around, still running</text><rect x="108" y="222" width="284" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="250" y="244" font-size="15" text-anchor="middle" fill="#34d399">6. Switch off, stop paying</text><path d="M352 66V26" stroke="#f472b6" stroke-width="3"/><path d="M352 16l-7 13h14z" fill="#f472b6"/><text x="388" y="88" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">back</text></svg>
```

1. **Stop accepting new rules.** While one comes in each week, the list never ends.
2. **Close the destination.** Every route points to the new system. The default destination refuses and records.
3. **Give the rules back.** Each translation gets another home: in the service, in the client or in the bin. The last is the most common once someone asks what it was for.
4. **Send 1% around it.** One group talks straight to the new system. Compare the answers with those from the facade. By the lemma, any difference is a translation nobody listed.
5. **Send everyone around it and leave the piece running** for a complete cycle of the business. Whatever still reaches it has a name and a telephone number.
6. **Switch it off, delete the configuration, revoke the certificate, end the contract.** Each item is a line of cost or an open door.

Clients you do not control need notice. Two HTTP fields help. `Deprecation` says that the resource has been or will be deprecated, and does not change how it behaves [@rfc9745, section 1]. `Sunset` says when it is expected to stop answering. The standard treats it as a **hint**, with no guarantee in either direction [@rfc8594, section 3]. Anyone who does not read headers will see neither. That is why the notice goes along with the search for names, which [aula:extrato] shows in detail.

## A conversation with someone who wants only one more rule
The request arrives on a Friday, and it is reasonable. Bento wants 10% off for the bank holiday, and the new system releases only on Wednesday. "It is two lines in the facade."

A flat refusal sends Bento looking for another route. A yes with no conditions creates the sixth rule that decides. Elis answers with three questions:
- *If the rule is wrong, who notices: sales or us?* She shows that the facade has no price tests.
- *On what day does it leave, and who takes it out?* Bento says "Monday", and his name goes on the line.
- *What happens to people who bought at the ticket office?* The ticket office does not go through the facade. The discount would apply to only some of the people, in the same queue.

The third question settles it: Bento would rather wait for Wednesday. On another day, the answer could be a yes with a date. What does not change is the order. First you decide who loses if it goes wrong. Then you decide where the line lives.

## Exercises
::: exercicio Four zones
The peak has gone up to 2,000 requests per second, and ViaSul is moving to four zones. Each copy serves 250. How many copies does it take to lose one zone, and how much is left over?
:::
::: solucao
That is $\lceil 2000/250 \rceil = 8$ live copies. Each zone carries $\lceil 8/3 \rceil = 3$, and the total is 12. Without one zone 9 are left, and they serve 2,250: a margin of 250. Notice that with three zones it would be $\lceil 8/2 \rceil = 4$ per zone, also 12 in total, and the margin without one zone would be nil.
:::

::: exercicio When it pays for itself
The old system has 99.5% availability, the facade 99.95% and the new system 99.9%. From what share of requests on the new system is the person no longer worse off? What changes in the conversation with the board, compared with the example in the lesson?
:::
::: solucao
$s^{*} = 0.995 \times 0.0005 / (0.9995 \times 0.004) = 0.124$, or 12.4%. With a poor old system, the facade pays for itself early. The conversation moves from "it will get worse for a good while" to "it will get worse for one or two waves". The availability argument is strong when the old system is weak, and weak when the old system is good. Many old systems are good.
:::

::: exercicio A floor no number of copies can cross
Prove that, with a common cause of probability $c$ that takes down every copy, the unavailability of the set is at least $c$, for any number of copies. Then say what the result does **not** forbid.
:::
::: solucao
Let $D$ be the event "the set is down" and $K$ the event "the common cause happened". If $K$ happens, all the copies fall, and $D$ happens. So $K \subseteq D$ and $\Pr[D] \ge \Pr[K] = c$. The number of copies does not appear in the sum. ∎

The result does not forbid reducing $c$. Waves stop a bad rule from reaching all of them. Two versions of the program stop a defect from being common. The floor belongs to the **cause**, and the cause can be worked on.
:::

::: exercicio Which of these lines holds the facade in place?
For each one, say whether it blocks the removal and where it goes: (a) `/sales` to the new system; (b) add a request identifier, if missing; (c) refuse more than 20 requests a minute from the same source; (d) rename `dt_travel` to `travel_date`; (e) give 5% off to people who come through the app.
:::
::: solucao
(a) Does not block. (b) Blocks a little: the new system or the client starts creating the identifier. (c) Blocks for safety: the protection has to exist somewhere else **before** the exit, or the removal leaves the service open. (d) Blocks: it is a translation, and either the client changes the field name or the new system accepts both for a while. (e) Blocks and should never have come in: it is a pricing rule and goes to the service, with the channel as an input. The order of removal is e, d, b, c. The last is the one that protects the others.
:::

::: exercicio The right deadline
The app gives up after 6 seconds. The old statements system answers within 4 seconds 99% of the time; the new one, within 0.8. The team set 10 seconds in the facade, the same for both routes. What is wrong, and what numbers would you propose?
:::
::: solucao
Ten is more than six: between the sixth and the tenth second, the facade holds a connection for someone who has already left. The deadline has to be below 6, with room for the answer to travel back, and above the destination's normal time. One proposal: 5 seconds for the old system and 1.5 for the new. For the new one, the short deadline has one more reason: during the migration, it lets you return the enquiry to the old system still within the 6 seconds. That holds only because asking for a statement can be repeated.
:::

## A case with more than one defensible answer
::: exercicio Qualifying case: the Serra Azul facade
The town council of Serra Azul, a fictional place, replaced the appointment system for its health centres. The facade was switched on 26 months ago, with removal planned for month 12. You are given these facts:
- The dashboard shows 99.6% of requests on the new system.
- The remaining 0.4% comes from two rural centres and from the printing of test referrals.
- The table has 41 routes. Six do more than forward. One of them decides the priority of pregnant patients, under a municipal law, and was put there on a Friday.
- The facade's contract expires in 60 days. Renewing for a year costs 96 thousand. By the month, with no commitment, it costs 11 thousand.
- The team has two people. One goes on leave in 45 days.
- Finance wants to switch it off when the contract expires. Platform proposes declaring it the council's official gateway.
- Last month, a new rule stopped appointments for 50 minutes.

Write the recommendation on one page: what to do with the facade, in what order, what you accept losing and what fact would change your mind.
:::
::: solucao
There are three serious answers.

**Remove it soon, renewing by the month.** Five months cost 55 thousand, against 96. The first action is not technical: the rule for pregnant patients goes to the appointment service, with a test and with the responsible area signing, **before** the leave. Then the other five. The referrals and the rural centres get a visit, because 0.4% may be people with no other way in. The risk is that the month with no commitment becomes month 38. So the recommendation carries a limit: if more than two rules are still stuck in five months, the decision comes back to the table.

**Take it on as permanent.** This can be defended if the council **needs** a gateway for other systems. Then it gets a team, a budget and a service level, and it loses the six rules all the same. A permanent piece that decides the priority of pregnant patients is worse than a temporary one. What is not acceptable is choosing this path because the removal was hard work.

**Switch it off when the contract expires.** This stands only if, within 60 days, the six rules have a new home and the two centres have another way in. With one person about to leave, it is a gamble. Whoever proposes it has to say who looks after the pregnant patient if it fails.

**What would change the choice.** If the facade also limits improper access, removal depends on another protection. If the monthly contract does not really exist, the yearly renewal with an exit clause becomes comparable again.

**Marking criteria (10 points).** Treats the 0.4% as people and not as leftovers (2). Separates route from translation (2). Takes the rule for pregnant patients out first and says who validates it (2). Compares 55 and 96 thousand and notes that the sum turns near the ninth month, because $96/11 = 8.7$ (1). Takes the leave into account in the calendar (1). Says what it accepts losing (1). Writes down the fact that would change the choice (1). Points are lost by anyone who uses the 50-minute stoppage as proof that the facade is bad, without asking how the rule was published.
:::

## A research project that fits in one term
**Question.** How long does a routing rule live, and do those that transform the request live longer than those that only forward?

**Method.** Choose open projects that keep an intermediary's configuration in the repository, in public formats. Rebuild, from the history, when each rule came in and went out. Classify each one as forwarding, translating or deciding, with two people working independently and a measure of agreement. Use survival analysis, which also makes use of rules still alive, as in the study of toggles [@ternava2026].

**Data.** Public. Fifty repositories are feasible for two people.

**Threats to validity.** An open repository does not represent a bank or a town council. Renaming a file looks like a death and a birth: in one of Tërnava's projects, a tidy-up into alphabetical order produced more than a hundred false entries and exits in one day. Classification depends on context the file does not carry. And a rule that lives long may be alive because it is good.

**What would count as a surprise.** Translations with **shorter** lives. That would suggest that teams already treat them as temporary, and that this lesson is worried about the wrong place.

# lembrar
## What is firm and what is a bet

| Statement | Basis |
|---|---|
| Removal requires a single route **and** no translation | Proved in this lesson, for the content of the answer |
| The facade worsens availability until a point you can calculate | Proved, with independent failures |
| Copies do not reduce the common-cause share | Proved; the concept comes from nuclear engineering [@mosleh1998] |
| A change of rules is a frequent trigger when the piece at the front goes down | Six public accounts, written by those who went down |
| Understanding a request costs far more than forwarding it | Measured in service meshes, in a laboratory [@zhu2022] |
| The temporary tends to stay | Measured in toggles in two projects [@ternava2026]; for facades, it is an analogy |
| Whoever asks for the rule does not pay for the removal, and so rules pile up | This lesson's explanation, untested |

## What is still debated
::: debate The emergency rule: fast or in waves?
Cloudflare published security rules worldwide in seconds **by choice**: an attack does not wait for four stages. After 2019, it announced that it would keep the fast lane for emergencies and put the rest into stages [@cloudflare2019]. In December 2025, the global lane brought down part of the network again, used for something that was not an emergency [@cloudflare2025b].

The argument for speed is strong: a delayed rule leaves people exposed. So is the argument for waves: the hurried rule brings everyone down, including those who were not at risk. The sources offer no sum that compares the two harms. A middle position, from this lesson: the fast lane exists, accepts only a restricted type of change and requires the signature of whoever answers for the damage. If it is used every week, it is no longer for emergencies.
:::

::: debate Are two facades better than one?
Diversity reduces common causes, and the two cases of 2025 show different versions failing at different moments. It also doubles what you maintain, and the shared configuration still couples the two. In a migration, diversity usually exists by accident, for a few months. Keeping it on purpose is expensive, and in this search we did not find a study showing from what size it pays off.
:::

::: limite How far this lesson goes
The sums assume independent failures, except for the common cause. The rates are invented. The six cases come from companies that sell infrastructure to the world, and the facade of a medium-sized company has other weaknesses: fewer people, fewer rehearsals, a certificate that expires on a Sunday. We did not find research that follows migration facades from birth to removal. What is said about them here comes from an account, from a similar object or from reasoning, and each passage says which.
:::

## Open problems, and how to investigate them
**Predicting the outage born of a valid change.** The Fastly case shows that validating the configuration does not reach the defect in what reads it. *Question:* can you measure which stretches of the program a new configuration exercises for the first time, and hold back only those? *Method:* compare the code coverage of the new rule with that of the rules already in use. *Data:* an open intermediary and its history of defects. *Threat:* the defect may depend on the combination, and not on the stretch.

**Recognising the vulnerable state before the trigger.** Nathan Bronson and colleagues treat as open the systematic building of systems that withstand still unknown outages that sustain themselves [@bronson2021]. For the facade, there is a smaller version: which cheap measure warns that the fleet is close to a limit nobody listed, such as the Kinesis threads?

**Measuring the price of not removing.** *Question:* do companies that keep the facade after the migration spend more time per change? *Method:* compare the time between request and release before and after the removal, in the same company. *Threat:* those who remove it tend to be those who already work better, and the difference may belong to the team.

## What would make this lesson change its mind
- A broad survey, with companies of several sizes, in which overload beats change as the cause of outages in the piece at the front. The emphasis of the text would have to be reversed.
- A study showing that translations in the facade leave as quickly as routes. The lemma would still hold, and the insistence on the list of rules would lose force.
- Facades that stayed, with an owner and a budget, and cost less than removing them. Some already argue for this. The published sum is missing.

## Three questions for Monday
1. *What was the last rule to come in, who asked for it and when does it leave?* If nobody knows within five minutes, start with the list.
2. *If the facade goes down now, how does the team get in to repair it?* Ask someone to walk the path, with the building's network switched off.
3. *What share of requests is already on the new system, and what is our $s^{*}$?* It is the difference between saying "it is getting better" and knowing whether it already has.

A well-kept facade takes up little room in people's memory. It got through the bank holiday, left the rules with those who understand them and went in the month that was set.
