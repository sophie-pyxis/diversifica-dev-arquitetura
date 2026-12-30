# ideia
## The phrase fits on a sticker, and the definition does not
"Never trust, always verify" is the phrase that goes with the subject at conferences, in sales proposals and on T-shirts. It is short, repeatable and impossible to follow to the letter. To verify is to compare what someone presents with something you already believe: a record, a certificate, the server's clock. Someone who trusts nothing has nothing to compare with. The phrase points in a direction and does not say where to stop.

NIST, the United States standards institute, published in 2020 a definition you can work with. Zero trust is a set of ideas for reducing the **uncertainty** in access decisions, one request at a time, with the least privilege possible, assuming that the network has already been invaded [@rose2020, p. 4]. Three words in that definition do the work the sticker does not. *Uncertainty* admits that mistakes will still exist. *Request* names the unit of the decision. *Least privilege* says what to hand over when the answer is yes.

The British cyber security centre reaches the same place by another road. If you take trust away from the network, says its guidance, you have to **gain** confidence in people, devices and services, and how much you need depends on the value of what is being opened [@ncsc2026]. The guidance uses the lunch menu as its example: you do not ask for the same proof to see the menu and to see personal data. The trust that the sticker tells you to throw away comes back as the thing to be built.

::: definicao Zero trust, in this lesson
A decision rule with four requirements. (1) The place a request comes from is never enough to authorise it. (2) Each resource is decided separately, by who asks, on what device and in what situation. (3) What is granted is the smallest access that gets the task done, with a time limit. (4) The decision can be withdrawn during use, when a signal changes. If one of the four is missing, there is an access control, perhaps a good one, and it has another name.
:::

The definition is this lesson's. It condenses NIST's tenets 2, 3, 4 and 6 [@rose2020, p. 6-7] and has a modest use: reading a proposal and asking which of the four it delivers.

## Zero trust is absence of proof, and distrust is proof against
The name gets in the way when you talk to people. Otto, with nine years at the foundation, hears "zero trust" and understands that someone doubts his character. There is an old distinction that helps with the answer.

In 1994, Stephen Marsh defended at the University of Stirling a thesis that tried to write trust down in numbers, so that programs could use it. His scale runs from minus one to plus one, with zero in the middle. Marsh takes care to separate the two things: zero trust and distrust **are not the same**. You may have zero trust in someone because you have only now met them, or because you are impartial towards them [@marsh1994, p. 75]. Distrust is a negative number and needs a reason.

The thesis is about software agents and does not discuss company networks. The link is this lesson's, and it yields a sentence for the corridor: "the system treats you as someone it does not know yet today, and not as someone it suspects". The access log, the refusal screen and the tone of the email have to match that sentence. When they do not, the person is right to take offence.

## The idea is more than fifty years old, and the name has an owner
In 1975, Jerome Saltzer and Michael Schroeder published eight principles for protecting information in computers. Four of them describe almost everything the first pass showed [@saltzer1975]:

- **Complete mediation.** Every access to every object is checked. The text adds a warning that reads as if written today: if the system keeps the result of a check to go faster, be suspicious of that memory, because the authorisation may have changed.
- **Fail-safe defaults.** The normal situation is to have no access. The design says when to permit, and not when to forbid.
- **Least privilege.** Every program and every person uses the minimum needed for the job.
- **Psychological acceptability.** The protection has to fit the way people think and work. Otherwise they make mistakes or go round it.

The fourth principle tends to be forgotten in presentations, and a good part of this lesson is about the price of forgetting it.

What has changed since 1975 is the place of the check. The authors were writing about one computer with many users. Companies grew, connected computers to each other and started checking at the edge: a strong wall, with everything open on the inside. Criticism of the wall is old too. NIST recounts that the United States Department of Defense already had a plan to protect transactions instead of perimeters, that the Jericho Forum publicised in 2004 the idea of reducing the trust tied to network location, and that the name *zero trust* was coined later by John Kindervag, when he worked at the consultancy Forrester [@rose2020, p. 2].

Luiz Arruda, in a dissertation at the University of Brasília, joins the two ends. He recognises in zero trust the fail-safe default, complete mediation and a third principle from 1975, sharing as little mechanism as possible between users [@arruda2023, p. 58]. That family tree protects against two mistakes. Those who call it a fad ignore fifty years of foundations. Those who call it a revolution hide the fact that the hard part, maintaining the list of who needs what, is as big as it always was.

## Principle, architecture and product are three different purchases
When Solange asks "how much does zero trust cost?", she may be asking three things.

```svg alt="Three floors joined by arrows: the principle, which changes over decades; the architecture, which changes over years; and the product, which changes with the contract" legenda="Read from top to bottom. Each floor serves the one above. Buying the lowest without having written the other two leaves you with a tool and no rule."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="20" y="14" width="360" height="64" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="36" y="41" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Principle</text><text x="36" y="64" font-size="15" text-anchor="start" fill="#e6edf3">place does not authorise</text><text x="368" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">changes over decades</text><path d="M200 78V102" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 105l-6 -10h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M200 78V102"/></circle><text x="212" y="97" font-size="15" text-anchor="start" fill="#a9b7c6">becomes a plan</text><rect x="20" y="106" width="360" height="64" rx="10" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="36" y="133" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Architecture</text><text x="36" y="156" font-size="15" text-anchor="start" fill="#e6edf3">who decides, who enforces</text><text x="368" y="133" font-size="15" text-anchor="end" fill="#a9b7c6">changes over years</text><path d="M200 170V194" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 197l-6 -10h12z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.8s" repeatCount="indefinite" path="M200 170V194"/></circle><text x="212" y="189" font-size="15" text-anchor="start" fill="#a9b7c6">is served by</text><rect x="20" y="198" width="360" height="64" rx="10" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="225" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Product</text><text x="36" y="248" font-size="15" text-anchor="start" fill="#e6edf3">what you sign for</text><text x="368" y="225" font-size="15" text-anchor="end" fill="#a9b7c6">changes with the contract</text><text x="200" y="294" font-size="15" text-anchor="middle" fill="#34d399">buying the lowest does not bring the others</text></svg>
```

The **principle** is free and does nothing on its own. The **architecture** is the plan that says which parts decide, which parts enforce, which signals come in and who maintains each list. NIST defines it as the organisation's security plan, with relationships between components, workflows and policies [@rose2020, p. 4]. The **product** is what the supplier delivers: a portal, an agent installed on the computer, an identity service.

NIST itself describes three ways of building it and warns that a full solution mixes all three [@rose2020, p. 11-13]:

| Approach | What drives the rule | Suits | What it leaves open |
|---|---|---|---|
| Identity governance | Who the person or service is | Cloud systems, visitors on the network | The basic network stays visible to whoever joins it |
| Micro-segmentation | Which piece of the network the resource lives in | Your own servers, old systems | It depends on an identity record to work in full |
| Software-defined perimeter | A controller that opens paths on request | Remote access, several networks | One more central part to keep running |

A network supplier sells the second and calls it zero trust. An identity supplier sells the first and calls it zero trust. Both are telling the truth about a part. The question that organises the buying meeting is: "which of the four requirements in the definition does this product deliver, and who delivers the others?".

## Official sources agree at the centre and differ at the edge
Reading four official documents side by side shows what is core and what is each government's choice.

| Question | NIST, 2020 | United Kingdom, reviewed in 2026 | US government, 2022 | CMN, Brazil, 2025 |
|---|---|---|---|---|
| What kind of text is it? | Guidance, with no obligation | Guidance | An order to federal agencies, with dates | A rule for financial institutions |
| Does the internal network authorise? | No | No, including your own | No; people log in to the application, and not to the network | It asks for access limited to authorised people and devices |
| Does the device count? | Yes, according to its state | Yes, its health is a signal | At least one signal from the device | Authorised devices only |
| Second factor | For some or all resources | Strong authentication according to value | For all public servants, and phishing-resistant | To enter the network from outside |
| Does it use the name zero trust? | Yes | Yes | Yes | No, in the part we read |

The sources for the table are [@rose2020, p. 6-8], [@ncsc2026], [@omb2022, p. 3, 5] and [@cmn5274].

The last column deserves attention. Resolution CMN 5.274, of December 2025, from Brazil's National Monetary Council, requires mechanisms that limit the corporate network to **accredited users and authorised devices**, a periodic review of permissions and multiple factors for those who come in **from external environments** [@cmn5274]. It asks for several parts of the model without using the name. And the last requirement still separates the outside from the inside. A bank that complies only with the wording can keep a soft interior. A bank that follows NIST goes beyond what that sentence asks. The details of the rule are in [aula:cmn5274] and [aula:acessorede].

## What stays with the neighbouring lessons
This lesson looks after the **access decision** and what holds it up. Where to put the rule at the entrance to a system is the subject of [aula:gateway]. Making services identify themselves to each other, with a certificate that changes by itself, is the subject of [aula:mesh]. Writing the policy sentence and testing it is in [aula:politicaacesso]. Reducing a broad permission with proof of use belongs to [aula:menorpriv]. The cipher that protects the path and the keys behind it are in [aula:cripto].

# imagine
## The building gets the door right and hides who writes the list
**Where it is right.** Twenty studios, twenty doors, one question at each. NIST uses a similar example, the airport: after screening, everyone walking about the terminal is treated as trusted, because the last check is behind them. It calls that space the **implicit trust zone** and asks for it to be as small as possible [@rose2020, p. 5]. The corridor of the old building was one of those zones, the size of the building. In the new model, it shrinks to the studio.

**Where it misleads.** A physical door decides once. Once you are in, you are in. In the digital version the door goes on watching, and it can close with the person inside, in the middle of a sentence. That protects, and it also brings down a presentation at ten in the morning.

**What it hides.** Someone wrote the list of badges. Someone takes off the list whoever left the choir in August. Someone answers the phone when the reader on the door breaks on a Saturday. The story shows twenty doors and none of these people, and they are where the cost lives. It also leaves out that the twenty readers consult the same central unit: if that goes down, the potter is locked outside with the kiln on.

**And a detail about living together.** In a building whose doors record everything, you can find out how long each artist spends in the toilet. The record was created to catch a thief and serves, with no technical change at all, to watch people who work. The section "Break it on purpose" comes back to this.

# preveja
## Betting on Lia at the office means using a rule that used to work
Many people answer that Lia gets through at the office, as naturally as Solange asked what the network was for. The bet has a historical reason. When there were only company computers, in company buildings, being on the network was a good sign of belonging to the team. The place worked as a summary of several proofs.

Rory Ward and Betsy Beyer, of Google, describe when the summary stopped working: teams that work on the move, varied devices and systems outside the building. The perimeter no longer matched the address, and the inside was no longer a protected place [@ward2014, p. 6]. The prediction error, then, is using a shortcut after the world that supported it has changed. There is nothing foolish about it. It is a habit past its date.

## Four predictions that research corrects
**"With a second factor, the account is safe."** It is far safer. A Microsoft team estimated, on commercial accounts with suspicious activity between April and September 2022, that the second factor reduced the risk of compromise by 99.22%. Among accounts whose password had already leaked, it stopped 98.56% of attacks [@meyer2023, p. 1, 3-4]. The gap between the two numbers is the useful part. In the second group, 1.44% of the attempts got through. In a thousand accounts with a leaked password and under attack, that is about 14. The first pass said that a stolen password stops at the second factor. That is true almost always, and we corrected it there to say so.

**"More proofs, more security, and everything else stays the same."** Everything else changes. At Google, Periwinkle Doerfler and colleagues looked at both sides. Challenges tied to the device stopped more than 94% of attempts that came from phishing and all the automated ones. And in a sample of 1.2 million legitimate people, 52% **failed** to sign in on that attempt. Almost all of them, 97%, got in a short time later [@doerfler2019]. The study measures sign-ins that the system already found suspicious, on personal accounts. Do not carry the 52% over to your organisation. Carry over the question: how many of the right people trip at our door, and what do they do next?

**"A divided network is a protected network."** Nardine Basta and colleagues compared two real networks before and after they were divided into pieces. The permitted direct links fell by about 95% in both. At the university, though, the number of machines still reachable **hop by hop** fell by only 5.6% [@basta2022, p. 6]. The section "Watch it unfold" reproduces that result in a small example and shows where it comes from.

**"This is for large companies."** NIST lists that belief among the obstacles it met, next to the fear of spoiling the experience of users [@borchert2025, p. 5]. The guide answers that these are principles, useful at any size. A survey of 64 professionals in Asia and the Pacific found what weighs most on smaller firms: the complexity of managing identities and of making that grow [@deng2026]. The two sources agree more than it seems. The principles fit the Tear foundation. The full package, with an agent on every machine and a staffed monitoring centre, may not.

## The name of the thing pushes the prediction
There is a quieter bias. "Zero" sounds like a state you arrive at. People who hear it predict a project with an end: buy, install, declare it finished. The official sources say the opposite in plain words. Migration is a journey, and most organisations will live with both models, the wall and the decision per request, **for an indefinite period** [@rose2020, p. 36].

When you read a plan, look for the end date. If there is one, ask what happens the month after to the list of roles, the inventory of devices and the exceptions. An architecture with no answer for the month after is a new wall with a modern name.

# rodar
The morning at the Tear foundation showed three requests. This section puts numbers on four questions that Ravi's team will face later: how often to look, how much the time limit costs in attention, when the alarm gets in the way more than it helps, and why dividing the network may change nothing. The programs below run in plain Python. The input numbers are invented for the lesson; the sums are not.

## The window between the problem and the closed door
A device goes bad in the middle of a session. The system looks from time to time. How long, on average, does the exposure last?

::: teorema Half the interval
If checks happen every $c$ minutes and the problem can appear at any instant with the same chance, the mean exposure until the next check is $c/2$ and the worst approaches $c$.
:::

::: demonstracao
Call $x$ the time between the last check and the problem. By assumption, $x$ is spread evenly between $0$ and $c$. The next check happens when $c$ is complete, and the exposure is $c - x$. The mean of $x$ is $c/2$, so the mean of $c - x$ is $c - c/2 = c/2$. When $x$ approaches $0$, the exposure approaches $c$ and never exceeds it, because there is a check at the end of every interval. $\blacksquare$
:::

The assumption "with the same chance" is a strong one. An attack that waits for the check to pass before acting makes $x$ stay close to zero, and the exposure close to $c$. If you plan against accidents, use the mean. If you plan against someone who is watching, use the worst case.

The program does the version in whole minutes, with the problem appearing at each possible minute, and adds the load: 12 people, 8 hours.

```python rodar
def window(interval):
    waits = [(-m) % interval for m in range(1, interval + 1)]
    return sum(waits) / interval, max(waits)


people, hours = 12, 8
for interval in (20, 10, 5, 1):
    mean, worst = window(interval)
    per_day = people * hours * 60 // interval
    print(f"every {interval:2} min: mean {mean:4.1f}, worst {worst:2}, {per_day:4} checks a day")
```

In whole minutes the mean is $(c-1)/2$, slightly below $c/2$, because a problem that appears at the exact minute of the check is seen at once. Look at the right-hand column. Halving the exposure costs twice as many checks, always. There is no point where the sum becomes cheap; there is a point where the team decides to stop.

There is another way out: not to ask, and to be told. In August 2025, the OpenID Foundation published the final version of a standard for this. It defines eight notices that one system sends another, among them *session revoked*, *credential change*, *device compliance change* and *risk level change* [@caep2025]. The notice swaps the mean window of $c/2$ for the delivery time. And it brings a new dependency: if the notice is lost, nobody knows that it existed. That is why this lesson recommends that the two go together: notices for speed, spaced-out checks to catch what got lost. It is the same reasoning as a bank that receives events and still compares totals at the end of the day, in [aula:reconciliar].

## The session limit is paid for in attention, and attention runs out too
The payroll team made 96 requests a day with the 60-minute limit. Suppose 20 seconds to drop what you were doing, confirm and come back.

| Time limit | Requests a day | Minutes a day, across the team | Hours in 22 days |
|---|---|---|---|
| 60 minutes for everyone | 96 | 32 | 11.7 |
| 240 at the office and 60 elsewhere | 42 | 14 | 5.1 |
| 240 minutes for everyone | 24 | 8 | 2.9 |

Eleven and a half hours a month, across twelve people, looks small. In 2009 Cormac Herley proposed an uncomfortable way of judging that "small". If an attack hits 1% of people a year and each victim loses 10 hours recovering, a measure that prevented **every** case would only pay off, in time, if it cost each person less than one second a day [@herley2009, p. 2]. The sum works: 10 hours are 36,000 seconds, 1% of that is 360, and 360 divided by 365 gives 0.99.

The argument has a limit that Herley recognises and that changes everything here: it is about losses that fall on the person themselves and are measured in their own hours. The payroll holds data about **everyone** at the foundation. If it leaks, the person who pays is not the person who clicked. Lia's time protects Otto. That justifies asking more of Lia, and it also obliges the foundation to treat her time as an expense, with a name and a line in the budget, and not as a moral duty.

NIST gives ranges to compare with. At the middle level of assurance, the recommendation is to ask for full reauthentication within 24 hours and to end an idle session within 1 hour. At the highest level, 12 hours are the limit, with 15 minutes of inactivity [@temoshok2025, p. 7, 9, 11]. The foundation's fixed 60 minutes are shorter than both, and they count even for someone who is typing. That does not prove them wrong. It proves that someone has to explain why.

The best way out is usually to change the type of limit. A limit on **inactivity** catches the abandoned desk. A limit by **signal** catches the device that got worse. A limit by **clock** catches both badly and irritates people who are working. The clock serves as a net under the others.

## When almost every alarm stops the right person
The supplier offers a "risk score" that ends suspicious sessions. In the demonstration, it catches 90% of the bad cases and is wrong about only 2% of the good ones. It looks excellent. One piece of information is missing: how many bad cases there are.

The payroll receives 96 requests a day, 2,112 in a 22-day month. Suppose 2 bad requests in the month, which would already be a terrible month.

```python rodar
requests = 96 * 22
bad = 2
catches = 0.90
for mistake in (0.05, 0.02, 0.005, 0.0005):
    hits = bad * catches
    blocked = (requests - bad) * mistake
    share = hits / (hits + blocked)
    print(
        f"wrong on {mistake:.2%} of the good: blocks "
        f"{blocked:5.1f} right people; "
        f"{share:.0%} of alarms true"
    )
```

With a 2% error, the score stops the right person 42 times and only 4% of its alarms are true. The root is arithmetic: 2% of many good people is more than 90% of almost nobody. Statisticians call this the **base-rate fallacy**, and it does not depend on the quality of the supplier. Only when it is wrong 5 times in every 10 thousand does the alarm start being right most of the time.

::: teorema How much error fits
Let $b$ be the share of bad requests, $d$ the share of them that the alarm catches and $f$ the share of the good ones that it stops. More than half of the alarms are true if and only if $f < \dfrac{b\,d}{1-b}$.
:::

::: demonstracao
Of all requests, a share $b\,d$ is bad and stopped, and a share $(1-b)f$ is good and stopped. The true fraction of the alarms is $\dfrac{b\,d}{b\,d + (1-b)f}$. It exceeds $1/2$ exactly when $b\,d > (1-b)f$. Since $1-b$ is positive, dividing by it keeps the sign and gives $f < b\,d/(1-b)$. $\blacksquare$
:::

In the example, $b = 2/2112$, about 0.00095, and $d = 0.9$. The limit is close to 0.00085, or less than 1 mistake in a thousand. Ask the supplier for that number. Most demonstrations show $d$ and keep quiet about $f$.

The design consequence: a weak signal should not close the door. It can **ask for one more proof**, shorten the time limit or alert a person. Closing is for signals that are almost never wrong, such as "this device has been reported stolen". NIST itself puts the balance between security, availability, usability and cost inside tenet 6, the one on continual re-evaluation [@rose2020, p. 7].

And proofs add up their mistakes. If three independent checks each stop 2% of the right people, the share that passes all three is $0.98^3$, or 94.1%. That is 5.9% of the right people outside, with each supplier swearing that it is wrong only 2% of the time.

## Cutting links is not the same as cutting reach
NIST's second approach divides the network into pieces. The figure and the program compare three networks with 40 machines in four groups and one shared server, which could be the one for identity, for backups or for updates.

```svg alt="Three networks with 40 machines and a shared server: in the flat one and in the one with groups and a server that talks to all, everything is reached; in the third, only the group of the invaded machine and the server" legenda="Compare the second with the first. Links fell from 1,640 to 440, and the reach of an intruder did not change. What changed the reach was the direction in which the shared server talks."
<svg viewBox="0 0 400 402" font-family="system-ui"><rect width="400" height="402" fill="#0f1419"/><rect x="10" y="10" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Flat network</text><text x="24" y="110" font-size="15" text-anchor="start" fill="#a9b7c6">1,640 links</text><text x="376" y="110" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">reaches 40</text><rect x="28" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="52" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="70" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><circle cx="200" cy="67" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="10" y="134" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Groups, shared talks to all</text><text x="24" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">440 links</text><text x="376" y="234" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">reaches 40</text><rect x="28" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="119" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="132" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="145" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="158" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="232" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="245" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="258" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="271" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="284" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="176" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="310" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="323" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="336" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="349" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="362" y="194" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><circle cx="200" cy="191" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="10" y="258" width="380" height="114" rx="10" fill="#17202c" stroke="#3b4a5c" stroke-width="2"/><text x="24" y="282" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Groups, shared only answers</text><text x="24" y="358" font-size="15" text-anchor="start" fill="#a9b7c6">400 links</text><text x="376" y="358" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">reaches 10</text><rect x="28" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="300" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="28" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="41" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="54" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="67" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="80" y="318" width="10" height="13" rx="3" fill="#fb8b8b" fill-opacity="1"/><rect x="106" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="119" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="132" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="145" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="158" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="106" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="119" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="132" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="145" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="158" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="232" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="245" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="258" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="271" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="284" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="232" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="245" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="258" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="271" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="284" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="310" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="323" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="336" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="349" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="362" y="300" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="310" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="323" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="336" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="349" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><rect x="362" y="318" width="10" height="13" rx="3" fill="#4b5a6b" fill-opacity="0.55"/><circle cx="200" cy="315" r="12" fill="#fb8b8b" stroke="#facc15" stroke-width="3"/><rect x="24" y="377" width="10" height="13" rx="3" fill="#fb8b8b"/><text x="42" y="388" font-size="15" text-anchor="start" fill="#fb8b8b">reached</text><rect x="138" y="377" width="10" height="13" rx="3" fill="#4b5a6b"/><text x="156" y="388" font-size="15" text-anchor="start" fill="#a9b7c6">safe</text><circle cx="238" cy="383" r="7" fill="none" stroke="#facc15" stroke-width="3"/><text x="252" y="388" font-size="15" text-anchor="start" fill="#facc15">shared server</text></svg>
```

```python rodar
def reach(arrows, start):
    seen, queue = {start}, [start]
    while queue:
        for neighbour in arrows[queue.pop()]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append(neighbour)
    return len(seen) - 1


def networks():
    machines = [(g, i) for g in range(4) for i in range(10)]
    everything = machines + ["shared"]
    flat = {m: set(everything) - {m} for m in everything}
    group = {m: {x for x in machines if x[0] == m[0]} - {m} for m in machines}
    two_way = {m: v | {"shared"} for m, v in group.items()}
    one_way = dict(two_way, shared=set())
    two_way["shared"] = set(machines)
    return {
        "flat": flat,
        "groups, shared talks to all": two_way,
        "groups, shared only answers": one_way,
    }


for name, arrows in networks().items():
    links = sum(len(v) for v in arrows.values())
    total = reach(arrows, (0, 0))
    print(f"{name}: {links} links, one invaded machine reaches {total}")
```

In the second network, 73% of the links have gone, and someone who invades one machine still gets to the other 40 positions. The path runs through the shared server: the invaded machine talks to it, and it talks to all of them. In the third, the server only **answers**. The intruder reaches the nine neighbours and the server, and stops.

This explains the result that appeared in "Predict". Basta and colleagues recorded that the best-connected machines after the division were precisely those of common management services, such as the directory, backups and names. The university had more of them, and chained reach fell by 5.6%. At the care organisation, it fell by 27.3% [@basta2022, p. 6].

::: teorema Reach does not see how many links you cut
In a network with $n$ machines, it is possible to have maximum reach with $n$ one-way links, while the flat network has $n(n-1)$.
:::

::: demonstracao
Put the machines in a circle and let each one talk only to the next. That makes $n$ links. From any machine, following the arrows, you get to all the others in at most $n-1$ steps. The reach is $n-1$, the same as in the flat network, where each of the $n$ machines talks to the remaining $n-1$. $\blacksquare$
:::

The theorem is a warning about an indicator. "We reduced network rules by 95%" may be true and say nothing about how far an intruder gets. The number that matters is the reach from each machine, and it can be worked out from the rule register itself, in an afternoon.

::: limite What this model does not represent
To reach is not to invade. An arrow says that the conversation is possible, and the intruder still needs a flaw or a credential on the other side. A longer path also costs time and leaves a trail, and Basta and colleagues measure that: at the university, the shortest attack paths fell from about 1.6 million to 3,455 [@basta2022, p. 7]. The study works with a graph of the two networks, and not with real attacks. One of the four authors works at ditno, a company named in the paper itself among those that sell segmentation [@basta2022, p. 1].
:::

## The licence is one line of the bill, and almost never the largest
The United States audit office describes the cost without giving amounts: extra computing, new tools, new practices and training, which can be expensive and slow, plus the work of integrating parts that were not made to talk to each other [@gao2022, p. 2]. We looked for a published total cost checked by an outsider, and did not find one. What is left is to draw up your own. The table uses numbers invented for Tear, in the first year.

| Line | Sum | Pounds a year |
|---|---|---|
| Licence for the identity service and the enforcement point | 40 people × 30 a month × 12 | 14,400 |
| Devices for people without an up-to-date one | 6 × 3,200 | 19,200 |
| Inventory and list of roles | 120 hours × 90 | 10,800 |
| Maintaining the list, exceptions and help desk | 8 hours a month × 12 × 90 | 8,640 |
| Waiting time of payroll users, with the 240-minute limit | 2.9 hours a month × 12 × 60 | 2,088 |
| **Total** | | **55,128** |

The licence is 26% of the bill. The devices cost more than it does, and they are the first line to vanish from the proposal, behind the words "requires a compatible device". If you read those words, you already know who will pay if nobody asks.

What reduction in risk pays for 55 thousand pounds a year?

::: teorema The break-even reduction
Let $C$ be the yearly cost of the measure, $P$ the loss from one incident and $p$ its yearly chance without the measure. If the measure takes that chance to $p - \Delta$, it pays for itself on average when $\Delta \ge C/P$. If $C/P > p$, not even removing the risk completely pays the bill.
:::

::: demonstracao
The mean yearly loss falls from $pP$ to $(p-\Delta)P$, a saving of $\Delta P$. It covers the cost when $\Delta P \ge C$, that is, $\Delta \ge C/P$. The chance cannot become negative, so $\Delta \le p$. If $C/P > p$, no permitted $\Delta$ reaches the value needed. $\blacksquare$
:::

Suppose a payroll leak costs the foundation 600 thousand pounds, between support, fines, legal action and stopped work. Then $C/P$ is about 0.092. The yearly chance would have to fall by 9.2 percentage points. If it is 15% today, the measure would have to cut 61% of the risk. If it is 5%, no cut pays.

That sum has three honest uses. It shows that the size of the loss and the starting chance decide more than the price of the licence. It shows that it is worth separating the lines: the second factor, alone, costs a fraction of the total and is the part with the best evidence. And it shows what it does **not** answer, because Otto's loss when his salary is exposed does not enter the foundation's accounts. The average loss also hides the bad year, the subject of [aula:perdaesperada].

# linhas
## The path of a request, from Lia's kitchen to the payroll
Tear's rule fits in three lines. Behind it there is a conversation between parts, and knowing who talks to whom shows where the thing breaks. NIST splits the decision point in two [@rose2020, p. 9]:

1. Lia opens the payroll. The request stops at the **enforcement point**, the only part that sits in the path of the data.
2. It takes the question to the **policy engine**. The engine gathers what it knows: who Lia is, what role she has, how the device is, what the payroll requires.
3. The engine answers yes or no and **records** the answer with the reason.
4. The **policy administrator** carries out the decision. It creates the credential for that session and tells the enforcement point to open.
5. During use, the same pair can order it to close.

Separating who decides from who carries out looks like bureaucracy until the day you investigate an improper access. If the engine said no and the door opened, the fault is in the execution. If it said yes, it is in the rule or in the record. Those are different teams, repairs and responsibilities.

There is a design rule hidden in the list. The parts that decide talk over a channel of their own, separate from the path of the data [@rose2020, p. 9]. Someone who can reach the payroll should not be able to reach the engine. An API gateway is a natural candidate for an enforcement point, with the limit that [aula:gateway] explains: it knows who the person is, and it does not know whether that payslip is theirs. That last question stays inside the system.

## Line 1: three proofs, and what each one lets through
The first line of the rule asks for second factor, role and device. Each proof answers one question and keeps quiet about the others.

| Proof | What it shows | What it does not show | How it usually fails |
|---|---|---|---|
| Second factor | Someone with Lia's phone is present | That it is Lia, and that she wants this | Approval out of habit; a code typed into a fake page |
| Role | The foundation said Lia looks after payroll | That she still does | She changed jobs and nobody said |
| Up-to-date device | The system has the known fixes | That it is clean | The agent that reports the state stopped, or lies |

The failure in the first row has a name in the standards. NIST describes **authentication fatigue**: someone fires off many approval requests until the person accepts one to get rid of the nuisance. For that reason, the 2025 version stopped accepting the lone approve button and now requires a code to pass from one screen to the other [@temoshok2025, p. 20].

The United States government went further with its own staff. The 2022 memorandum orders agencies to drop methods that do not resist phishing, and names SMS, calls, one-time codes and approval notifications [@omb2022, p. 7]. What resists is a proof that works only on the true site, such as a physical key or a credential kept on the device and tied to the address. The same memorandum orders an end to routine password changes and to the demand for special characters, because they lead to worse passwords in real use [@omb2022, p. 8]. If your organisation announces zero trust and still makes people change passwords every 60 days, it has added a new ritual to an old one.

The third row is at its most honest when the program admits doubt. A device can be *up to date*, *behind* or *unheard from*. The third state is the one teams forget to design. Google handled it this way: a device that stops sending news has its trust re-evaluated, in the same way as a device that changes [@osborn2016, p. 28].

## Line 2: the role is the cheapest part to write and the dearest to maintain
"Lia looks after the payroll" fits in one line. Keeping it true for five years requires someone to tell the system when Lia goes on holiday, changes team or leaves. At Google, the database of people is connected to the human resources processes and changes when someone joins, leaves or changes role [@ward2014, p. 7]. That connection is worth more than the policy engine. An excellent engine with an old record decides wrongly at speed and with a complete log.

NIST adds a caveat that runs against practice. A set of permissions given to several people can be seen as a role, but the permission should be assigned **to each person**, and not only because they seem to fit a role [@rose2020, p. 18]. At Tear, that means asking whether all 12 payroll people need everything: does someone who checks benefits need to see salaries? Does someone who closes the month need the address? The method for reducing, with a usage log in hand, is in [aula:menorpriv]. The comparison between roles and attributes at scale is in [aula:rbac].

## Line 3: the time limit is the only control that works when all the others are wrong
A permission that expires has a rare virtue. It does not depend on anyone noticing the mistake. A role given by mistake on Monday, with an end date, disappears on its own. A role given by mistake with no end date lasts until the next review, which may never come.

There is a distinction that the three lines of the first pass merge to fit on the sheet. The **session limit** is how long today's decision is valid. The **permission limit** is how long Lia stays on the list. The first is measured in minutes or hours, and the second in months. Shortening the session to make up for a list nobody reviews tires the 12 people every day and leaves untouched the problem of the thirteenth, who left in March.

Saltzer and Schroeder's principle about memory comes back here. Every session is a stored decision. They accepted storing it, on condition that what was stored is updated when the authorisation changes [@saltzer1975]. Ask the supplier: "if I take Lia off the list now, how long until her open session closes?". The honest answer is a number. At Google, a change of state reached the doors in less than one second in most cases, and in several minutes when it depended on a system that had to be consulted from time to time [@osborn2016, p. 31, 33].

## Lines 4 to 6: why the same Lia gets two answers
The Lia in line 4 and the one in line 6 are the same person. The system does not decide about people. It decides about the **combination** of person, device, resource and moment. NIST calls that combination an authorised subject: user, application or service, and device, together [@rose2020, p. 4].

There are two ways of turning the combination into an answer [@rose2020, p. 19]:

- **By criteria.** Every proof has to pass. That is what Tear does. A refusal has a reason you can say in one sentence.
- **By score.** Each signal adds or subtracts, with a weight, and the door opens above a threshold. A device that is behind can be made up for by a known network.

The second looks cleverer and has two costs. Lia receives "insufficient score" and does not know what to fix. And the weight becomes a policy hidden in a number that nobody approved: if the office network is worth 40 points and the threshold is 60, someone decided that the place is worth two thirds of the trust. NIST points out that the weights may be a supplier's proprietary algorithm [@rose2020, p. 19]. In that case, the foundation outsourced the rule without noticing.

For the payroll, prefer criteria. Leave the score for **asking for one more proof**, where a mistake costs twenty seconds instead of a day's work.

## Joining with "and" closes, joining with "or" opens
The order of the lines of the rule decided who got in, in the section about the shortcut. Behind it there is a fact of logic that helps you review any policy in a minute.

::: teorema One more condition
Let $A$ be the set of requests that a rule accepts and $L$ the set of those that come from the office network. (1) Also requiring the network accepts $A \cap L$, which is never larger than $A$. (2) Also accepting whoever is on the network accepts $A \cup L$, which is never smaller than $A$ and contains **every** request from the network.
:::

::: demonstracao
(1) A request in $A \cap L$ is in $A$, by definition. So $A \cap L \subseteq A$. (2) A request in $A$ is in $A \cup L$, so $A \subseteq A \cup L$. A request in $L$ is also in $A \cup L$, so $L \subseteq A \cup L$, without any other proof having been examined. $\blacksquare$
:::

"If they are at the office, open" is an **or** disguised as a first line. All the proofs after it have no effect for whoever is at the office. "If they are at the office, open for longer, after the proofs" touches only the time limit, and the set of people who get in does not change.

Take away a reviewing habit. In a policy with exceptions, underline every "or", every "except" and every "allow if". For each one, write the name of a real person who gets through **only** by that route. If the person is a visitor with a network cable, the rule is wrong.

The other side of the theorem also sends its bill. Each extra "and" never lets in more of the wrong people and never lets in more of the right ones. Security and exclusion grow together when all you do is add proofs.

## The place as a signal: three legitimate uses
"The network does not authorise" does not mean "ignore the network". NIST includes the place among the attributes a policy may look at [@rose2020, p. 6-7]. Three uses hold up:

- **Adjusting the time limit**, as Tear did with the 240 minutes, after the proofs.
- **Raising a doubt.** The same user in two cities twenty minutes apart deserves one more proof. The example even appears in the standard for notices between systems [@caep2025].
- **Reducing noise.** A filter on the network cuts automated attempts before they get to the door and spares the engine.

The fourth use, replacing a proof, is the one the model forbids. And all three have an effect that has to be said: people who work from home, on the road or in a hotel get more questions. If the remote team is also the one with more small children at home, or the one that lives far away because rent near the office does not fit the salary, the technical rule distributes nuisance by income and by caring duties. Measure the number of requests per group before someone has to complain.

## Services ask for access too, and nobody approves on their behalf
Many of the requests have nobody at the other end. The program that produces payslips reads the payroll at two in the morning. It has no phone on which to confirm a second factor.

NIST extended the model to that case in 2023. The central idea is to swap the network address for the **identity of the service**, proved by a credential of its own, and to apply the rules with gateways, helpers next to each service and an infrastructure that issues those identities [@chandramouli2023]. The decision to adopt a mesh for this has a sum of its own, and it is in [aula:mesh].

For Tear, the modest version is enough: the payslip program has an identity of its own, reads only the fields on the payslip, only at the time it runs, and the credential expires. The frequent mistake is to protect the people's door with three proofs and leave beside it a service account with an everlasting password and access to everything. NIST lists that risk among the threats specific to the model: a program may face a lower bar for authentication than a person when it carries out administrative tasks [@rose2020, p. 31].

## Where to start, and why this lesson disagrees a little with NIST
Tear started with the payroll, a high-risk resource. NIST suggests the opposite: an organisation **may wish** to start with a low-risk process, because a disruption does not hit the whole house, and move critical ones later, once it has gained experience. The same text also says that a system used by an identified group, such as purchasing, may be a better first step than one everybody uses, such as email [@rose2020, p. 39].

The payroll meets the second suggestion, with 12 people, and goes against the first. The choice can be defended on three conditions, and without them NIST's advice is better:

1. There is a rehearsed emergency route, for pay day.
2. The new rule runs first in **observation mode**, noting what it would refuse without refusing.
3. The person who owns the process, and not only security, accepts the date.

Observation mode deserves attention, because it is what allowed Google to change without stopping. The team created a simulator that ran on each person's computer, with the old network still in force, and recorded what the new network would have blocked. Only devices whose traffic would already pass were moved [@peck2017, p. 51]. A foundation the size of Tear does this with a log and a spreadsheet over two weeks.

## Five steps, and the proof that unlocks the next one
NIST describes migration as a cycle: survey what exists, assess the risk, write the policy, deploy, observe and go back to the beginning [@rose2020, p. 37-40]. For a small team, the order below puts a proof at each passage. The proposal is this lesson's.

| Step | What is done | Proof for moving up |
|---|---|---|
| 1. Know | A list of resources, people, programs and devices for **one** process | The list taken from the log matches the one the process owner wrote |
| 2. Observe | The rule runs and only takes notes | Two weeks with less than one wrong refusal a day |
| 3. Prove identity | Phishing-resistant second factor, individual accounts | No shared account; two ways of recovering access |
| 4. Close | The rule comes into force, with exceptions that have an owner and an end date | Time to get back to work after a no: minutes |
| 5. Cut the old shortcut | The network stops opening the resource; the old path is switched off | An attempt from the office, without proofs, is refused |

Step 5 is the one most worth asking about in a presentation of results. While the old path exists, the foundation has two doors and has locked one.

The exceptions in step 4 have a tested design. At Google, each one was born with an **owner** and an **expiry date**, enforced by a program and not by memory. The pressure fell on those who maintained the service that did not adapt, and not on those who used it. The paper also gives the price: over time, it became harder to answer the question "why was I refused?" [@osborn2016, p. 32].

## Measuring maturity is not measuring protection
Anyone looking for a route finds maturity models. The United States government's organises the effort into five areas, identity, devices, networks, applications and data, with three themes that cut across all of them: visibility, automation and governance [@omb2022, p. 4]. We tried to open the full model, from the agency CISA, and the site refused automated reading; what is here comes from the memorandum that adopts it.

The model is good for conversation: it shows that an organisation can have excellent identity and no idea which devices it owns. Arruda used CISA's in a Brazilian federal body, with a method in which the people who decide build the weights themselves, and the reported gain was a better understanding of the problem and of the order of the controls [@arruda2023, p. 57-58]. It is a good gain. Notice that nobody measured incidents.

The risk appears when the level becomes a target. "Reaching level 3 by December" leads to buying what scores points. The level describes what the organisation **installed**, and not what an intruder can do. Next to every maturity mark, put a measure of outcome: the reach from any one machine, the time to close a session, the share of accounts with a resistant second factor. What happens to a number that becomes a target is in [aula:goodhart].

# quebre
## What has been measured, and what nobody has measured
A sales proposal usually carries a large number for risk reduction. We looked for where a number like that could come from. The figure sums up what we found.

```svg alt="Four bars of evidence, from the most direct to the least: second factor, segmentation, continuous checking and the whole" legenda="The longer the bar, the more direct the measurement we found. The length is this lesson's judgement, and not a number from a study. The whole, which is what is sold, has the shortest bar."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="16" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Second factor</text><text x="384" y="30" font-size="15" text-anchor="end" fill="#a9b7c6">real accounts, two companies</text><rect x="16" y="40" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="40" width="330" height="16" rx="5" fill="#34d399"/><text x="16" y="98" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Segmentation</text><text x="384" y="98" font-size="15" text-anchor="end" fill="#a9b7c6">two networks, as a model</text><rect x="16" y="108" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="108" width="250" height="16" rx="5" fill="#facc15"/><text x="16" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Continuous checking</text><text x="384" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">rarely published</text><rect x="16" y="176" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="176" width="130" height="16" rx="5" fill="#facc15"/><text x="16" y="234" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">The whole</text><text x="384" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">no comparison group</text><rect x="16" y="244" width="368" height="16" rx="5" fill="#17202c" stroke="#3b4a5c"/><rect x="16" y="244" width="60" height="16" rx="5" fill="#fb8b8b"/><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">longer bar: more direct evidence (our judgement)</text></svg>
```

| Part | What was measured | Where | What is missing |
|---|---|---|---|
| Second factor | A 99.22% fall in the risk of account compromise | Microsoft commercial accounts, 2022 [@meyer2023, p. 4] | Random assignment: people who turn on the second factor may be more careful about everything |
| Challenge tied to the device | More than 94% of phishing and 100% of robots stopped | Google accounts [@doerfler2019] | Work accounts, with a targeted and patient attack |
| Segmentation | 95% fewer direct links; chained reach 5.6% to 27.3% smaller | Two networks, as a graph model [@basta2022, p. 6] | Real attacks, before and after |
| Decision per session and continual re-evaluation | Description by those who deployed it | Google and the NIST lab [@osborn2016; @borchert2025] | The effect separated from the rest, a published cost |
| The whole architecture | Opinions of professionals and correlation with incidents | Questionnaires and incident databases [@aiello2024; @menard2025] | Comparison with similar organisations that did not adopt it |

Both studies of the second factor were done by those who sell or operate the service measured. That does not invalidate them: only those companies have the data. It calls for a double reading. The Microsoft paper is clear about its method, a sample reviewed by hand and an estimate for the whole, and it ends by recommending what the company offers [@meyer2023, p. 2-4]. The caveat about random assignment is this lesson's.

The NIST lab is another instructive case. In 2025 it published 19 builds made with products from 24 suppliers [@borchert2025, p. 1]. That is proof that the parts **fit together**. It is not proof that an organisation built that way suffers less. The guide does not promise that, and proposals that cite it sometimes do.

A review of 91 papers published between 2016 and 2025 arrives at the same gap: the questions about real-world benefit against complexity, resource use and user experience remain largely unanswered [@gambo2025]. The United States audit office put the question in terms of public policy: which goals and measures would help to justify the investment? [@gao2022, p. 2].

In this search we did not find any study that compared, with a control group, organisations with and without the full architecture. The search was in English and Portuguese, in open databases, in December 2026. That does not prove that none exists.

## The thesis that set out to prove the whole
Samuel Aiello defended in December 2024, at Dakota State University, a thesis with the right question in its title: what is the impact of zero trust on the prevention of attacks? It is worth reading slowly, because it shows why the answer is hard.

He heard from 138 security professionals, 78.3% of them in North America [@aiello2024, p. 60, 98]. Halfway through, the text states that environments with zero trust came out ahead in every case [@aiello2024, p. 65]. One of the tests the thesis presents says something else. Organisations with and without one of the tools associated with the model, the one that watches cloud configuration, reported improper access in similar proportions: 29 against 32 answers, with no statistical difference ($p = 0.332$) [@aiello2024, p. 118].

At the end, the limits are listed frankly. The sample is one of convenience. The data are what each person said, unchecked. Those who answered already knew the subject. And there was no **comparison group** of organisations without zero trust, which makes it hard to claim an advantage [@aiello2024, p. 176-177].

A hurried reader cites page 65. A careful reader cites page 177. When a proposal hands you a study, go first to the section on limits and look for two things: who was compared with whom, and who counted the incidents.

## Ten years of breaches and an awkward result
Philip Menard, Elizabeth Reyes and Ray Bateman took another road. They used a decade of incidents collected by Verizon to infer, from what went wrong, which practices were missing. The abstract says that some aspects of zero trust appear linked to **fewer** incidents and others to **more** [@menard2025].

We read only the abstract, and it does not say which are which. Even so, the reversed sign teaches something. Three explanations fit, and none of them requires the practice to do harm:

- **Those who were attacked reinforced.** The tool came after the incident and appears together with it.
- **Those who look more find more.** An organisation with good logs counts incidents that another did not even notice.
- **Those who are attacked more buy more.** Banks show up with more controls and more attacks.

All three are this lesson's hypotheses. They cut both ways: a chart in which adopters suffer less may also be only the portrait of those who have more money.

## The case everyone cites, told by those who did it
Google published a series of papers about its own change, BeyondCorp. It is the most detailed account available in public, and it was written by company employees. Read it with both facts in mind.

**What went well.** Access stopped depending on the network, and the work of using and maintaining the VPN fell sharply. In one year of automatic migration, more than half of the devices were already on the network without privilege [@peck2017, p. 52].

**What took time.** Before that year there were others. The first layer alone, the one that identifies the device when the cable is plugged in, took years. Several more passed before the inventory could decide [@peck2017, p. 51].

**What resisted.** Programs that do not speak the language of the web: design editors that depend on a network folder, old programs that open connections of their own, licence servers. Each one became a project [@peck2017, p. 51-53]. The company acknowledges a rare advantage: most of its busiest applications already worked in the browser [@peck2017, p. 52]. Yours may not be so lucky.

**What went wrong in the records.** A serial number typed with letters swapped, a component moved from one computer to another during a repair. A small share of wrong records could lock hundreds or thousands of people out [@osborn2016, p. 33].

**What became volume.** The intermediary returned about 12 million refusal pages a day. Finding the cause of a single one could take minutes of an experienced person's time. The answer was to build a portal that explains the reason and the repair in ordinary language [@escobedo2017, p. 41-42]. The number includes every refusal by the intermediary, for any reason, and not only the right people stopped by mistake.

**What is not known.** The paper says that the productivity gains comfortably exceed the cost, according to the team's rough estimates [@peck2017, p. 52]. The estimates were not published. Nor is there a number of incidents before and after. Anyone who uses BeyondCorp to justify a budget is using an example that it **can be done**, in a technology company the size of Google, and not a measurement of how much it yields.

## When the door depends on one part, the part becomes the door
In the old model, a directory outage was a nuisance. In the new one, it stops everything. NIST is direct: resources do not connect without the policy administrator's permission, and an operating error or the outage of a cloud service can stop the whole organisation from working [@rose2020, p. 28].

A sum in series helps to size it. If the identity provider is up 99.9% of the time, the policy engine 99.9% and the service that reports device state 99.8%, and the door needs all three, the whole is up $0.999 \times 0.999 \times 0.998$, about 99.6%. In a month of 720 hours, that is almost 2.9 hours without a door. None of the three broke its contract. The multiplication assumes independent failures, and they are not always so: all three may live with the same provider.

What Tear decides **before** the first outage:

| When this is missing | For the payroll | For the events calendar |
|---|---|---|
| Device signal | Ask for one more proof and shorten the time limit | Open |
| Policy engine | Keep open sessions until they expire; open no new ones | Use the last decision, for a few hours |
| Identity provider | Emergency access, with two people and a log | Wait |

The table is this lesson's proposal. What matters is that it exists and that the two columns are different. "Close everything" is safe for the information and dangerous for people on pay day. Emergency access has to work **without** the part that went down, be kept out of daily use, raise an alert when used and be tested. The discussion about opening or closing on failure is in [aula:gateway].

There is a second concentration, of power. Whoever edits the engine's rule can open any door. NIST treats the capture of the decision process as the first of the threats specific to the model [@rose2020, p. 28]. The people who administer the engine should pass the strictest rule in the house, with two people needed to change policy and a log that they themselves cannot erase.

## Who is left outside
"Up-to-date device" looks like a neutral criterion. It asks about the machine and answers about income.

In Brazil, 65% of the people who use the internet use **only a phone**. The average hides the staircase:

```svg alt="Bars with the share of internet users who use only a phone: class A 5%, B 35%, C 67%, D and E 87%, Brazil 65%" legenda="Each bar is a share of the people who use the internet. An access rule that requires a managed computer starts from here. The survey counts who uses only a phone; it does not count the age of the device."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="14" y="40" font-size="15" text-anchor="start" fill="#e6edf3">Class A</text><rect x="140" y="22" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="22" width="10" height="26" rx="6" fill="#facc15"/><text x="388" y="41" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">5%</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3">Class B</text><rect x="140" y="70" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="70" width="70" height="26" rx="6" fill="#facc15"/><text x="388" y="89" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">35%</text><text x="14" y="136" font-size="15" text-anchor="start" fill="#e6edf3">Class C</text><rect x="140" y="118" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="118" width="134" height="26" rx="6" fill="#facc15"/><text x="388" y="137" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">67%</text><text x="14" y="184" font-size="15" text-anchor="start" fill="#e6edf3">Classes D and E</text><rect x="140" y="166" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="166" width="174" height="26" rx="6" fill="#facc15"/><text x="388" y="185" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">87%</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Brazil</text><rect x="140" y="214" width="200" height="26" rx="6" fill="#17202c" stroke="#3b4a5c"/><rect x="140" y="214" width="130" height="26" rx="6" fill="#6aaeff"/><text x="388" y="233" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">65%</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#a9b7c6">use the internet only by phone, 2025</text></svg>
```

The same survey shows 73% among Black people (*pretas*, in the census term), 69% among people of mixed race (*pardas*) and 54% among white people, and 84% among those with primary schooling against 24% among those with a degree [@cetic2025]. These are face-to-face interviews with 24,535 people, carried out from March to August 2025. The figure is about how many kinds of equipment the person uses, and not about how old their phone is. The bridge between the two is our inference, and the next source supports it only in part.

Daniel Thomas, Alastair Beresford and Andrew Rice followed 20,400 Android devices between 2011 and 2015. On average, 87.7% were exposed to at least one of 11 known critical flaws, and each device received 1.26 updates a year. The bottleneck was the manufacturer, and not carelessness by users [@thomas2015]. The study is more than ten years old, the situation of devices has changed, and the volunteers had installed a research program. The mechanism still stands: **the person cannot fix what the manufacturer stopped fixing**. When the screen says "update your device" and there is no update, the translation is "buy another".

Elissa Redmiles, Sean Kross and Michelle Mazurek knock down the prejudice that usually comes with this conversation. In 3,000 telephone interviews in the United States, with a sample representative of the census, people with less schooling reported an equal or **smaller** number of incidents than the others [@redmiles2017]. People with less formal education did not appear there as the weak link.

And some people give up in silence. Kat Krol and colleagues followed 21 customers of British banks. One person changed banks to avoid using the little password device. The authors warn that the sample contained people used to technology, and that, if even that group struggled, older and less experienced people are probably driven away from the service [@krol2015, p. 1, 9-10]. No security dashboard shows that loss. It appears, when it appears at all, as one customer fewer in another spreadsheet.

On the other side of the scale, a well-made requirement is tolerated. At a United States university that made the second factor compulsory, people found it annoying and fairly usable, and the difference between those who were obliged and those who chose it was smaller than expected [@colnago2018]. Making it compulsory does not doom the measure. Making it compulsory with no alternative dooms some people.

What Tear can do, in order of cost:

1. **Provide the device** to anyone who needs one to work. If the rule is the foundation's, so is the cost. Demanding a new device from the person and calling it security policy is passing on an expense.
2. **Offer more than one second factor**, including a cheap physical key for those who do not have, or do not want to use, their own phone. NIST tells designers to consider alternatives for loss, damage and a flat battery [@temoshok2025, p. 70].
3. **Separate the resource.** Seeing your own payslip does not need the same proofs as opening the whole payroll. Otto can see his on an old phone, on a screen that stores nothing.
4. **Keep a help desk.** A person who confirms identity and sorts things out. Without one, exclusion does not appear in any report.

Barriers of reading, movement, memory or connection count too. A six-digit code that expires in 30 seconds is a speed test. Giving more time and more than one route helps the whole team, including whoever has a child on their lap.

For the general public, the first pass already gave the warning: NIST wrote the tenets for work inside the organisation and with partners, because a company does not impose internal policy on customers [@rose2020, p. 7]. The United States government made the same separation. For staff, the phishing-resistant second factor is compulsory. For the public, it has to be offered as an **option** [@omb2022, p. 5, 9].

## Twenty-six exceptions for eight people
The previous section looked at people who cannot meet the rule. There are also people who manage not to. The scene is composite and fictional, with invented numbers.

A flower exporter has 130 people. Six months after requiring a second factor, a role and an up-to-date device, Otoniel, who answers for security, counts the exceptions granted.

| Group | People | Exceptions | Per person |
|---|---|---|---|
| Directors | 8 | 26 | 3.25 |
| Sales, who travel | 9 | 14 | 1.56 |
| Everyone else | 113 | 12 | 0.11 |

Half of the exceptions sit with 6% of the people. Some of that is travel, and the second row helps to show how much. Some of it is not. Of the directors' 26, 17 had no end date and are still open. Those are the accounts that reach prices, contracts and payroll.

Nobody asked for a privilege by that name. Each request was reasonable, urgent and made by telephone to whoever was on the support desk.

### Wednesday, 2.20 pm
Dione is a support analyst, in her second year there. The phone rings. "It's Estela. I'm at the trade fair, my computer died, I bought another one here. I need the price list for a meeting at three. Clear this device for me, please."

Estela is the commercial director. The voice sounds like hers. Dione knows two things at once. That a voice on the phone does not prove who is speaking. And that last year a colleague said no to a director and became "the one who doesn't help".

The company's rule lets support clear a device "in justified cases". Whoever wrote that pushed the company's decision on to the person with the least power to refuse.

Dione could clear it in two minutes. It probably was Estela, and exception number 27 would stay open like the others. She could refuse and quote the policy, rightly, while the meeting went ahead with no price list. What she does is this: "I can't clear that device for anyone. I can open the list for reading, on screen, once you confirm with the second factor on your own phone. I'll ring the number we have for you, and we'll do it together". It takes 25 minutes, between the call back and a forgotten password.

The list opens at 2.45 pm. The discount request, which needed the whole spreadsheet, goes nowhere. The customer signs for half of what was hoped and promises to talk in October. Estela writes to the chief executive from the corridor of the fair: "our security is selling flowers for the competition".

### Each side, without caricature
Estela answers for half the revenue and was alone, on her feet, in another time zone. She approved the rule in January. It had not occurred to her that "up-to-date device" included that one, bought in a hurry. Otoniel needs the rule to survive, and knows it dies on the day the chief executive orders a door opened. Dione needs somebody above her to say, before the next call, that she did right.

### What research helps us see
Adam Beautement, Angela Sasse and Mike Wonham interviewed 17 people from two large companies about why they do or do not follow security rules. They proposed an image: each person has a **budget** of effort to spend on the rule. Every interruption uses up a piece, and when it runs out, the shortcuts come [@beautement2008, p. 6-7 of the manuscript].

The image defends Estela better than her e-mail does. People who travel spend more of that budget each week. It also complicates the defence. If directors never spend theirs, because they ask and are served, they are deciding on a cost they do not feel. That last sentence is this lesson's reading. The study is made of interviews, did not separate directors from the rest and did not measure incidents.

### Thursday
Otoniel takes the table to the chief executive before the e-mail turns into an order. He does not defend the whole rule. He proposes three changes. Two travel computers, always up to date, for 9,600 reais. Support loses the power to open exceptions and gains a sentence: "that is Otoniel's decision, I'll ring him with you on the line". And every exception is born with a date, the chief executive's included. The 17 open ones expire in ten days.

It costs more than the computers. In the first week, two directors lose a morning's access because nobody read the notice. Otoniel starts taking calls at 6 am. And that Wednesday's sale does not come back.

::: exercicio The 2.20 pm call
You are Dione, and the rule is still the old one. Write what you say to Estela, in five sentences at most, and the two-line message you send Otoniel straight afterwards.
:::
::: solucao
One version, to Estela: "I can help, and there is time to open the list before three. I don't clear a new device for anyone, because I don't know what is on it. I'll hang up and ring your registered mobile, and you confirm from there. Then the list opens for reading only. What else do you need for the meeting besides that?" To Otoniel: "Estela is at the fair with an unregistered device; I opened the list for reading at 2.45 pm, with second factor. She needs the discount spreadsheet and is going to complain. The decision is yours."

**Marking, from 0 to 5.** Begins with what can be done (1). Confirms by a route that existed before the call (2). States the limit as a rule for everyone, and not as suspicion of her (1). Passes the case up at once, with the facts and with what is missing (1). Lose two points for asking for proof on that same call.
:::

**One step up.** A principal sorts the exceptions by reach, and not by number, and starts with the 17 that have no date. The reading for the board is harder. Eight people approved a rule for 130 and spent it down by telephone, each believing they were the only one. The chief executive notices that the first exception without an end date on the list is his own.

## The log that protects also watches
Tenet 7 asks for as much information as possible to be collected about the state of devices, the network and communications [@rose2020, p. 7]. The same document, 25 pages later, warns that part of that traffic contains private information and asks the organisation to identify the risks, inform people and, where appropriate, ask for consent [@rose2020, p. 32].

The two sentences are at odds. "As much as possible" is not a criterion that Brazilian law accepts calmly, because it works with purpose and necessity, as [aula:lgpd] shows. And an agent installed on someone's **personal** phone may see applications, places and times that are nobody's business at the foundation.

Three limits that fit in a one-page policy:

- The agent reports **state**, and not content: version, encryption on, screen locked. Write the list and show it to whoever installs it.
- The access log serves security and has an end date. Using it to measure productivity or punctuality changes the purpose and calls for another decision, on another basis and with another conversation. The subject continues in [aula:dadospessoastime].
- A personal device with an agent is a real choice only when there is an alternative. If the only alternative is not to work, call it a requirement and provide the device.

## The same question, put to suppliers
The visitor in the shortcut came in through the network. Many come in through a contract. Thiago do Amaral, at the University of Brasília, applied the principles to the digital supply chain: in each relationship, asking which trust is implicit and which control replaces it, with a checklist and three real attacks as a test [@amaral2022].

The exercise yields a question for the renewal meeting. The protection program installed on every computer, with full permission and automatic updates, is the part the foundation trusts most. Who verifies that part? The principle has no exception for the supplier that sells the principle.

## When not to use it, or not to use it now
- **There is no list of who uses what.** NIST puts the inventory of people, devices, processes and flows at the base, and warns that incomplete knowledge usually ends in a stopped process, because the engine refuses for lack of information [@rose2020, p. 36-37]. Make the list first.
- **The system accepts a shared password.** Deciding per person makes no sense when five people are "finance". Separate the accounts beforehand.
- **The system controls a machine and a delay hurts someone.** A pump, a lift, hospital equipment. There, availability comes first and the design is different, with people from the field.
- **The problem is another one.** If the leaks come from a spreadsheet emailed by someone allowed to see it, the door is right and the data left through the window. Zero trust does not protect against someone who has permission and misuses it. NIST says so: a person with a valid credential and device still reaches what was granted to them [@rose2020, p. 29].

# agora
## Forty minutes on Monday
Choose **one** resource and fill in this sheet with the person who looks after it. You do not have to buy anything to start.

| Question | Tear's answer, for the payroll |
|---|---|
| Which resource is it, and what hurts if it leaks? | Payroll; everyone's salary, address and bank account |
| Who uses it today, by name? | 12 people, from a list taken from the access log, and not from memory |
| Who uses it and is not a person? | The payslip program, at two in the morning |
| Which proofs do we ask for? | Second factor, role and up-to-date device |
| Where does the place come in? | Only in the time limit, after the proofs |
| When does a permission on the list expire? | In 6 months; human resources confirms each name |
| How long until a session closes if I remove someone? | Measured in a test: fill in with a number |
| What happens if the identity provider goes down on the 5th? | Emergency access with two people; rehearsed in March |
| Who cannot meet the rule, and what is their route? | Two people without an up-to-date device; the foundation lends one |
| Which number do we look at every week? | The right people stopped, and minutes until they are working again |

The rows most often left blank are the third, the seventh and the ninth. They are also the ones that teach most.

## Exercises
::: exercicio 1. Principle, architecture or product?
Classify each sentence and say what it lacks: (a) "We bought the portal and we are in zero trust." (b) "No request is accepted only because it comes from the internal network." (c) "The engine runs in two regions, and the enforcement point keeps the last decision for one hour."
:::

::: solucao
(a) It is about a **product**. The rule, the list of who uses what and the person who maintains it are missing. (b) It is the **principle**. It lacks what is accepted instead. (c) It is **architecture**, and good architecture, because it says what happens on failure. It lacks which resources may reuse the last decision: for the events calendar, yes; for the payroll, perhaps not.
:::

::: exercicio 2. The window and the notice
Tear checks the signals every 10 minutes and now also receives notices, which arrive in 30 seconds. One notice in 20 is lost. What is the mean exposure, counting in continuous time? And if the team, confident in the notices, spaces the check out to 60 minutes?
:::

::: solucao
With a 95% chance, the exposure is 0.5 minutes. With 5%, the notice is lost and the check applies, with a mean of 5 minutes. The overall mean is $0.95 \times 0.5 + 0.05 \times 5 = 0.475 + 0.25 = 0.725$ minutes. (When the notice arrives, the check may come before it, which lowers that value slightly; we ignore the effect.)

With a check every 60 minutes: $0.475 + 0.05 \times 30 = 1.975$ minutes. The mean stays small, and the worst case went from 10 to 60 minutes. Someone who looks only at the mean approves the change. Someone who thinks of a person able to **stop** the notice from leaving does not, because in that case the exposure is always that of the check.
:::

::: exercicio 3. How much error fits
A fictional hospital has 50,000 accesses a month to patient records and estimates 5 improper ones. The alarm catches 80% of them. What is the largest error rate on legitimate accesses for more than half of the alarms to be true? How many of the right people would be stopped each month with a rate of 1%?
:::

::: solucao
$b = 5/50000 = 0.0001$ and $d = 0.8$. The limit is $b\,d/(1-b) = 0.00008/0.9999$, about 0.00008, or 8 in every 100 thousand. With 1%, almost 500 of the right people are stopped each month, in exchange for 4 improper accesses halted. In a hospital, stopping someone has a cost beyond time. The signal can serve to **review afterwards**, and not to close the door. [aula:politicaacesso] discusses when to let people in and check later.
:::

::: exercicio 4. The exception that swallowed the rule
Read the policy: "Requires second factor, role and up-to-date device, **except** for directors who are travelling, **or** when support clears it by phone." Rewrite it without losing the two real needs it serves.
:::

::: solucao
Each exception is an "or", and by the union theorem each one opens a path in which no proof is examined. Two real people: someone who says they are a director in a hotel, and someone with a good telephone voice.

The needs are real: the director travels with a borrowed device, and support has to solve cases. A better version: "When travelling, use the foundation's loan device, which leaves the building up to date. Support may give **four hours** of access to someone who confirms their identity by a second route already on record; the clearance appears in the log with the name of who cleared it and who asked, and the person responsible for the resource receives the notice." The exceptions became routes with a proof, a time limit and an owner.
:::

::: exercicio 5. Prove that adding proofs never helps the right people in
Show that, if a policy requires $k$ independent proofs and each one stops a fraction $f_i$ of the right people, the fraction of the right people stopped never falls when a proof is added. Under what condition does it not change?
:::

::: solucao
The fraction that passes all of them is $P_k = \prod_{i=1}^{k} (1 - f_i)$, by independence. Adding proof $k+1$ gives $P_{k+1} = P_k\,(1 - f_{k+1})$. Since $0 \le 1 - f_{k+1} \le 1$, we have $P_{k+1} \le P_k$, and the fraction stopped, $1 - P$, does not fall. It stays the same only if $f_{k+1} = 0$ or if $P_k = 0$, that is, if nobody was passing before. Without independence, the conclusion holds: the set of those who pass $k+1$ proofs is contained in the set of those who pass $k$. Independence only serves to work out the size. $\blacksquare$
:::

## A qualifying case: the cooperative and the six-month proposal
The **Rio Manso Cooperative** is fictional, and the numbers are invented. It has 420 people: 90 in the office, 310 in deliveries and 20 in technology. A supplier proposes "complete zero trust in six months". You receive these facts, and some contradict each other:

- The proposal promises to reduce the risk of an incident by 80% and cites "international studies", unnamed.
- The last incident began with a contractor's password and got to the backup server in four hours.
- The 310 delivery people use their own phones to see routes and payslips. An informal survey says that "some 40%" no longer receive updates. The supplier says it is 10%.
- The board wants the same standard for everyone, "to be fair".
- The current identity provider was down three times in the year, for a total of 11 hours.
- The technology team counts 260 network rules. Nobody can say what 90 of them are for.
- The budget covers the licence or the purchase of 120 devices, and not both.

**Your task.** In two pages: (1) what to recommend for the next six months, with an order and a stopping criterion; (2) what to refuse from the proposal and why; (3) which two facts you confirm before signing; (4) which number the board will look at every month.

::: solucao One defensible answer, and another
**Answer A: start with the path of the incident.** A phishing-resistant second factor for contractors and for the 20 in technology, separation of the backup server so that it only answers, and an expiry date on every contractor account. None of this requires the full licence. The four-hour incident had two links, the password and the reach, and both are dealt with. The stopping criterion is a measurement: from a contractor's account, how many machines can be reached? If the number has not fallen in three months, review.

**Answer B: start with deliveries.** They are 310 people and the largest unprotected group. A screen for routes and payslips that stores nothing on the device makes it unnecessary to demand an up-to-date phone and takes the data off the old one. It is defensible if the payslip contains sensitive personal data, and it loses strength because the known incident did not go that way.

**What to refuse in both.** The 80% figure, until the supplier shows the study, the population and the comparison. The "same standard for everyone": the same rule on unequal devices becomes unequal access. The six-month deadline for "complete", given what NIST and Google say about duration.

**What to confirm.** The share of phones without updates, with a sample of 60 people drawn at random, because 10% and 40% lead to different decisions. And what the 90 ownerless rules do, in observation mode, before deleting any of them.

**The identity provider.** Eleven hours in a year are about 0.13% of the time, which seems little. In the new model, those hours start stopping deliveries. Emergency access goes in the first month, and not the last.
:::

::: limite How to mark it
Up to 10 points. **2** for linking the first action to the real path of the incident or justifying another start with a fact from the case. **2** for dealing with the reach of the backup server, and not only the password. **2** for giving a route to those without an up-to-date device, at the cooperative's cost. **2** for refusing the unsourced number and saying what proof would be accepted. **1** for planning for the provider's outage. **1** for an indicator that includes the right people stopped. Points are lost by those who promise a deadline for the whole, who demand new devices from people without saying who pays, and who repeat the sticker in place of an argument.
:::

## A research project that fits in a semester
**Question.** In an organisation that starts requiring an up-to-date device, who is stopped, for how long, and what do they do next?

**Why it matters.** The studies we found measure prevented compromises or professionals' opinions. The other side of the door appears rarely, and almost always on personal accounts or at banks.

**Method.** Staggered entry: departments receive the rule on dates drawn at random, one a month. Those that have not yet received it serve as a comparison for those that have. Each month, record refusals by job group, time until working again and calls to support. Add 15 short interviews with people stopped more than once.

**Data.** The enforcement point's log, without names, with job group and type of device. Only with the organisation's authorisation, notice to the people and an ethics review.

**Threats.** Departments talk to each other, and those who have not yet entered may buy a device beforehand. Support improves with practice and masks the effect in the last departments. A department of three people identifies who is who even without names: merge small groups.

**What would change the conclusion.** If the share stopped is similar across jobs and salary bands, this lesson's concern about exclusion loses strength in **that** place, and it is worth publishing all the same.

# lembrar
## What is firm, what is custom and what is a bet
**Firm by logic.** A shortcut with "or" cancels the proofs after it. Reducing links does not guarantee reducing reach. With few bad cases, almost every alarm stops the right person. These are proofs, and they hold in any organisation.

**Measured, with limited range.** The second factor greatly reduces account compromise in the services that studied it [@meyer2023; @doerfler2019]. Segmentation lengthens and thins out paths in two real cases, and poorly kept shared services undo part of the gain [@basta2022].

**Well-founded custom.** Deny by default, check every access, give the minimum: the justification dates from 1975 and is still convincing [@saltzer1975]. It is a design argument, and not a measurement.

**A bet.** That the whole architecture reduces incidents enough to pay for what it costs. It may be true. We have not yet found anyone who has shown it with a comparison.

## The debate: does the name help or hinder?
**It helps**, say the facts of its own spread. Under that banner, the United States government managed to order every agency to adopt a phishing-resistant second factor and a device inventory by a set date [@omb2022, p. 3-5, 28]. NIST brought 24 suppliers into the same lab. A name that moves budgets has value.

**It hinders**, say the consequences. Among the obstacles that NIST recorded is the lack of shared understanding and language about what the thing is [@borchert2025, p. 5]. Arruda counts two implementations and three standardisations in the literature he examined, with wide variation between organisations [@arruda2023, p. 58]. A term that covers an access portal, a divided network and a human resources policy serves those who sell and confuses those who buy.

This lesson's position: use the name to get the meeting and replace it with testable sentences once inside. "From June, no access to the payroll is accepted on the strength of the network alone" can be tested on Friday. "We will be in zero trust in June" cannot.

## Open problems
::: aberto The effect of the whole
**Question:** how much does the architecture reduce incidents, separately from the second factor? **Method:** staggered entry across similar branches or agencies, with the same team counting incidents in all of them. **Data:** incident records with a definition fixed beforehand. **Threat:** a serious incident is rare, and one year with few units has no power to show a difference. The gap is pointed out by the 2025 review [@gambo2025] and, as a policy question, by the audit office [@gao2022, p. 2].
:::

::: aberto Programs that administer security themselves
**Question:** what proof should be required of a software agent that changes access rules? NIST recorded this as an open issue in 2020 [@rose2020, p. 30-31], before agents based on language models became a product. **Method:** controlled exercises in which someone tries to persuade the agent to widen an access. **Threat:** the result ages with every version of the model.
:::

::: aberto Who pays for the friction
**Question:** how is the cost of verification distributed by job, income and place of work? The Google study shows the share of people who trip, and the abstract we read does not break it down by group [@doerfler2019]. **Method:** the project in the section "Your turn". **Threat:** those who give up vanish from the log, and they are precisely the ones of interest.
:::

::: aberto Small organisations
**Question:** what is the smallest set of measures that delivers most of the benefit to an organisation without a security team? The 2026 pilot proposes three stages, identity, separation of what is worth most and targeted monitoring, and warns that the proposal has not yet been validated [@deng2026]. **Data:** 34 of the 64 answers came from small and medium-sized firms, and the study measured only perception.
:::

## What would make this lesson change its mind
- A study with a comparison showing a large fall in incidents attributable to the whole. The word "bet" would leave this page.
- A study showing that the second factor alone explains almost all of the gain. The advice to Tear would then be to stop there and spend the rest on backups.
- An open and adopted standard for reporting device state with no agent and without revealing anything else. The argument about surveillance would lose much of its strength.
- A change in Resolution CMN 5.274 or in NIST's text. Both were read on 29 December 2026.

## To take with you, in five questions
1. Would this request pass if it came from a hotel? If the answer changes, the place still authorises.
2. If I take a person off the list now, how many minutes until their session closes?
3. From this machine, how many others can be reached, hop by hop?
4. How many of the right people did we stop this week, and who are they?
5. On the day the identity provider goes down, who opens the payroll, and who finds out?
