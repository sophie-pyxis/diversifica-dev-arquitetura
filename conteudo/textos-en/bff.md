# ideia
## The BFF is the half of the screen that lives on the server
The first pass said what a BFF does: it picks fields, combines and arranges. What is missing is what it **is**, and the people who created the pattern did not all answer in the same way.

Phil Calçado, who was working at SoundCloud when the name appeared, says that the team began by thinking of an API used by the application. In time they noticed something else: the BFF was part of the application [@calcado2015]. That sentence changes the conversation. If it is part of the application, then releasing the screen and releasing the BFF are the same delivery, and whoever looks after one looks after the other.

Compare four descriptions of the same pattern:

| Who describes it | What the BFF is | What that asks of you |
|---|---|---|
| Phil Calçado, 2015 | Part of the application, which happens to run on the server [@calcado2015] | The screen's team releases and supports both |
| Sam Newman, 2015 | One server per experience, tied to a screen on purpose [@newman2015] | Decide what counts as an experience |
| Microsoft, read in 2026 | A layer that handles only what is specific to that interface [@msbff] | Take out whatever serves them all |
| SoundCloud, 2021 | Several dedicated front doors, with rate limits and authentication inside [@soundcloud2021a] | A shared library and a group that reviews changes |

The first two talk about the **owner**. The third talks about the **contents**. The fourth talks about the **position on the network**. A team can meet one and miss the others. A server called `bff-mobile`, kept by a central team that works through a queue of requests, is in the right place on the network and has nothing of what Calçado described.

::: definicao BFF, in this lesson
A **BFF** is a server that meets three conditions:
1. it serves **one** experience, that is, a set of screens that change together;
2. it changes at the pace of that experience, with the people who look after it;
3. it is not the only home of a decision that another experience must also respect.
:::

The definition belongs to this lesson. The third condition is the one the first pass defended with Boa Folha's delivery charge. The next pages show how to recognise it before it fails.

## Three drawers: shared rule, channel rule and presentation
"Business rules stay in the service" is advice that almost nobody disputes and almost nobody manages to apply. Everyone agrees, and each person draws the line somewhere else. The trouble is the word "rule". A more useful definition looks at the **harm done by a difference**.

::: definicao The three drawers
Let $S$ be the state of the business (the order, the customer, the stock) and let $c$ be a channel. A decision $f$ answers something from the two of them.
- **Shared rule:** the answer must be the same in every channel. For every state $s$ and any channels $c_1$ and $c_2$, $f(s, c_1) = f(s, c_2)$.
- **Channel rule:** the answer changes with the channel because **the business decided** that it does. The channel is an input to the rule.
- **Presentation:** the answer may change with the channel without anyone gaining or losing money, a right or safety.
:::

The first two belong to the service. The third belongs to the BFF. The middle one misleads the most. "Discount in the app only" sounds like a matter for the app, because it mentions the app. It is a pricing rule, with the channel as one of its ingredients. If it lives in the phone's BFF, the counter will not be able to explain why it charges more, and the financial report will have to guess.

For each decision, ask three questions in order:
1. If two channels give the same person different answers, can somebody complain with good reason? If not, it is presentation.
2. Was the difference chosen by whoever answers for the business? If it was not, the rule is shared, and the difference is a fault.
3. If it was chosen, the service receives the channel and decides.

```svg alt="First question: does the difference harm anyone? If no, it goes to the BFF, which presents. If yes, second question: did the business choose it? If no, service, shared rule. If yes, service, which receives the channel" legenda="Work down the questions. Only one path ends at the BFF. The other two end at the service, with or without the channel as an input."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="10" y="14" width="230" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="38" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">1. Does the difference</text><text x="125" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">harm anyone?</text><path d="M240 43H281" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290 43l-12 -7v14z" fill="#a9b7c6"/><text x="264" y="33" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="290" y="14" width="100" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="340" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">BFF</text><text x="340" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">presents</text><path d="M125 72V111" stroke="#a9b7c6" stroke-width="2.5"/><path d="M125 120l-7 -12h14z" fill="#a9b7c6"/><text x="142" y="101" font-size="15" text-anchor="start" fill="#a9b7c6">yes</text><rect x="10" y="120" width="230" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="125" y="144" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2. Did the business</text><text x="125" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">choose it?</text><path d="M240 149H281" stroke="#a9b7c6" stroke-width="2.5"/><path d="M290 149l-12 -7v14z" fill="#a9b7c6"/><text x="264" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="290" y="120" width="100" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="340" y="144" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Service</text><text x="340" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">shared rule</text><path d="M125 178V217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M125 226l-7 -12h14z" fill="#a9b7c6"/><text x="142" y="207" font-size="15" text-anchor="start" fill="#a9b7c6">yes</text><rect x="10" y="226" width="230" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="125" y="250" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Service, given channel</text><text x="125" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">channel rule</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.4s" repeatCount="indefinite" path="M125 72V226"/></circle></svg>
```

Applied to the pharmacy:

| Decision | Drawer | Where it lives |
|---|---|---|
| Free delivery from 100 upwards | Shared rule | Order service |
| 5% off the first purchase in the app | Channel rule | Order service, which receives `channel` |
| Showing "Order 7" or the full number | Presentation | BFF |
| Hiding the name of the medicine in the phone notification | Shared privacy rule | Service, which says whether the name may appear |
| Sorting the picking list by shop aisle | It depends | BFF, if it is for comfort; service, if the order prevents mixing up medicines |
| Notice that the medicine needs a prescription | Shared rule | Service, which returns the requirement; the wording belongs to the screen |

The fifth row teaches the most. The same sentence falls into different drawers depending on the reason. **The drawer is not in the code. It is in the consequence.**

The test also works the other way round. If someone asks whether the BFF may **show** a rule at work, the answer is yes: a badge, a sentence, a colour, an order. Showing is not **being** the rule. The screen that writes "free delivery" because the service sent `delivery: 0` is showing. The one that writes it because it compared the total with 100 has become one more place where the rule lives.

## A pattern from 2013 with relatives from 1998
The name is recent. The problem is not.

In 1998, Armando Fox, Steven Gribble, Yatin Chawathe and Eric Brewer wrote that the devices connected to the internet varied too much in screen, bandwidth and processor. The network could not hide the difference, and adaptation would have to happen in the application. Their answer was an intermediary that transformed content along the way, in use at the University of California, Berkeley since April 1997 [@fox1998]. The argument about place is what matters here. Putting adaptation in the middle, and not in the origin server, allowed gradual adoption and shared the cost of operation.

In 2003 the W3C, which looks after web standards, published principles for pages that would work on any device. Two of them form a step. The first asks that it be possible to offer an experience that **works**. The other asks that authors be able to offer an experience well designed for that context [@w3cdi2003, principles 3 and 5]. The text was already asking where adaptation takes place: on the server, along the way or on the device.

The BFF answered with something new that is not technical. In the intermediaries of 1998, a general program adapted pages by any author. In a BFF, the adaptation is written by hand, by the people who design that screen. **What changed was the owner.**

SoundCloud says that it began in 2013, on leaving a model in which its own applications used the same public API offered to outsiders [@soundcloud2021a]. Calçado lists three annoyances of that model: the company could not offer anything exclusive to its own applications, a profile page needed many calls, and every change had to be agreed with all the clients [@calcado2015]. Only the second is about performance. The other two are about business and coordination.

This matters when you assess a BFF. Those who adopt it for speed measure milliseconds. Those who adopt it for autonomy ought to measure how long a change to a screen waits for another team. Many teams adopt it for the second reason and present the first.

## Neighbours that look like a BFF
- **Gateway.** It applies the same policy to every request: who you are, how much you may do, where it goes. The full division is in [aula:gateway].
- **Aggregator.** It combines answers from several services, for whoever wants them. It may serve three screens. A BFF usually aggregates, and not every aggregator is a BFF. How to combine with a deadline and a partial answer is the subject of [aula:comporapi].
- **GraphQL.** A language in which the client says which fields it wants. It settles the choice of fields. Who decides the delivery charge is still another question, and the part called "Line by line" returns to it.
- **The server that keeps the token.** In the browser, a BFF also stops the credential from reaching the code of the page. It is another reason for the same name, and it is in [aula:bff13].
- **Presentation model.** In 2004 Martin Fowler described an object that holds the data and behaviour of a window, without the buttons that draw it [@fowler2004]. Calçado says the team found itself writing much of that object inside the BFF [@calcado2015]. It is the closest relative: the same idea, on the other side of the network.

# imagine
## The tray misleads in two places
The hospital kitchen gets the main thing right: one recipe, several trays, and nobody touches the salt afterwards.

It misleads when it suggests that whoever sets out the tray decides nothing important. In a real hospital there is a question before the tray: **may this person eat this?** The answer depends on the patient's notes, and not on the container. In a system, that question is called authorisation. When it is left to whoever sets out the tray, each floor of the hospital comes to hold its own opinion about allergies. That was the risk that appeared in one of the cases in this lesson, with songs that had not yet been released.

It misleads again about time. The pot is one pot, and there it stands. Two BFFs that ask the same service at different hours may receive different answers, both of them right. The midday soup and the six o'clock soup came from the same recipe, and somebody may have changed the recipe at three. Equality between channels needs an owner **and** a moment.

The picture also hides who pays for the trolley. Each new tray is one more server, with releases, alarms and people on call. In a hospital, nobody opens a whole floor to serve a single dish.

# preveja
## "Two independent teams do not slip in the same place"
When someone finds the copied rule, a defence appears: these are two good teams, and if the two numbers match, the number must be right. It is a prediction about independent errors. It was tested in the 1980s, for another purpose.

At the time, critical systems used several versions of the same program, written by separate teams, and a voter kept the majority's answer. The technique assumes that the teams fail in different situations. John Knight and Nancy Leveson gathered 27 versions, made at two universities from the same specification, and ran one million tests. Each program was very reliable on its own. Even so, the cases in which more than one failed together were far more numerous than independence allowed [@knight1986].

We read the abstract of the paper. The lesson draws two consequences from it, and they are our own reading. The first: two BFFs that agree do not prove that the rule is right, because the ambiguous sentence that misled one team misleads the other too. The second is worse. The systems in that research had a voter. **Two BFFs with the same rule are two versions without a voter.** When they disagree, nobody is told. The customer is the one who finds out.

## "One cheap order and one expensive order cover the rule"
At the pharmacy, the test with 80 and 130 passed and the fault was at 100. The instinct to test "one of each kind" has a name, equivalence partitioning, and it has been measured against the alternative.

Stuart Reid compared three techniques on an avionics system of about 20,000 lines: one value from each group, values at the boundary between groups, and values drawn at random. Boundary analysis was the most effective, and neither of the others reached half its effectiveness. Eight random values per module matched the test with one value per group. Matching the boundary test would have taken around 50,000 [@reid1997].

It is one system, in one language, from the 1990s. The ranking of the techniques is what you can use. And it suits the kind of fault in this lesson: when two people read "above" and "from", they agree everywhere **except** at the boundary.

## "If the screen does not allow it, it cannot be done"
The third guess comes from those who trust their own application. The screen shows only the person's accounts, so nobody transfers to another.

Abner Mendoza and Guofei Gu examined 10,000 free and popular Android applications. They were looking for validation that existed in the application and was missing on the server. They found problematic logic in the services used by more than 4,000 of them [@mendoza2018, p. 756]. One of the cases is from a large bank in the United States. The application allowed transfers only between linked accounts, shown in a list. One of the authors tried it with two accounts of his own that were not linked, and the transfer went through. Neither the application nor the website offered that [@mendoza2018, p. 767].

The study is about application and server, and not about BFFs. The lesson carries over whole. The BFF is closer to the screen than to the data, and everything it hides still exists behind it. **Hiding is presentation. Preventing is a rule.**

# rodar
The five programs below use the pharmacy from the first pass. They run on your machine, with no network. The times and chances are invented, and serve to show the shape of the sum.

## Every copy of the rule is a chance to forget
Suppose that the delivery limit changes from time to time. Each BFF that copied the rule has to be altered. Each alteration has a small chance of not happening: the team was on holiday, the message got lost, someone thought it did not apply to the kiosk. The program works out the chance that **some** copies change and others do not.

```python rodar
def mismatch(copies, forget):
    """Chance that a change reaches some copies and not others."""
    everyone = (1 - forget) ** copies
    nobody = forget**copies
    return 1 - everyone - nobody


print("copies   one change   ten changes")
for copies in [1, 2, 3, 6, 12]:
    one = mismatch(copies, 0.05)
    ten = 1 - (1 - one) ** 10
    print(f"{copies:6} {one:12.1%} {ten:13.1%}")
```

Let $p$ be the chance of forgetting one copy and $n$ the number of copies. The channels stay equal in two cases: all of them changed, or none did. The rest is mismatch:

$$ D(n) = 1 - (1 - p)^n - p^n $$

With $n = 1$, the sum gives zero for any $p$. A single copy can only be wrong, and never **mismatched**. That is the exact gain of a single owner: it does not guarantee the right rule, it guarantees the same rule.

With two copies and 5% forgetting, one change in ten already separates the channels. After ten changes with no repair, the chance of at least one mismatch passes 60%. The calculation assumes independent forgetting and a fixed chance. In real life, a good change notice brings $p$ down, and a reorganisation pushes it up.

## The boundary is where the channels clash
This program compares the two faulty BFFs at **every** value from 1 to 200, and then asks how long it would take to find the fault by drawing at random.

```python rodar
from math import ceil, log


def phone(total):
    return total + (0 if total > 100 else 12)


def counter(total):
    return total + (0 if total >= 100 else 12)


values = range(1, 201)
clash = [t for t in values if phone(t) != counter(t)]
print("they disagree at:", clash)

miss = 1 - len(clash) / len(values)
for tests in [2, 20, 200]:
    print(f"{tests:3} drawn, find it: {1 - miss**tests:.0%}")
print("to find it 95% of the time:", ceil(log(0.05) / log(miss)))
print("at the boundary, 99, 100 and 101 find it in 3 tests")


def discounted(pence):
    """Charges 93% and rounds to the nearest penny."""
    return (pence * 93 + 50) // 100


def compare(top):
    differ = largest = 0
    for a in range(1, top + 1):
        for b in range(1, top + 1):
            per_item = discounted(a) + discounted(b)
            on_total = discounted(a + b)
            differ += per_item != on_total
            largest = max(largest, abs(per_item - on_total))
    return differ / top**2, largest


share, largest = compare(200)
print(f"rounding before or after: {share:.0%} differ,", end=" ")
print(f"by up to {largest} penny")
```

One value in two hundred. Twenty random tests almost never land on it. Three tests chosen at the boundary always do. It is Reid's result in miniature, set up to work: here we knew where the boundary was. **If you have both implementations to hand, you do not even need to know.** Compare the answers at every value, or on a large sample that includes the boundaries of each rule. Whoever disagrees gives themselves away. The technique is called differential testing, and it serves very well on the day a copied rule goes back to the service.

The second half shows a mismatch with no misreading. Both teams wrote "7% off, rounded to the penny". One rounded each item. The other rounded the total. In a quarter of the pairs of prices the result differs by one penny. Nobody got the rule wrong: the rule was incomplete. **Rounding is part of the decision**, and a service that returns finished money avoids the question.

## What is gained on the journey
The technical reason for a BFF is distance. The phone is far from the server, and the servers are close to one another. The program compares a screen that needs 1, 2 or 4 steps in sequence, on three networks.

```python rodar
SERVICE, INSIDE, ASSEMBLE = 20, 2, 5


def direct(steps, network):
    return steps * (network + SERVICE)


def with_bff(steps, network):
    return network + ASSEMBLE + steps * (INSIDE + SERVICE)


print(" steps  net  direct with BFF")
for steps in [1, 2, 4]:
    for network in [10, 100, 400]:
        d, b = direct(steps, network), with_bff(steps, network)
        print(f"{steps:6} {network:5} {d:7} {b:8}")
```

```svg alt="Time bars on a 400 ms network. One step: 420 direct and 427 with a BFF. Two: 840 and 449. Four: 1,680 and 493" legenda="The red bar grows with the steps; the green one hardly moves. With one step, the BFF loses by a little. Invented times, the same as in the program."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="12" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">400 ms network, in milliseconds</text><text x="12" y="76" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1 step</text><rect x="100" y="48" width="50.0" height="18" rx="4" fill="#fb8b8b"/><text x="158" y="63" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">420</text><rect x="100" y="72" width="50.8" height="18" rx="4" fill="#34d399"/><text x="158.833" y="87" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">427</text><text x="12" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 steps</text><rect x="100" y="114" width="100.0" height="18" rx="4" fill="#fb8b8b"/><text x="208" y="129" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">840</text><rect x="100" y="138" width="53.5" height="18" rx="4" fill="#34d399"/><text x="161.452" y="153" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">449</text><text x="12" y="208" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 steps</text><rect x="100" y="180" width="200.0" height="18" rx="4" fill="#fb8b8b"/><text x="308" y="195" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1,680</text><rect x="100" y="204" width="58.7" height="18" rx="4" fill="#34d399"/><text x="166.69" y="219" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">493</text><rect x="60" y="244" width="14" height="14" fill="#fb8b8b"/><text x="82" y="256" font-size="15" text-anchor="start" fill="#fb8b8b">direct</text><rect x="200" y="244" width="14" height="14" fill="#34d399"/><text x="222" y="256" font-size="15" text-anchor="start" fill="#34d399">with BFF</text></svg>
```

Read the one-step rows first. The BFF **loses** on every network: it adds a hop and saves none. From two steps upwards, the slow network starts to decide. With four steps and a 400 ms network, the wait falls from 1,680 to 493 ms.

The sum behind it is short. Let $e$ be the number of steps, $R$ the phone's round trip, $r$ the inside round trip and $m$ the work of assembling. The service time appears on both sides and cancels out. The BFF wins when

$$ (e - 1)\,R > m + e\,r. $$

Two consequences. With $e = 1$, the left side is zero: **for a screen that makes a single call, speed is never what justifies the BFF.** And what counts is steps, not calls. Ten requests sent together are one step. Before creating a server, check whether the screen is queuing out of habit.

This has been measured away from paper. In a master's dissertation defended in Lund, Sweden, Samer Alkhodary built three BFFs for the application of a data analytics company and compared them with the solution in use, with 300 repetitions per case. To assemble the history of an alert, on a good network, the mean fell from about 1,463 to 443 milliseconds. On simulated 3G, from 4,319 to 1,152 with the REST BFF [@alkhodary2022, p. 75-76]. On the screen that needed a single request, no relevant difference appeared between the routes [@alkhodary2022, p. 48].

::: limite Why not to promise "three times faster"
The author himself explains where part of the gain comes from. The old solution made $2N + 1$ requests, with $N$ evaluations per alert, and opened a new connection, with a new security handshake, for each one [@alkhodary2022, p. 47]. Reusing the connection and sending requests together might have taken a slice off the advantage with no server at all. The study did not measure that alternative. It is one company, one screen and one author. The direction is reliable. The size belongs to that case.
:::

## One price read at two moments
Now with a single owner. The rule lives in the service, the BFFs copy nothing, and the customer still sees one amount and pays another.

```python rodar
rule = {"version": 1, "limit": 100, "delivery": 12}
quotes = {}


def work_out(total):
    fee = 0 if total >= rule["limit"] else rule["delivery"]
    return {"to_pay": total + fee, "rule": rule["version"]}


def quote(number, total):
    quotes[number] = work_out(total) | {"valid_for": 15}
    return quotes[number]


def charge(number, total, minute):
    q = quotes.get(number)
    if q and minute <= q["valid_for"]:
        return q["to_pay"], f"rule {q['rule']}, quoted"
    new = work_out(total)
    return new["to_pay"], f"rule {new['rule']}, worked out again"


print("minute 0, screen:", quote(7, 120)["to_pay"])
rule.update(version=2, limit=150)
print("minute 5, no quote:", work_out(120)["to_pay"])
print("minute 5, with quote:", *charge(7, 120, 5))
print("minute 20, quote expired:", *charge(7, 120, 20))
```

Between the screen and the charge five minutes went by, and the delivery limit moved from 100 to 150. With no quote, the order of 120 was shown as 120 and would be charged at 132. Both answers came from the same service and were right in their own minute.

The **quote** settles this with three things: a number, the version of the rule used and a deadline. Within the deadline, what was shown holds. After it, the service works the amount out again, and the screen has to say so. Notice who decides the deadline. Fifteen minutes is a business rule: it says how long the company stands by a price. A BFF that keeps the amount in memory "to be faster" is choosing that deadline without knowing it.

## An inspector that looks for money inside the BFF
The first pass suggested looking for rule numbers during review. A small program can do the first sorting.

```python rodar
import ast

bff = """
def screen(o):
    large = o["total"] >= 100
    short = len(o["name"]) > 20
    return {"badge": large, "name": o["name"][:20]}

def other(o):
    return min(o["total"] // 100, 1)
"""
MONEY = {"total", "delivery", "discount", "limit"}


def fields(node):
    return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and n.value in MONEY}


def digits(node):
    return [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and type(n.value) is int]


def search(text, kinds):
    for n in ast.walk(ast.parse(text)):
        if isinstance(n, kinds) and fields(n) and digits(n):
            print(f"  line {n.lineno}: {ast.unparse(n)}")


print("comparisons only:")
search(bff, ast.Compare)
print("comparisons and sums:")
search(bff, (ast.Compare, ast.BinOp))
```

The first search looks only at comparisons. It finds `total >= 100` and ignores `len(name) > 20`, which is the length of a text. It misses the second function, which asks the same question with a division. Including sums catches both.

The inspector is still blind to a great deal: a limit kept in a variable with another name, a table in a configuration file, an `if channel == "app"` that changes the price. And it accuses the innocent. `total / 100` may be the conversion of pence for display. Treat each finding as a question for the review, and not as an automatic failure. How to turn a rule like this into a check in the pipeline, with written exceptions, is the subject of [aula:fitness] and [aula:cincofitness].

# linhas
## What can be proved about a single owner
"One owner, one reading of the rule" is an act of faith until someone writes down the conditions. There are few of them, and each has a known way of failing.

::: teorema Agreement by construction
Let $D$ be the owning service, which from the state $s$ and the version $v$ of the rule works out $D(s, v)$. Suppose that each BFF $i$ shows $g_i(D(s, v))$, and that the amount to pay appears in the service's answer in the field `to_pay`, written $\text{pay}$ here. If
1. all the BFFs read the same $s$ and the same $v$, and
2. each $g_i$ copies $\text{pay}$ without altering it,

then all channels show the same amount to pay, whatever other fields each one chose.
:::

::: demonstracao
By condition 1, there is a single answer $x = D(s, v)$, and all of them start from it. By condition 2, the amount shown by channel $i$ is the field $\text{pay}$ of $x$. The right-hand side does not depend on $i$. So the amount is the same for every $i$. $\blacksquare$
:::

The proof is short on purpose. The interest lies in breaking each assumption:

- **Without condition 1, in time.** The two channels read at different minutes, and the rule changed in between. That was the quote program.
- **Without condition 1, in state.** One BFF kept the answer in memory and the other read it at that moment. HTTP lets you say how long an answer is valid. Newman points out that the validity of an assembled answer has to be as short as that of the most perishable piece inside it [@newman2015].
- **Without condition 2, by arithmetic.** One BFF received `total` and `delivery` and added them. Today the sum is right.

```svg alt="The service says to pay 100. The phone and the counter copy 100. The kiosk redoes the sum, 88 plus 12, and also gets 100" legenda="A solid arrow is a copy; a dashed arrow is a sum done again. All three agree today, and only two are guaranteed to agree tomorrow."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="125" y="14" width="150" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="44" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">to pay: 100</text><rect x="14" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="64" y="153" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">phone</text><text x="64" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><rect x="150" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="153" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">counter</text><text x="200" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><rect x="286" y="130" width="100" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="336" y="153" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">kiosk</text><text x="336" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">88 + 12</text><path d="M160 64L72 119M200 64V119" stroke="#34d399" stroke-width="2.5"/><path d="M64 129l3 -14 9 10zM200 129l-7 -12h14z" fill="#34d399"/><path d="M240 64L328 119" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M336 129l-12 -4 9 -10z" fill="#fb8b8b"/><text x="64" y="96" font-size="15" text-anchor="middle" fill="#34d399">copies</text><text x="340" y="96" font-size="15" text-anchor="middle" fill="#fb8b8b">redoes</text><text x="14" y="216" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Today all three say 100.</text><text x="14" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">If the rule changes, only the first two</text><text x="14" y="261" font-size="15" text-anchor="start" fill="#a9b7c6">follow. The kiosk keeps the old one.</text></svg>
```

The third item is in the code of the first pass, on line 8: `o["total"] + o["delivery"]`. The comment beside it says that adding two ready numbers is presentation. It is right **for as long as the rule is a sum**. On the day a coupon appears that applies to the total with delivery, or a tax, the BFF's sum becomes an old copy of the rule. The phone would charge one amount, and the counter would show items and a delivery charge that do not add up to it. That is why a mature service returns `to_pay` ready, and the sum disappears from the BFF. The practical rule holds: **if the result is money that someone will pay, the BFF does not even do addition.**

The theorem also says what it does not guarantee. If $D$ is wrong, all channels show the same wrong amount. A single owner trades mismatch for a uniform error. That is easier to find, to explain and to repair. And it reaches everybody at the same time.

## The contract that takes the rule off the screen
A good many rules end up in the BFF for an honest reason: the service returned too little. The screen has to write "20 more for free delivery", the service returns only `delivery: 12`, and someone sorts it out along the way. The answer is to return the **decision and its reasons**. This example is for reading, and is not executed:

```json
{
  "to_pay": 9200,
  "currency": "GBP",
  "delivery": { "amount": 1200, "reason": "below_limit", "missing": 2000 },
  "notices": ["prescription_required"],
  "may": ["pay", "collect_in_shop"],
  "quote": { "id": "q-7", "rule": "delivery-v2", "valid_until": "2026-12-29T15:15:00Z" }
}
```

Read it field by field, by the error each one prevents:
- `to_pay` in whole pence: nobody rounds again.
- `reason`: the screen chooses the sentence without deducing the cause. The code is stable, and the wording changes freely.
- `missing`: the number the kiosk in the first pass needed.
- `may`: the actions allowed for this person, now. The screen shows or hides buttons without knowing the policy. The service checks again when the request arrives.
- `quote`: the number, the version and the deadline.

There is a limit. If the service starts returning `"text": "Only £20 to go!"`, it has invaded the screen. The phone's short sentence does not suit the kiosk, nor being read aloud. **Codes and numbers travel down. Sentences are born at the edge.**

How do you stop the service changing a field and silently breaking a BFF? In 2006 Ian Robinson proposed that each consumer write down what it expects from the provider, and that the sum of those expectations say what the provider may change without breaking anyone [@robinson2006]. The design suits BFFs well: there are few consumers, all known, all in house. Each publishes a test with the fields it uses, and the service runs those tests before each release.

## Repeating the rule on the screen to warn sooner
There is a request that seems to knock down everything this lesson has said. The person types the quantity, and the screen has to warn **at once** that the limit is three boxes. Asking the service at every keystroke is slow. The counter has a similar request: the internet went down, and the queue is still there. Both want a copy of the rule close to the person.

The way out begins by separating two things that conversation tends to mix: **defining** the rule and **checking** the rule. Defining is saying what the limit is and how it is read. Checking is looking at a request and comparing it with the limit. The distinction belongs to this lesson, and it settles a good part of the quarrel. **A rule may be checked in several places. What it may not be is defined in several places.**

When is an early check safe? Call $A$ the set of requests the service accepts and $T$ the set of those the screen lets through.

::: teorema An early warning that takes nobody's right away
Suppose that every request that passes the screen is still judged by the service. Then:
1. no request outside $A$ is carried out, whatever $T$ may be;
2. nobody loses a valid request because of the screen if, and only if, $A \subseteq T$.
:::

::: demonstracao
A request is carried out when it passes the screen **and** the service, that is, when it belongs to $T \cap A$. That set is contained in $A$, which proves item 1. The valid requests the screen stopped are those in $A \setminus T$. That set is empty exactly when $A \subseteq T$, which proves item 2. $\blacksquare$
:::

The statement belongs to this lesson, and its practical consequence fits in one sentence: **the copy on the screen may be looser than the rule, and never tighter.** If it is looser, someone gets the refusal a second later. If it is tighter, someone hears a "no" that the service never said, and nobody records it. On the day the limit rises from three boxes to four, the old screen becomes the tight one.

Three precautions follow:
- **Ask the service for the numbers used in the check.** It returns `maximum: 3` along with the product, and the screen compares. The interpretation has to come clear as well: `maximum` includes the three.
- **When in doubt, let it through.** If the screen could not read the limit, it does not make one up.
- **Record the screen's refusals.** Without that, an error on the tight side is invisible.

The counter with no internet is a harder case, because there the local answer **stands**: the customer pays and leaves. The service does not judge afterwards. It receives a fact. So the business has to decide, before the outage, what may be sold without asking, at what price and up to what amount. Boa Folha could choose to sell saline and gauze at the morning's prices and not to sell controlled medicine. That is a channel rule, written by whoever answers for the business and signed with the version of the price list used. The BFF has no part here, because the network that leads to it has gone down too. What is lost and what is gained when two parties go on working without talking to each other is the subject of [aula:cap].

## Three ways not to repeat, and what each leaves open
Once the repeated rule is found, there are three possible destinations.

| Destination | When the new rule takes effect | What can go wrong |
|---|---|---|
| Shared library | When the last BFF releases with the new version | Different versions at the same time |
| Owning service | When the service releases | One more call, one more team on call, a failure common to all |
| Configuration read by all | When the last BFF reads the value again | The value is shared and its **interpretation** is still copied |

The third row deserves care because it looks like the cheapest. Keeping `limit = 100` in one place does not cure the fault in the first pass. Both teams read the same 100. One wrote `>` and the other `>=`. **Centralising the number does not centralise the rule.**

SoundCloud considered the library and rejected it for the playlist rule. The published reason: different versions could be in use in each service, with conflicting dependencies [@soundcloud2021b]. The same company does use a library for something else. The edge capabilities of its BFFs, such as rate limits and header handling, come from an internal library whose versions reach all of them within hours, almost automatically [@soundcloud2021a].

The two decisions fit together. The difference lies in the cost of spending a few hours with two versions live. For a header, almost nothing. For the question "may this person listen to this song?", it is a leak. That gives a criterion: let $h$ be the number of hours between the first and the last BFF updated. **If two different answers for $h$ hours are acceptable, a library will do. If they are not, use a service.**

## How many BFFs
The phrase that Newman attributes to Stewart Gleadow, who in turn credited Calçado and another colleague, is "one experience, one BFF" [@newman2015]. It answers by passing the question on: what is an experience?

Newman describes two models he has seen. In one, each type of client has its own, and Android and iOS stay apart. In the other, used by SoundCloud, the two share one, because they are the same class of screen: the listener's application. The application for people who publish music had another. He prefers the first, accepts the second when the same team looks after both applications, and records that people at SoundCloud itself said they might reconsider [@newman2015]. A colleague of his suggests following the split between teams. Newman replies that teams change faster than systems [@newman2015]. Both remarks are true, and the tension is not settled by principle. What lies beneath it, the relationship between teams and boundaries, is in [aula:conway].

What you can do is measure. Take the last three months of changes to two screens and count:

| Measure | How to get it | A sign to merge | A sign to split |
|---|---|---|---|
| Shared fields | Fields used by both, divided by those used by either | Above 80% | Below 40% |
| Joint change | Changes that touched both, divided by the total | Almost all | Almost none |
| Waiting | Days one screen waited for the other to release | Zero | More than a few days |
| Risky hours | Can a failure in one bring the other down at a bad moment? | Does not matter | Matters |

The 80% and 40% cut-offs belong to this lesson, to start the conversation. They do not come from a study. The four measures also serve for undoing: two BFFs that spent three months changing together, with almost the same fields, are a single server with two on-call bills.

And there is a floor. SoundCloud says that a feature missing from the platform pushed people towards creating more BFFs: with no way of saying "this partner may reach only these endpoints", it was tempting to create a whole server for them [@soundcloud2021a]. When the reason for a new BFF is permission, limits or logging, what is missing is a function in the gateway. One server too many.

## Two screens, one server, and a table that proves both right
The four measures above can disagree with one another, and then each side quotes its own. That is what happens in a fictional chain of launderettes, with made-up people and numbers. The same BFF serves the application and the kiosk inside the shop.

| Measure, over three months | Result | Who quotes it |
|---|---|---|
| Shared fields | 83% | Alzira, from the application: "it's a single server" |
| Joint change | 3 of 46 releases, or 7% | Custódio, from the kiosk: "there are two" |
| Wait to release | 1 day for the application, 12 for the kiosk | Nobody, until the meeting |

The application has five people and brings in 86% of the orders. The kiosk has two. The server was born with the application, and Alzira's team approves every change to it. She has never refused Custódio anything. His change waits its turn, behind those of people who release every day.

### Janete's phone number
This time the change that is stuck is a short one: accept an order **without** a phone number. The BFF requires the field, because in the application it always exists. At the kiosk there are people who have no mobile, people who have lost theirs and people who would rather not give the number.

Janete works at the counter of the town-centre shop. So that the clothes don't sit there, she types in her own number. Last month she did it for 61 orders. All 61 "your clothes are ready" messages came to her. She rang the customers who had left some way of being reached, and waited for the others to turn up.

In the application's numbers, all is well. In the kiosk's too: 61 complete orders, every one with a phone number.

### Three ways to be fair with the same queue
Alzira explains the order of the queue without malice: "we start with whatever reaches most people". Custódio replies: "people who use the kiosk have no other door". Both are talking about fairness.

The psychologist Morton Deutsch gave names to this divergence in 1975. Sharing out by contribution, sharing out equally and sharing out by need are different criteria, and the conditions of a group favour one or another [@deutsch1975]. It is a work of theory, with hypotheses, and we read its abstract. It doesn't say which criterion is right here. It helps you to see that the argument about shared fields was, underneath, a different argument.

Put all three in the review queue. By **contribution**, the kiosk brings in 14% of the orders and would have one day of review in every seven, which would already beat today. By **equality**, the two teams alternate. By **need**, whatever stops someone being served goes first, whichever screen it comes from.

### What each of them paid
Custódio wanted a server of his own. He worked out the on-call rota and drew back: with two people, each would be on call 26 weeks a year. Alzira wanted to keep everything as it was, and couldn't explain the 61 messages.

One server stayed, with a folder for the kiosk. Custódio releases what is in it without asking permission, and the phone requirement goes that same week. Whatever is shared still gets reviewed by both teams, under the rule of need first. In exchange, the kiosk team joins the on-call rota. With seven people on it, that is about seven weeks a year each; the application's five used to do ten.

Alzira gives up a guarantee: a mistake in the folder next door can bring her application down. Custódio and his colleague lose nights that used to be theirs, and will need a month's training before the first one. They agree on the sign that it has failed: two application outages caused by the kiosk in one quarter, and they split the servers.

::: exercicio Write the rule before the next request
Two teams share a review queue, and neither knows what it will ask for next week. Write the rule for the order, in up to four sentences, so that you would accept it in either position.
:::
::: solucao
One version: "A change goes first when, without it, someone can't be served, and whoever asks says who that person is and how many there are a week. Among the rest, the two teams alternate. No change waits more than three working days for review; after that, whoever asked calls both leads together that afternoon. The list and the days each screen has waited are open to all, and the rule is reviewed on 1 September."

**Marking, from 0 to 5.** Says which criterion comes first, and not "according to priority" (2). Asks for short proof from whoever claims need, so that the exception doesn't become a shortcut (1). Sets a ceiling on the wait and says what happens when it is passed (1). Measures the wait on both sides (1). If your rule works only when the other team is smaller than yours, read it again with the names swapped.
:::

**One step up.** A principal is wary of a table that each side quotes by halves, and asks about the row nobody read. Donato, the director, put two screens on one server "to save money" and didn't say who would decide the order. Every month he congratulates the application on its 86%. Part of that number comes from a kiosk that turns away anyone without a phone. The investment follows the channel that grows, and the channel grows because the investment follows it.

## The field the screen hides and the answer gives away
A lazy BFF passes on the service's whole answer and lets the screen choose. It works, and it hands the person what the screen does not show. OWASP, the organisation that keeps the list of API security risks, deals with this in the third item of its 2023 edition: an API is vulnerable when it exposes sensitive properties that the person ought not to read, and looking at the response is usually enough to find them [@owasp2023].

At Boa Folha, `order_service` could return the purchase cost of the medicine and the courier's telephone number. The phone shows neither. If the BFF passes everything on, anyone who opens the browser's tools can read them.

Two precautions, in different places:
- **In the BFF, list what goes out.** Build the answer field by field, as the functions in the first pass do, instead of copying and deleting. The new field the service creates tomorrow stays out until someone asks for it.
- **In the service, do not trust the BFF.** The service needs to know **for whom** the data is meant, and not only which server asked. If it hands everything to the BFF and the BFF filters, the permission lives in the BFF. If there are three of them, it lives in three places.

The second precaution is what separates the real cases that come next. On the token and the session between browser and BFF, see [aula:bff13].

## Does GraphQL do away with the BFF?
Microsoft's documentation says that, with GraphQL, the query mechanism removes the need for a separate BFF layer, since the client asks for the data it wants [@msbff]. The statement is right about half the work.

Start with what has been measured. Gleison Brito, Thais Mombach and Marco Tulio Valente, of the Federal University of Minas Gerais, in Brazil, migrated seven programs that used REST APIs. The size of the responses plunged: at the median, from 93.5 fields to 5.5. The number of calls barely moved, from 29 to 24 [@brito2019, p. 1]. Those who adopt GraphQL to **make fewer trips** may be disappointed. Those who adopt it to **fetch fewer fields** find what they are looking for.

The effort has been measured too. In a controlled experiment with 22 students, the median time to write a query was 6 minutes in GraphQL and 9 in REST. The gain was concentrated in queries with many parameters [@brito2020, p. 1-2]. They are students, using a single API, GitHub's.

The bill that arrives later is the server's. When the client writes the query, it also chooses how much work to hand out. Alan Cha and colleagues point out that a short query can ask for an enormous amount of data, and propose working out the cost before running it [@cha2020]. A BFF has a predictable cost: the questions are the ones the team wrote.

The review by Antonio Quiña-Mera and colleagues, with 84 primary studies, concludes that adoption is growing and that evidence gathered in companies lacks both quantity and rigour [@quina2023]. So be wary of strong numbers on either side.

And the delivery charge? A GraphQL schema answers which fields exist. Someone still writes the function that works out `delivery`. If it stays in the GraphQL layer, the rule has left several BFFs and moved into one. That is better than before, and it is still the edge. Zalando noticed this and adopted the principle that the layer holds no business rules [@zalando2021]. **The query technology decides how fields are chosen. This lesson asks who works out their value.**

# quebre
## The label and the till: the oldest mismatch in retail
Before there were applications, a single shop already had two channels with the same price copied: the label on the shelf and the till. It is worth looking at, because someone measured it.

Richard Clodfelter brought together four years of reports by weights and measures inspectors from nine American states, in shops that used barcode scanners. In 3.86% of the checks the price charged was not the price advertised. The error went both ways: 2.21% under and 1.65% over. And it fell over the four years [@clodfelter2004]. We read the abstract.

Two details help anyone who has BFFs. The first: an almost symmetrical error suits careless updating better than intent. That reading belongs to this lesson. The second: it went down while there were inspectors looking. A copy that nobody checks has no reason to improve.

Researchers in services gave a name to what is lost. Rui Sousa and Chris Voss argue that the quality of a service with several channels is not the sum of the quality of each. There is a component of its own, **integration quality**, formed across all the person's contacts with the company [@sousa2006]. The application may be excellent, the counter may be excellent, and the experience poor because the two do not know each other. No screen team measures that. Both dashboards are green.

## SoundCloud: from the pattern invented to the pattern corrected
The company that gave the BFF its name published three texts in 2021 about what came next. They are the most useful account we found, because those telling it have every reason to defend the pattern and criticise it all the same.

**The starting point.** Dozens of BFFs, hundreds of millions of requests per hour. Each type of client with its own API, and several releases a day [@soundcloud2021a].

**What went wrong.** The core entities, track and playlist, were divided into several small microservices. None of them knew alone whether a person could listen to a track. The decision could only be taken where the parts met, and that place was the BFF. With few BFFs and a short rule, nobody worried. The rule grew, so did the BFFs, and the implementations began to drift apart [@soundcloud2021a]. The worst case had a name: leaking private or unreleased tracks to the public [@soundcloud2021b].

Notice the sequence. Nobody decided to put authorisation in the BFF. **It was pushed there when the services became too small to answer the whole question.** The fault appeared at the edge, and the cause was underneath.

**The repair.** A new layer between the BFFs and the small services. Each core entity gained a service that gathers the parts, applies authorisation and returns the whole. The one for tracks began in 2019. When it was the turn of playlists, in 2020, the team had two options: copy the logic from another BFF into the new one, or create the service. It created the service [@soundcloud2021b].

**The price.** One more service to release and support, and one more network trip in each request. Migrating the BFFs took longer than writing the service: there were more than 50 endpoints, one by one, with the old and new responses compared side by side [@soundcloud2021b].

**The side effect.** The new service began to fetch everything for everyone, and the BFFs did not need everything. The answer was to let each one say which part it wants. Later, the same track came to serve two lines of business, that of the listeners and that of the people who publish music. The team preferred one service for each domain and wrote that it accepts some duplication in exchange for autonomy [@soundcloud2021c].

```svg alt="Four stages from top to bottom: one API for all, teams wait; one BFF per screen, the rule drifts; one service per entity, fetches too much; one service per domain, some repetition" legenda="Each square is a place where the decision lives. The number of places swings back and forth; the basis for splitting moves from screen to domain. Drawn for this lesson from the company's three accounts."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><rect x="51" y="25" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="35" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">One API for all</text><text x="134" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">teams wait</text><path d="M66 60V83" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 92l-7 -12h14z" fill="#a9b7c6"/><rect x="17" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="51" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="85" y="103" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="113" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">One BFF per screen</text><text x="134" y="134" font-size="15" text-anchor="start" fill="#fb8b8b">the rule drifts</text><path d="M66 138V161" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 170l-7 -12h14z" fill="#a9b7c6"/><rect x="51" y="181" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="191" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">One service per entity</text><text x="134" y="212" font-size="15" text-anchor="start" fill="#facc15">fetches too much</text><path d="M66 216V239" stroke="#a9b7c6" stroke-width="2.5"/><path d="M66 248l-7 -12h14z" fill="#a9b7c6"/><rect x="34" y="259" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="68" y="259" width="28" height="28" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="134" y="269" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">One service per domain</text><text x="134" y="290" font-size="15" text-anchor="start" fill="#34d399">some repetition</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M66 58V260"/></circle></svg>
```

The drawing is a pendulum. A single place holds the teams up. Many places drift apart. A single place, once again, holds them up. Many, now separated by **business** and not by screen. What improves with each swing is the basis for the split.

::: limite What these texts do not prove
They are the company's own accounts. They do not say how many mismatches there were before, nor how many remained. Success is declared in the form of "well received". They serve to understand the mechanism, and not to predict the gain in your own house.
:::

## Zalando: the same illness, another remedy
Zalando, a European fashion retailer, adopted microservices in 2015 and created many BFFs, several of them per page: product detail on the web, wish list on the web, wish list in the application. The company's text lists the result: repeated effort, security handled in fragments and a different experience on each platform. The example is a delivery estimate of 5 to 9 February in the application and 1 to 3 February on the computer, for the same article. The author warns that the example is hypothetical, and that faults of this kind did happen [@zalando2021].

The remedy was the reverse of a BFF per screen: **one** GraphQL server for all the screens, in production since the end of 2018. In February 2021 it served more than 80% of the web cases and 50% of those in the application, with more than 12 domains in a shared repository [@zalando2021].

The company also tells what it began to watch. A piece that everyone uses can become an oversized component, and its failure reaches everybody. Against the second risk, the same application is deployed separately for the web and for the mobile application [@zalando2021]. Look again: one body of code, two deployments. The split by experience came back, in the place where it protects.

| | SoundCloud | Zalando |
|---|---|---|
| Symptom | Authorisation drifting between BFFs | Rules and dates drifting between BFFs |
| What stayed at the edge | Several BFFs, thinner | One query server |
| Where the rule went | A service per entity, then per domain | The domains' services; the shared layer holds no rules |
| Who changes the edge | Everyone contributes, a group reviews | More than 150 people, with contribution principles |
| New risk declared | A service that fetches too much | An oversized component |

The two disagree about **how many** edge servers to have. They agree about the rule: it moved down. When two companies reach the same point by opposite routes, the point deserves more trust than either route. The choice between one and several depends on how much the screens differ and on who can look after a shared piece.

## Is copying code really so bad?
Newman says he is fairly relaxed about code repeated **between** services, because the remedy, extracting what is common, tends to tie the services to one another. His rule of thumb is to extract at the third time [@newman2015]. Research on code clones has two sides, and both help.

**The dangerous side.** Elmar Juergens and colleagues examined five systems, three of them commercial and one open, and talked to the people who maintained them. Half of the clone groups, 52%, had differences between the copies. Of those differences, 28% were not intended. And, among those that were not intended, **half** were faults [@juergens2009, p. 8].

**The defending side.** Cory Kapser and Michael Godfrey classified clones in two open programs and judged up to 71% of them good, in one of the samples. In another, 33% [@kapser2008, p. 35]. They describe a kind of clone that resembles a BFF: the one that serves as a starting point for something that will evolve on its own [@kapser2008, p. 6]. The judging was done by a single person, one of the authors [@kapser2008, p. 39].

The numbers seem to clash and answer different questions. The first study asks what happens when copies **that ought to be equal** drift apart. The second asks whether every copy ought to be equal. Put the two together and this lesson's rule appears. The assembly of a screen is a copy born to diverge. The delivery charge is a copy that must not.

In microservices, there is less evidence. Ran Mo and colleagues examined eight projects and found clones inside services and **between** services, with changes made together [@mo2021]. We read the abstract. The general discussion about extracting early or late is in [aula:abstracao].

## What Brazilian law says when channels disagree
For Boa Folha, a mismatch is more than an embarrassment.

Law No. 10,962 of 2004 deals with how prices are displayed in Brazil. Article 5 says that, when the price information systems used by the shop disagree about the same product, the consumer pays the lowest [@lei10962, art. 5]. The Consumer Defence Code says that sufficiently precise information, published by any means, binds whoever publishes it and becomes part of the contract [@cdc1990, art. 30]. If the supplier refuses to honour it, the consumer may demand that it be honoured [@cdc1990, art. 35].

Translated into engineering: **when two channels disagree, the cheaper one tends to hold.** The error stops being neutral. Every mismatch costs the company's side, and that changes the sum of how much prevention is worth.

There is a limit. In 2020 the Third Panel of Brazil's Superior Court of Justice judged the case of a couple who booked flights to Amsterdam for about R\$ 1,000, because of a fault in loading prices. The court held that the error was gross, that nothing had been charged and that the warning came within two days. The companies did not have to issue the tickets. The compensation of R\$ 2,000 for moral damages, set earlier, was upheld [@stj2020]. A delivery charge of 12 too many does not look like a gross error.

A caution in reading: the 2004 law speaks of systems used **by the shop**. Whether it reaches a difference between the application and the counter of the same chain, or whether it covers delivery, which is not the price of the product, is a question for a lawyer. This lesson is not legal advice. The question arrives better framed when you already know in how many places the price is worked out.

## When the difference is on purpose, someone is left out
"5% off in the application" is a channel rule, legitimate and common. The right architecture puts it in the service, with the channel as an input. That settles consistency. It does not answer who loses.

Cetic.br, which studies internet use in Brazil, published in December 2025 that 65% of internet users go online only by phone. Among those with a household income of up to one minimum wage, it is 85%. Above ten minimum wages, 21% [@cetic2025]. If the full version of the service exists on the web and the phone's is the reduced one, those who get less are those who have less. If the discount belongs to the application and the person buys at the counter because they do not use a phone, they pay more for the same medicine.

The BFF lets this inequality be built without anyone noticing. Each team chooses the fields of its own screen, and "it does not fit" becomes the decision of a single team. Three questions for the review:
1. What information or right exists in one channel and is missing in the other? Who decided?
2. Are the risk notice, the legible type and the way to complain in all of them?
3. Do people who use a screen reader or the kiosk receive the same offer?

The W3C principles of 2003 already dealt with the case where the device cannot cope: if the experience cannot be offered there, the person should receive a message that explains [@w3cdi2003, principle 4]. A screen that silently leaves out a right is worse than a limited screen that says so.

A service that returns `may` and `notices` helps here as well. The screen's team may change the form of the notice. It may not forget that the notice exists.

## Who answers for the BFF at three in the morning
"The screen's team looks after its own BFF" is the sentence that gives the pattern its meaning. It is also a promise about people, and promises like that deserve examination.

Richard Trebichavský's master's dissertation, defended at Aalborg University, in Denmark, puts the objection clearly. People who specialise in screens use other languages and other tools. One should not expect much of the quality of server code from those with little experience of it, and a loop that calls services without stopping can exhaust everyone's resources. The way out he suggests is for the server team to offer a library that already takes care of authentication and logging [@trebichavsky2021, p. 45]. It is an argument, and not a measurement: the work did not compare teams.

Two replies are possible. The first is that the objection describes training that is missing, and not a limit of the people. Those who write a phone application already deal with poor networks, old versions in use and state that changes halfway through. What tends to be missing is the on-call rota, the alarm and the habit of putting limits on calls. The second reply is SoundCloud's: any team contributes, and a central group reviews [@soundcloud2021a]. It protects quality and brings back a little of the queue the BFF came to remove.

The other discussion is about **what** lives there. Do authentication, rate limits and logging sit inside the BFF or in a layer in front of it?

| Who | Position | Argument |
|---|---|---|
| Sam Newman, 2015 | Torn | A layer in front avoids repetition, and adds delay and one more piece to assemble in testing [@newman2015] |
| SoundCloud, 2021 | Inside, by library | Each BFF is a complete front door, and a failure does not bring the others down [@soundcloud2021a] |
| Pascal Vahldiek, 2022 | Inside | Describes the BFF with the same functions as a gateway, separated by type of client [@vahldiek2022, p. 24-25] |
| Microsoft, read in 2026 | Outside | The BFF handles only what is specific to the interface [@msbff] |

The positions contradict each other less than it seems. Newman and Microsoft have in mind people who have a gateway to use. SoundCloud has dozens of BFFs, a platform of its own and almost automatic updating of the library. Without that updating, the same choice would leave different versions of a security check live. **The deciding question is how long your company takes to replace a library in every BFF.** If it is hours, inside works. If it is months, put it in front.

Vahldiek's dissertation, written at the University of Erlangen-Nuremberg, in Germany, also brings a remark from the opposite side. In one of the two interviews in the case study, in a single company, the person explains why they kept the interface in one piece: there was one team, and dividing it into several projects would cost more than it returned [@vahldiek2022, p. 15]. The sentence is about the interface, and not about a BFF. This lesson's reading is that the reasoning holds equally: separate servers for a single team are a separation with nobody on the other side.

## The BFF that wants to do everything for the screen
SoundCloud records a neighbouring temptation. Since the BFF is the back half of the client, why not push the heavy work there? One of their examples is pagination: instead of the screen asking page by page, the BFF fetches them all and returns the whole collection. In small cases, it is faster. In large collections, what came were timeouts and bursts of requests capable of bringing the system down [@soundcloud2021a].

The sum is direct. A collection of 5,000 items, in pages of 50, is 100 calls. If the screen asks by page, they happen as the person scrolls, and most never happen. If the BFF asks for everything, each opening of the screen becomes 100 calls in an instant. With 200 people opening the screen in the same second, that is 20,000.

**The BFF makes the client's trip cheaper. It does not make the work of those behind it cheaper.** And because it sits close to the services and far from the person, it can fire requests much faster than any phone. A BFF needs a ceiling on items, a deadline and a limit on simultaneous requests. The mechanisms are in [aula:breaker].

## When not to create a BFF
- **There is only one screen.** The service answers in its format. The Lund dissertation saw no gain in time when the screen made a single request [@alkhodary2022, p. 48].
- **The screens ask for almost the same thing.** Microsoft's documentation lists these first two cases among those where the pattern may not fit [@msbff].
- **The screen's team will not operate the server.** With nobody on call, the BFF becomes another team's piece. The queue you wanted to avoid comes back.
- **The reason is permission, limits or logging.** That is the gateway's work.
- **The service is the one returning too little.** Ask for the field before creating a server to deduce it.

In 2017 Holger Harms, Collin Rogowski and Luigi Lo Iacono compared ways of connecting screens to microservices, with prototypes of the same application assessed by a quality model. The published result is a guide for choosing, and not a winner [@harms2017]. We read the abstract. It is the kind of answer that suits the subject.

# agora
## Exercises
::: exercicio 1. Put it in the drawer
Classify each of Boa Folha's decisions as shared rule, channel rule or presentation, and say where it lives: (a) showing the price per tablet next to the price of the box; (b) limiting the sale of a controlled medicine to three boxes; (c) allowing collection in the shop only for orders placed by 6 pm; (d) in the application, allowing the last purchase to be repeated with one tap; (e) rounding up, on the kiosk's screen, the estimated waiting time.
:::
::: solucao
**(a)** The calculation is a shared rule: if the counter quotes another price per tablet, there is a fair complaint. Showing it or not is presentation. The service returns the number. For certain products the information is required by law, and then not even showing it is optional. **(b)** A shared rule, and a safety one. It lives in the service, which refuses the order even if the screen fails. **(c)** A shared rule. The screen may hide the option at 6.01 pm, and the service decides by its own clock. **(d)** The button is presentation. The purchase it sets off goes through all the rules again: current price, prescription, limit. Repeating does not mean reusing the old answer. **(e)** It depends on the consequence. If it is a courtesy, presentation. If someone decides to leave or to take a medicine on the strength of the number, the way of rounding is shared. In (a) and (d), the same feature has a part in each drawer. That is the normal case.
:::

::: exercicio 2. The sum of the journey
A screen in the application makes three calls in sequence. The phone's round trip is 80 ms. Each service takes 30 ms. Inside the network the round trip is 2 ms, and the BFF spends 6 ms assembling the answer. (a) Compare the two routes. (b) A colleague suggests not creating the BFF and sending the three calls together. How long does that take, and when is it possible? (c) What is the smallest network time at which the BFF beats the sequential version?
:::
::: solucao
**(a)** Direct: $3 \times (80 + 30) = 330$ ms. With the BFF: $80 + 6 + 3 \times (2 + 30) = 182$ ms. **(b)** Together, they are one step: $80 + 30 = 110$ ms, better than the BFF in sequence. It is only possible if no call needs the answer of another. It is worth trying before creating a server. If the BFF also sends all three together, it spends $80 + 6 + 2 + 30 = 118$ ms: 8 more than the phone alone, in exchange for fewer fields and fewer connections. **(c)** From the inequality, $(3 - 1) R > 6 + 3 \times 2$, so $R > 6$ ms. In sequence, the BFF wins on almost any mobile network.
:::

::: exercicio 3. Read the mismatch
A customer shows two screens of the same order. The application says "Total 118.50" and the website, "Total 118.49". Give three hypotheses compatible with what this lesson has taught, and say which data confirms or rules out each one.
:::
::: solucao
**Rounding at different points.** One rounds per item, the other on the total. You confirm it by working it out both ways with the items of the order. If neither gives 118.49, it is ruled out. **Versions of the rule.** The BFFs use a library in different versions. You confirm it from the version released in each one. **Different moments.** The price or the discount changed between the two readings. You confirm it from the time of the screens and the record of changes to the rule. A difference of one penny favours the first. It is a hunch, and not proof: begin with the cheapest test, which is to work it out again.
:::

::: exercicio 4. Break the theorem
Give an example in which both conditions of the agreement theorem hold, all channels show the same `to_pay`, and the customer is still misled by the difference between channels.
:::
::: solucao
The theorem speaks of one field. Suppose the service returns `to_pay: 92.00` and `notices: ["price valid for collection only"]`. Both channels copy `to_pay`. The website shows the notice and the application drops it, because "it did not fit". The number is the same, and the **promise** is different. The repair is to widen what must be preserved: besides copying `to_pay`, no screen may leave out an item from `notices`. That gives a test: for each answer with a notice, the assembled screen contains some text linked to that code.
:::

::: exercicio 5. Move it without closing the shop
Three BFFs work out the delivery charge, each in its own way. Write the plan for taking the rule to the service without a surprise change in price.
:::
::: solucao
1. **Find the true rule.** Run the three versions over all the totals in a range that includes the boundaries, and list where they disagree. Each disagreement is a question for whoever answers for the price, and not for whoever writes the program. The answer is written down.
2. **Release the service** with the rule decided and its version in the answer. Nobody uses it yet.
3. **Compare in silence.** Each BFF goes on charging the old way, calls the service in parallel and records the difference. SoundCloud compared the old and new responses endpoint by endpoint, and that part took longer than writing the service [@soundcloud2021b].
4. **Switch one BFF at a time**, starting with the quietest, with a way back.
5. **Delete the old rule** on the same day the last one switches, and turn the inspector on in the pipeline.
The step most often forgotten is the first. Without it, the new service becomes the fourth version. The general route for comparing in parallel is in [aula:sombra].
:::

## A qualifying case
::: exercicio 6. The clinics that cannot decide whether to merge or split
Vereda, a fictional chain of low-cost clinics, has four BFFs: patient application, website, reception and kiosk. There are 22 people in three teams: one looks after the application and the website, another the reception and the kiosk, and the third the services. In three months:
- application and website changed together in 41 of 48 releases and share 88% of their fields;
- reception and kiosk changed together in 6 of 37 releases and share 35%;
- the rescheduling rule ("up to 24 hours before, at no cost") exists in all four, and the kiosk accepts rescheduling with 23 hours and 40 minutes to go, because it rounds to the whole hour;
- the services team takes 12 days on average to deliver a new field;
- the director proposes "one GraphQL for all", citing a European company;
- the platform has one and a half people to look after releases and alarms.

Recommend what to do in the next three months, what to leave for later and what would change your recommendation.
:::
::: solucao
There is no single answer. This is one that can be defended.

**Now: take the rescheduling rule out of all four.** It is the only urgent matter. The kiosk grants a right that reception denies, and the person at the desk hears the complaint. The service starts to return `may_reschedule`, `cost` and `reason`. Before that, someone who answers for the business decides whether 23h40 counts. The answer may be that the kiosk is the one that is right.

**Now: merge application and website into one BFF.** They change together in 85% of releases, have almost the same fields and the same team. The split yields only one more on-call rota. Deploying the same application twice, once for each channel, keeps failures isolated if that is needed.

**Keep reception and kiosk apart.** They change together in 16% of releases, and the task is different. The same team looks after both, which weighs in favour of merging. The difference in fields weighs more.

**Treat the 12 days as a cause.** If a new field takes that long, the screen teams will deduce what is missing inside the BFF. The rule returns there within six months. One way out is to let the screen's team propose the change in the service, with a review by its owners.

**Leave GraphQL for later.** It would choose fields, and Vereda's problem is a repeated rule. A single piece for all also asks for people to look after it, and there are one and a half. The European company had more than 150 trained contributors [@zalando2021].

**What would change the recommendation:** the application and website team being divided in two; the kiosk being used by patients at home; the service starting to answer in two days; a fifth screen appearing with very different fields.

**Marking criteria.** Separates the rule from the number of servers (2 marks). Asks for the business decision before writing the rescheduling code (2). Uses the joint-change numbers, and not only the fields (1). Treats the delay in the service as a cause (2). Rejects or accepts GraphQL with an argument tied to the data of the case (1). Says what would change your mind (1). Remembers who loses if nothing is done (1). Whoever proposes four equal BFFs or a single one for everything may earn a high mark, provided they answer the numbers against it.
:::

## A small study you can carry out
**Question.** Do BFFs owned by the screen's team gather fewer shared rules than BFFs kept by a central team?

**Why it matters.** The accounts say that the rule ended up at the edge because the services were small. Another possible explanation is the delay of the services team. We did not find in this search a study that compares the two.

**Method.** In a company with at least six BFFs, list the decisions in each one and classify them with the three drawers. Two people classify without talking, and you report the agreement between them. For each BFF, note who owns it, how many services it calls and the median number of days a new field takes. Compare the counts per thousand lines.

**Data.** Code and history of changes. One hour of conversation per team.

**Threats.** Six cases do not support a statistical test: treat it as a case study. Older BFFs hold more rules because they are old, so record their age. Those who classify know the teams and may protect their own: swap the assessors. And one company is one company.

# lembrar
## What is firm and what is a bet
**Demonstrated in this lesson.** With one owner, the same reading and screens that copy without altering, the channels show the same amount. A one-step screen does not get faster with a BFF. With more than one copy, there is a chance of mismatch at every change.

**Measured by other people, with limited reach.** Copies of code often drift apart, and part of the unintended drift is a fault [@juergens2009]. Boundary values find more errors than typical values [@reid1997]. In one case, the BFF brought down the latency of a screen with many calls [@alkhodary2022]. Asking only for the fields you need shrinks the response a great deal [@brito2019].

**Reported by companies, with no before-and-after measure.** That taking the rule out of the BFFs improved the teams' life at SoundCloud. That a single server improved consistency at Zalando.

**A bet.** That having a BFF increases autonomy. It is the main reason for adoption and appears in every account. We did not find in this search a study that measures the waiting time before and after. SoundCloud itself calls the idea of complete autonomy for those who build the screen an illusion, because the BFF sits where two worlds meet [@soundcloud2021a].

## The debate that goes on
**One or several?** Newman and the first SoundCloud: one per experience. Zalando and those who defend a single graph: one for all, with no rules inside. What decides is not taste. It is how much the screens differ and how many people can look after a shared piece. With few, similar screens, both sides recommend the same thing without noticing.

**Is the BFF an API or an application?** If it is an application, documenting and versioning it for outsiders is waste. If it is an API, someone outside will use it. The danger lives in the middle: the internal BFF that a partner began to call and that can no longer change with the screen.

**With software agents using the systems, is each one a new experience?** A program that buys on behalf of a person does not need a screen, and needs everything the screen said in pictures: the notice, the deadline, the reason for the refusal. Our bet is that services that return `may`, `reason` and `notices` will be better prepared than those that return loose numbers. It is the lesson's opinion, with no study behind it.

## Open problems
::: aberto How much does the mismatch cost
The review on GraphQL asks for more studies in companies, with more rigour [@quina2023]. The same holds for consistency between channels. **Question:** what fraction of support calls is born of two channels saying different things? **Method:** classify six months of calls, with two assessors. **Threat:** those who notice the difference and pay in silence do not open a call, so the number is a floor.
:::
::: aberto Finding the copied rule when the code is different
Copies between BFFs are seldom textual: different languages, different names. Amr Abdelfattah and colleagues treat the search for repeated behaviour in microservices as a problem with few dedicated solutions [@abdelfattah2023, p. 1-2]. **Question:** does comparing responses, instead of code, find more repeated rules? **Method:** generate requests, send them to two BFFs and look for fields that vary together. **Threat:** two fields may agree by chance across the whole sample.
:::

## On Monday
1. Choose **one** rule that involves money or permission. Find out in how many places it is written.
2. If there are two or more, run the versions side by side, with the boundary values. Note where they disagree.
3. Take the disagreements to whoever answers for the business. Come away with an unambiguous sentence: "from 100, inclusive, not counting delivery".
4. Ask the service for the result **and** the reason.
5. Take off the screen the last sum that involves money, even if it is an addition.
6. Write in the BFF's description: whose it is, which experience it serves and what may not live there.

## What would change this lesson's mind
A study across several companies that showed BFFs full of rules, with clear owners and shared tests, and no more mismatches than the others. Then the problem would be the lack of checking, and not the place. It would also change if a cheap way of proving that two implementations answer alike became routine in the pipeline. Copying would stop being risky, and autonomy would gain the argument. For now, the copy that nobody compares is still the shortest route to charging 112 to someone who owes 100.
