# ideia
## Access lives in five places, and the contract closes only one
In the first pass, Rui's account went that same afternoon. Amparo recorded the time and moved on to Lia. One question was missing: did Rui's **access** end at that hour?

The account was one of the things that let him in. To repair the roof and the alarm, Rui was also given an address opened on the network, a password in the alarm maker's system, a session left open on the reception computer, and a certificate that the equipment on the job uses to talk to the credit union. Five doors. The contract closed one.

::: definicao Access, in this lesson
Everything that makes a request be accepted today: the **account**, the **session** already open, the **credential** a machine keeps (key or certificate), the **path** opened on the network and the **accounts outside**, in systems the house does not run. An access ends when the last of them stops working.
:::

The definition is ours, and the last sentence is the one that changes the work. Whoever removes access thinks of the first one to close. Whoever attacks looks for the last one left.

::: teorema Access lasts as long as the slowest door
A person can get in by $n$ independent means. Means $i$ stops working $t_i$ days after the end of the contract. The time during which it is still possible to get in is $\max_i t_i$. Reducing any $t_i$ that is not the largest does not change that time.
:::

::: demonstracao
On day $d$ it is still possible to get in if some means works, that is, if there is an $i$ with $t_i > d$. This holds exactly while $d < \max_i t_i$. If means $j$ is not the largest, replacing $t_j$ by a smaller value leaves the maximum the same.
:::

```svg alt="Five bars of days after the end of the contract: account, zero days; session, half a day; network address, 26; password in the maker's system, 26; certificate, 304" legenda="Each bar is one of Rui's doors, in days after 30 November 2026. The top bar is the one the report shows. The bottom one is the one that decides. Invented numbers."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">days until each door closed</text><text x="20" y="58" font-size="15" fill="#e6edf3" text-anchor="start">account</text><rect x="20" y="65" width="4" height="18" rx="4" fill="#34d399"/><text x="32" y="80" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">0</text><text x="20" y="110" font-size="15" fill="#e6edf3" text-anchor="start">open session</text><rect x="20" y="117" width="4" height="18" rx="4" fill="#34d399"/><text x="32" y="132" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">½</text><text x="20" y="162" font-size="15" fill="#e6edf3" text-anchor="start">network address</text><rect x="20" y="169" width="25" height="18" rx="4" fill="#facc15"/><text x="53.480000000000004" y="184" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">26</text><text x="20" y="214" font-size="15" fill="#e6edf3" text-anchor="start">maker's password</text><rect x="20" y="221" width="25" height="18" rx="4" fill="#facc15"/><text x="53.480000000000004" y="236" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">26</text><text x="20" y="266" font-size="15" fill="#e6edf3" text-anchor="start">certificate</text><rect x="20" y="273" width="298" height="18" rx="4" fill="#fb8b8b"/><text x="325.92" y="288" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">304</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 282H318"/></circle></svg>
```

Girassol's automation switches the account off at midnight. It is a good control, and its bar has zero length. The equipment's certificate expires on 30 September 2027, 304 days later. **The dashboard that measures "time to switch off the account" would be green with Rui still connected.**

## The rule uses different verbs, and each verb asks for its own proof
Three paragraphs of the same article deal with this lesson's subject [@cmn4893, art. 3, §§ 9, 11 and 12]. Read in haste, they say "have controls". Read by their verbs, they say distinct things.

| Verb in the text | About what | What proves it |
|---|---|---|
| **Limit** access to the network | Accredited people and authorised devices | An attempt with a strange device, refused |
| **Review** permissions, periodically and in good time | Contractors in particular | What was removed, and how many days after the reason |
| **Implement** multiple factors | Getting into the network from outside | An attempt with a password only, refused, by **each** path |
| **Segment** the network | Production and critical processes | A connection that should fail, failing |
| **Identify, analyse, treat** unusual events | Production, above all at night and on non-business days | A real case, from the warning to the outcome |
| **Validate** revoked certificates, in good time | With the certificate authorities | A revoked test certificate, refused |

Look at the right-hand column. Almost all the proofs are **attempts that fail**. A configuration file shows the intention. A refusal shows the effect.

::: definicao Proof by effect, in this lesson
The record of an agreed attempt, made by someone entitled to make it, in which the control should say no. It carries the time, the origin, the destination, what was expected and what happened.
:::

"Agreed" is part of the definition. Testing somebody's door without authorisation is intrusion, even with good intentions. The request goes in writing to whoever answers for security, with a date, a scope and the telephone number of someone who can stop it.

## "Contractor" covers people nobody calls by that name
The rule asks for particular attention to **outsourced staff with access to the computing resources** [@cmn4893, art. 3, § 9, II]. At Girassol, the word brought Rui and Lia to mind. Amparo made another list, of those who get in and **do not appear on the payroll**:

- the external auditor, who comes for two months a year and can read almost everything;
- the technician from the alarm maker, who connects from afar, with an account the credit union did not create;
- the intern, who leaves through the school;
- the supplier's supplier, whom Jonas has never seen;
- the retired person who still helps with the year-end close.

Each case has an event that ends the relationship, and no two go through the same department. For some it is a date. For others, the end of a project or a conversation in the corridor. **The review fails where the end of the relationship produces no paper.** The useful test is not the type of contract. It is the question "when this person goes, which department gets to know?". If the answer is "none", the account has to be born with a date.

## Those who take part in Pix have a tighter text
The resolution speaks of a periodic and timely review, with no number. The Security Manual of Brazil's financial system, in the version of 9 November 2026, speaks of a **quarterly review of every access** to the environment of Pix, the instant payment scheme, of a second factor for privileged credentials and of more than one approval for granting privileged access, with a deadline of 7 February 2027 [@manualseg2026, p. 10-11]. [aula:regula60] sets the two texts side by side, and [aula:pixstr] deals with the environment.

Girassol's three-monthly review, which in the first pass was the house's choice, may be a duty for part of it. Ask compliance **which part**.

## What stays with the neighbours
How much each person may do once inside, and why the review that approves everything happens, in [aula:menorpriv]. Roles and attributes, in [aula:rbac]. The idea of not trusting the place a request comes from, in [aula:zerotrust]. Whether the list of leavers is complete, in [aula:controleevidencia]. Where to keep keys, in [aula:cripto]. The certificates of Pix and of the reserves transfer system, in [aula:pixstr].

What stays here: the door nobody listed, the network rule that decides nothing, the list of revoked certificates that arrives old, the warnings in the small hours, and the person who finds out from the door that her work is over.

# imagine
## The pass is right about forgetting and hides the other keys
**Where it is right.** Nobody did anything wrong in December. The open door is the result of a **non-event**, and non-events do not appear in incident reports. Only a list shows them.

**Where it misleads.** The pass is a single object, and handing it back settles the matter. In a system, the person leaves with copies she does not know she has. Rui was surprised by the account. He would be more surprised by the certificate, which sits in the equipment and never passed through his hands.

**What it hides.** Somebody told Rui that the job was over. There was a handshake, perhaps a coffee. The door does not do that. When the only message a person receives is a red light, the control has worked, and something else has broken. The part "Break it on purpose" tells that story.

# preveja
## Five bets about doors
Write your numbers before reading on.

**Of every hundred institutions supervised by the Central Bank of Brazil, how many say they revoke access? And how many say they review permissions periodically, especially those of contractors?** 87 and 75, in the survey of 1,365 institutions published in October 2026 [@ref2026, p. 87]. The distance between the two numbers is Rui's story: twelve in every hundred know how to remove and do not report a routine for finding out **whose**.

**And a second factor for getting into the network from outside?** 72 [@ref2026, p. 87]. The resolution has demanded it since December 2025, and the period for adapting ended on 1 March 2026 [@cmn5274, art. 2]. The survey was done in the first half of the year, and the report does not say in which week each one answered.

**A serious defect allowed the secret key of many sites to be copied, in April 2014. Three weeks later, how many of the affected certificates had been revoked?** Fewer than 13 in every hundred. More than 87% were still valid, and 73% had not even been replaced [@zhang2014]. The case received enormous attention.

**Among 84 sets of company firewall rules, how many had a rule of the kind "from here to anywhere, any service"?** More than 60% [@wool2009, p. 9]. These are data from 2003 to 2005, from customers of an analysis tool, and the author warns that the sample may lean towards the most complicated cases [@wool2009, p. 4].

**How many hours of the week fall outside Girassol's opening times?** It opens from 7 am to 8 pm, Monday to Friday. That is 65 hours open, out of 168. That leaves 103, or **61%**. "At night and on non-business days" sounds like the exception and is most of the time.

```svg alt="Seven columns, one per day, with 24 hours each. Opening times run from 7 am to 8 pm, Monday to Friday; everything else is off hours" legenda="Blue: the credit union open. Purple: nights and the weekend, 61% of the time. This is the area the rule asks you to watch with more attention."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">the 168 hours of one week</text><text x="82" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Mon</text><rect x="64" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="64" y="109" width="38" height="91" fill="#6aaeff"/><text x="128" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Tue</text><rect x="110" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="110" y="109" width="38" height="91" fill="#6aaeff"/><text x="174" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Wed</text><rect x="156" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="156" y="109" width="38" height="91" fill="#6aaeff"/><text x="220" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Thu</text><rect x="202" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="202" y="109" width="38" height="91" fill="#6aaeff"/><text x="266" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Fri</text><rect x="248" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><rect x="248" y="109" width="38" height="91" fill="#6aaeff"/><text x="312" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Sat</text><rect x="294" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="358" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">Sun</text><rect x="340" y="60" width="38" height="168" rx="4" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="56" y="72" font-size="15" fill="#a9b7c6" text-anchor="end">0h</text><text x="56" y="114" font-size="15" fill="#a9b7c6" text-anchor="end">7h</text><text x="56" y="204" font-size="15" fill="#a9b7c6" text-anchor="end">20h</text><text x="56" y="232" font-size="15" fill="#a9b7c6" text-anchor="end">24h</text><rect x="64" y="246" width="16" height="16" rx="3" fill="#6aaeff"/><text x="88" y="259" font-size="15" fill="#6aaeff" text-anchor="start">open: 65 h</text><rect x="206" y="246" width="16" height="16" rx="3" fill="#2a2140" stroke="#c084fc" stroke-width="1.5"/><text x="230" y="259" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">off hours: 103 h</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M83 62V226M129 62V226M175 62V226M221 62V226M267 62V226M313 62V226M359 62V226"/></circle></svg>
```

## Why we err on the same side
In almost all of them the common bet is optimistic, and for the same reason. We imagine the moment when someone **does** something: revokes, replaces, writes the rule. The open door lives in the interval when nobody did anything, and the interval has no scene to remember.

These are percentages of what each institution says about itself, and the report itself warns that they do not replace an assessment of effectiveness [@ref2026, p. 86]. If there is an error, the more prudent guess is that the portrait looks better than the house.

# rodar
## Looking for Rui's doors took an afternoon and found five
Amparo retraced the path with a single question, put to five people: "how did Rui get in here?". She did not ask "what access does he have", because that question is answered with the list from the accounts system.

| Who answered | What they said | Was it in the review? |
|---|---|---|
| Accounts system | One account, already switched off | Yes |
| Reception | "The computer here stays on with his password" | No |
| Networks | An address opened for the job, with no date | No |
| Noa, who followed the work | A password in the alarm maker's system | No |
| Rui himself | "The alarm box sends you data, doesn't it?" | No |

The last answer is the most useful, and hardly anyone asks for it. **Whoever leaves knows how they got in.** A ten-minute conversation on the last day is worth more than a scan, and it is also a decent way of saying goodbye.

From this comes the first measure we recommend changing. Instead of "time to switch off the account", count the **time to the last door**, with the list of doors beside it. In Rui's case, the first measure gave 26 days. The second, on the day of the review, had not yet ended.

## The rule that denies contractors may deny nobody
A firewall reads its rules in order and stops at the first that fits. A correct rule, in the wrong place, becomes decoration. Girassol has four, from top to bottom. The second was written during the job, when staff and contractors were in the same group.

The program does what a tired person does not: it tries **every** combination of source and port, asks whether contractors reach production, and counts how many times each rule decides.

```python rodar
from itertools import product

SOURCES = ["contractors", "office", "app"]
PORTS = ["web", "database", "admin"]
# (name, sources, ports into production, action)
rules = [
    ("1 app uses database", {"app"}, {"database"}, "allow"),
    ("2 internal team", {"office", "contractors"}, {"web", "admin"}, "allow"),
    ("3 deny contractors", {"contractors"}, set(PORTS), "deny"),
    ("4 deny the rest", set(SOURCES), set(PORTS), "deny"),
]


def decide(items, source, port):
    for name, origin, target, action in items:
        if source in origin and port in target:
            return action, name


def check(items):
    bad = []
    for port in PORTS:
        action, name = decide(items, "contractors", port)
        if action == "allow":
            bad.append((port, name))
    pairs = product(SOURCES, PORTS)
    uses = [decide(items, s, p)[1] for s, p in pairs]
    print("contractors get in by:", bad or "none")
    for name, *_ in items:
        print(f"  {name:<20} decides {uses.count(name)} of 9")


check(rules)
print("moving rule 3 up:")
check([rules[2], rules[0], rules[1], rules[3]])
```

In the first list, contractors get in by two ports, and the rule that denies them decides **one** combination out of nine. Whoever opens the file sees "deny contractors" and feels reassured. Moving the rule up solves it, without writing anything new.

::: teorema When a rule does nothing
In a list read from top to bottom, in which the first rule that fits applies, a rule never decides if, and only if, all the requests it covers are already covered by the earlier ones. Swapping two neighbouring rules changes the result only if they cover some request in common and order different things.
:::

::: demonstracao
Rule $k$ decides a request when it covers it and no earlier rule does. It never decides exactly when no such request is left: everything it covers lies in the union of the earlier ones.

Now, two neighbouring rules. If a request is not covered by both, whichever covers it (if any) decides, in either order. If it is covered by both, whichever comes first decides; the swap only shows in the result when the actions differ.
:::

The second half of the theorem has a daily use. It says when a tidy-up is harmless, and when "I only reorganised the list" has changed the security of the house.

People get confused by this as the list grows. Avishai Wool, of Tel Aviv University, examined 84 sets of company rules and found that the more complex ones carried more errors, for both makers studied [@wool2009, p. 3-4, 9-10]. The data came from customers of an analysis tool, which may pull the sample towards the difficult cases. In Brazil, André Favero was already dealing in 2007, in a master's dissertation at the Federal University of Rio Grande do Sul, with the difference between checking the rules **against the policy** and checking the rules **against one another** [@favero2007]. The first requires a written policy, and his abstract observes that most organisations do not have one.

::: limite What the program does not see
It checks one list. A real network has several, on different devices, plus the cloud provider's rules. Ari Fogel and colleagues built a tool that calculates the effect of the whole and used it on two university networks that were working well, in which nobody knew of any defect [@fogel2015, p. 10]. Adding up the article's table, there were 191 violations; the operators of the networks confirmed 119 as unwanted behaviour, and 33 had been fixed when the text was written [@fogel2015, p. 11]. **Working is not a sign of being right.** It is a sign that nobody has complained.
:::

## Six networks have thirty directions, and the drawing shows five
Girassol split its network into six parts: office, contractors, branches, production, backups and administration. The drawing has five lines, the connections somebody planned. What needs checking is the rest.

Each pair has two directions, because "A reaches B" and "B reaches A" are different rules. That makes $6 \times 5 = 30$. Five should work, and those already have someone to complain if they fail. **The other 25 should fail, and nobody complains when they work.** In a house with ten parts, there would be 90 directions.

Thirty attempts fit in a morning, with a small program and a signed authorisation. If they do not fit, begin with those that lead to production and to the backups: ten directions. It is worth repeating when someone touches the rules, and not by the calendar.

| Result | Reading |
|---|---|
| Should work and works | Nothing to do |
| Should fail and fails | The proof § 11, I, asks for |
| Should fail and **works** | The finding. Learn since when before closing it |
| Should work and fails | Someone went round by another path. Find out which |

The fourth row teaches more than it seems. If a planned connection has been closed for months and the work still gets done, the data is passing through some place that is not in the drawing.

Two refusals in a row do not prove isolation either. The office does not reach production, and the print server reaches both. Following paths with stops in between belongs to [aula:zerotrust].

## The list of revoked certificates always arrives a little old
A partner warns: the key has leaked. The certificate authority cancels the certificate. For how long does the credit union still accept it?

Three clocks are running. The authority takes $a$ hours to record. It publishes the list every $T$ hours. The credit union fetches the list every $D$ hours.

::: teorema The age of the list
If the recording falls at any moment between two publications, and the publication falls at any moment between two fetches, the cancelled certificate goes on being accepted, on average, for
$$ a + \frac{T}{2} + \frac{D}{2} $$
hours, and in the worst case for almost $a + T + D$.
:::

::: demonstracao
From the recording to the next publication there is a uniform time between $0$ and $T$, with mean $T/2$. From that publication to the next fetch, a uniform time between $0$ and $D$, with mean $D/2$. The means add up, whether or not the times are related. The worst case takes both maxima.
:::

| Recording | Publication | Fetch | Mean | Worst case |
|---|---|---|---|---|
| 4 h | Every 24 h | Every 24 h | 28 h | 52 h |
| 4 h | Every 24 h | Every hour | 16.5 h | 29 h |
| 4 h | Every hour | Every hour | 5 h | 6 h |

```svg alt="Timeline: the key leaks, 4 hours until it is recorded, 12 until the list comes out, 12 until it is fetched; 28 hours on average. With a phone call, less than 1 hour" legenda="Follow the dot: it is the cancelled certificate, still accepted. The red bar is the mean from the first row of the table. The green one is the block made at home, at the moment of the warning."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">from the leak to the refusal</text><path d="M34 92H372" stroke="#a9b7c6" stroke-width="3"/><circle cx="34" cy="92" r="9" fill="#fb8b8b"/><circle cx="82" cy="92" r="9" fill="#c084fc"/><circle cx="226" cy="92" r="9" fill="#6aaeff"/><circle cx="370" cy="92" r="9" fill="#34d399"/><text x="34" y="70" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">leak</text><text x="96" y="122" font-size="15" fill="#c084fc" text-anchor="middle">recorded</text><text x="226" y="70" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">list out</text><text x="384" y="122" font-size="15" fill="#34d399" text-anchor="end">we fetch it</text><text x="58" y="150" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">4 h</text><text x="154" y="150" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12 h</text><text x="298" y="150" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">12 h</text><rect x="34" y="170" width="336" height="34" rx="8" fill="#331c20" stroke="#fb8b8b" stroke-width="2.5"/><text x="202" y="192" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">28 h accepting it, on average</text><rect x="34" y="222" width="24" height="34" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="70" y="244" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">with a phone call: under 1 h</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M34 92H370"/></circle></svg>
```

Compare the first two rows. Fetching 24 times as often cuts less than half, because the list **over there** is still old. Fetching a daily list every hour is, almost always, downloading the same file. Before tightening your clock, find out the other one's. In the 2014 data, more than 95% of the lists had been updated within the previous 24 hours [@zhang2014].

The table also says what to do in a real leak. Twenty-eight hours is too long. **Block the certificate's number at home, by hand, at the moment of the phone call**, and let the list confirm later.

## And if the list does not answer? The regulator gave two answers
The first pass refused the connection when the lookup failed, and warned that in a service that cannot stop the choice is different. The Security Manual, in its volume on Pix, shows both choices on the same page [@manualseg2026, p. 37-38].

| Situation | What the manual orders | What is at stake |
|---|---|---|
| A participant's certificate appears as revoked | The Central Bank stops accepting its transactions | Somebody passing for a bank |
| It is not possible to tell whether the **Central Bank's** certificate was revoked | Warn, and go on accepting for now | Stopping Pix over an outside problem |
| It is not possible to tell whether the certificate of a **QR Code** site was revoked | Refuse the transaction | One purchase |

The manual explains why the lookup is not made at each message: the Pix systems have no way out to the internet, and the lookup would take time from every payment. The check runs **separately** and often [@manualseg2026, p. 37-38].

Why opposite answers to the same doubt? Because the doubt is the same and the price is not. Call $q$ the chance that the connection is compromised in that window, $L$ the loss if it is, and $B$ the cost of stopping. Refusing is worth it when $qL > B$. For a QR Code, $B$ is one lost sale, and the person tries another way. On the channel with the Central Bank, $B$ is the whole of that institution's Pix.

::: limite The attacker chooses when the lookup fails
$q$ is not fixed. Yabing Liu and colleagues point out that someone who controls the victim's network can **bring the lookup down** on purpose, and then accepting when in doubt amounts to not checking [@liu2015, p. 3]. That is why the manual's word "temporarily" needs a number in your house. Accept for how many hours? Who is woken in the first? And who decides to stop?
:::

Write your answer beforehand, one line per connection. The decision taken at 3 am, with payments at a standstill, will always be "accept".

## Expiry also brings things down, and it will happen more often
The cancelled certificate lets in someone who should not enter. The expired one keeps out someone who should. It is the most common defect and the silliest, because the date was written from the first day.

For the public certificates of websites, the maximum term is shrinking. The forum that brings together certificate authorities and browsers approved, in April 2025, a fall from 398 to **47 days**, in stages, from March 2026 to March 2029 [@cabforum2025]. Do the sum for a house with 120 certificates, in which each swap made by hand is forgotten once in two hundred.

```python rodar
CERTIFICATES = 120
FORGETS = 0.005

print("validity  swaps/year  some expire unnoticed")
for days in (398, 200, 100, 47):
    swaps = CERTIFICATES * 365 / days
    some = 1 - (1 - FORGETS) ** swaps
    print(f"{days:>5} d {swaps:>11.0f} {some:>13.0%}")
robot = 1 - (1 - 0.00005) ** (CERTIFICATES * 365 / 47)
print(f"47 days, swapped automatically: {robot:.0%}")
```

The steps of 200 and 100 days serve as examples, and the chance of forgetting is invented. It is the shape of the sum that matters. With one certificate a year, a spreadsheet and a careful person will do. With swaps every seven weeks, **care loses to quantity**, and the accident becomes almost certain. The last line replaces the person with a program that fails a hundred times less.

::: limite Which certificates this applies to
The forum's decision covers sites reachable over the internet. Certificates used on the network of Brazil's financial system follow rules of their own. There, the detail to memorise is another: the Central Bank deactivates them all **24 hours before** the expiry date [@manualseg2026, p. 37]. Whoever books the swap for the last day arrives a day late.
:::

And why shorten, if it is so much work? Zane Ma and colleagues looked for certificates that were still valid after the world had changed: the key leaked, the address was sold, the site changed supplier. They estimated that lowering the limit from 398 to 90 days would reduce improper access to valid keys by 75% [@ma2023]. It is Rui's longest bar, seen across the whole internet. **The short term is the plan for when nobody warns you.**

# linhas
## Four lines in the review, and the one with no face
The three accounts in the first pass belong to people. A real review has a fourth type, which tends to be the largest, and which nobody recognises by name.

| Type | Who answers | What ends it | The review's question |
|---|---|---|---|
| Person on the staff (Noa) | Her manager | A change of area or leaving | Does she still need all of this? |
| Person from outside (Rui, Lia) | Whoever signed the contract | The contract's date | Is the contract in force today? |
| Emergency account | The director of security | The end of the emergency | Who opened it, when, and what was done? |
| Machine account | **A person**, with a stand-in | The departure of the system that uses it | Which program breaks if I switch it off? |

The fourth row is the one that brings reviews to a halt. Nobody knows what the account `alarm_link` is for, and the fear of breaking something keeps it alive. The Central Bank names the technical accounts used to integrate systems among the credentials that appeared in incidents in 2026 [@ref2026, p. 87].

The way to deal with an account that has no owner has four steps. Search the logs of who it talks to. Announce that it will be switched off, with a date, somewhere everybody reads. **Switch it off without deleting it**, in business hours, with someone ready to switch it back on. Wait for a full cycle, with a month end inside it, and only then delete. Whoever turns up to complain has become the owner.

## What each item accepts as proof, and what only looks like it
This is the sheet Amparo uses, item by item [@cmn4893, art. 3, §§ 9, 11 and 12]. The middle column is this lesson's proposal. Compliance confirms it.

| Item | Proof by effect | Looks like proof and is not |
|---|---|---|
| § 9, I: network only for accredited people and authorised devices | A test device plugged in in a room, and the time it was stopped | The contract for the tool that controls the network |
| § 9, II: periodic and timely review | Source list, how many went, days between the reason and the removal | A spreadsheet with "agreed" on every line |
| § 9, III: several factors from outside | An attempt with a password only, by each entrance there is | The configuration screen of the main entrance |
| § 11, I: segmentation | A connection from the office network to the production database, refused | The drawing of the network |
| § 11, III and V: connections and unusual events | A real warning from the small hours, from the ring to the outcome | The month's total of warnings |
| § 11, IV: improper connections **from inside to outside** | A test server tries to talk to any address on the internet, and cannot | The rule that protects the entrance |
| § 12, I: use of certificates | "This certificate signed these messages, from this hour to that" | The list of certificates bought |
| § 12, II and III: keeping the key | Who may use it, who did, and the attempt to copy it, denied | "It's in the vault" |
| § 12, IV: revoked | A test certificate, revoked on purpose, refused | The expiry date |

§ 11, IV, deserves a pause. Most of the effort goes to whoever wants to get in. That item speaks of the opposite: the machine inside that tries to **talk to the outside** when it should not. That is how data leaves and how an intruder's program receives orders. A database server hardly ever has a reason to open a page on the internet. If it can, the exit rule does not exist.

::: exemplo A line of proof that holds up
"**28/12/2026, 10.14 am.** Item: § 11, I. Amparo, authorised in writing on 21/12, tried from computer 0417, office network, to reach the accounts database, port 5432. **Expected:** refusal. **Result:** refusal in 3 s, rule 4. Repeated from the contractors' network: **accepted**, rule 2. Item 61 opened, owner Téo, due 30/12. Firewall log attached."
:::

That line carries the bad finding inside it, and that is why it convinces. A sheet in which everything was refused, without a single surprise, invites a question about how the attempts were chosen.

## The second factor has been measured, and the measure has an owner
The first pass quoted a reduction of more than 98%. It is worth opening the number. Lucas Meyer and colleagues, from Microsoft, examined company accounts with suspicious activity, between April and September 2022. In those whose password had leaked, the second factor reduced the risk by 98.56% [@meyer2023, p. 1]. That leaves 1.44%, or one in every seventy.

The type of factor matters. The app failed in about 1% of cases, and the text message in 1.66% [@meyer2023, p. 4]. These are the numbers of whoever sells the service, in a text that has not been through peer review, and they only reach attacks the company managed to see.

So the auditor's question is not "do you have a second factor?". There are three.

- **On which doors?** A strong factor at the front door and an old entrance with a password only are worth an entrance with a password only.
- **Who can change the factor?** The Central Bank reports, in 2026, cases of improper resetting of authentication mechanisms [@ref2026, p. 87]. If a convincing phone call to support registers a new device, the second factor is support.
- **Who cannot use it?** Whoever works without a mobile phone, somewhere the device is forbidden, or does not want to install a company program on a personal phone. With no decent path for these people, a list of exceptions is born, and nobody reviews it. A physical key supplied by the house solves most of it.

## What the certificate says, and where it falls silent
A certificate is a signed sentence: "this public key belongs to this name, from this day to that, for these uses". The specification that describes the format also provides for the list of cancelled certificates, with the date of the next list and, if the issuer wishes, the **reason** for each cancellation [@rfc5280, sections 4.1, 5.1 and 5.3.1].

The reason changes what you do.

| Reason on the list | What happened | What to do in your house |
|---|---|---|
| Key compromised | Another person may hold the key | Block at once, and **look back**: which messages did this certificate sign? |
| Superseded | It was replaced by a new one | Check whether the new one is already in use |
| End of operation | The service is over | Switch off the connection and the accounts tied to it |
| No reason | They did not say | Telephone |

The first row holds a job that almost every script forgets. Cancelling holds from now on. The question about yesterday can only be answered with the trail that links each certificate to what it signed, and that is why § 12, I, orders the two to be joined. [aula:rastrear5274] shows how.

What the certificate does not say: who, inside the partner company, has access to the key; whether the key is the same as the previous certificate's; and whether the contract that justified the connection still exists. After the 2014 defect, 4.1% of the certificates replaced in haste **reused the same key** [@zhang2014]. The paper was new, and the secret was the one that had leaked.

## The key that two machines know
The rule asks for means to **avoid the improper sharing** of private keys [@cmn4893, art. 3, § 12, III]. It is hardly ever bad faith. Somebody set up the spare server and copied the key file along with the rest. Now there are two copies, and the signature of one is identical to the other's. If a false message appears, no expert will be able to say where it came from.

Four signs show up without opening any vault.

- **The same certificate in use from two addresses.** The connection log shows it.
- **Two certificates with the same public key.** The public key is no secret, and comparing the list takes minutes. It is the way to find those replaced with the old key.
- **The key in an installation folder or in an ordinary backup.** Whoever restores the copy gains the key.
- **A supplier who fixes a signing problem alone.** To do so, they need the key. For messages on the financial system's network, suppliers are barred from access to the private signing keys [@cmn4893, art. 3-A, I, "f"].

The structural repair is a key that is born inside a device and does not leave it. The program asks for a signature and never sees the key. The Pix manual requires it, by this means or an equivalent, by 8 March 2027 [@manualseg2026, p. 10-11]. What such a vault guarantees, and what it does not, is in [aula:cripto].

## Accredited people on an unknown device
§ 9, I, joins two demands that houses tend to meet by half: accredited **people and** authorised **devices**. In the Central Bank's survey, 78% said they restrict the network by both criteria. One specific form of doing so, control at each network socket, was reported by 57% [@ref2026, p. 87].

The difference shows up in the meeting room. Lia, accredited, arrives with her own company's computer and plugs in the cable. The person is in order. The machine is unknown to everyone. If it carries an intruder's program without her knowing, the right password has opened the door for it.

The way out is not to forbid Lia. It is to give her a visitors' network that leads to the internet and nowhere else, and a separate path to what she needs to reach. Whoever plans only the prohibition discovers, a month later, that someone lent her a house computer, with their own password, "so that she could get some work done".

## A certificate's calendar runs backwards
The expiry date looks like the deadline. In Pix, it is the end of a queue. The manual supplies the pieces: the Central Bank has up to 7 days to activate a certificate it has received, supports the sending only in business hours and deactivates every certificate 24 hours before it expires [@manualseg2026, p. 34, 37]. Build it backwards, for one that expires on Thursday 30 September 2027.

| Step | By when | Why |
|---|---|---|
| Written expiry | 30/9 | It is in the certificate |
| Stops being valid in Pix | 29/9 | Deactivated 24 hours earlier |
| New certificate active | 28/9 | A whole day with both valid |
| File sent | 21/9, in business hours | Up to 7 days to activate |
| First attempt to send | 14/9 | A week in case it is refused |
| Request to the certificate authority | 31/8 | Two weeks for issuing, a period of ours |

The alarm that rings "thirty days before" rings on 31 August, on the last comfortable day. For certificates of QR Code sites, add another week: the manual recommends waiting 7 days after registration before using them, until the other participants know them [@manualseg2026, p. 35].

The period in which the old and the new are both valid is the part that gets cut when there is haste. It is also the only one that lets you go back. The manual allows several certificates active at the same time precisely to avoid a stoppage during the swap [@manualseg2026, p. 36].

## Three questions for the partner, in writing, before the call at three in the morning
1. If your key leaks, **who rings whom**, on what number, within how many minutes?
2. What do you do first: cancel with the authority or tell us? (Tell us first. The block at home is faster.)
3. When we change the way we connect, who confirms that the old certificate has been deactivated?

The third comes from a real and recent case, told in [aula:cmn4893].

# quebre
## The door that did not appear even to those paid to look for it
In May 2021, an attack stopped a pipeline that carried 45% of the fuel for the east coast of the United States. A month later, the company's president spoke to the Senate, in a public hearing [@senado2021]. The investigation was still under way, and he said what was believed: the way in had been an old remote access, **which was not meant to be in use** [@senado2021].

Three statements in the testimony are worth a lesson each.

**It had a single factor.** The company used a second factor for its normal remote access. That one, a legacy, had only the password. He made a point of saying that it was a complicated password.

**They could not see it, and it did not show up in any intrusion test.** Read that again with the sheet of proofs in your hand. There were tests. They looked at the doors on the list.

**The board had never refused money for security.** The answer sounds like a defence, and it is a piece of data. What was missing could not be bought with more money on the same line. What was missing was knowing that the door existed.

What can a credit union do with this? Once a year, order the search the other way round. Instead of "test these accesses", ask "**find the accesses that are not on this list**": addresses of the house seen from the internet, accounts created before a certain year, network rules with no owner, supplier systems where someone here has a password. Pay for each new finding, and not for each item checked.

::: limite What this case supports
It is the testimony of the person who ran the company, a month later, with the inquiry in progress. It was not known then how the password was obtained. The case shows that a forgotten door can be the way in. It does not measure how often it is.
:::

## Everyone replaced the certificate, and most left the old one valid
In April 2014, a defect was discovered in a library used by a good part of the internet. It allowed the server's memory to be read and, with luck, the secret key. The repair had three steps: fix the program, **replace** the certificate with a new key and **cancel** the old one. Liang Zhang and colleagues followed the million most visited sites.

Among those that replaced because of the defect, **60% did not cancel** the previous one [@zhang2014]. The site became safe in its owner's eyes. Whoever had copied the key still held a valid certificate, able to pass for it.

The second finding answers § 11 of the rule by an unexpected road. The pace of cancellations **fell at weekends**, even in the weeks of the scare [@zhang2014]. The team supposes, with caution, that the reason is that people are part of the process, and cannot say whether the pause belonged to the sites or to the certificate authorities. The rule asks for attention at night and on non-business days because that is when attacks come. The study shows the other side: it is also **when nobody defends**.

These are public sites, more than ten years ago. The mechanism is the same as Rui's. Replacing is a project, with a beginning, a celebration and an end. Cancelling is the part with no audience.

## Forty warnings a night teach people not to look
Full of energy, Girassol switches on a warning for every privileged access outside business hours. Remember the 61% of the hours. In the first week 280 warnings arrive: backups, updates, the shift on call, the robot that closes the day.

Bushra Alahmadi, Louise Axon and Ivan Martinovic listened to those who live by this: a questionnaire with 20 professionals and interviews with 21. One of them summed up that 99% of the warnings were false and that all of them still had to be looked at. The study's most useful finding is a distinction. Most of the "false" ones were **true and harmless**: the warning was right, and there was a legitimate reason it did not know about [@alahmadi2022]. These are few people, in seven operations centres, and the percentage is a remark, and not a measurement.

The distinction changes the repair. A false warning calls for a better detector. A true and harmless warning calls for **the reason to reach the detector**.

| Origin of the 280 warnings | How many | What to do |
|---|---|---|
| Scheduled routine | 210 | Its own account, fixed time and origin; warn only when it leaves the track |
| Approved change | 40 | Link the warning to the number of the change |
| Shift on call | 22 | The person records the reason **on entering**, in one sentence |
| No explanation | 8 | A person asks, the same day |

The numbers are invented. Eight questions a week fit in a team of two. Two hundred and eighty do not, and what does not fit is ignored evenly, the eight included.

Beware of the next step, which tempts every tired team: silencing the routine's warning. Whoever gets in with the backup account becomes invisible. Do not silence the account. Describe the track, with origin, time and destination, and warn when it **leaves** it.

And there is the human price. Covering the 168 hours of the week with one person awake takes more than four, even without counting holidays. Two people "permanently on call" are not an operations centre. If the house cannot pay for the cover, buy it in or join other credit unions, and write down what stays uncovered. For the Pix environment, the manual asks for monitoring 24 hours a day, 7 days a week, in-house or equivalent, by 8 March 2027 [@manualseg2026, p. 10-11].

## Lia learnt it from the door
Girassol's rule works. A contractor's account is born with the date of the contract and dies with it. Three months after the review, on a Thursday, 1 April, Lia tries to get in at 7.40 am. The screen says: access ended. She rings support, who read the file aloud: "end of contract, the 31st".

Nobody had told her. She had worked until 6 pm the day before. She had arranged a conversation with Noa for Monday.

On Amparo's dashboard, Lia's line is perfect. Contract ended at midnight, account closed at midnight. Zero minutes of exposure.

### Each had a reason
**Jonas** had known since the 10th. The budget had shrunk, and the contract would not be renewed. He thought it could still be reversed and did not want to frighten Lia for nothing. Then it was late. "I was going to speak on Wednesday."

**Sônia**, from legal, had recommended silence until the decision was signed. Lia is employed by another company, and the news that her work is ending belongs to her employer. Giving it over their head creates a real problem.

**Amparo** had heard, on a course, that you cut access **before** telling, because a hurt person may erase what they built. She had never thought of it as a choice. It was the order of the steps on the form.

**Lia's company** received the letter on the 29th and assumed that the credit union would speak to her.

Four reasonable people produced an undignified morning. And the automatic control, which got everything right, was the one that gave the news.

### Three possible orders, and what each one charges
**Cut and then tell.** It closes the window of harm. It treats everyone who leaves as a suspect, and those who stay are watching. It makes sense when there is a concrete reason: a threat, an inquiry in progress, an access capable of damage with no way back. Then the decision belongs to security with legal, and is recorded.

**Tell and keep everything until the end.** It respects. For days it leaves someone with bad news and good keys. It almost always goes well, and the "almost" can be expensive if the person administers the payments system.

**Tell and narrow at the same hour.** The person learns from somebody's voice. The accesses that can cause harm with no way back go during the conversation, with an explanation: "this goes today, for everybody who is finishing; the rest stays until the 31st, so that you can hand over your work". It requires the three areas to agree beforehand, and someone to hold the list of what is irreversible.

Girassol settled on the third. The form gained two fields above the cut-off date: **told by** and **told on**. Without them, the automatic rule does not cut on the date: it warns Jonas, the contracting company and Amparo, and gives one working day. The exception is the cut for risk, signed by two people.

The price shows on the dashboard. The time of exposure is no longer zero. On average it is four hours, and in one case it was 26, because nobody could find the person who was meant to tell. Amparo had to explain the number to audit. She took the written reason, the list of what goes during the conversation and the two signatures. The auditor asked for one thing more: that the delay should have a ceiling.

### What the research supports, and where it stops
Manuela Richter and colleagues, in Germany, ran two experiments with 344 people who imagined being dismissed. They changed one thing at a time. Being treated with **respect** increased the sense of fairness and lowered anger towards the company. So did hearing the news from one's own manager, and not from an outside consultant [@richter2016]. A better explanation of the reasons was welcome and did not, on its own, reduce the anger [@richter2016, p. 30 of the manuscript].

It is a scenario, and not life: nobody lost a job, and a good part of the people were students. The study measures attitude, and not action.

On action, there is an argument and little measurement. Robert Willison and Merrill Warkentin propose that research on computer abuse by employees should look at what comes **before** the intention, and name the disgruntlement born of perceived injustice as one of three areas to study [@willison2013]. We read the abstract. It is an agenda, and not a proof.

Putting it together frankly: we did not find, in this search, a study that compares the three orders and counts the damage. Whoever says "cutting first is safer" and whoever says "telling first is safer" speak from experience. What can be stated is smaller, and helps to decide: the first order **has a certain cost** in respect, paid by everyone who leaves, to avoid a rare harm caused by few. The third avoids almost all the cost and almost all the harm. That reckoning is ours.

::: debate One step up
**As a principal**, Amparo sees that her rule held a hidden assumption: that somebody has already spoken to the person. Every automation that affects people has a human step before it. The design has to show it, with a name and a deadline, or it will be skipped to perfection, every time. She also takes Jonas a sentence ready for the 10th: "it isn't decided yet, and I want you to hear it from me".

**Whoever leads** looks at the budget cut. The decision that took Lia away was made on a spreadsheet, without a line for "who tells her, and when". The director who signs cuts can sign that line along with them. And she can notice what she rewards: the dashboard praised zero minutes of exposure, and nobody was measured by that Thursday morning.
:::

## A friendly phone call changed the second factor
It is 6.50 pm. Someone rings support: it is Jonas, he has a new phone, he is at the airport and needs to approve a payment within ten minutes. He knows the manager's name, the floor and the roof project. The person on support wants to help, because helping is the job. He registers the new device.

It was not Jonas. The password had leaked months earlier, and the second factor was what still held the door. The case is fictional. The pattern is in the Central Bank's report: in 2026 there was improper resetting of authentication mechanisms, with social engineering, giving access to accounts with high privileges [@ref2026, p. 87].

Training support to be suspicious puts the weight on the person with the least power in the story. The design can do better:

- **A change of factor is never completed in the same call.** Support rings back on a number already registered, or the manager confirms by another channel.
- **A newly changed factor comes in with reduced access** for 24 hours: it reads, and does not approve payments.
- **The person receives a warning on the old device and by email**, with a button for "this wasn't me".
- **Whoever says no to "Jonas" is protected in writing**, even if it was the real Jonas, furious, missing the deadline.

The last line decides the other three. If a director complains about the delay the following week and the person on support is reprimanded, the house has taught everybody which rule is the real one.

## Rui comes back, and comes back with all he had
In January, the leak in the roof brings Rui back for three days. The first pass discussed whether he should return. What remains to be seen is **what** returns.

Switching the old account back on is one click, and it is the trap. It returns with the permissions of the whole job, the mailbox and membership of seven groups. To change a seal, Rui needs the alarm system and nothing else. November's account was measured for other work.

Three short rules prevent a return by inertia. **Switching on does not give permissions back**: the account returns empty and receives what the present work asks for. **The reason is the new one**, written with an end date. **The other doors do not reopen by themselves**: the network address and the maker's password need a request of their own, even if that annoys.

The same goes for whoever changes area inside the house, with an aggravating factor: nobody notices the arrival. The person adds the keys of the new place to those of the old. She will often say so herself, if someone asks without a tone of reproach.

## Who pays for the well-shut door
**The contractor goes through the review that the director does not.** The rule asks for special attention to contractors, and has good reasons. It does not excuse the others. Begin the next review with the most powerful accounts, including that of whoever does the reviewing.

**The person on shift becomes a suspect.** A warning at 2 am falls on whoever was working. The first question sets the climate: "was this access yours? What did you need to do?". Whoever asks like that gets an answer. Whoever arrives with an infringement form gets silence, and next time the person finds a path with no warning.

**The small one pays per head.** A credit union with two security people and 60 suppliers will not do everything in the same year. Say what is left for later, with the reason.

## When not to follow this recipe
- **If there is an intruder inside now.** Switching accounts off one by one warns whoever is there. Follow [aula:crisecyber].
- **If there is suspicion about a person.** That is an inquiry, with legal and people management. Do not use the periodic review as a disguise.
- **If the account with no owner sustains something that serves people who are ill, in transit or out of money.** Look for the owner before switching off to see who complains.

# agora
## An hour and a half to find the slowest door
Choose **one** person from outside whose work ended in the last six months. Only one.

1. **Ask five places how she got in**, and not what access she had: accounts, reception, networks, whoever worked with her, and she herself.
2. **Write the date on which each door closed.** Leave blank those that are still open.
3. **Close the open ones** and note the time. If one of them is a machine account, stop and look for the owner first.
4. **Work out the days to the last door.** Compare them with the number the dashboard shows.
5. **Ask for a proof by effect**, agreed in writing: an attempt to get in by the slowest door, refused.
6. **Choose one door that will never again depend on memory.** The one that took longest.
7. **Ask who told the person** that the work was over, and when.

The result fits in two lines and tends to be worth more than the whole review, because it shows a kind of door the review does not know.

::: exemplo Girassol's leaving sheet, one page
"**Person:** (name). **Contract until:** 31/3. **Told by:** the manager at the contracting company, with Jonas present. **Told on:** 24/3, 3 pm. **Went during the conversation:** alarm administration, remote access. **Stays until the date:** email, project folder. **Doors:** account, session at reception, network address, password in the maker's system, equipment certificate. **Last door closed on:** 31/3, 6.20 pm. **Proof:** attempt on 1/4, 9 am, refused at all five. **What she knew and nobody else knows:** noted by Noa."
:::

## Four objections that will come up
**"If I switch it off, something will stop."** It may. That is why you switch off without deleting, in business hours, with someone ready to switch it back on. Finding out at 10 am on a Tuesday, with the team in the room, is much better than finding out in an incident.

**"This supplier has been with us for fifteen years."** That is a reason to trust the person, and the account is not the person. Whoever uses a leaked password has not been here for fifteen years.

**"Audit has never asked for that."** The rule does [@cmn4893, art. 3]. And audit asks for what it knows how to ask for. Taking it a proof by effect tends to change what it goes on to ask of the others.

**"Trying to get in where I shouldn't looks bad."** It does, if it is done without agreement. Show the authorisation first, tell the team that looks after the door and invite one of them to watch. A test that humiliates the operators happens only once.

## Exercises
::: exercicio 1. Which bar do you shorten?
A departure has four doors, with these times to close: account, 1 day; network, 9 days; supplier's system, 40 days; a robot's key, 40 days. You can bring **two** down to zero. Which? What happens if you can only do one?
:::
::: solucao
The two at 40. Access then lasts 9 days. Bringing down only one of the two 40s changes nothing: the maximum is still 40. It is a good argument for anyone asking for budget. Half of the repair costs half and delivers zero. If only one fits, choose by the gravity of what the door reaches, and record that the time did not fall.
:::

::: exercicio 2. The dead rule
A list has three rules, read from top to bottom: (1) allows the office to reach production on the web port; (2) denies any source on the web port; (3) allows the partner to reach production on the web port. The partner complains of not getting in. (a) Which rule never decides? (b) Someone proposes swapping 2 with 3. What changes? (c) And swapping 1 with 3?
:::
::: solucao
(a) Rule 3. Everything it covers is already covered by 2. (b) The partner now gets in, and nothing else changes: the swap only affects the requests in common, which are the partner's. (c) After the swap, the order is 3, 2, 1. The partner gets in and the **office** no longer does, because its rule is now below the denial. Whoever answered "it makes no difference" to (c) should redo it with the list in hand.
:::

::: exercicio 3. The old list
The authority publishes the list of cancelled certificates every 12 hours and takes 2 hours to record a cancellation. Your house fetches it every 6. (a) For how long, on average and in the worst case, is a cancelled certificate still accepted? (b) Which is worth more, fetching every hour or arranging a phone call from the partner, which arrives within 20 minutes?
:::
::: solucao
(a) Mean: $2 + 6 + 3 = 11$ hours. Worst case: $2 + 12 + 6 = 20$. (b) Fetching every hour lowers the mean to $2 + 6 + 0.5 = 8.5$ hours. The phone call, with a block at home, lowers it to less than one hour, when the partner notices the leak and rings. The two add up: the call covers the known cases, and the list, the partner who forgot to ring.
:::

::: exercicio 4. Accept or refuse when in doubt?
For each connection, choose what to do when revocation cannot be checked, and for how long: (a) sending wages to the partner bank, on payday; (b) looking up the dollar rate for the home page; (c) remote access by the alarm supplier.
:::
::: solucao
(a) Accept for a short, written period, with a warning in the first hour, a maximum amount and a confirmation by telephone with the partner. The cost of stopping falls on those waiting for their wages. (b) Refuse and show the last rate, with the time. Nobody is hurt. (c) Refuse. The service can wait, and the access is powerful. A different answer to (a) is defensible if it says who decides to stop and what happens to the wages.
:::

::: exercicio 5. Tell Lia
It is the 10th. The contract will probably not be renewed, and the decision has not been signed. Write what Jonas can say, in up to five sentences, and what he needs to agree beforehand with legal. Mark it from 0 to 5.
:::
::: solucao
One point for each item: (1) it agrees beforehand who speaks, since Lia has another employer; (2) it says what is known and what is not, without promising; (3) it gives a date for the next news; (4) it does not ask for a secrecy that harms her; (5) it acknowledges the work with a fact.

An answer worth 5: "Lia, I agreed with your company that we would speak together. The budget has fallen, and there is a strong chance that the contract will not be renewed on the 31st. It has not been signed yet, and I will speak to you again on Wednesday the 17th with whatever there is. You can look for other work without worrying about what we will think. The alarm inventory you made spared us two nights on call, and I will say so to anyone who asks me."

Whoever says "don't worry" loses a point, and so does whoever tells her by text message.
:::

## A qualifying case: three proofs and a doubt
Financeira Pequi, a fictional lender, receives audit on Friday. You have two days. This is the material.

- **Access.** October review: 212 accounts, 212 approved, none removed. Signed by 14 managers on the same day.
- **Second factor.** A system screen showing "mandatory" for remote access. A technician remarks: "there's also accounting's old entrance, but hardly anyone uses it".
- **Network.** A drawing with production kept apart. One attempt from the office, refused. None from the suppliers' network.
- **Certificates.** A spreadsheet with 38, all within their dates. The revocation lookup has been failing for 11 days, and the system accepts when in doubt. Nobody was told.
- **Small hours.** 1,900 warnings in November. All marked as "checked".

1. Put the five in the order you would tackle them, with the reason.
2. Which two attempts do you ask for today, and from whom?
3. What do you write to audit about the October review?
4. Your director suggests doing a new review by Thursday, "with some removals". What do you answer?
5. What will still be open on Friday, and how do you present it?

::: solucao
**(1)** A defensible order: the revocation lookup, because it is failing **now** and the repair may take minutes; accounting's old entrance, because it is a known door with a password only, if the technician is right; the suppliers' network; the warnings; the review. Whoever puts accounting first is also right, if they say that open access matters more than the unchecked certificate.

**(2)** Getting in by accounting's entrance with a password only, and reaching production from the suppliers' network. Authorised in writing by whoever answers for security, with a set time.

**(3)** What it is: "In October, 14 managers approved 212 accounts on the same day, with no removals. We do not consider this an effective review. We will redo it on a sample of the most powerful accounts and those of contractors, with the contract date alongside."

**(4)** Reviewing the contractors' accounts by Thursday is good, and the removals will be those that turn up. Agreeing on a number of removals for audit to see is manufacturing evidence. Say so with that clarity and offer the honest path: "if we do it by Thursday and find any, we show them; if there is no time, we show the plan". If he insists, the matter goes to compliance.

**(5)** A sheet with five lines: what was found by us, since when, what has been done, owner, date. The 11 days go on it. An audit that discovers by itself a failure the house knew about asks what else was not told.

**Marking criteria.** Excellent: tells what is happening from what is badly documented, proposes attempts with authorisation, refuses the staging without breaking with the director, and puts what is missing in plain view. Good: finds the five problems and gives them all the same weight. Insufficient: spends the two days improving the spreadsheet, or presents the lookup as solved without saying that it went 11 days without working.
:::

## A piece of research that fits in one semester
**Question.** Does asking the person who is leaving how they got in find doors that the formal process does not know?

**Design.** In three or four organisations, follow 40 to 60 departures of contractors. For each one, record the doors in the formal process. Then, a ten-minute conversation with the person, with a fixed script.

**Data.** Doors found only by the process, only by the conversation and by both. With the two lists you can estimate how many escaped both, with the caution explained in [aula:controleevidencia].

**Threats.** Those who agree to talk may be those who left on good terms. The person may leave out a door for fear of having done something wrong. The two lists are not independent.

**Ethical care.** The conversation is voluntary, does not serve to investigate conduct, and this is in writing. An ethics committee assesses it first. The doors found are closed the same day, without the name of whoever told of them in the public record.

# lembrar
## What is firm and what is a bet
| Statement | Strength | Why |
|---|---|---|
| Access lasts until the slowest door | Proved, given the doors | The list of doors is the fragile part |
| A rule covered by the earlier ones never decides | Proved | Holds for a single list read in order |
| Fetching more often a list that changes seldom helps little | Proved in the model | The delay at the other end is estimated |
| The text demands a second factor for getting in from outside and validation of revoked certificates | Firm | Read on 30 December 2026 |
| A second factor greatly reduces intrusion with a leaked password | Well supported | Measured by the seller, on visible attacks |
| Whoever replaces a certificate tends to forget to cancel the old one | Measured in 2014 | Public sites, one episode |
| Respect when giving bad news reduces anger | Supported by experiments with scenarios | Attitude, and not action |
| Telling and narrowing is the best order | **The lesson's bet** | We found no comparison of the three |

**How far we read.** Among the studies, Favero's dissertation and the article by Willison and Warkentin were read in the abstract. The numbers about Brazilian institutions are their own statements. An American report on sabotage by employees, which would have helped in the discussion of the order of steps, did not open as text; we did not use it.

## What is in dispute
::: debate Check revocation or shorten the certificate's life?
**Check.** It is the only defence between the leak and the expiry, and the Brazilian rule demands it [@cmn4893, art. 3, § 12, IV]. Without it, a one-year certificate stolen in January is valid until December.

**Shorten.** On the open internet, checking failed for years. In 2015, mobile browsers did not do it [@liu2015, p. 1]. Ma's team treats revocation as largely ineffective and bets on the shorter term [@ma2023]. One of the largest free certificate authorities switched off its instant status lookup in 2025 and kept only the lists [@letsencrypt2025].

**Where each side is right.** On the internet, with millions of clients nobody administers, the short term wins. On a closed network, with few known participants and a compulsory rule, checking works, and the telephone works better still. Girassol is in both worlds, with its site in one and the payments channel in the other. It needs both answers.
:::

::: debate Who should review: the manager or the machine?
The manager knows who works with whom, and approves almost everything. The machine compares contracts and dates without tiring, and does not know that Rui still has to come back because of the leak. This lesson's position: **the machine removes what has a date; the person decides what has none; and the owner of the exception is always a person.** The study on reviews that approve too much is in [aula:menorpriv].
:::

## Open questions, and how to investigate each one
**How long does the last door really last?** We found percentages of those who say they revoke, and no public measure of the time to the last means of access. Method: this lesson's research, repeated in several sectors. Threat: those who agree to be measured tend to be those who already take care.

**Does the order between telling and cutting change the harm?** We did not find a comparison in this search. Drawing people at random would be hard to defend. It is possible to compare organisations that changed their rule, before and after, counting incidents and also labour claims and voluntary departures. Threat: the harm is rare, and the comparison needs many years or many houses.

**Which night warnings are worth the question?** Method: for three months, record the outcome of each warning and the reason the detector did not know. Then simulate what would have happened if the reason had arrived earlier. Threat: a real attack is so rare that the study measures tiredness, and not protection.

## What would make this lesson change its advice
If the Central Bank details the frequency of review or the type of second factor, as article 24 allows [@cmn4893, art. 24, V], the house's numbers give way. If a study appears, with damage counted, that favours cutting before telling, the leaving sheet changes, and the respectful conversation stays. And if checking the network by program becomes common and cheap, the attempt by hand will serve only to check the program.

## Take this to Monday
- Which was the last door to close at the last departure, and how many days later?
- Which network rule has decided nothing for a year?
- If the list of revoked certificates stops now, who finds out, and how soon?
- Who can change a person's second factor by telephone?
- What access exists here and is on no list? Who was paid to look for it?
- Who did the last person to leave hear it from?
