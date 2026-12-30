# ideia
## The open definition talks about owners, not about a bus
On the first pass, service, bus and governance appeared as three roles. It is worth checking where each one comes from, because the official texts and what was sold under the name of SOA do not say the same thing.

The most quoted public definition comes from the OASIS consortium, in 2006. SOA is a way of organising and using distributed capabilities **that may be under the control of different owners** [@oasis2006, p. 8]. The group that wrote the sentence explains why it is so abstract: there were many conflicting definitions, and the model kept only what holds for all of them [@oasis2006, p. 4].

Three absences surprise anyone who met SOA through products. The word bus is not in the definition. Web services are mentioned as a common way of doing SOA, too specific to belong in the model. And the terms "loose coupling" and "coarse-grained" were left out on purpose, because they are subjective choices with no useful measure [@oasis2006, p. 9].

::: definicao Service, in the OASIS model
A mechanism that gives access to one or more capabilities, through an agreed interface, within the constraints and policies written in the service description [@oasis2006, p. 12].
:::

The sentence separates two things that everyday talk joins. The **capability** is what someone knows how to do: work out the fee. The **service** is the door through which others reach it. The capability exists without the door. And whoever looks after the door may be someone else, because the owner of the knowledge may not want, or may not know how, to maintain the access [@oasis2006, p. 9].

The text offers an example from outside computing. The electricity company knows how to generate power. The distribution grid is the service. The socket is the interface. The voltage is a technical assumption, an account in someone's name is a constraint, and the price is a policy [@oasis2006, p. 9-10]. Notice the detail that helps an architect most: a visitor who plugs a charger in at your house uses the service with no contract at all. The real consumer is not always the expected one. The model itself says that the provider may not know who uses the service, nor imagine the uses [@oasis2006, p. 12].

## The web consortium drew four layers of question, and the owner is in one of them
The W3C, which looks after web standards, published a note on web services architecture in 2004. It describes the same system through four models: messages, services, resources and policies. The service model holds an element that vendor diagrams seldom show: the **owner**, a person or organisation that answers for the service in the real world [@w3cwsarch2004].

The note also records a useful asymmetry. Services need messages in order to exist. Messages do not need services [@w3cwsarch2004]. Whoever installs a message carrier has messages. There is no service yet, because nobody has promised a result.

| Role | The question it answers | If it is missing | Who usually looks after it |
|---|---|---|---|
| Service | What result do you promise, and to whom? | There are calls, and nobody answers for them | The area that knows the rule |
| Bus | How does the request arrive, and in what format? | Each pair makes its own arrangement | A platform team |
| Governance | Who decides about the promise, and how does it change? | The promise changes without notice | The owners, together, with an arbiter |

The table is this lesson's. The middle column is the most useful one in a meeting: describe what is missing and you find out which role is vacant.

## The bus was born with many duties in its job description
If the open definition says nothing about a bus, where did it come from? From the product side and those who explained it. Four IBM authors presented it in 2005 as the infrastructure that supports a complete SOA. In that view, it keeps information about each service in a registry and uses the registry to configure, connect, match and discover the participants, with mediations along the way [@schmidt2005].

Michael Papazoglou and Willem-Jan van den Heuvel, in the 2007 review cited in the lesson, add service orchestration, "intelligent" routing, provisioning, message integrity and security, and service management [@papazoglou2007].

Read the two lists as if you were hiring someone. The person will carry, translate, watch, register, introduce and coordinate. Neither text tells you to put the exemption rule there. But a piece that already coordinates steps is one request away from deciding. Raul's sentence, "the website was slow and they asked me to help", lands on ground prepared twenty years ago.

OASIS's own **reference architecture**, from 2012, keeps its distance. It says that other reference architectures use the enterprise bus as their foundation, and that its own does not depend on a specific technology [@oasis2012, p. 10]. Anyone who wants SOA without a central bus is within the standard. Estonia did it at the scale of a country, and the case appears further on.

## Governance means agreeing who decides, not approving everything
The same reference architecture gives a chapter to governance. It separates three functions that many companies fold into one committee. **Leadership** sets the policy. The **governance body** turns the policy into rules. **Management** writes the details and measures compliance [@oasis2012, p. 79-80].

Two passages deserve a frame on the council's wall. The first: in SOA, participants may not answer to a single authority, so governance depends on cooperation, with everyone accepting the authority of the body they created [@oasis2012, p. 82]. The second: the recommended blend is strict control over a **small** set of foundations and as few constraints as possible beyond them [@oasis2012, p. 82].

The text also takes apart a common obsession, that of avoiding any repeated service. It describes two regimes: a controlled environment, where duplication is forbidden, and a market, where consumers choose among alternatives. It concludes that the central question is less which services to approve and more how to ensure enough description for an informed choice [@oasis2012, p. 83-84].

## The practice came before the name
Everton Agilar's dissertation, at the University of Brasília, credits the first use of the term to Roy Schulte and Yefim Natis, of the consultancy Gartner, in 1996 [@agilar2016, p. 7]. The bank Credit Suisse created its information bus two years later, on CORBA, a distributed object technology older than web services. Two of the bank's architects say that the principles were adopted there before the term appeared [@murer2014].

The order matters for the argument. The companies that arrived first had a problem of owners and old systems, and looked for a way to solve it. Those that arrived later found a name, a shelf of products and a promise. Much of what this lesson tells about failure is the story of the second group.

::: limite What this lesson read and what it did not
The OASIS and W3C standards are open, and the pages cited were read. The best-known commercial books on SOA are paid for and were not opened: nothing here summarises or reproduces their content. For the IBM article, the one by Papazoglou and the one by Murer and Hagen, we read the public abstract.
:::

## Six neighbours that get confused with SOA
| Neighbour | What it shares | What is different |
|---|---|---|
| Web services (SOAP, WSDL) | An interface described for machines | They are a technology; you can use them with no owners and no governance |
| Application integration | It connects old systems | It connects what exists; it does not ask which promise is worth making |
| Microservices | A capability behind a contract | They ask for independent delivery and avoid logic in the transport; see [aula:micro] |
| Events | They decouple in time | They announce that something happened, without promising an answer; see [aula:eventos] |
| API gateway | A common entry point | It looks after the outside door; see [aula:gateway] |
| IT service catalogue | It lists promises and the people responsible | The promise is made to people, not to programs |

The kinship with microservices is the most debated, and what changed from one to the other is left to the final part. The list of styles and what each one favours is in [aula:estilos].

# imagine
## The front desk is right about overreach and hides the agreement
**Where it is right.** The front desk has access to everything that comes in. Whoever stands in everyone's path gains power without anyone voting for it. The porter who decides what is urgent began by wanting to help, and that is how the rule reaches the transport.

**Where it misleads.** In a block of flats, everyone lives in the same building and votes at the same meeting. The council in our case is different: no department can give orders to another. The SOA meeting is more like an association of neighbouring buildings, in which each one may leave. That is why the standard insists on cooperation and on accepting the agreed authority.

**What it hides.** The plumber does not change the way the door opens every week. Services do change. The analogy does not show the most expensive question of all: what happens to those who still use the old lock. It returns in the next parts, with a measure.

# preveja
## The common point saves less than the sum suggests
The prediction on the first pass compares 20 with 9. It is worth seeing the whole sum, because it sells a lot of buses.

With $c$ channels and $s$ systems, the direct links are $c \cdot s$ and the connections with a common point are $c + s$. The saving is

$$ E = cs - (c+s) = (c-1)(s-1) - 1 $$

::: demonstracao
Expand the product: $(c-1)(s-1) - 1 = cs - c - s + 1 - 1 = cs - c - s$. That is what we wanted.
:::

With 5 channels and 4 systems, $E = 4 \times 3 - 1 = 11$, the number that appears in Tuesday's decision. Now test the extremes. With a single channel, $E = -1$: the common point adds a connection and removes none. With two channels and two systems, $E = 0$. The advantage begins at three on one side and two on the other, and grows with the product.

One part is hidden by the sum. It assumes that **every** channel talks to **every** system. If the kiosk only consults Records, its link with Health would never exist. Call $u$ the number of pairs that are really used. The honest saving is $u - (c+s)$. At the council, if only 10 of the 20 pairs are in use, the common point saves one connection.

It also assumes a **common format**. The bus does not make translation disappear: it changes where translation lives.

| Situation | Connections | Translators to write |
|---|---|---|
| Direct links, different formats | 20 | up to 20 |
| Bus without a common format | 9 | up to 20, inside it |
| Bus with a common format | 9 | up to 9 |

The second row is the trap. The drawing became clean, with nine arrows, and the twenty translators are still there, now inside a single piece, in the hands of a single team. The real gain comes from agreeing on meaning, which is governance work, and not from the machine in the middle. The limits of that common format are the subject of [aula:canonico].

## Why so many people bought it: peers weigh more than magazines
If the return was uncertain, what led companies to adopt? Intuition says fashion. Joachim's thesis measured it, and the answer is more interesting. The factor that best explained adoption was the technical knowledge of a company's own people. Support from the top came with it. Cost got in the way a little. Complexity did not show up as an obstacle: the architects saw it as something you solve by paying [@joachim2012, p. 90].

Fashion had a smaller and more particular role. What had influence was seeing **other companies in the same group** adopt, more than reading consultancies and the press. What people read mattered at one moment only, the move from first trials to a wider adoption. Pressure from competitors had no effect [@joachim2012, p. 90-91]. One bank architect, interviewed in the thesis, described the combination of a bus with process management as extremely expensive, complex and cumbersome [@joachim2012, p. 90].

It leaves a warning for anyone who visits a neighbouring company in order to decide. The visit shows what works today, in the part the neighbour chose to show. Ask to see what was switched off.

## Three predictions that often fail
**"We bought the platform, so we have SOA."** In an industrial case described by three researchers at Delft University of Technology, an organisation with nearly 700 systems spent about one million euros on the proof of concept, and nine tenths went to the infrastructure in the middle. Almost 900,000 euros left before there was any assurance that the units of the house would cooperate [@nasr2011, p. 8]. The authors themselves say that the infrastructure turned out to be more advanced than necessary [@nasr2011, p. 17].

**"A finished service will be reused."** Joachim Schelp and Stephan Aier wrote, back in 2009, that the arguments of reuse and cost cutting would lead to disappointment, because of the complexity that SOA itself adds. The potential they defend is another one, agility [@schelp2009].

**"If the data type matches, the contract is right."** The W3C gives a counterexample that should be in every training course: withdrawing and depositing may have messages with the same types and opposite effects [@w3cwsarch2004]. A contract that describes only fields lets the most expensive mistake through.

::: exemplo A prediction to make before you buy
For each pair of channel and system, write down whether it is used today. Count $u$. Then list the meanings that need to be the same on both sides, such as "resident" and "exempt". If the list of meanings is empty, the problem is one of connection, and good links solve it. If it is long, start there, because no machine in the middle will solve it for you.
:::

# rodar
## Tuesday's failure has two sums, and the second is the frightening one
The bus stopped for an hour, the four systems were up and nobody could reach them. The director wanted to go back to the direct links. It is worth measuring what the common point makes worse and what it changes in kind.

Suppose each service fails 0.5% of the time and the bus fails 0.1%. These numbers belong to the lesson. A query that goes through the bus needs the bus **and** the service. With independent failures, it works with probability $(1-b)(1-s)$. The question the director felt was a different one: for how many hours a year can **no** service be reached?

```python rodar
HOURS = 8760
service = 0.005
bus = 0.001
shared = 0.2


def connected(b):
    one = 1 - (1 - b) * (1 - service)
    every = b + (1 - b) * service**4
    return one * HOURS, every * HOURS


def standby(b):
    together = shared * b
    apart = ((1 - shared) * b) ** 2
    return together + apart


cases = [
    ("direct link", 0),
    ("one bus", bus),
    ("with standby", standby(bus)),
]
for name, b in cases:
    one, every = connected(b)
    print(f"{name:14} one: {one:5.1f} h  every: {every:6.3f} h")
```

The "one" column shows the waiting hours for someone who needs one specific service. It rises from 43.8 to 52.5, an increase of one fifth. The "every" column shows the hours in which nothing answers. With direct links, all four services would have to fail together, and the sum gives almost zero. With the bus, it is nearly nine hours a year.

**The common point adds a little to the failure of each service. What it really changes is gathering them all into the same minute.** For a stock service, that may not matter. For a counter with people standing in line, it is the difference between "the fee system is down" and "we are closed today".

```svg alt="Two groups of timelines. With direct links, four services fail at different times. With the bus, a vertical band crosses all four at the same moment" legenda="Each line is a service, and time runs to the right. Red means failure. The scattered failures exist in both cases. The vertical band is the bus failing, which stops all four together."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">direct links</text><text x="14" y="51" font-size="15" text-anchor="start" fill="#a9b7c6">Records</text><path d="M96 46H386" stroke="#34d399" stroke-width="6"/><path d="M120 46h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="81" font-size="15" text-anchor="start" fill="#a9b7c6">Finance</text><path d="M96 76H386" stroke="#34d399" stroke-width="6"/><path d="M205 76h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">Health</text><path d="M96 106H386" stroke="#34d399" stroke-width="6"/><path d="M265 106h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="141" font-size="15" text-anchor="start" fill="#a9b7c6">Education</text><path d="M96 136H386" stroke="#34d399" stroke-width="6"/><path d="M340 136h20" stroke="#fb8b8b" stroke-width="10"/><path d="M14 162H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="188" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">everything through the bus</text><text x="14" y="215" font-size="15" text-anchor="start" fill="#a9b7c6">Records</text><path d="M96 210H386" stroke="#34d399" stroke-width="6"/><path d="M120 210h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="245" font-size="15" text-anchor="start" fill="#a9b7c6">Finance</text><path d="M96 240H386" stroke="#34d399" stroke-width="6"/><path d="M205 240h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="275" font-size="15" text-anchor="start" fill="#a9b7c6">Health</text><path d="M96 270H386" stroke="#34d399" stroke-width="6"/><path d="M265 270h20" stroke="#fb8b8b" stroke-width="10"/><text x="14" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">Education</text><path d="M96 300H386" stroke="#34d399" stroke-width="6"/><path d="M340 300h20" stroke="#fb8b8b" stroke-width="10"/><rect x="168" y="198" width="18" height="114" fill="#fb8b8b" opacity=".85"/><text x="177" y="330" font-size="15" text-anchor="middle" fill="#fb8b8b">the bus fails: nobody answers</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M96 198H386"/></circle></svg>
```

The last line of the program brings in the standby, with an unpleasant assumption: 20% of the bus failures have a cause shared by both machines, such as a wrong configuration. The standby cuts the nine hours to under two. It gets nowhere near zero, and what remains comes almost entirely from the shared cause. It is the second effect written in the standby option, now with a number: buying a third machine does not help, and applying a configuration change in two stages does. The spread of failures in a chain is the subject of [aula:cascata].

## Where the rule lives decides how many queues a change must face
The other cost of the case did not appear on any dashboard. When the law changes, Finance adjusts the rule. If the copy lives in the bus, the change has to enter **two** work queues: the one at Finance and the one at the bus team.

Treat each team as a single queue, with irregular arrivals and irregular work. The mean time until a change is ready is $1/(\mu - \lambda)$, where $\lambda$ is what arrives each week and $\mu$ is what the team can deliver. The idea behind sums like this is in [aula:little].

Finance receives 1 change a week and could handle 2. The bus team could handle 5 and receives 1.5 of pure transport, such as routes and formats, plus the rules that someone put there.

```python rodar
def wait(arrive, fit):
    return 1 / (fit - arrive)


finance = wait(1, 2)
print(f"rule in Finance only: {finance:.2f} week")

for rules in (3, 2, 1):
    middle = wait(1.5 + rules, 5)
    total = finance + middle
    print(f"rules in the middle: {rules}", end="  ")
    print(f"bus {middle:.2f}  total {total:.2f}")
```

With three rules a week in the middle, each change takes three weeks instead of one. And there is an effect that people feel before they can explain it: the rules also delay the **transport** work, which would wait 0.29 of a week without them and now waits 2.

::: limite What this model defends and what it does not
It does not prove that a central team is slow. On the contrary: if all the work were transport, one team with capacity 5 would answer sooner than five teams with capacity 1. What it shows is the price of requiring **two** teams for a change that has a single owner. The numbers are invented, the queues are treated as independent, and real teams negotiate priority.
:::

## How many versions live at the same time
There is a third cost, which grows in silence. Every old version that stays up is one more contract to test, watch and explain. The amount is not luck. If the council publishes $\lambda$ new versions a year for each service and each one lives $T$ years, from publication to shutdown, the average number of live versions is

$$ V = \lambda \, T $$

It is Little's law applied to contracts: what is in the system is what arrives times how long it stays. Take 16 services and 2 versions a year. Each version spends 6 months as the current one and another 12 months living alongside its successors, 18 in all. That is $16 \times 2 \times 1.5 = 48$ live contracts. Cutting the overlap to 6 months brings it to $16 \times 2 \times 1 = 32$, and requires every channel to update within half a year. The minimum is 16, one per service, and it is reached only by moving everyone on the same day.

The formula shows that there are only two levers: **publish fewer breaking changes** or **overlap for less time**. The second is a governance decision, because the deadline falls on those who consume. The first is a design decision, and the condition for a safe swap, in "Line by line", tells you how to publish changes that do not count as a new version.

## The notice announced and the notice that holds
How long does the overlap last in real life? Tiago Espinha, Andy Zaidman and Hans-Gerhard Gross, from Delft, looked at how large providers of web interfaces retired versions, around 2013, and interviewed six people who maintained programs that depended on them.

| Who | Notice announced | What happened |
|---|---|---|
| Google Maps, from version 2 to 3 | 1 year | 3 years, plus a 6-month extension |
| Twitter | 6 months | On the date, it began switching off for one hour, as a rehearsal |
| Facebook | 90 days | Strictly enforced |
| Financial institutions of two interviewees | None | Old versions kept with no end date |

Source: [@espinha2015, p. 15 and 19-21]. These are the rules of that time, and they may have changed since. In Google's case, the authors read forums and saw people leaving the move to the last minute. They suppose that the long notice made people relax [@espinha2015, p. 19].

Put that into the formula. If the council's 12 months of overlap stretch in the same proportion, 3.5 times, they become 42. Each version now lives 4 years, and the live contracts rise from 48 to $16 \times 2 \times 4 = 128$. **The cost follows the notice you keep, and not the one you announce.**

The one-hour rehearsal solves a problem that a warning email does not: it reveals who still depends on the old version without knowing it. The council can copy the idea, with a precaution that is this lesson's own. Pick an hour with nobody at the counter, and have someone at hand who can switch it back on.

## Celeste, seen through the contract
Go back to Celeste's journey and mark, at each step, who answers for what was said.

| Step | What is claimed | Who may claim it |
|---|---|---|
| The website asks | "This person requested an answer" | The channel |
| The bus forwards | "I delivered the question to Finance at 10:02" | The transport |
| The service answers | "Under the rule in force today, she pays" | Finance |
| The website shows | "Finance says that you pay" | The channel, quoting the owner |

The defect of the first version fits on one line: the bus claimed something from the third row with the authority of the second. A practical rule comes out of it. Ask each piece to say its sentence aloud, with a subject. If the transport needs to say "the person is exempt", the sentence is in the wrong mouth.

# linhas
## Why the exemption does not fit in the transport: an argument from 1984
The record has eight lines, and the seventh is in the wrong place. Common sense already said so. There is also a design argument, known since the 1980s, that explains **why** and lets you settle less clear cases.

Jerome Saltzer, David Reed and David Clark, at MIT, asked where to place each function in a system that communicates. The answer became known as the **end-to-end argument**: if a function can be done completely and correctly only with the knowledge of those at the ends, then offering it inside the communication system is not possible. An incomplete version in the middle may be worth having as a performance improvement [@saltzer1984, p. 2].

Their example is the careful copy of a file. The network may check every packet, and even so the disk may write it wrongly. Whoever copies has to check the whole file at the end in any case. Once that check is done, the network's guarantee only reduces the number of repeats. It does not change correctness [@saltzer1984, p. 3].

Now translate it to the council. Can the bus work out the exemption **correctly**? Only if it knows, at every instant, the rule in force, the exceptions and the date on which they change. That knowledge is at Finance. So any calculation in the middle is an incomplete version, acceptable as a speed shortcut and unacceptable as an answer. The W3C note itself already cited the article when discussing message delivery: guaranteeing delivery, on its own, may not improve the reliability of the service [@w3cwsarch2004]. The next step, from delivery to a business rule, is this lesson's.

::: teorema The copy diverges at the first change
Let $r_t$ be the owner's rule at instant $t$ and $k_t = r_{t-d}$ the copy, updated with delay $d > 0$. If the rule changes at $t_0$ and at no other moment between $t_0 - d$ and $t_0 + d$, there is an interval of length $d$ in which the copy and the owner use different rules. Anyone in the range where the two rules disagree receives different answers throughout that interval.
:::

::: demonstracao
For $t$ in $[t_0, t_0 + d)$, the owner uses the new rule, because the change has happened and there has been no other. The copy uses the rule from $t - d$, which lies between $t_0 - d$ and $t_0$. There was no change in that stretch either, so the rule is the old one. The two differ, because the rule changed at $t_0$. A person whose answer depends on the difference then receives two answers.
:::

The theorem is short and takes apart the most common defence, "we only need to keep the copy up to date". Only $d = 0$ avoids the interval, and $d = 0$ means asking the owner.

::: exemplo What the shortcut saved and what it cost
Invented numbers. There are 40,000 fee queries a year. The copy saved a tenth of a second on each: $40{,}000 \times 0.1 = 4{,}000$ seconds, about 1.1 hours of waiting in the whole year, adding everyone together.

The rule changes once in the year, and the copy takes 60 days to catch up. That is $60/365 \approx 16.4\%$ of the time. If 3% of the queries come from people aged between 60 and 64, the wrong answers are $40{,}000 \times 0.164 \times 0.03 \approx 197$.

A little over an hour of waiting, against almost two hundred people misinformed. Nobody would make that trade on purpose. It happened because the gain was measured and the cost was not.
:::

There is one honest exception. Keeping the owner's **answer** for an agreed period is different from copying her **rule**. A stored answer has a date and an expiry, and the owner can say for how long she accepts that it circulates. The decision is still hers.

## The message standard already separated the envelope from the letter
SOAP, the W3C message protocol, drew this division into the format. A message travels along a path of nodes: a sender, zero or more **intermediaries** and an **ultimate receiver**. The intermediary processes the header blocks addressed to it and passes the message on. The ultimate receiver is the one responsible for processing the content of the body [@soap2007].

```svg alt="A message in two parts. The envelope, with destination, origin and format, is read by the bus. The letter, with the record and age, is read by Finance, which decides" legenda="The top part is enough for transport. If a task given to the bus needs the bottom part, stop and ask whether it is a decision."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">what each one may read</text><rect x="14" y="40" width="372" height="112" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="28" y="64" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Envelope (header)</text><text x="28" y="90" font-size="15" text-anchor="start" fill="#e6edf3">to: Work out fee</text><text x="28" y="112" font-size="15" text-anchor="start" fill="#e6edf3">from: website, at 10:02</text><text x="28" y="134" font-size="15" text-anchor="start" fill="#e6edf3">format: version 2</text><text x="374" y="112" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">bus</text><text x="374" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">reads and stamps</text><rect x="14" y="164" width="372" height="112" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="188" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Letter (body)</text><text x="28" y="214" font-size="15" text-anchor="start" fill="#e6edf3">record: 4471</text><text x="28" y="236" font-size="15" text-anchor="start" fill="#e6edf3">age: 62</text><text x="28" y="258" font-size="15" text-anchor="start" fill="#e6edf3">exempt or pays?</text><text x="374" y="236" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">Finance</text><text x="374" y="258" font-size="15" text-anchor="end" fill="#a9b7c6">reads and decides</text></svg>
```

Read lines 5 to 8 of the record with that ruler:

- **Choosing the destination** uses the address, which is on the envelope.
- **Logging the call** uses the time, origin and destination, also from the envelope. If the log copies the body, it starts to keep personal data for no reason.
- **Converting the format** is the borderline case. Changing the packaging is an envelope task. Changing "M/F" into a new category is interpreting the letter, and needs the agreement of whoever wrote it.
- **Working out the exemption** requires reading the age and applying a law. It is the whole letter.

The standard also allows active intermediaries, which do more than the header asks. In other words, the technology lets you put the rule in the middle. What prevents it is the agreement between people.

## A contract has three floors, and tools check only the first
OASIS insists that knowing the structure of a piece of data does not guarantee understanding what it means. A street name and a city name are both text, and they are not the same thing. Between different owners, the interpretation has to be the same on both sides, and that is a stronger demand than agreeing on types [@oasis2006, p. 17].

| Floor | What it agrees | At the council | Who checks |
|---|---|---|---|
| Form | Fields, types, what is mandatory | "age" is a whole number | A tool, in seconds |
| Meaning | What each field stands for | Age on which date: today or the due date? | People, with examples |
| Effect | What changes in the world afterwards | Asking creates no charge; issuing does | People, with acceptance tests |

The second floor hides the most expensive defects. If the channel sends today's age and Finance expects the age on 31 December, no system complains, and anyone with a birthday in November gets the wrong answer.

::: exemplo A contract sheet that fits on half a page
**Service:** Work out fee. **Owner:** Finance, revenue coordination. **Promise:** to say whether a person pays the collection fee on a given date.
**Input:** record number; reference date, which is the due date. **Output:** pays or exempt, with the section of the law used and the date of the rule.
**It does not:** issue the payment slip, change the record or keep the query.
**Limits:** it answers within 1 second; up to 50 requests per second; down on Sundays from 2 am to 4 am.
**Version:** 2, since 1 October 2026. Version 1 ends on 31 March 2027. **Change:** 90 days' notice. **Disagreement:** the owners' group decides, within 10 days.
:::

The "it does not" sentence prevents the most arguments, and is almost never written. Returning the section of the law with the answer also has a reason: at the counter, the assistant can explain, and Celeste can contest.

## The rule that disguises itself as a flow
One kind of decision enters the middle without looking like a decision. Someone draws a sequence: ask Records, then Finance, and if the person is over 65 skip the second call. This is called **orchestration**, a central program that conducts the steps. The drawing looks like transport. The word "if" gives the rule away.

Orchestrating is not a mistake. A process that crosses four departments needs someone who knows which step each request has reached. The mistake is the missing owner. The orchestration is a **service**, with a promise of its own ("the duplicate slip arrives in five days"), and it deserves a sheet, an owner and a version like the others. Left inside the bus, it becomes configuration that nobody signs.

Between different organisations, the single conductor works even less well. In the Accenture test, the example was the electronic prescription, which passes through a doctor, an insurer and a pharmacy, each with its own process. The authors found the model of one central conductor too constraining for that case [@bierhoff2007, p. 5]. The alternatives for long processes are covered in [aula:saga].

## The intermediary and the identity of who is asking
The envelope also has to say **who** is asking, and here the middle creates a new risk. If the bus introduces itself to Finance with its own password, every request seems to come from it. Finance loses the ability to refuse a specific channel, and the log answers "it was the bus" to any question about misuse.

The W3C draws the distinction that resolves it. Protecting each stretch of the path is one thing. Protecting from one end to the other is another. Mechanisms of the first kind may not meet what web services require in the second [@w3cwsarch2004]. It is the end-to-end argument again, with a padlock.

On the contract sheet, that becomes one line: "the request carries the identity of the channel and, where there is one, of the person being served; the transport does not replace them". Estonia applies the same idea to the letter, with messages signed by whoever sent them.

## Who pays for the service that everyone uses
The best-written contract can die for lack of a budget. A shared service costs its owner more than one made only for herself: it has to handle cases that are not hers, with documentation, notice periods and on-call cover. The gain appears in other people's accounts.

Do the sum with invented numbers. A calculation of its own costs 100 for each channel that writes one. A service prepared for everyone costs Finance 180. Using the service costs each channel 30. With $n$ channels, counting Finance's own:

$$ \text{all together: } 180 + 30n \qquad \text{each on its own: } 100n $$

The shared service wins from $n = 3$, with 270 against 300. The council as a whole gains. Finance, alone, spent 210 instead of 100. If nobody shares the bill, **its** rational choice is to build only for itself, and reuse does not happen, however good the technology.

The economist and political scientist Elinor Ostrom spent decades studying how groups look after shared resources, such as irrigation water and fishing grounds, with no single owner and no market. In her Nobel lecture she summed up the features of the arrangements that lasted, which were absent from those that failed [@ostrom2009, p. 422]. A computer service is not a river: using it does not deplete it in the same way. The platform around it, with limited capacity, attention and on-call cover, is a closer match. The reading below is this lesson's.

| Feature of lasting arrangements | Question for the owners of services |
|---|---|
| Clear limits on who uses it | Do we know which channels consume each service? |
| Costs in proportion to benefits | Do heavier users pay more, or does the owner carry it all? |
| Those affected take part in the rules | Does the counter have a vote on the notice period? |
| Monitoring by users or by those who answer to them | Is the measure visible to everyone? |
| Graduated sanctions | Does the first excess bring a warning or a block? |
| Fast, cheap, local conflict resolution | Is a disagreement settled in ten days? |
| The right to organise | Do senior managers respect what the group decided? |
| Nested layers | Does what is local stay off the group's agenda? |

A review of over one hundred studies, which she cites, tested the list. Two thirds of them confirmed that robust arrangements have most of these features and that failed ones do not. Among the rest, some authors found the list too rigid [@ostrom2009, p. 422-423]. Use it as a script of questions, not as a pass list. The second row tends to be the most uncomfortable, and ways of sharing cost between areas are in [aula:showback].

## Brazilian law asks for a single source and allows a familiar exception
Brazil's Digital Government Act, of 2021, deals with this subject without using the acronym SOA. It applies to the federal government. A city council comes in when it adopts the act through a rule of its own [@lei14129, art. 2]. Three passages speak to this lesson.

**A replica is an exception, and needs a reason.** Whoever provides digital public services must eliminate the replication of data records, except for performance or security [@lei14129, art. 24, V]. It is almost the reservation made by Saltzer, Reed and Clark: the version in the middle is acceptable as a performance improvement. The act speaks of **records**, not of rules. Extending the care to a copied rule is this lesson's reading.

**A person can check.** Anyone may verify whether their data in the reference registers is right and complete, and follow who has accessed it [@lei14129, art. 40]. A bus that introduces itself to every system with its own password makes that answer impossible.

**Each body pays for its own adaptation.** The cost of adapting systems and databases for the exchange falls on each body [@lei14129, art. 41]. The rule is clear and leaves the problem of the earlier sum standing: the owner of the service in most demand pays alone for what benefits everyone. The decree that details who answers for each piece of data is the subject of [aula:donos].

## Controlled or market: choose by subject, not for the whole house
The OASIS architecture describes two regimes of governance and says that the balance may differ by category of use [@oasis2012, p. 83-84]. At the council, the difference becomes concrete.

| Subject | Regime | Why |
|---|---|---|
| Working out the fee, saying who is exempt | Controlled: one service only | Two answers harm someone's rights |
| Identifying the resident | Controlled, with double care | The error spreads to all the others |
| Turning an address into a point on the map | Market: two services may live together | The divergence is small, and competition improves both |
| Sending a notice by message | Market | Channels have different needs |

The criterion in the table is this lesson's: **what happens to a person if two services disagree?** If they lose a right, some money or a service, duplication is forbidden. If they only notice a different tone in the message, duplication is a cheap way of learning. Governing everything with the rigour of the first case spends the patience that will be needed for it.

## Changing without breaking has a condition that can be written down
When Finance publishes version 2, those who use version 1 need to keep working. The condition has two sides.

::: teorema A safe swap for those who already consume
Let $A_1$ be the set of requests that current consumers send and $R_1$ the set of answers they know how to handle. A new provider accepts the requests $A_2$ and returns, to the requests in $A_1$, answers in $R_2$. It breaks nobody if $A_1 \subseteq A_2$ and $R_2 \subseteq R_1$, provided the meaning of each request and each answer is preserved.
:::

::: demonstracao
Take any request from a current consumer. It is in $A_1$, therefore in $A_2$, and is accepted. The answer is in $R_2$, therefore in $R_1$, and the consumer knows how to handle it. As the meaning was preserved, the consumer handles it the right way. The request was arbitrary, so the argument holds for all.
:::

In words: the provider may become **more tolerant** in what it receives and **more restrained** in what it returns. Adding a new answer, such as "partly exempt", violates the second condition, even though it looks like an innocent addition. The rule is the same as for substituting types, covered in [aula:substituir], and the planned retirement of an old version is part of [aula:versaodesign].

The first condition is usually respected in practice. The second, much less. Daniele Romano and Martin Pinzger compared successive versions of four real public services, among them 22 versions of Amazon EC2. Deleted elements were close to 4% of the changes in EC2, 12% in one FedEx shipping service and 6% in another. The authors read this as care not to break clients. And, among the **modified** elements, some 92% were data types [@romano2012, p. 6-7]. The door stays, and what changes is what goes through it.

The detail lies in the lists of permitted values, such as "pays" and "exempt". In the shipping rates service, within the types that changed, 1,141 values were added and 702 removed, 83% of all the changes [@romano2012, p. 7]. Each value added to an answer is a "partly exempt". Each value removed from a request is a question no longer accepted. The study does not separate requests from answers, so it does not say how many clients broke. The authors think the FedEx services are more likely to break clients than Amazon's, which grows by adding operations [@romano2012, p. 6]. Four services are few for a generalisation. For the contract sheet the message still holds: write down what the channel must do with a value it does not know.

## Testing what is not yours
A contract is worth only what can be verified, and there is a cost here that plans forget. Whoever consumes depends on a service that is not finished yet, that changes or that is down on the day of the test.

The second Delft case shows it happening. The project had no control over the other teams' deliveries. Operation names, addresses and functions changed several times, and not always with a warning. People began to write stand-ins that imitated the missing service, and the delay was a couple of weeks [@nasr2011, p. 21]. In the first case, tests were already done this way, without the real systems behind them [@nasr2011, p. 13].

The imitation solves the waiting and creates a risk: it answers what **the consumer** imagines. If the imagination is wrong on the second floor of the contract, that of meaning, everything passes the test and fails on opening day. Two practices reduce the risk. The owner publishes the examples, with question and answer, and the stand-in is built only from them. And the same examples run against the real service every night.

The authors also report that, among the studies they reviewed, one migration pilot spent two to three times more effort on testing than on wrapping the old code as a service [@nasr2011, p. 3-4]. It is a single pilot, cited by another study. As an order of magnitude for a budget, it is already useful: if the proposal has no line for tests between teams, it is incomplete.

## Three governance functions, with people's names
The ninth line, which nobody wrote in the record, would be "who decides when we disagree". OASIS's separation of leadership, governance body and management becomes a small table at the council.

| Function | At the council | Decides | Does not decide |
|---|---|---|---|
| Leadership | The four heads of department, twice a year | That every service has an owner and a notice period | The content of each contract |
| Governance body | Four service owners, one hour a month | Common rules, exceptions and tie-breaks | Each department's business rule |
| Management | Raul and the bus team | Technical details and the measure of compliance | Whether the rule is good |

One limit in the original text applies to the case: setting rules guarantees nothing if compliance cannot be measured, and the measure has to be visible to all the participants [@oasis2012, p. 81]. A measure that fits on the wall: how many services have an owner, how many have an old version with an end date, how many changed without notice this quarter.

# quebre
## The copied rule is a measured defect outside the council too
The case of the two ages is invented. The problem is not. At the University of Brasília, Everton Agilar's dissertation starts from a computing centre where the same business rules were written in several systems. The effect described is rework and a higher chance of failure when the versions do not match [@agilar2016, p. 4]. A single student support system lived in three versions, with 16,087, 11,078 and 9,558 lines of code [@agilar2016, p. 86].

The answer in that work was to put the rules in a layer of services and create a bus for them. Four years later, another dissertation at the same university studied that bus in use. It starts from a familiar scene: a person signs in, clicks on the menu and nothing appears, because the screen works and the service behind it does not [@santos2020, p. 6]. The author recalls the risk described in the literature, that a bus can be a single point of failure [@santos2020, p. 21]. And he justifies watching the piece, because the failure of a central resource, such as authentication, could prevent entry to the applications [@santos2020, p. 68]. Read together, the two pieces of research are the council's case at full size: the copy of the rule leaves, and the dependence on the middle arrives.

## How much of the promise arrived
Nils Joachim's thesis, defended in Bamberg in 2012, is the most careful study we found of what SOA delivers. He sent questionnaires to 955 people responsible for architecture in German service companies and received 174 replies, 18.2% [@joachim2012, p. 18]. For measuring benefits, 162 were complete enough [@joachim2012, p. 28].

The starting picture is poor. The thesis cites a Forrester survey of the 2,000 largest companies in the world: 84% said they were using SOA or about to, 12% achieved the intended benefits and 55% fell short or struggled to get them [@joachim2012, p. 6 and 72]. The report is paid for, and we know it only through the thesis.

Joachim's own data are less gloomy and more precise. More SOA goes with more of all six benefits measured. The size of the effect is what disappoints those who bought a revolution.

| Benefit | Strength of the link (β) | Extra variation explained by SOA |
|---|---|---|
| Monitoring processes | 0.417 | 15.7% |
| Agility | 0.353 | 11.6% |
| Processing from start to finish with no intervention | 0.329 | 9.9% |
| Integrating with other companies | 0.240 | 5.4% |
| Data quality | 0.233 | 4.8% |
| Cutting cost | 0.195 | 3.2% |

Source: [@joachim2012, p. 128]. The β is a standardised coefficient, running from near zero (no link) to near one. Notice the order. The benefit most promised in sales, cutting cost, comes last. The author adds that flexibility can be achieved without SOA [@joachim2012, p. 28].

::: limite What these numbers let you claim
They are answers from one person per company, on an opinion scale, in one country, at one moment. The study shows association and does not prove cause. The thesis itself admits that it could not get values in money: the questions about cost drew few answers [@joachim2012, p. 41].
:::

Another survey, with 108 organisations, reaches a compatible picture: those that implemented SOA reported better integration between applications and faster connection with partners, and support from top management was the factor that most helped implementation [@boh2010].

## The new committee gets in the way, and well-kept services help
Here is the result that most contradicts the manual. Joachim, Daniel Beimborn and Tim Weitzel tested seven governance mechanisms in 81 organisations that used SOA. The question: which of them go with reuse?

```svg alt="Bars of the link with reuse: service management 0.48; standards 0.27; training 0.15; new decision body minus 0.38; the other three have no significant link" legenda="To the right of the line, the mechanism goes with more reuse. To the left, with less. 81 organisations, in the model without modularity. Data from Joachim (2012), p. 241; drawing by this lesson."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">link with reuse (β)</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#e6edf3">Service management</text><rect x="262" y="44" width="77.12" height="20" fill="#34d399"/><text x="345.12" y="59" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0.48</text><text x="14" y="92" font-size="15" text-anchor="start" fill="#e6edf3">Standards</text><rect x="262" y="78" width="43.36" height="20" fill="#34d399"/><text x="311.36" y="93" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0.27</text><text x="14" y="126" font-size="15" text-anchor="start" fill="#e6edf3">Staff training</text><rect x="262" y="112" width="24.32" height="20" fill="#34d399"/><text x="292.32" y="127" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">0.15</text><text x="14" y="160" font-size="15" text-anchor="start" fill="#a9b7c6">Development process</text><rect x="262" y="146" width="19.04" height="20" fill="#64748b"/><text x="287.04" y="161" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">0.12</text><text x="14" y="194" font-size="15" text-anchor="start" fill="#a9b7c6">IT and business talk</text><rect x="262" y="180" width="2" height="20" fill="#64748b"/><text x="269.6" y="195" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">0.01</text><text x="14" y="228" font-size="15" text-anchor="start" fill="#a9b7c6">Work across units</text><rect x="257.04" y="214" width="4.96" height="20" fill="#64748b"/><text x="268" y="229" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">−0.03</text><text x="14" y="262" font-size="15" text-anchor="start" fill="#e6edf3">New decision body</text><rect x="201.2" y="248" width="60.8" height="20" fill="#fb8b8b"/><text x="268" y="263" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">−0.38</text><path d="M262 34V278" stroke="#a9b7c6" stroke-width="1.5"/><text x="14" y="300" font-size="15" text-anchor="start" fill="#a9b7c6">grey: no significant link</text></svg>
```

Creating a **new** decision body for SOA came out with a negative sign, −0.38. Having clear **service management** processes, with an inventory, versions and people responsible, was the strongest, 0.48. Standards came next, 0.27, and staff training helped a little, 0.15. The mechanisms explain 48.7% of the variation in reuse, against 6% for the company's characteristics alone [@joachim2012, p. 240-241].

The authors offer an explanation that anyone in a public office will recognise. The new committee is usually **added** to those that already existed. More people have to agree, everything takes longer, and departments start hiding initiatives to avoid going through it [@joachim2012, p. 243].

A footnote in the thesis asks for some restraint in the reading. In the two groups the author compared, those who had recently started and those with five years of SOA, close to 90% gave the creation of new bodies a mark from 1 to 3, out of 5 [@joachim2012, p. 243]. In other words, few companies really had a strong new committee, and the negative sign rests on differences between "none" and "a little".

::: debate So is it better to have no central team?
**Joachim and colleagues** answer that it is best to use a body that already works and to invest in managing the services.

**Nasr, Gross and van Deursen**, in the Delft research, followed two organisations from the inside and recommend the opposite: in both cases, a coordination centre was beneficial [@nasr2011, p. 24].

**The two can be reconciled by reading the details.** In the second Delft case, the centre was created and did not work. The people assigned had other projects and gave them priority. It improved only when management freed their time [@nasr2011, p. 18]. In the first, the centre worked because it was seen as independent and had a method in which the units took part [@nasr2011, p. 11]. What the German research measures as a "new body" includes both kinds, the one with time and the one with only a name.

**This lesson's reading:** ask what the centre **does** during the week. If it looks after the inventory, the versions and the notices, it is on the side of 0.48. If it only approves, it is on the side of −0.38.
:::

The two studies have opposite limits. One has many companies seen from afar. The other has two seen up close, in projects run by a consultancy, with names changed for confidentiality. And neither organisation had finished the migration when the report was written. The authors say that it was not possible to know whether cost and flexibility had improved [@nasr2011, p. 23].

## The good number needs reading too
It would be weak to distrust only the bad stories. The MITRE review brings a favourable case: the insurer Guardian Life created about 60 services in 28 months, 50 of them used by the three main systems, with savings of 30% in the development budget [@pizette2009, p. 3].

It is an impressive result, and three questions help in using it. **Thirty per cent compared with what?** With the year before, with what was expected or with what would have been spent without the services? The text does not say. **Who measured it?** The case arrives through a chain of citations, not through an audit. **Why did it work?** The services supported three systems of the same company, tied to the same insurance business. It is the most favourable setting for reuse, with a single owner of the bill. The council, with four owners, does not inherit the number.

The same ruler applies to Joachim's table and to the 0.48 for service management. None of them is a promise for your organisation. They are reasons to measure in yours.

## Credit Suisse: the numbers of an early mover
The best documented case of successful SOA is the Swiss bank's, told almost always by people from the house. Read it with that discount.

In 2006, two of the bank's architects wrote that there were about a thousand services, called 15 million times a day, and 19 application domains that talked through a bus. Every screen fetched data from the mainframe through services [@hagen2006]. In 2008, a technology management magazine recorded 2,200 services, some 200 applications and four billion calls a year [@klostermeier2008].

::: exemplo Checking two numbers that seem to clash
Fifteen million a day, every day, would give 5.5 billion a year in 2006, more than the four billion of 2008. Did services double while use fell? If the first number refers to **working days**, with 250 in the year, the sum becomes 3.75 billion, and the two sources agree. Neither text says which it is. Before quoting a volume in a presentation, ask: per day of what?
:::

The most useful thing the bank tells is not the volume. It is what hurt. By 2008, the standard chosen ten years earlier had lost its vendors, and people entering the profession no longer knew it. The bank was building a new infrastructure beside the old one. And, in rolling it out to other countries, the difficulties were more about organisation than about technique [@klostermeier2008]. The contract outlived the technology that carried it. It is the best argument for keeping the two apart.

The same report includes, almost in passing, the council's Tuesday at the size of a bank. If the common infrastructure goes down, the journalist writes, within three seconds every alarm lights up, because almost all services stop together: from the cash machine to the counter and the stock exchange system [@klostermeier2008]. It is the "every" column of the outage program. Ten years of well-governed SOA did not remove that effect. Whoever chooses the common point also chooses to invest so that it does not fall.

## Estonia: governance at the centre, traffic at the edges
What if the council took the traffic out of the middle? Estonia has done it since December 2001, with a data exchange layer called X-Road. At the end of 2016 it connected 975 organisations, with 1,789 services from 246 providers and about 575 million transactions a year, in a country of 1.3 million people [@freudenthal2017, p. 2].

```svg alt="A central authority sends signed configuration to the organisations, along dashed lines. Requests go directly from one organisation to another" legenda="The dashed purple is governance. The green lines are traffic. Look for a green line through the centre: there is none. The names of the organisations are examples from this lesson."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><rect x="110" y="14" width="180" height="58" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Central authority</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">register and policies</text><path d="M150 72L71 166" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5" fill="none"/><path d="M250 72L329 166" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 5" fill="none"/><text x="200" y="118" font-size="15" text-anchor="middle" fill="#c084fc">signed</text><text x="200" y="138" font-size="15" text-anchor="middle" fill="#c084fc">configuration</text><path d="M128 192H270" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.4s" repeatCount="indefinite" path="M128 192H270"/></circle><path d="M128 290H270" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-3.2s" repeatCount="indefinite" path="M128 290H270"/></circle><path d="M128 206L270 276" stroke="#34d399" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M128 206L270 276"/></circle><rect x="14" y="170" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="71" y="198" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Tax office</text><rect x="272" y="170" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="329" y="198" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Hospital</text><rect x="14" y="268" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="71" y="296" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">School</text><rect x="272" y="268" width="114" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="329" y="296" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Council</text><text x="200" y="336" font-size="15" text-anchor="middle" fill="#34d399">requests go direct, signed</text></svg>
```

A central authority keeps the register of members, the list of accepted certifiers and the policies. Messages **do not go through it**: they travel directly from one organisation to another, through a standard security server that each one installs. Messages are signed and time-stamped [@freudenthal2017, p. 3-4].

Compare this with the council's Tuesday. The lesson's three roles are still there, and the arrangement is different. The service decides at the edge. The transport is spread over hundreds of identical pieces. Governance is what stayed at the centre. If the central register stops for a while, those who already hold the signed copy of the configuration have something to carry on with. That last sentence is this lesson's deduction from the design, not a result measured in the article. And it has a limit: the validity of certificates has to be refreshed from time to time, within a period set by the authority [@freudenthal2017, p. 5]. The authors come from the company that developed the system, which calls for care with the tone more than with the register's data.

There is a price too. Each organisation has to run its own server, and asking that of a small health centre is different from asking it of a ministry.

Would it work in Brazil? In 2021, Kelson de Almeida built a prototype with X-Road at the Federal University of Paraíba, imitating an application for Auxílio Emergencial, the country's pandemic emergency payment. The modules played the parts of the bank, the revenue service, social security and the Ministry of Labour, with fictional people, and the answers arrived at once [@almeida2021, p. 61-63]. The trial shows that the pieces fit together. It ran in a local environment, and the author himself leaves for later the load tests and what to do when communication fails [@almeida2021, p. 73]. Those are the two questions of Tuesday at 2 pm.

## The United States: the middle delivered, and nobody checked whether the answer was any use
The American health law of 2010 created an almost perfect case for this lesson. To know whether a person is entitled to a subsidy, the government has to consult the tax authority, Social Security and Homeland Security. The agency responsible built a single point of connection to those sources, the *data services hub*.

Congress's audit office, the GAO, examined the first enrolment period, which ended in March 2014. The agency did not track whether the queries brought useful information. For the operation of the hub, both results, "here is the data" and "I do not have the data", were valid, and nobody told one from the other [@gao2016, p. 10]. At the tax authority alone, income or family information was missing for queries that represented about 30.7 million people [@gao2016, p. 12].

Outside, the effect was large. About 431,000 applications, with 1.7 billion dollars in subsidies, still had unresolved inconsistencies in April 2015, months after the end of the year of cover. They were some 34% of the inconsistencies [@gao2016, p. 17]. In a test with fictitious applications, 11 out of 12 were approved [@gao2016]. The auditors warn that this test is illustrative and cannot be generalised.

Read it through the three roles. The **transport** was correct, and even virtuous: by design, it did not keep personal data [@gao2016, p. 10]. The **services** answered what they were asked. What was missing was someone with the task of looking at the whole and saying: "answers are arriving, and a third of the inconsistencies are still open". That was a governance task.

The lesson for the council's dashboard: **delivering a message is not the success of a service**. Measure the two separately. The owner of the promise answers for the second.

## Three portraits of Brazil
**The technology ran ahead, and the business did not follow.** Claynor Mazzarolo's thesis, at the University of Brasília, applied a maturity model to the SOA programme of the Ministry of Health in 2011, 2012 and 2014. The domains of architecture, information and technology advanced, with significant investment. The strategic ones did not keep up. The conclusion is that the programme was technical and operational, without proper business sponsorship [@mazzarolo2015, p. 124-125]. It is a single case, assessed with a 12-hour questionnaire created by the author himself [@mazzarolo2015, p. 108], with questions that changed between rounds.

**The federal data exchange layer grew, and the tie-break was missing.** The Conecta gov.br programme publishes data services among federal bodies. An audit by the Office of the Comptroller General, reported in January 2026, counted 2,536 integrations between 2020 and 2024. In the catalogue it found 86 services, of which 47 had at least one body using them and 25 had a recorded integration with digital services for the public [@grossmann2026]. That is 55% and 29%. And about 85% of the integrations were concentrated in three registers: personal taxpayer numbers, company numbers and postcodes [@grossmann2026].

**The reading of reuse changes with the question.** By volume, the programme is a success. By catalogue, almost half had no recorded take-up on that platform. The body responsible explained that many prefer to publish or consume outside it [@grossmann2026]. Both can be true, and only whoever keeps the inventory can say. The audit also pointed out that no working forum existed to settle conflicts between those who ask for data and those who hold it [@grossmann2026]. It is the line that was missing from the council's record. The bill nobody wants to split appeared as well: the central body avoided discussing how to share the cost, for fear of slowing take-up, and the auditors saw a risk to continuity in that [@grossmann2026]. It is Finance's 210 against 100, on a federal scale. We know the report through the news article, because we did not find an official copy that would open. The federal rule changed in December 2026, and the lesson that covers it is [aula:donos].

## The open standard did not guarantee that the pieces would talk
If everyone follows the same standard, does everything fit? Kevin Bierhoff, of Carnegie Mellon University, and two colleagues from Accenture described, in a 2007 paper, the tests of an internal project on platforms from several vendors. They found three causes of misfit: each vendor adopted the standards at its own pace, each adopted different **parts** of the same standard, and the standards depended on one another [@bierhoff2007, p. 4-5].

The example of reliable delivery is almost a parable. One specification became an official standard when another already existed, better and incompatible. Vendors had to choose between the official one and the good one, and buyers paid for the difference [@bierhoff2007, p. 4].

Cesare Pautasso, Olaf Zimmermann and Frank Leymann help to explain where the sense of weight came from. They compared, decision by decision, full web services and the REST style. The two differ in the number of decisions to be made and in how many alternatives each one offers. The perceived complexity came from the freedom of choice [@pautasso2008]. For basic, one-off integrations, they recommend REST. For advanced quality of service demands, full web services.

## The 2009 obituary and what it really said
In January 2009, Anne Thomas Manes, an analyst at the consultancy Burton Group, published the obituary of SOA on a blog. The title went round the world, and the argument much less so. On the same day she told a journalist what she had seen: millions invested, systems that were no better and, in some cases, higher costs and longer projects. The few cases with spectacular results had carried out a broad transformation of the technology area, instead of putting interfaces on top of applications. And the conversation had moved from architecture and services to buses [@krill2009].

The end of the text is almost never quoted. According to her, the word was dead, and the need for a service-oriented architecture was stronger than ever. The success she gave as an example was an engineering company that did not even use the acronym [@krill2009]. A review by MITRE, written for public bodies in the United States in the same year, warned that SOA is neither a cure-all nor something that can be purchased [@pizette2009, p. i].

The criticism by James Lewis and Martin Fowler, in 2014, belongs to the same family: complexity hidden in the bus, initiatives of many years that cost millions and delivered no value, and central governance that prevents change [@lewisfowler2014]. A 2019 review of practitioner and academic sources named the first defect, misuse of the bus: placed as a single centre, it becomes a bottleneck of the architecture **and** of the organisation [@neri2019, p. 8].

## Who loses when the rule leaves its place
The research measures reuse and agility. Hardly any of it asks about Celeste. A wrong automatic answer about an exemption hits those least able to contest it: those who do not keep the screen, those who cannot come back on Thursday, those who believe that the computer knows.

Brazilian law gives her two points of support. The LGPD, the data protection law, grants the right to ask for a review of a decision made solely by automated processing of personal data that affects her interests, and requires the criteria used to be explained [@lgpd2018, art. 20]. Meeting that requires knowing **which rule** answered. With two copies, the council does not even know what to explain. How the law applies to a real case is for a lawyer or the person in charge of data protection to say.

There is also a redistribution of power between teams. Whoever runs the middle gains sight of everything and starts to be consulted about everything. Whoever knows the rule loses the final word without being told. In the second Delft case, technical staff resisted for fear that their knowledge would no longer be needed [@nasr2011, p. 25]. Calling that resistance to change is lazy. It was a correct reading of the risk, and it improved when someone explained what would happen to each person.

## The two-day favour that became a rule in the middle
Nobody decides to put a business rule in the bus. Somebody helps somebody. This story is invented and takes place in a federation of 22 campsites, with bookings in a shared system.

**September.** Cleide coordinates the coastal campsites and asks the Bookings team for a new requirement: on public holidays, a minimum of two nights. Adauto, who owns the availability service, answers sincerely: "it goes in the queue, six weeks". The holiday is in four.

**Two days later.** Wanda, who runs the bus, hears the complaint over lunch. She can do that in the bus itself: if the campsite is on the coast and the date is a public holiday, refuse a single night. It is ready the same week. Cleide sends flowers.

**By January.** There are nine favours. Each needs about four hours of care a month, 36 in all, which Wanda does after hours.

**Carnival.** Adauto publishes an official rule in the service: in the week of a holiday, pitches left over may be sold for a single night. He tells the channels. He does not tell Wanda, because he does not know that he should. For three days, 132 families receive two answers: the service says there is room, and the middle refuses, on an old condition that nobody remembered any more.

### Who gained from each favour
Look for the person who behaved badly. Cleide had four weeks and a queue of six. Adauto takes requests in order, because he had been criticised for serving friends first. Wanda saw a problem she knew how to solve.

But everyone received something for not speaking. Cleide received the rule without negotiating priority. Adauto received a shorter queue, and even presented it as an improvement. Wanda received what her job does not give: the bus is noticed only when it falls over, and the favours made her well liked. Her review that year said "indispensable".

Kan Ouyang and colleagues measured that return. In 89 groups from a telecommunications company and two kindergartens in China, with 362 people, those who gave more favours than they received had **more** status among colleagues three months later, in part because they seemed more competent [@ouyang2018, p. 18 to 20 and 24 to 26 of the manuscript]. The authors warn that cause cannot be settled, and that they did not measure the size of the favours [@ouyang2018, p. 31 of the manuscript]. Nor did they measure what concerns us here: what a favour does to the system of someone who was **not** in the conversation. That part is this lesson's reading.

The study changes the tone of the advice. Telling Wanda "stop helping" means asking her to give up the only thing that made her visible.

### Three ways out, and who loses in each
Pulling out all nine rules on one day would clean up the design and break nine agreements that the campsites consider theirs. Leaving things alone means waiting for the next holiday. Returning one a month, the worst first, would take nine months, and it only works if the cause changes too: the six-week queue.

They took the third way out, with a condition. Adauto set aside one day a week for requests from outside, with a limit: whatever fits in a day goes in the following week. The price is arithmetic. A project of his that needs ten weeks now takes 12.5. He asked the federation's management whether that was acceptable **before** promising it, and the reply took a while. The request day does not cover everything either: a favour worth three weeks of work stays in the queue, and Cleide was told so.

Wanda asked that the removal should not be described as cleaning up a mistake. The note to the campsites said: "the rule that Wanda created in September saved the holiday. It now moves to Bookings, with the team that looks after the dates". She became the person who reads every new request and says whose it is. She still gets thanked, less often. She said she misses it.

::: exercicio Help without keeping the rule
You look after integrations for a library network. A colleague asks: "can you put it in the middle that a reader with a fine cannot reserve? It is ten lines. The Loans team can only do it in a month, and the festival is next week." Write the reply, in up to six sentences.
:::
::: solucao
One version: "I can write the ten lines, and the problem with them comes later: when Loans changes the fine, my copy will refuse the wrong people. Let us go and talk to Sílvia, from Loans, now. The question is whether a small version fits before the festival. If it does not, I will do it in the middle with her written authorisation, an alert at each refusal and a day to leave, 30 June. If she says the rule is wrong, I will not put it in. Who tells the festival people, you or me?"

**Marking, from 0 to 5.** Says what happens when the owner changes the rule (1). Takes the request to the owner, rather than only refusing (1). Has a way out for real urgency (1). That way out has the owner's authorisation, a signal and an end date (1). Accepts that the owner may say no (1).
:::

**One step up.** A principal counts how many rules live in the middle and treats each one as a request the owner could not meet: it is a map of the queues. A director reviews her own praise. In the same year she rewarded Adauto for a short queue and Wanda for being indispensable, without noticing that they were the same story.

# agora
## A script for Monday
Choose **one** piece of information that has already caused an argument between two areas. Do not start with the whole catalogue.

1. **Find the copies.** Search for the rule by the number it uses ("65", "2%"), not by its name. Note every place where it appears.
2. **Ask who the owner is.** The right answer is a person's name. "The system" and "IT" do not count.
3. **Write the half page.** Use the contract sheet from "Line by line". The "it does not" field is mandatory.
4. **Measure the fear.** If the copy exists for speed, measure how long the call to the owner takes before you argue.
5. **Switch one consumer.** The lowest risk first. Compare the answers from the copy and the owner for two weeks and keep the differences.
6. **Mark the end of the copy.** A date, a person responsible and what happens if someone still uses it.
7. **Agree the tie-break.** One sentence: "if we disagree, so-and-so decides within ten days". Use a group that already meets.

Step 7 follows the German research: using a body that works paid better than creating another. Stop here and see whether the following week hurt less. Only then think about a piece in the middle.

**When not to use this script.** With a single consumer, a plain contract between two people is enough. With a single team, owner of both sides, a shared library costs less; see [aula:monolito] and [aula:modular].

## Which arrangement suits your situation
The table sums up the lesson as decisions. Read it row by row and stop at the first one that describes you.

| Situation | Start with | Leave for later |
|---|---|---|
| One team, one system | Modules with a clear boundary | Services and a bus |
| Two or three owners, few pairs in use | Contracts and direct links | A piece in the middle |
| Many owners, old formats, too many pairs | Contracts, a common format and transport with no rules | A centre of excellence |
| Independent owners, sensitive data, the scale of a country | A central authority and traffic at the edges | A single bus |
| A bus full of rules | Giving one rule a month back to its owner | Changing the product |

The third row is the council. The fourth is Estonia. The fifth is the most common situation in companies that bought the platform first, and the most thankless, because nobody praises a rule that went back home.

## How to talk to the person who copied the rule
Raul hid nothing. Walking into the room with "who authorised this?" ends the conversation, and the next copy will be made in silence. An order that tends to work better, suggested by this lesson:

1. **Give thanks for the reason.** "The website was slow and you fixed it. Was the slowness real?"
2. **Show a person.** "Celeste received two answers." A concrete case takes the matter out of the field of opinion.
3. **Ask what he fears.** Almost always it is being blamed for the slowness again. Agree who answers for it now.
4. **Measure together.** The tenth of a second in our case changed more minds than any argument.
5. **Record the exit, not the blame.** "From the 12th, the exemption comes from Finance. If it takes over 1 second, Finance is told."

If the copy exists because the owner does not answer requests, the repair is on her side. A rule in its right place, in an area that does not respond, is still a problem for whoever is at the counter.

## Exercises
::: exercicio 1. The honest sum
A cooperative has 3 channels and 6 systems. Only 8 of the 18 pairs are in use. How many connections does the common point save in the sales sum and in the honest sum? What do you recommend?
:::

::: solucao
In the sales sum: $18 - 9 = 9$. In the honest one: $8 - 9 = -1$. The common point adds a connection. Recommend direct links with the **same** contract sheet, and redo the sum when new uses appear. If the 8 pairs use very different formats for the same data, agreeing on meaning is worth it even without a bus.
:::

::: exercicio 2. Envelope or letter
Classify each task requested of the bus: (a) refuse messages larger than 2 MB; (b) fill in the postcode from the street; (c) refuse requests from people in debt; (d) change the date from DD/MM/YYYY to YYYY-MM-DD; (e) send requests from older people first.
:::

::: solucao
(a) Envelope: size does not depend on meaning. (d) Packaging: the same date, written another way. (c) Letter: it is a Finance rule, with a law behind it. (b) Borderline, closer to the letter: a street name shared by two districts needs interpretation, and the error stores a false address; it should be a Records service. (e) It depends on where the decision is. If the channel already marks the priority in the header, following a rule written by the owner of the counter service, the bus is obeying the envelope. If it opens the letter to read the age, it has decided.
:::

::: exercicio 3. Is the swap safe?
Version 1 of "Work out fee" receives a record number and a date, and answers "pays" or "exempt". Version 2 also accepts a request with no date, which it takes as today, and answers "pays", "exempt" or "under review". Apply the safe swap theorem. Repair version 2.
:::

::: solucao
The old requests are still accepted: $A_1 \subseteq A_2$. The answers are not contained: "under review" is in $R_2$ and outside $R_1$. An old channel may treat the unknown answer as an error or, worse, as "pays".

Two defensible repairs. In the first, version 2 returns "under review" only to those who declare that they can handle it, and answers the others as before. In the second, "under review" becomes a new operation, and the old one stays intact. Telling everyone to update on the same day also works on paper, and goes against the reason for having a contract between different owners.
:::

::: exercicio 4. The shared cause
In the failures program, the standby leaves 1.76 hours a year with nothing. How much of that comes from the shared cause? And what if, instead of a standby, the council spent money to reduce the shared cause from 20% to 5%?
:::

::: solucao
With unavailability $b = 0.001$ and shared cause $\beta = 0.2$: the shared part is $\beta b = 0.0002$, or $1.752$ hours a year. The part from two separate failures is $(0.8 \times 0.001)^2 = 6.4 \times 10^{-7}$, less than 0.006 hours, some 20 seconds. Almost all of it comes from the shared cause.

With $\beta = 0.05$: $0.438 + 0.0079 \approx 0.45$ hours. Applying the configuration to one machine, waiting an hour and only then applying it to the other yields more than any extra machine. The model assumes that the switch between machines takes no time, which you only know by rehearsing.
:::

::: exercicio 5. Reading a study critically
A manager read that "SOA committees reduce reuse by 38%" and wants to abolish the council's owners' group. What is wrong with the sentence? What does the study allow you to tell her?
:::

::: solucao
**The number.** −0.38 is a standardised coefficient, not a percentage drop. It means that companies one standard deviation higher on "new body" had, on average, 0.38 of a standard deviation less reuse, with the other factors held constant.

**The cause.** The 81 answers come from a single moment. Companies with reuse problems may have created committees **because of that**.

**The target.** The question was about creating a **new** body only for SOA. The owners' group may be a body that already existed.

**The context.** Service companies in Germany, around 2010.

**What to say:** "the study does not support abolishing the group. It supports checking whether it is stacked on another and whether it looks after the inventory, the versions and the notices. If its only task is to approve, let us change the task".
:::

::: exercicio 6. Qualifying question: three departments and a consultant
The fictional council of Vila Aurora has 12 systems, 6 channels and 41 pairs in use. Health and Education publish 9 services with a complete sheet. Finance has 7 services without a sheet, used by everyone. In six months there were 4 general stoppages: 2 from bus configuration, 1 from a power cut and 1 from too many calls by Education. The exemption rule exists in 3 places. A consultancy proposes replacing the bus with a product costing 1.2 million and creating a centre of excellence with 8 people. The technology director prefers to abolish the bus and connect everything directly. You have 300,000, 9 months and one opponent on each side. Write the recommendation in two pages.
:::

::: solucao
**One defensible answer: keep the bus, empty it and invest in Finance's contracts.**

*Diagnosis.* The honest sum is $41 - 18 = 23$ connections saved, and abolishing the common point would bring that work back. Half of the stoppages came from configuration: a new product would have the same cause, with fewer people who know it. The greatest silent risk is at Finance, with seven promises that nobody wrote down and the rule in three places.

*Plan.* Months 1 to 3: sheets for Finance's 7 services, with an owner and a tie-break; configuration changes in two stages; a limit on calls per channel. Months 4 to 6: removal of the two copies of the exemption, comparing answers first. Months 7 to 9: a direct connection, with the same contract, for the channel with people waiting. Governance in the directors' group that already meets.

*Money.* Most of it on freed time for Finance's people, because that is what unblocked the second Delft case. A part for rehearsing the switch to the standby machine.

*What would change my mind.* If the current vendor ends support, replacing the product comes back, at the smallest size. If over half of the changes are still waiting for the bus team after month 6, the director is right, and the traffic should leave the middle, as in Estonia.

**Another defensible answer: take the traffic out of the centre.** Each department runs a standard entry point, and the centre keeps the register and the policies. It has to explain who runs the entry points in the small departments and how to fit within 300,000.

**Marking criteria (10 points).** Separates the three roles and locates the problem in one of them: 2. Uses the pairs in use, and not 72: 1. Tells shared cause from machine failure: 1. Treats the rule in three places with a verifiable removal plan: 2. Uses the research with its limits: 1. Says what is refused and why, with respect for the two opponents: 1. Writes the review condition with a number and a date: 1. Says who ends up worse off and what will be done about it: 1. Anyone who proposes cutting the counter to reduce calls scores zero on the last point.
:::

## A small and viable research project
**Question.** Do business rules duplicated in the middle of an integration produce diverging answers, and for how long?

**Method.** In an organisation with a bus, list the transformations configured in it. Two people classify each one, separately, as envelope or letter, with this lesson's definitions, and their agreement is measured. For each "letter", look for the same rule in the owner's system and compare the dates of change in the two places, in the version history.

**Data.** Configuration and change history, with no personal data. A sample of 40 transformations is viable for a dissertation.

**Main measure.** The delay, in days, between the change at the owner and the change in the copy. The median, and the cases in which the copy never changed.

**Threats.** Only rules that someone recorded appear. The history may show the date of publication and not the date the law took effect. A single organisation does not represent the others. And whoever opens the configuration to a researcher probably already has the tidiest house.

# lembrar
## What SOA taught us, with how sure we can be of each lesson
| Lesson | Where the confidence comes from |
|---|---|
| An owner's boundary weighs more than a machine's boundary | The standard's definition, and cases in Germany, the Netherlands, Estonia and Brazil |
| A function that depends on knowledge at the edge is not correct in the middle | A design argument, with a proof for the case of the copy |
| Looking after the inventory and the versions goes with reuse | One survey of 81 companies; association, not cause |
| A new committee added to the old ones goes with less reuse | The same survey; contested by two case studies |
| SOA cuts cost | The weakest support among the six benefits measured |
| The contract outlives the technology that carries it | One long case, told by people from the house |

## Microservices: what moved and what stays the same
The interview question deserves a finer answer than "it is SOA under another name". Tomas Cerny, Michael Donahoo and Michal Trnka compared the two styles and concluded that microservices do not address every shortcoming of SOA and bring challenges of their own [@cerny2018].

With the lesson's three roles, it can be said precisely. The **transport** lost its decisions, and that was the clearest change. The **service** shrank and gained independent delivery. **Governance** left the committee and moved into tools, platform standards and agreements between teams. It changed address, and it is still work.

What has not changed is coupling through the promise. The article by Espinha, Zaidman and Gross on notice periods, seen in "Watch it unfold", has a title that sums up the matter: loosely coupled yet strongly tied. Those who consume are forced to accompany the provider in its evolution [@espinha2015]. Changing the message format does not undo that knot. The contract and the notice period do.

## What is still open
**How much of the failure was the style and how much was the purchase?** Stories of failure come from consultancies, interviews and paid surveys, with little open data. To investigate: public projects with published contracts and amendments, comparing the spending on infrastructure and on service contracts in the first year. Threat: a project that fails publishes less.

**Does governance in tools reproduce the committee effect?** The −0.38 sign came from groups of people. An automatic check that blocks changes is also a decision body, without a meeting. We did not find, in this search, a study that repeats the German measure with automated rules. Rules that can be tested are the subject of [aula:fitness].

**How can reuse be measured without fooling ourselves?** Counting services in the catalogue overestimates. Counting calls favours the chatty service. In the Brazilian case, the three counts gave 86, 47 and 25, and three registers accounted for 85% of the integrations. A better measure asks how many consumers with **different** owners stopped building the same thing, and that requires knowing what was not built.

## What would change this lesson's conclusion
A study that followed the same organisations for years, before and after, would be worth more than everything cited here about benefits. If it showed that rules in the middle do not diverge when the change is automated from end to end, with $d$ near zero, the prohibition would become a matter of preference. Until then, it has a proof in its favour and no measure against it that we know of.

## Take this with you
In front of any piece in the middle of the path, three questions: **does it carry or decide? Who owns the promise? Who breaks the tie when we disagree?** If any of them is left without a person's name, you have found the next piece of work.
