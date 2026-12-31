# ideia
## Two labels were not enough: the same sheet needs five
*Official texts read on 30 December 2026, for study. Nothing here is legal advice. Scope, wording and deadlines should be confirmed with whoever answers for them in your organisation.*

The first pass used two labels, requirement and choice, and warned that it had not read the financial system's manuals. They have now been read. Banco Cais's sheet changes because of that, and the change teaches more than the five original lines did.

Article 3-A has a sole paragraph telling institutions to follow **all** the technical requirements for the financial system's network set out in the Service Catalogue, the Network Manual and the Security Manual [@cmn4893, art. 3-A, sole paragraph, III]. The Pix Regulation goes further: it lists those three documents among the ones that **make it up** [@bcb1, regulation, art. 2, V to VII]. Anyone who looks for the requirement in the resolution alone is looking in one room of the house.

Inside the manuals there is a surprise. In volume I of the Security Manual, the Central Bank itself labels its guidelines: (OB) for those that must be implemented, (RE) for those it recommends [@manseg1, item 3.2]. The regulator already separates what it orders from what it advises. It is the team that mixes them.

| Label | What it means | The question that holds it up |
|---|---|---|
| **Requirement** | A text in force obliges us, today | Which article, item or page? |
| **Dated requirement** | The text exists and obliges us from a given day | Which day, and what is missing? |
| **Official recommendation** | The regulator advises it in writing | If we do not follow it, where is the reason? |
| **House choice** | We decided it, for a reason | What reason, whose, reviewed when? |
| **Legend** | Everyone obeys and nobody finds the origin | Who said this first? |

The five labels are this lesson's own. The two that were missing are the second and the third, and they are the ones that most change a budget conversation.

::: definicao Origin label, in this lesson
A record beside each design decision, with four fields: the label, the address in the text (or the name of whoever chose), the date on which someone read it and **what would change the label**. A label without a date is a memory.
:::

## Thirteen decisions, reread with the manuals open
Rafael, from cloud, and Pilar, from security, redo Banco Cais's sheet. The five lines have become thirteen.

| Design decision | Label | Origin |
|---|---|---|
| Dedicated, separate instance for Pix in the cloud | Requirement | [@cmn4893, art. 3-A, I, "b"] |
| Two or more factors to administer Pix and STR | Requirement | [@cmn4893, art. 3-A, I, "a"] |
| Check integrity before signing | Requirement | [@cmn4893, art. 3-A, I, "e"] |
| No supplier access to the signing key | Requirement | [@cmn4893, art. 3-A, I, "f"] |
| One certificate to connect, another to sign, both for Pix only | Requirement | [@manseg2, p. 32] |
| Stateful firewall between the financial system's network and the internal one | Requirement | [@redes94, p. 33] |
| Testing and production with no server, container or network in common | Dated requirement: 7 Feb 2027 | [@manseg2, p. 10-11] |
| Key vault (HSM) or an equivalent solution for Pix | Dated requirement: 8 Mar 2027 | [@manseg2, p. 10-11] |
| Key vault for STR | Recommendation | [@manseg1, item 3.6.7] |
| Two data centres far apart | Recommendation | [@redes94, p. 33] |
| Cloud account for Pix only | Choice | Rafael, with a written reason |
| Administrative session recorded on video | Choice | internal audit, years ago |
| Pix dashboard that opens only in room 4 | Legend | nobody knows |

That is six requirements, two dated requirements, two recommendations, two choices and one legend. Three things stand out.

**The same control has different labels in neighbouring environments.** Keeping the key in a specialised device is a recommendation in volume I, which speaks of the whole network [@manseg1, item 3.6.7]. For those who take part in Pix, volume II treats the device, or an equivalent solution, as mandatory by 8 March 2027 [@manseg2, p. 10-11]. "Is the vault mandatory?" has no answer without "for which environment?".

**The video is a choice, and what it records is not.** None of the texts read mentions filming the screen. Volume I does, however, oblige institutions to keep mechanisms that identify and trace **interventions** in the environment [@manseg1, item 3.6.14]. Whoever switches off the video to save money has to show that the text log does that job. The form was a choice; the result is owed.

**The legend is not harmless.** When room 4 floods, someone will swear that Pix cannot be administered from anywhere else.

## "Good practices" that oblige
On 9 November 2026, volume II gained section 1.1. Its title is "Good practices in cyber security". Its first sentence says that Pix participants **must** manage their environments according to them, and that this is compulsory [@manseg2, p. 10]. The document that asked for the change is blunter still: it speaks of mandatory good practices [@drt601, p. 6].

It is a textbook case. Someone who reads titles files the section under advice. Someone who reads verbs files it under duty. A text's title does not settle the label: the verb does, and [aula:norma] shows how to take the whole sentence apart.

There are seven items, with two deadlines. Total separation of testing and production; zero trust, with least privilege, several approvals and quarterly access reviews; well-managed keys and certificates; monitoring round the clock, seven days a week, or an equivalent service; governance, with penetration tests and simulations every six months; supplier risk; awareness campaigns. The items on keys and on monitoring fall due on 8 March 2027. The other five, on 7 February [@manseg2, p. 10-11]. On the day of this reading, 68 and 39 days were left.

Note that 7 February 2027 is a Sunday. Anyone who planned delivery for "the week of the deadline" has planned for after it.

## Why the regulator walks into your house at this point
Resolution 4.893 usually asks for a policy, an assessment and a record, and leaves the form to the institution. In article 3-A it goes into detail: instance, factors, key. The economic explanation helps you see what is at stake, and guess where the next rules will come from.

The international committee that brings central banks together on payments dealt with this in 2018. Fraud in high-value systems begins at **one** participant, at the point where it exchanges instructions with the network. The direct loss stays there. But if the others lose confidence in the messages they receive, each one starts holding payments back on its own account, and the sum of those precautions jams the system [@cpmi178, p. 2]. Whoever decides how much to spend on security looks at their own loss and does not see that whole cost. Investment ends up below what the group needs [@cpmi178, p. 3].

Economists call this an externality. It is the best argument in favour of a requirement, and it brings a limit with it: it explains why the point of contact with the network should be isolated, and it does not explain why the screen should be filmed.

The same strategy draws this lesson's dividing line. The operator of the system should have clear requirements, **and** each participant should set its own, according to its own risk [@cpmi178, p. 4-5]. A house choice is not a missing requirement. It is the second half of the work.

## Who is inside the rule, and through which door
There are three ways in, and they do not open for the same people.

**Article 3-A of CMN Resolution 4.893** applies to institutions authorised by the Central Bank, with exclusions: payment institutions, brokers and others follow a rule of their own. That other rule, BCB Resolution 85, has an article 3-A with the same six items [@bcb85, art. 1 and 3-A]. In both, the items speak of cases of **electronic data communication on the financial system's network**.

**Section 1.1 of the manual** speaks of participants in the Pix scheme [@manseg2, p. 10], a group defined in another way. An institution that takes part in Pix through another one, without connecting to the network, is clearly through the second door. Whether it is through the first is a question for legal, and this lesson does not answer it.

And there is **BCB Resolution 498**, on the provider that connects institutions to the network. It asks the provider to isolate the Pix and STR environments when it also sells the software as a service [@bcb498, art. 17, IX and X]. More than that: it forbids the provider to have access to the signing keys, and tells the institution to **keep possession** of them and to check the transaction before signing [@bcb498, art. 17, § 1, and art. 35, § 1, IV]. The same obligation is written on both sides of the contract.

## What belongs here, and what belongs next door
The fourteen minimum controls are in [aula:cmn5274]. Turning each of them into a test is the work of [aula:rastrear5274] and [aula:acessorede]. The path of a Pix, message by message, is in [aula:pixreal]; the scheme's time limits and contracts, in [aula:pixopen]. How to keep and change keys, in [aula:cripto]. What to ask legal about "dedicated instance", in [aula:regula60].

What stays here is the question none of them answers in full: **what it means to isolate an environment that has to talk to the others**, how to prove it, and what happens to people when someone finds out that the rule was the house's own.

# imagine
## The recipe does not say who gains from the blue tin
Grandmother's recipe is right to separate the text from the habit. And it is right about something less visible: the blue tin **works**. Finding out that it is not compulsory is not the same as finding out that it is bad.

**It misleads about the text.** The recipe is a single sheet, and it does not change. The rules for Pix and STR live in several documents, with different dates. In November, a line that was habit became an obligation. It is as if grandmother suddenly sent a letter: "from March, a metal tin".

**It misleads about innocence.** In the kitchen, nobody profits from the legend. In a company, saying "it is mandatory" ends the conversation, and ending the conversation is worth a great deal to whoever usually loses it. The legend has an author, and the author nearly always had a decent reason.

**It hides the oven door.** The cake has to go in and come out. An oven that never opens is perfectly isolated and bakes nothing.

# preveja
## Five predictions that reading the manuals knocks down
Answer yes or no before you open each one.

**"If I bought a dedicated machine, it is separate from my other systems."** Not necessarily, and here the name misleads. Amazon sells a product called Dedicated Instance. The documentation explains what it separates: the physical machine is reserved for **one account**. And it warns that the machine may share hardware with others **from the same account** that are not dedicated. It also warns that the network disk attached to it does not sit on exclusive hardware [@awsdedicada].

Compare that with the text. The item asks for Pix to be isolated "from the other systems **of the institution**" [@cmn4893, art. 3-A, I, "b"]. The product separates you from strangers. The rule asks you to separate yourself from yourself. Buying the product with the matching name, in the account where billing lives, may leave the two on the same board. With an account for Pix only, the same sentence in the documentation starts to work in your favour.

**"The danger is the unknown neighbour in the cloud."** That neighbour exists. In 2009, a team showed that with a few dollars it could get a 40% chance of placing a machine next to a target's, at a large provider [@ristenpart2009, p. 199]. In 2015, another team found that new defences had killed several of the old techniques, and found new ways of becoming a neighbour at three providers [@varadarajan2015, p. 913]. But the rule points somewhere else. The incidents the Central Bank describes in 2026 start with a valid credential, a breached supplier, a forgotten certificate and too little segregation between environments of the house itself [@ref2026, p. 85-87].

**"With the key in the vault, nobody signs for us."** The vault stops the key from **leaving**. It does not stop someone with authority, or someone with that person's password, from having the key **used**. The part "Watch it unfold" shows this in twenty lines.

**"Pix and STR are about the same thing, so they can live together."** Items "b" and "c" isolate each of them "from the other systems of the institution". STR is one of the other systems as far as Pix is concerned, and the reverse holds too. The reading is ours, taken from the letter of the text; confirm it.

**"If it is a recommendation, I can ignore it."** You can **choose not to follow it**. Ignoring is something else. On the day the only data centre stops, someone will ask who read the recommendation and what they wrote beside it.

## Why the legend spreads so well
Drew Rae and colleagues studied a neighbouring phenomenon in workplace safety, across four projects in Australia: activities carried out in the name of safety that do not contribute to it. They called it safety clutter [@rae2018, p. 4-6].

One of the mechanisms they describe has an awkward name for people who work with rules: **conservatism**. The rule at the top leaves room for judgement, and each level below applies it without the room [@rae2018, p. 13]. "Where appropriate" becomes "always". Swap the building site for the bank, and "equivalent solution" becomes "this device", and "dedicated instance" becomes "its own account, network and room, because the Central Bank says so".

Another finding explains why it stays. In all the organisations studied, nobody asked for evidence to **add** an activity, and everybody asked for it to **remove** one [@rae2018, p. 29]. The path runs one way only. The team calls it a ratchet effect [@rae2018, p. 17].

The study is qualitative, was partly paid for by companies in the sector, and is about accidents rather than digital crime. Carrying it over to our case is this lesson's doing. It is useful for one reason: it predicts that the sheet of labels will grow by itself, and will shrink only if someone sets a date for that.

## What institutions say about themselves
One last prediction, with a number. What share of Brazilian financial institutions says it demands a second factor on **all** privileged accounts? Write down your guess.

In the Central Bank's survey of the first half of 2026, 65% said they used several factors on privileged accounts, and 72% for access from outside the network [@ref2026, p. 87]. The rule asking for a second factor to administer Pix and STR had an adaptation deadline of March that same year [@cmn5274, art. 2].

Be careful with the quick conclusion. The survey question covers any privileged account, at 1,365 institutions, many of them with no direct connection to Pix. The answers are the institutions' own. The number does not measure non-compliance. It shows where intuition tends to go wrong: the control most often quoted in talks is still missing in about a third of the answers, in the very place the year's incidents exploited.

# rodar
## To isolate is to be able to cut the bridge and have nothing left
What does it mean, precisely, for an environment to be isolated if it takes orders from the branch, sends logs to audit and fetches money from STR? The most useful answer we read dates from 1981.

John Rushby proposed thinking of a secure system as if each part lived on its own machine, physically separate, joined to the others by a few known wires. A shared computer does the job when the parts **cannot tell** life inside it from life in that set of separate machines [@rushby1981, p. 9 of the reprint]. The test he suggests is elegant: cut the **permitted** channels. If the parts are then completely isolated, the permitted channels were the only ones [@rushby1981, p. 12 of the reprint].

::: definicao Isolated environment with declared bridges
An environment is isolated, relative to a list of bridges, when every influence on it from outside passes over some bridge on the list. The test: remove the bridges on the list and ask whether anyone outside still reaches anything inside.
:::

The definition is this lesson's, inspired by Rushby, who was dealing with information flow inside one computer. It changes the team's question. "Is Pix isolated?" cannot be answered. "Apart from these five bridges, what else reaches Pix?" has an answer, and the answer is a list.

Jerome Saltzer and Michael Schroeder had given, in 1975, the advice that goes with it: keep to a minimum the mechanism that is **common** to more than one user, because everything shared is a possible path between them [@saltzer1975, section I.A.3, "h"]. The single monitoring for Pix and STR, from the first pass's decision, is exactly that: a common mechanism.

```svg alt="The Pix environment in the centre with five declared arrows: orders, STR top-up and release go in; notices and logs come out; a dashed line with a question mark stands for what is not on the list" legenda="Five bridges with names. Isolating means proving that the dashed line does not exist."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Five bridges, and the question of a sixth</text><rect x="140" y="44" width="120" height="236" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="200" y="70" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">Pix</text><text x="14" y="90" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">orders</text><path d="M14 100H126" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M138 100l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 100H136"/></circle><text x="14" y="150" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">top-up (STR)</text><path d="M14 160H126" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M138 160l-10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 160H136"/></circle><text x="14" y="210" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">release</text><path d="M14 220H126" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M138 220l-10 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="2.6s" repeatCount="indefinite" path="M14 220H136"/></circle><text x="276" y="120" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">notices</text><path d="M262 130H374" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M386 130l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 130H384"/></circle><text x="276" y="190" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">logs</text><path d="M262 200H374" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round" /><path d="M386 200l-10 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 200H384"/></circle><path d="M276 262H372" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 6"/><text x="324" y="252" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="276" y="286" font-size="15" fill="#fb8b8b" text-anchor="start">and what else?</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">cut all five: silence should remain</text></svg>
```

## Four layers approved, three paths open
The first pass swapped "do they have different names?" for "what do they have in common?", layer by layer. That is progress, and it still lets one mistake through. [aula:projeto10] showed a case, with network and roles. Here is the general rule.

The program keeps links between places, each on one layer. The permitted bridges are left out: this is the design **after the cut**. It looks for paths from outside to Pix, first one layer at a time.

```python rodar
from itertools import combinations

# (from, to, layer). The permitted bridge is left out.
links = [
    ("billing", "release server", "network"),
    ("release server", "Pix account", "roles"),
    ("portal", "backup server", "network"),
    ("backup server", "Pix disk", "backups"),
    ("support", "dashboard", "roles"),
    ("dashboard", "agent in Pix", "monitoring"),
]
outside = ["billing", "portal", "support"]
layers = sorted({layer for _, _, layer in links})


def reaches(start, looked_at):
    seen, queue = {start}, [start]
    while queue:
        here = queue.pop()
        for source, target, layer in links:
            new = target not in seen
            if source == here and layer in looked_at and new:
                seen.add(target)
                queue.append(target)
    return any("Pix" in place for place in seen)


def holes(looked_at):
    return [o for o in outside if reaches(o, looked_at)]


for layer in layers:
    print(f"only {layer:<12}", holes({layer}) or "no path")
for pair in combinations(layers, 2):
    if holes(set(pair)):
        print("together:", " + ".join(pair), holes(set(pair)))
print("all:", holes(set(layers)))
```

One layer at a time, everything passes. Together, three paths. Billing reaches the release server over the **network**, and that server writes to the Pix account through its **roles**. Whoever examined the network saw that billing does not reach Pix. Whoever examined the roles saw that billing has no role in Pix. Both reports are right.

```svg alt="On the network layer billing reaches release and stops; on the roles layer release reaches Pix and billing does not reach release; with both together there is a whole path from billing to Pix" legenda="Each layer is cut in a different place. Put together, no cut is left."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Two green checks, one open path</text><text x="14" y="52" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">network only</text><rect x="14" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="62" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">billing</text><rect x="150" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="198" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">release</text><rect x="290" y="60" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="338" y="82" font-size="15" fill="#a9b7c6" text-anchor="middle">Pix</text><path d="M112 77H138" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M149 77l-10 -6v12z" fill="#6aaeff"/><text x="268" y="83" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">×</text><text x="14" y="122" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">roles only</text><rect x="14" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="62" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">billing</text><rect x="150" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="198" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">release</text><rect x="290" y="130" width="96" height="34" rx="10" fill="#17202c" stroke="#475569" stroke-width="2.5" /><text x="338" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">Pix</text><text x="130" y="153" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">×</text><path d="M248 147H278" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M289 147l-10 -6v12z" fill="#f472b6"/><text x="14" y="204" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">both together</text><rect x="14" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="62" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">billing</text><rect x="150" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="198" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">release</text><rect x="290" y="212" width="96" height="34" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="338" y="234" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Pix</text><path d="M112 229H138" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M149 229l-10 -6v12z" fill="#6aaeff"/><path d="M248 229H278" fill="none" stroke="#f472b6" stroke-width="3" stroke-linecap="round" /><path d="M289 229l-10 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M62 254H338"/></circle><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">the hole lives in the middle piece</text></svg>
```

::: teorema Approving each layer does not approve the whole
Let $E = E_1 \cup \dots \cup E_k$ be the set of links left after the bridges are removed, divided into $k \ge 2$ layers. **1.** If there is a path from outside to inside using only links of one layer $E_i$, there is a path in $E$. **2.** The converse fails: there may be no path in any $E_i$ on its own and a path in $E$. **3.** If every path from outside to inside has been eliminated in $E$, then each layer is clean too.
:::

::: demonstracao
**1.** A path in $E_i$ is a path in $E$, because $E_i \subseteq E$. **3.** This is the same statement read backwards: if $E$ has no path, no subset has one. **2.** One example is enough. Take three places, $f$ outside, $m$ in the middle and $p$ inside, with $f \to m$ on layer 1 and $m \to p$ on layer 2. In $E_1$ you never get to $p$. In $E_2$ you never leave $f$. In $E$, the path $f \to m \to p$ exists.
:::

Item 3 says which examination stands for them all: that of the whole. Item 2 says where to look: at the places in the **middle**, which belong neither to Pix nor to billing and which both teams call infrastructure. Release server, backup server, monitoring dashboard, identity directory. They are few, their owner is looking elsewhere, and they hardly ever appear in the drawing that goes to the board.

::: limite What this program does not see
The program knows the links somebody wrote down. A forgotten link vanishes from the model without leaving a trace. And it treats every link as certain, when some of them need a mistake or a stolen password. Use it to find questions, and not to sign off compliance.
:::

## The vault obeys whoever talks to it
Item "e" asks the institution to validate integrity **end to end** before signing [@cmn4893, art. 3-A, I, "e"]. Item "f" takes the key out of third parties' reach. Why both, if the key is already protected?

Because a well-kept key signs whatever it is handed. Mike Bond and Ross Anderson showed, in 2001, that key vaults could be beaten **through the front door**: with valid commands, given in an order nobody had foreseen [@bond2001, p. 1 of the manuscript]. Matteo Bortolozzo and colleagues tested 17 commercial devices in 2010 and managed to attack 9. The other 8 offered very restricted functions [@bortolozzo2010, p. 260]. The uncomfortable lesson is in that last part: safety came from the vault knowing how to do **little**.

The problem here does not even require extracting the key. The program has a vault that signs anything. Three versions of the check try to protect it.

```python rodar
import hashlib


def digest(order):
    text = f"{order['to']}|{order['amount']}"
    return hashlib.sha256(text.encode()).hexdigest()[:8]


confirmed = {"to": "ana", "amount": 150}
kept = digest(confirmed)


def vault(order):  # signs whatever it is handed
    return f"signed {order['to']} {order['amount']}"


def check_then_fetch_again(queue):
    if digest(queue[0]) != kept:
        return "refused"
    queue[0] = {"to": "ana", "amount": 1500}  # swapped here
    return vault(queue[0])


def check_what_is_signed(queue):
    order = dict(queue[0])  # one copy, used to the end
    queue[0] = {"to": "ana", "amount": 1500}  # same swap
    if digest(order) != kept:
        return "refused"
    return vault(order)


def check_against_the_message_itself(queue):
    order = {"to": "ana", "amount": 1500}  # arrived altered
    copy = digest(order)  # the copy came from the same place
    return vault(order) if digest(order) == copy else "refused"


for f in (check_then_fetch_again, check_what_is_signed, check_against_the_message_itself):
    print(f"{f.__name__:<33}", f([dict(confirmed)]))
```

The first one checks and then **fetches the order again** from the queue. Between the two reads, someone swapped the amount. The check took place, it is on record, and the signature went on something else. The second takes a copy, checks the copy and signs **the same copy**. The third carefully checked a message against itself.

::: teorema A copy born in the wrong place approves everything
If the comparison copy is computed from the message that arrived, and not from the order the person confirmed, the check accepts any message.
:::

::: demonstracao
Let $h$ be the digest and $m$ the message that arrived, altered or not. The copy is $v = h(m)$. The check accepts when $h(m) = v$, that is, $h(m) = h(m)$, which is always true.
:::

It looks silly written like that. In production, the sentence is "the signing service recalculates the digest and compares it with the digest that came **with** the message". Whoever changed the message changed both. "End to end" means that one of the ends is the person who confirmed, or the first system they trusted. Keep two rules: the copy comes by a route that whoever alters the message does not control, and what you check is **the same bytes** you sign. In Pix, the signature covers the header, the document and the certificate data [@manseg2, p. 15-16]. Checking a field that is not part of the signature protects nothing.

## The floor turns "how long" into "how much money"
Suppose everything has failed: someone is sending valid orders in the bank's name. [aula:pixreal] introduced the balance floor with an automatic block. It is **optional** for the participant: setting the minimum limit is among the duties of those who connect directly, and switching the block on or off is a recorded choice [@bcb195, regulation, art. 18, VII, "c" and "d", and art. 26-A]. It is a good place to apply the labels with a sum.

```python rodar
def night(balance, floor, per_min, reaction, top_up=0, every=0):
    """Thousands. Returns what left before anyone acted."""
    out = 0
    for minute in range(1, reaction + 1):
        if every and minute % every == 0:
            balance += top_up
        if balance - per_min < floor:
            return out, f"blocked in minute {minute}"
        balance -= per_min
        out += per_min
    return out, "someone acted"


cases = {
    "no floor, 90 min": (20_000, 0, 200, 90),
    "no floor, 180 min": (20_000, 0, 200, 180),
    "floor of 12 m, 180 min": (20_000, 12_000, 200, 180),
    "floor and automatic top-up": (20_000, 12_000, 200, 180, 5_000, 20),
}
for name, data in cases.items():
    out, end = night(*data)
    print(f"{name:<27} left {out:>6} | {end}")
```

The figures are invented: a working-day afternoon, 20 million in the account, 200 thousand leaving per minute. With no floor, the loss depends on how long it takes someone to notice. With a floor of 12 million, it stops at 8, whether or not the team is watching. The last line is the surprising one. The floor is still there, and 36 million left.

::: teorema The floor limits the loss to what was put above it
Let $S$ be the balance at the start, $L$ the floor and $A$ the sum of everything that entered the account in the period. If every order that would take the balance below $L$ is rejected, the total that left is at most $S + A - L$.
:::

::: demonstracao
After each accepted order, the balance is at least $L$. The final balance is $S + A$ minus what left. So $S + A - \text{left} \ge L$, and $\text{left} \le S + A - L$.
:::

The term $A$ is the hole. Automatic top-ups exist for a good reason: nobody wants the bank's Pix to stop for lack of balance. The regulation provides for money to come from STR [@bcb195, regulation, art. 44, I], and blocking the account does **not** stop those top-ups [@bcb195, regulation, art. 18, § 5, II]. If a robot covers the balance every time it falls, the floor protects a bucket with the tap running.

The clock changes the sum. STR works on business days, from 6.30 am to 6.30 pm, with an extra window for these top-ups that normally runs until 7 pm [@bcb105, regulation, art. 17 and 18]. At night and at weekends the STR tap closes by itself, and $A$ shrinks. In exchange, someone has to **fill up beforehand**, and on Friday afternoon the $S$ in the theorem is the largest of the week. Friday's floor should not be Tuesday's.

```svg alt="Two buckets with the same floor of 12; 8 leaves the first and the flow stops; the second has an open tap above it and 36 leaves" legenda="The floor is the same. The tap is what changes. Figures in millions, invented."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Same floor, two losses</text><path d="M30 78L44 230H156L170 78" fill="#17202c" stroke="#a9b7c6" stroke-width="3" stroke-linejoin="round"/><path d="M37 160L44 228H156L163 160Z" fill="#1f3b63"/><path d="M34 160H166" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="100" y="200" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">floor 12</text><text x="100" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no top-up</text><path d="M164 142H188" fill="none" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.8s" repeatCount="indefinite" path="M164 142H188V210"/></circle><path d="M230 78L244 230H356L370 78" fill="#17202c" stroke="#a9b7c6" stroke-width="3" stroke-linejoin="round"/><path d="M237 160L244 228H356L363 160Z" fill="#1f3b63"/><path d="M234 160H366" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="300" y="200" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">floor 12</text><text x="286" y="62" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">top-up on</text><path d="M364 142H388" fill="none" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.8s" repeatCount="indefinite" path="M364 142H388V210"/></circle><text x="100" y="130" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">8</text><path d="M392 48H356V76" fill="none" stroke="#34d399" stroke-width="5" stroke-linecap="round" /><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="1.8s" repeatCount="indefinite" path="M392 48H356V146"/></circle><text x="300" y="130" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">36</text><text x="100" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">stops by itself</text><text x="300" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">stops if someone acts</text><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">most that can leave: balance + inflow − floor</text></svg>
```

Notice what has happened to isolation. The bridge between STR and Pix is necessary, declared and legitimate. And it is the one that decides the size of the loss. **Isolating well is not about having few bridges; it is about knowing what each one can cost.** The top-up bridge needs a limit of its own, per hour and per day, and someone to confirm anything above it.

::: limite What the sum assumes
A steady outflow, a single attacker and no money received in the period. Incoming Pix also raises $A$, without anyone asking. The theorem still holds, and the limit is looser than the sum suggests.
:::

## What a wrong label costs
There are two mistakes, and they are neither the same size nor equally noisy.

| Mistake | What happens | When it shows | Who notices |
|---|---|---|---|
| Requirement marked as choice | Someone cuts it, in good faith | In the supervisor's examination, or in the incident | Everyone, late |
| Choice marked as requirement | The house pays for it without review | Hardly ever | Nobody |

The first mistake is frightening, so the temptation is to mark everything as a requirement, "to be safe". The bill for the second is silent. Suppose, with invented figures, that a house adds 6 controls a year to its payments environment, each taking 40 hours of work a year, and removes none. In ten years that is 60 controls and 2,400 hours a year, more than one whole person. If each year's review removes or replaces 15% of what exists, the stock stops growing near $6 / 0.15 = 40$.

The second sum is that of a tank: a fixed amount goes in, a fraction of what is there goes out. The level settles where the two are equal. **What decides the length of the list is not how many controls go in, but whether there is a day for them to come out.** In one of the projects it studied, Rae's team estimated the time spent on unnecessary safety activities at 3% of the total cost of the works [@rae2018, p. 27]. It is an estimate, from one project.

There is a third cost, which no spreadsheet shows. When everything is mandatory, the word loses its force for the things that are.

# linhas
## Six items, and the word each one hides
The first pass commented on five lines of the sheet. Here is the whole of clause I of article 3-A, with the word that causes most discussion in each item [@cmn4893, art. 3-A, I].

| Item | Word | What it says | What it leaves open |
|---|---|---|---|
| a | **administrative** access | The second factor is for those who administer, from anywhere, including inside the building | Do program accounts administer? |
| b, c | **other systems of the institution** | The separation is the house against the house | From what point is a system "another" one? |
| b, c | dedicated **and separate** **instance** | Two adjectives: it is not only exclusive, it stands apart | Machine, account, cluster? |
| d | **monitoring the use** | It is not only keeping the credential: it is seeing when it was used | How often does someone look? |
| e | **end to end**, **before** | From the origin to the signature, and not after it | Where is the origin? |
| f | **prohibition of access** | Not for emergencies, not for support, not in the small hours | Is whoever administers the vault a supplier? |

Compare item "b" with its near twin in the providers' rule. There, the dedicated instance is asked for in cases of "**public** cloud" [@bcb498, art. 17, IX]. Here, in cases of "**contracted** cloud computing services". The second is wider: a private cloud run by another company is also contracted. Anyone who read the provider's rule first may have taken the wrong word home. The comparison is ours; the reach of each term is for legal to say.

The vote that justified the change helps in reading its intention. The providers' rule, of September 2025, had created a difference: those who connected through them faced greater demands than those who connected on their own. The December change set out to **level** the two [@votocmn88, p. 3 of the file]. That explains why the texts are so alike, and why a one-word difference deserves attention.

## Physical, logical, and what the provider's paper can prove
"Physical and logical isolation" asks for both things. The logical part can be examined through your own configuration. The physical part, in the cloud, you **cannot see**. You can only ask for it, buy it and keep the statement.

| Part | Physical question | What can answer it |
|---|---|---|
| Processor and memory | Which other systems of ours run on this machine? | Type of contract, account that owns the machine, provider's statement |
| Network disk | Does the volume share hardware? | The service's documentation; at Amazon, the text warns that it does [@awsdedicada] |
| Network | Does traffic pass through shared equipment? | Circuit contract, drawing of the connection |
| Vault | Is the device exclusive? | Type of service bought and the device's certificate |
| Backups | Where does Pix's copy sleep? | The copy's account and key, and who can delete it |

In the texts we read, we found no official definition of "physical isolation" in the cloud. The article gives a clue: in that case, it asks for a dedicated and separate instance to be kept. One reading says that this is the form accepted there. Another, harsher one demands exclusivity of the disk as well. The sheet records both, what each one costs and who chose.

## The network manual has requirements too, and a warning
The Network Manual, version 9.4, of August 2026, has four sentences that touch the design.

**Under no circumstances** may the segment of the financial system's network be joined to the internal network without a stateful firewall that allows traffic to be segregated and controlled [@redes94, p. 33]. It is a requirement, with the strongest wording in the document.

A participant that uses a provider needs **redundant and independent** access to it [@redes94, p. 11]. Also a requirement, and often forgotten by those who think redundancy is the provider's problem.

Data centres far apart, on the other hand, are **recommended** [@redes94, p. 33]. The same paragraph recommends that, if the message's path depends on providers, they should be different ones and share no parts.

And the **hybrid** connection allows Pix to go through a provider and the messages of the SPB domains over a direct link, or the reverse, because those flows can be segregated [@redes94, p. 20]. For anyone looking for isolation, it is a design option hidden in a telecommunications manual.

The warning is this: whoever harms the network or uses it against the manual can be suspended, if necessary **without prior notice** [@redes94, p. 11]. A technical manual with that paragraph is not a leaflet.

## The seven items of section 1.1, each with its trap
November's list fits on a page and changes a lot of work. The middle column gives the core of the requirement, paraphrased [@manseg2, p. 10-11]. The right-hand one is ours.

| Item | What it asks | Where a hurried reading trips |
|---|---|---|
| a | Testing and production with no server, machine, container or network in common; their own credentials, certificates and domains | The verb is to forbid, with no "where possible". Production data copied for tests is not in the sentence, and is still a problem |
| b | Zero trust, least privilege, separate duties, several approvals, **quarterly** review of **all** access | Many houses review only the privileged ones, once a year |
| c | A vault **or** an equivalent solution: it protects the key, resists extraction and separates who administers | That is three properties. "It is encrypted in a file" meets perhaps one |
| d | Round-the-clock monitoring **or** an equivalent service, plus a response plan | Buying the service is allowed; having nobody to answer its call cancels the purchase |
| e | Defined roles, risk assessment, vulnerabilities, penetration tests and simulations **every six months** | The resolution speaks of testing at least **once a year** [@cmn4893, art. 22-A, I]. Which does "every six months" apply to, the list or only its end? |
| f | Supplier and contractor risk, with security clauses | An old contract is a contract too |
| g | Campaigns on message scams and manipulation | The yearly talk has faded by the following week |

Item "e" deserves a pause. In Portuguese the adverb comes after a list: assessments, vulnerability management, penetration tests and simulations. It may qualify the whole list, the last two or only the simulations. It is the same grammatical doubt that [aula:norma] teaches you to take apart. The robust choice, which satisfies every reading, is to run a test and a simulation every six months. If that is too expensive, the doubt goes to compliance with the price beside it.

And notice how the deadlines combine. The key needs a vault in March; testing and production must be separated, **certificates** included, in February. Whoever generates a new certificate in January, keeps it in a file and moves to the vault in March will change everything twice. The dates belong to the regulator. The order belongs to architecture.

## A sentence in the security manual that nobody labels
In explaining why certificates are not verified at every message, volume II states that the Pix systems of participants, providers and Central Bank are connected **only** to the financial system's network and have no connection to the internet [@manseg2, p. 37].

Is that a requirement? The sentence does not say "must". It describes, and builds a technical reason on top of the description. It is a **premise**: if it is not true in your house, a piece of the regulator's reasoning stops holding for you. A Pix environment in the cloud that downloads updates from the internet, or uses a vault service at a public address, contradicts the premise without breaching a "must".

What to do with a premise: write it on the sheet, say whether it is true and, if it is not, take it to security before someone from outside does. That is more honest than forcing it into one of the five labels.

## A bridge has its own record
If isolating means declaring bridges, each bridge deserves a line. Banco Cais's look like this.

::: exemplo The five bridges of the Pix environment
| Bridge | What crosses | Direction | The worst it allows | Who closes it |
|---|---|---|---|---|
| Orders from the channels | Confirmed order, with the copy | in | False order with a true copy | Pix on-call |
| Notices to the ledger | Settled payment | out | Credit without settlement | Accounting |
| Top-up from STR | Money | in | Filling a leaking bucket | Treasury, with two people |
| Logs | Events, without sensitive data | out | Leaking who paid whom | Security |
| Release | New program | in | Everything | Two people, outside the team that wrote it |

**The cut test.** Close all five in the test environment and try to get in from outside, by network, roles, backups and monitoring. Expected result: nothing. Last time: 11 December 2026. Finding: a monitoring agent that accepted commands.
:::

The column that takes work is the fourth. It forces you to write the unpleasant sentence. On the release line, "everything" is the right answer: whoever puts a program in the environment can do anything the program can. That is why the manual asks for several approvals for changes [@manseg2, p. 10], and why that bridge has more people than the others.

Norm Hardy told, in 1988, the story that explains the risk of service bridges. A compiler was authorised to write in a system folder, for a good reason. Someone asked it to save its output under the name of the **billing** file, which sat in the same folder. The compiler obeyed, with its own authority, a request from someone who had none [@hardy1988, p. 36-38]. He called it a confused deputy. The release server, the top-up robot and the monitoring agent are candidates for the part. The question for each: **when it acts, does it use the authority of whoever asked, or its own?**

## A guard on the bridge needs to be dim on purpose
Rushby uses an example that serves us whole. A device encrypts what leaves a computer for the network. Part of the data has to go around the encryption, such as the destination address. That bypass is a risk: a large, complicated program on the inside could send the secret that way. He does not try to prove that the large program is honest. He puts a small **censor** on the bypass, which lets through only what has the shape of a legitimate header [@rushby1981, p. 8 of the reprint].

For Pix, the idea becomes three bridge rules. **Closed format**: known fields, maximum lengths, no free text. **Maximum pace**: so many messages a minute, and the bridge stops above that. **One way**: the reply, if there is one, is another bridge, with another line on the sheet.

The guard is useful because it fits in one person's head. If the bridge's rule needs thirty exceptions, it has become another system, with defects of its own. Hardy made the same complaint about permissions on his system: the last time he wrote down the rule for a program to open a file, it took fourteen "ands" and "ors" [@hardy1988, p. 36-38].

## A label has an expiry date too
Look at the vault line over a year. It changed without anyone at the bank touching the design.

```svg alt="Timeline of the key vault for Pix: recommendation until 9 November 2026, dated requirement until 8 March 2027 and requirement afterwards; this lesson's reading falls in the middle stretch" legenda="The design did not change. The label changed twice."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The same vault, three labels</text><rect x="14" y="60" width="116" height="54" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="72" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">recommended</text><rect x="134" y="60" width="116" height="54" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="192" y="92" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dated</text><rect x="254" y="60" width="128" height="54" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="318" y="92" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">required</text><path d="M14 134H386" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M14 134H386"/></circle><path d="M132 120V148" fill="none" stroke="#e6edf3" stroke-width="2" stroke-linecap="round" /><text x="132" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9 Nov 2026</text><text x="132" y="188" font-size="15" fill="#a9b7c6" text-anchor="middle">version 6.01</text><path d="M252 120V148" fill="none" stroke="#e6edf3" stroke-width="2" stroke-linecap="round" /><text x="252" y="168" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8 Mar 2027</text><text x="252" y="188" font-size="15" fill="#a9b7c6" text-anchor="middle">deadline</text><path d="M170 204V222" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M170 203l-6 10h12z" fill="#34d399"/><text x="170" y="242" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">this reading, 30 Dec</text><text x="200" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">an undated label ages in silence</text></svg>
```

Until 8 November 2026, "a vault for Pix" was a recommendation in volume I, which applies to Pix as well, on top of the duty to look after the key. On 9 November the dated requirement was born. On 8 March 2027 the label changes again. Whoever made the sheet in October and did not note the date of reading has, in December, a wrong sheet that looks right.

The routine that holds this together fits on one line: at each update of the manual, someone reads the **revision history** and the technical requirements document that comes with it, and redoes the labels affected. The one for version 6.01 has seven pages, and the list of changes takes up half of one [@drt601, p. 6]. How to make that a routine, with a queue and an owner, is in [aula:regranova].

A detail for those who check sources: the cover of volume I says version 6.01, and the header of the inside pages still says 6.00 [@manseg1, p. 1-2]. Note the date on the cover and the address of the file. Official documents have header errors too.

## The key has a clock as well
A certificate is the part of the environment that expires by itself. Four rules in volume II make up the calendar.

- The Central Bank deactivates the certificate **24 hours before** its expiry date [@manseg2, p. 37].
- After receiving a new one, the Central Bank has **7 days** to activate it [@manseg2, p. 34].
- More than one can be active at the same time, even for the same purpose [@manseg2, p. 36].
- The archive keeps certificates and **public** keys; storing a private key for that purpose is forbidden [@manseg2, p. 41].

Put the first two together. A certificate that expires at noon on the 20th stops working at noon on the 19th. For the new one to be active for certain, it has to arrive by the 12th, also at noon. Your real slack ends **eight** days before the printed date. And it is better sent on a working day, because support exists only in office hours [@manseg2, p. 34].

The third rule is a gift and a trap. It lets you change without stopping: the new one goes in, the two coexist, the old one comes out. And it lets you forget the last step. The old one is what stayed behind in the Brazilian case of 2026. The task of changing ends only with the old one **deactivated**, and with someone trying to use it and being refused.

# quebre
## Dhaka, 2016: the messages were genuine
The best-documented case we read on this subject is not Brazilian and is not about Pix. In February 2016, 81 million dollars left the account that Bangladesh's central bank held in New York. The source here is the complaint filed with the courts of the United States, with an agent's sworn statement. It is the version of those who accuse, and not a judgment [@doj2018, p. 57].

The mechanism, according to it, fits in four steps.

1. Booby-trapped messages were sent to staff. Somebody opened one.
2. For nearly a year there was movement **inside** the bank's network, from one computer to another.
3. On 29 January 2016, one of those moves reached the system that talked to the international messaging network [@doj2018, p. 63-64].
4. From there came **authenticated** messages, made on the bank's computers, which the bank had not authorised [@doj2018, p. 54].

Read step 4 again with item "e" beside it. The signature worked. The network worked. What was missing was someone asking, before signing: did this order come from a real request?

One more detail matters for the design. The program used in the attack also **deleted** the fraudulent messages from the local database, so that the next day's check would find nothing [@doj2018, p. 75]. The record lived in the place that was broken into. It is the same flaw as the third function in the earlier program: the copy was within reach of whoever tampered with the message.

## Vietnam: when the bridge belongs to a supplier
The same complaint tells another case, with less fame. A Vietnamese bank's connection to the messaging network was managed by a **contracted company**. Each message became a PDF document, kept on that company's server. The bank's staff logged in remotely and read the documents.

The attack was tailored to that way of working. When someone at the bank opened a PDF that would show the fraud, a program standing in for the reader **altered the document** before displaying it [@doj2018, p. 76]. The person checked, with their own eyes, a clean sheet.

```svg alt="What went out, with fraud, passes through the supplier's screen and reaches the person as a clean document; below, the bank's own path carries raw data to reconciliation" legenda="Above, the person checks what the supplier shows. Below, what the bank itself kept."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Checking in someone else's mirror</text><rect x="14" y="60" width="110" height="60" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="69" y="86" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">what left</text><text x="69" y="108" font-size="15" fill="#fb8b8b" text-anchor="middle">with fraud</text><rect x="150" y="50" width="100" height="80" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="84" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">screen</text><text x="200" y="106" font-size="15" fill="#a9b7c6" text-anchor="middle">supplier's</text><rect x="276" y="60" width="110" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="331" y="86" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">what is seen</text><text x="331" y="108" font-size="15" fill="#34d399" text-anchor="middle">all clean</text><path d="M126 90H138" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" /><path d="M149 90l-10 -6v12z" fill="#fb8b8b"/><path d="M252 90H264" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M275 90l-10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 90H274"/></circle><rect x="14" y="176" width="110" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="69" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">raw data</text><path d="M69 122V164" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M69 175l-6 -10h12z" fill="#6aaeff"/><rect x="276" y="176" width="110" height="50" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="331" y="206" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">reconciling</text><path d="M126 201H264" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M275 201l-10 -6v12z" fill="#6aaeff"/><text x="200" y="192" font-size="15" fill="#6aaeff" text-anchor="middle">own path</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 201H274"/></circle><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">the check needs another origin</text></svg>
```

Nobody at the bank was careless in that gesture. The check existed, it was done, and it looked into a mirror held by another house. Carry it over to today: if the provider that connects you to the network also supplies the **screen** on which you check what went out, your check is theirs. The providers' rule asks for audit trails to be accessible to the contracting institution, for reconciliation or risk management [@bcb498, art. 17, § 2, IV]. Ask for the raw data, and reconcile it with your own ledger, on your own system.

## Brazil, 2026: the key nobody switched off
The Financial Stability Report of October 2026 describes, without names, one of the main events of the year. Someone entered a supplier's environment and obtained **private keys** linked to a digital certificate of a client institution. The certificate had not been deactivated after a change in the way of connecting, and was still valid. With it went out fraudulent messages that looked legitimate [@ref2026, p. 85].

Run the sheet of labels over it. Item "f" already existed, with an adaptation deadline of 1 March 2026 [@cmn5274, art. 2]; the report does not give the date of the event, so we do not say that it was breached. The institution's **new** design may have been perfect. What opened the door was the old design, which nobody looked at any more.

Isolation is a property of what **exists**, and not of what is in the current diagram. The list of bridges has to include the dead ones: certificates from before the migration, the previous supplier's accounts, copies made for a test. The survey in the same report, with 1,365 institutions, helps to show the size of this: 47% said they had specific procedures for **ending** the relationship with a supplier [@ref2026, p. 86]. These are the institutions' own answers, and the report warns that they do not measure whether the control works. [aula:cmn4893] deals with that end of contract in full.

::: limite Three cases, no scoreboard
Known cases are the ones somebody discovered and told. They show possible paths, and not how frequent each one is. In this search we found no study measuring how much separating environments reduces the chance or the size of a payments fraud. The rule asks for isolation because of a good argument, and not because of a number.
:::

## The owner of the middle
The theorem's second item says that the hole usually lives in the middle, in a part that belongs to neither side. That has a political consequence.

At Banco Cais, the release server belongs to platform, Quirino's area. It serves forty teams. The cut test found a path through it from billing to Pix. The owner of Pix, Teodora, wants a server to herself. Billing does not want to change anything: for them, it works. Quirino does not want to maintain two.

Each position can be defended. Quirino is measured on cost per team, and a second server worsens his number to improve hers. Billing did not create the risk and would lose a week. Teodora answers for the requirement and is in charge of none of the parts that breach it.

The conversation is stuck while the question is "who is wrong?". It moves when it becomes "whoever receives the protection pays for it, and whoever runs the part decides how". That was the agreement: a separate server for Pix, in Teodora's budget, run by Quirino's team, with two people from Pix approving each release. The price was in plain sight. Quirino's number came to be measured **without** that server, because nobody cooperates with something that punishes them.

One part did not fit in the agreement. The path stayed open for eleven days, between the finding and the new server. The person who accepts such a risk is none of the three: it is whoever answers for the environment to the regulator, in writing, with an end date. [aula:apetite] deals with that signature. Architecture that "makes a note" and carries on has accepted the risk in someone else's name.

## "The Central Bank won't allow it"
In June 2026, Pilar took a request to Banco Cais's investment committee. She wanted a monitoring team, day and night, for the Pix environment **only**. Cost: 1.1 million a year, an invented figure. In 2024 she had explained the risk with care, over twelve pages. Refused. In 2025, with a simulation. Postponed. In 2026 she said one sentence: "the Central Bank requires a 24-hour watch dedicated to Pix". Approved in four minutes.

In December, the principal architect, Noêmia, is preparing the sheet of labels for Thursday's meeting. The operations director, Heitor, has to cut costs and asked for the sheet to find out what he can touch. Noêmia reaches the line about the watch and looks for the address.

For June, she **did not find one**. The SPI regulation already asked for the settlement account to be managed every day, at any hour, and for unusual movements to be spotted in real time [@bcb195, regulation, art. 18, III]. That is close, and it is something else. A security monitoring centre appears only on 9 November: 24 hours a day, seven days a week, "or an equivalent service", by 8 March 2027 [@manseg2, p. 10-11]. And the word **dedicated** is not there.

Pilar's sentence had no support when it was said. Today it has half. And the decision it won may well be a good one.

Notice who Pilar is. She is the same person who, in the first pass, asked Rafael which item the video was in. Those who demand an origin from others also slip when they are tired of losing.

### What each person is protecting
**Pilar** is protecting the environment that keeps her awake, and something she really learned: in this committee, argument loses and orders win. She did not invent the sentence to gain power. She invented it because, the time before, nobody read the twelve pages.

**Heitor** answers for a real cut. If he finds out that a "requirement" was a wish, he will ask how many others are. It is a fair question, and it may bring down the real requirements with the rest.

**Adélia**, from compliance, has a problem of her own. The Central Bank's name was used in a committee, she was in the room and said nothing. She thought it odd and let it pass.

**Noêmia** depends on all three. The sheet is hers, with her name on it.

### Three ways out, and the price of each
**Write today's truth and keep quiet about June's.** "Dated requirement, manual, item d." Not one false word. The cut does not touch the watch. The price: Heitor will decide believing that "dedicated" is mandatory, because nobody told him otherwise. And Noêmia now knows that her sheet hides things when it suits.

**Correct it in the meeting.** The sheet comes out clean. The price falls entirely on Pilar, in public, and on the next genuine requirement she brings. Whoever saw the scene learns not to show Noêmia anything they have doubts about.

**Talk to Pilar first.** That is what Noêmia did, on the Tuesday, in a small room. "I found November's text. It asks for round-the-clock monitoring or an equivalent. I found nothing in force in June, and I did not find the word dedicated. The sheet will say so. I would rather you were the one to say it on Thursday."

Pilar was silent and then said: "If I say that, he cuts it." Noêmia did not promise otherwise. She offered two things that were in her hands: to put a separate line on the sheet for the dedicated part, with Pilar's reason written out in full, and to present both lines herself, right after the correction.

On Thursday, Pilar said: "In June I stated that the Central Bank required a dedicated watch. It did not. Since November it has required the monitoring, without requiring it to be for Pix alone. The dedicated part is my proposal, and the reason is on line nine." Adélia added: "I was in the room in June and I should have asked."

Heitor asked the question everyone was dreading. "What else here is yours, and not the regulator's?" The meeting took two hours. The six requirements went through uncut. The dedicated watch lost half its budget and became a shared service, with alarm criteria of its own for Pix. Pilar left with less than she had in May, and did not pretend that all was well.

That was the price of the best way out: less money for a control that may be missed. What the bank gained does not show on that day. Three weeks later, she asked for the money for the key vault and said: "This one is a requirement, item c, 8 March." Nobody argued.

### What research helps us see
Lauren Edelman, Steven Abraham and Howard Erlanger compared, in the United States, the real risk of a legal theory on dismissal with the risk described in personnel and law journals. They found a striking gap: the professions that explained the threat described it as **larger** than it was [@edelman1992]. Whoever translates the law for the company helps to decide the size of the fear.

Kenneth Abbott, David Levi-Faur and Duncan Snidal give the place a name. Between those who make the rule and those who comply with it there is nearly always an **intermediary**, who interprets, facilitates and monitors, and who can also be captured [@abbott2017]. Pilar, Adélia and Noêmia are intermediaries. Their power comes from an asymmetry: they have read it, and the others have not.

Garry Gray and Susan Silbey, in field studies of safety practices in several organisations, saw that the same regulator appears as an ally, a threat or an obstacle, depending on the position, autonomy and expertise of whoever is speaking [@gray2014]. At Banco Cais it was all three in the same week. Of the three works we read the abstract; none studied Brazilian banks, and the link with the scene is ours.

Theory corrects a hasty reading of the story, the one in which Pilar lied and got caught. Her behaviour was **responding** to something.

::: debate One rung up
**As a principal**, Noêmia understands that the sheet of labels is a tool of power, and that she is holding it. She changes two rules. Whoever says "it is a requirement" writes the address, herself included. And the line "house choice" gets as much space as a requirement, with the reason in full, so that nobody has to dress a wish up as an order. Neutrality, here, is not staying quiet: it is putting the same question to the friend and to the director.

**As a director**, the uncomfortable sentence is another: why did a good proposal have to put on a uniform to be approved? A committee that refuses twelve pages and approves four words has taught people, with money, to say the four words. The repair belongs at the table, and not in Pilar. Set aside part of the budget for risk that no rule demands. Ask, at every "the regulator requires it", *where* and *since when*, without irony. And, once a year, approve a house choice in public because of its reason.
:::

::: exercicio Line nine
Write, in up to 90 words, the line for the **dedicated** watch as Pilar should have written it in June: label, reason, cost, what happens without it and what would make the proposal fall. Then say, in two sentences, what you would answer Heitor if he asked: "if it is not mandatory, why would I pay for it?".
:::

::: solucao
**One possible line.** "House choice, proposed by Pilar in June 2026. A watch that looks only at Pix, day and night: 1.1 million a year. Reason: at night, the general watch takes 40 minutes on average to look at a Pix alarm, and in that time 8 million above the floor can leave. Without it, we raise the floor and accept more refusals in the small hours. The proposal falls if the general watch answers within 10 minutes, measured over three months."

**To Heitor.** "Because today 40 minutes are worth up to 8 million, and there are two ways of buying that time back: people or a higher floor. The floor is cheaper and refuses customers' Pix payments; I want you to choose knowing that."

**Marking, from 0 to 5.** One point for each item: the label says "choice", without appealing to the regulator; the reason has a measurement, and not an adjective; the cost appears; there is a cheaper alternative, with its price; it says what would bring the proposal down. Take off a point if the answer to Heitor threatens ("if anything goes wrong, it is your fault").

The figures are invented: 40 minutes times 200 thousand a minute makes 8 million.
:::

## When separation hurts
**Those on call.** Two environments, two screens, two sets of credentials, sometimes the same person. Separating systems without adding people swaps a risk for exhaustion.

**Those waiting for the Pix.** A high floor and an automatic block protect the bank and refuse somebody's payment at the chemist's till. The refusal also needs a number, an owner and a message that explains. [aula:pixreal] tells the side of whoever answers the phone.

**The small institution.** Accounts, vaults, watches and half-yearly tests have a fixed cost that does not shrink with size. A small cooperative pays proportionally more for the same rule. Buying together helps, and creates a part common to several houses, which is the subject of [aula:cmn4557].

**Those who analyse.** An environment so closed that the fraud team does not receive the events is safe and blind. The outgoing bridge exists for that.

## When not to use this sheet
- **In the middle of an incident.** Nobody discusses labels with money leaving. Close the bridge and come back to the sheet later.
- **To win arguments.** If the sheet appears only when someone wants to cut or to block, it has become a weapon.
- **As an opinion of counsel.** The label "requirement" put there by architecture is a reading. Compliance or legal confirms it, in writing.
- **On a system that will die within weeks.** List the bridges, close the ones you can and spend the time on switching it off, certificates and accounts included.

# agora
## Monday: ninety minutes with thirteen lines
Call whoever operates, whoever looks after security and someone from compliance. Choose one environment only.

1. **List the decisions from memory (15 min).** Without opening a document. What each person thinks is mandatory is already a finding.
2. **Each person labels in silence (10 min).** The disagreements are what the meeting produces.
3. **Open the texts (35 min).** The resolution or the equivalent rule, both volumes of the security manual, the network manual. Write down address, date of reading and deadline.
4. **List the bridges (20 min).** In, out, service, and the dead ones. One line for the worst each one allows.
5. **Book two tests (10 min).** Cutting the bridges in the test environment, and the question "if I swap the amount here, does anyone refuse?".

If a legend is left over, ask whoever has been there longest. Many have a forgotten reason that still holds. Give credit to whoever remembered.

## Exercises
::: exercicio 1. Basic: which label is this?
Classify each one and say where to look. (a) "For Pix, the certificate that opens the connection does not sign messages." (b) "Our STR uses a key vault." (c) "Only Dora approves changes to Pix." (d) "Testing shares no server with production."
:::

::: solucao
(a) Requirement, volume II, p. 32. (b) Recommendation in volume I, item 3.6.7; following it is a house choice, with official advice in its favour. (c) Half and half. From 7 February 2027, changes call for **several** approvals [@manseg2, p. 10-11]. One person alone does not meet that, and "Dora" is a choice or a legend. (d) Dated requirement, the same February one.
:::

::: exercicio 2. Basic: what the floor theorem answers
The account holds 30 million, the floor is 24 and the automatic top-up limit is 10 million a day. What is the largest possible fraudulent outflow in a day, with no other receipts? And if the floor rises to 28?
:::

::: solucao
$S + A - L = 30 + 10 - 24 = 16$ million. With a floor of 28: $30 + 10 - 28 = 12$. Raising the floor by 4 lowered the loss by 4. Cutting the automatic top-up would lower it by 10, without refusing legitimate payments while there is balance. Compare the two before you touch the floor.
:::

::: exercicio 3. Intermediate: the provider's vault
A bank uses a cloud provider's key vault service. The key is born inside it and cannot be exported. The provider applies updates to the device. Item "f" forbids suppliers access to private keys. Is it met?
:::

::: solucao
The text does not answer, and anyone who says yes or no with confidence is choosing a reading. **In favour:** nobody at the provider sees the key, and the rule speaks of access **to the key**. **Against:** whoever administers the device or the permission system could, in theory, have it used, and the lesson's program showed that use is what matters.

What to gather before taking it to legal: the statement and certification of the device; who grants permission to use the key, and whether the provider can grant it to itself; a record of each use, kept outside the provider; and the cost of the alternative, a vault administered by the house. The master's dissertation by André Bereza Júnior, at UFSC, proposes exactly that the **owner** of a vault should be able to know which attack happened, when and by whom, at any point in the device's life [@bereza2013, abstract]. Ask your provider for that and see what the answer is.
:::

::: exercicio 4. Intermediate: find the path
Pix and billing have separate accounts, networks, administration and keys. Both send their backups to a shared server, administered by the billing team. The first pass's four-layer test comes out all green. Is there a path? To do what?
:::

::: solucao
There is. Whoever administers billing administers the backup server and can read or swap Pix's copy. **Reading** reveals customers' payments. **Swapping** waits: on the day Pix is restored, it comes back with whatever someone put there. The second is a bridge with a delay, and today's reachability test does not show it, because nothing crosses today. Repair: Pix's copy in its own account, with its own key, and deletion that requires another team.
:::

::: exercicio 5. Advanced: prove it, or knock it down
"If no pair of layers, taken together, has a path from outside to Pix, then all of them together have none either." True or false?
:::

::: solucao
False. Take four places $f, a, b, p$ and three links, one per layer: $f \to a$ on the network, $a \to b$ in the roles, $b \to p$ in the backups. Any pair of layers leaves a stretch missing: network and roles stop at $b$; network and backups stop at $a$; roles and backups never leave $f$. The three together join $f$ to $p$. The argument extends: a path with $k$ links on $k$ different layers appears only when all $k$ are looked at together. So there is no safe saving in testing by pairs.
:::

::: exercicio 6. Advanced: the independent copy
The person confirms in the app. The app's server records the order, computes the copy and sends both to the signing service through different queues. Can someone who breaks into the app's server pass an altered amount? What changes if the person's device signs the order?
:::

::: solucao
They can. Order and copy are born on the **same** server; the two queues separate the transport, and not the origin. By the theorem, the check compares two children of the same lie.

If the device signs the order with a key the server does not have, the origin end moves back to the person, and an amount swapped on the server is refused. Three problems remain: the device may be compromised and show one amount while signing another; the person may have been deceived and be genuinely confirming a scam; and orders born from a company's file have no device at all. Each solution moves the question "where is the origin?" to a better place. None of them closes it.
:::

## A qualifying question: the finance company and the 39 days
::: exercicio 7. What goes on Wednesday's sheet?
Financeira Umbu, fictional, is an authorised financial institution and takes part in Pix connected through a provider. Today is 30 December 2026. Facts:

1. Pix runs in a cloud account together with billing. The networks are separate, and the Pix machines were bought as "dedicated".
2. Testing and production of Pix share a container cluster.
3. The signing key is in an encrypted file on the Pix server. The provider has, "for emergencies", a copy.
4. The commercial director has promised a partner a new product for 1 March, which uses the same people.
5. The budget pays for **two** of these three by March: separating testing, buying a vault, opening an account for Pix only.
6. The technology manager says: "the provider is accredited by the Central Bank, so the copy of the key is covered".
7. The security analyst, Iolanda, warned about the copy in August, by message. Nobody replied.

Write the sheet: labels, order, what to ask for, from whom, and what to say to the commercial director and to Iolanda. One page.
:::

::: solucao A defensible answer, with comments
**Today, before the sheet: the copy of the key.** It is the clearest requirement and already overdue: supplier access is forbidden [@cmn4893, art. 3-A, I, "f"], possession belongs to the institution [@bcb498, art. 35, § 1, IV], and the adaptation period ended on 1 March 2026 [@cmn5274, art. 2]. Accreditation does not authorise it: the very rule that accredits the provider forbids it access to the key [@bcb498, art. 17, § 1]. **Asking for the copy back does not solve it**, because nobody can prove that no other was kept. The way out is to generate a new key and certificate, change over and **deactivate** the old ones. The 2026 case is exactly this. Small cost, outside the list of three. Compliance and legal know today, and decide whether there is anything to notify.

**The shared account: overdue requirement, with doubt about the form.** Dedicated machines in the same account as billing may share hardware with it [@awsdedicada], and administration is common. "Own account" is not in the text; **isolating from billing** is. There may be a cheaper form, and in January someone has to show it or open the account.

**Testing: dated requirement, 7 February.** There are 39 days left, and the day falls on a Sunday.

**Vault: dated requirement, 8 March.** An equivalent solution is accepted.

**Three things, money for two.** None of the three is optional, and the sheet cannot pretend that it is. Strong answer: tell the board that the budget does not cover what the text asks for, with three routes. *More money.* *A cheaper form*: a contracted vault service in place of the device, with the doubt in exercise 3 answered first. *Smaller scope*: postpone the product and use the people. Choosing on your own which two requirements to meet is deciding above your authority.

**To the commercial director.** "If the product goes out on 1 March, one of the two rule dates falls. Today I bring what it takes to keep all three, and what it costs to postpone the product by four weeks. The choice is the board's, in writing."

**To Iolanda.** "You warned us in August and you were right. Your warning is on the sheet, with its date. From now on, whoever receives a warning like that has two days to answer." Without the last sentence, the first is consolation.

**Marking, from 0 to 10.** Key changed, and not returned (2). Accreditation separated from authorisation (1). "Dedicated" read against billing, and not against strangers (2). Dates right and Sunday noticed (1). Budget conflict taken to whoever decides, with options (2). Answer to the director with a price, without a threat (1). Iolanda acknowledged, with a concrete change (1). An answer that puts the account before the vault, with an argument, is worth the same.
:::

## A research project that fits in a term
**Question.** How much of what a team calls mandatory has an address in a text in force?

**Method.** In 6 to 10 institutions, each participant lists and labels, alone, 15 decisions about the payments environment. Two people with legal training, without seeing the answers, look for the origin of each one. Measure the agreement between the two, the share with no origin and who created those.

**Data.** Anonymous sheets, with role and length of service. No network drawing and no weakness: only the sentence of the decision.

**Threats to validity.** Those who agree to take part may be better organised. The list of 15 may lean towards what is famous. "No origin found" is not "no origin". And there is an ethical risk: the sheet may expose whoever invented the rule. Agree beforehand what goes back to management, which is nothing with a name on it.

# lembrar
## What is firm and what is a bet
| Statement | Support |
|---|---|
| Article 3-A asks for Pix and STR to be isolated from the institution's other systems | Official text, read on 30 December 2026 |
| Section 1.1 of the manual obliges Pix participants, with deadlines on 7 February and 8 March 2027 | Official text, version 6.01 |
| Approving each layer does not approve the whole | Proved here |
| The floor limits the loss to balance plus inflow minus floor | Proved here, with the regulation's rejection rule |
| A key vault can be attacked with valid commands | Measured on 17 devices, in 2010 |
| "Dedicated", in the product's name, separates accounts, and not systems in the same account | Provider's documentation, on the date of reading |
| An account of its own meets the isolation asked for | Common reading, to be confirmed with legal |
| Pix and STR need to be separated from each other | This lesson's reading, taken from the letter of items "b" and "c" |
| Separating environments reduces payments fraud | Good argument; we found no measurement |

*How far we read. Of this lesson's 28 works, 4 were read only in abstract: three support the reading of Pilar's scene, and the fourth is the dissertation on key vaults. The rules were read in the articles we cite; the manuals, in the sections given in the notes.*

## What is in dispute
::: debate Should the regulator state the result or the form?
**For the result.** The manual itself says that requirements should rest on market standards, without choosing a product [@manseg2, p. 6]. A fixed form ages, and the phrase "two data centres far apart" means different things each decade.

**For the form.** Those who read "isolation" in five ways comply in five ways, and the cheapest wins. Rae and colleagues also observed that goal-based rules can **increase** clutter: not knowing what is enough, each house does more, so as to have something to show [@rae2018, p. 22-23].

**What would settle it.** Comparing houses under the two kinds of rule, measuring real separation and cost. Section 1.1, which mixes "sharing servers is forbidden" with "or an equivalent solution", is an experiment nobody designed.
:::

::: debate May a person exaggerate in a good cause?
**Some defend it.** If the committee hears only threats, the alternative to exaggeration is an unprotected environment. June's result protected people who will never know.

**The opposing argument is not only moral.** The sentence works because people trust it, and each use spends a little of that trust. The one who pays is the next genuine requirement, perhaps brought by someone else.

**This lesson's limit.** Knowingly misinforming whoever decides is not a communication style. If the committee does not work, repair the committee, or take the risk in writing to whoever is above it. [aula:limitesdiscordar] deals with the point at which disagreeing from the inside is no longer enough.
:::

## Open questions, and how to investigate each one
::: aberto What counts as physical isolation in the cloud?
**Method:** gather the forms used by authorised institutions and what each provider states in writing, and ask the regulator for guidance. **Data:** contracts and statements, without names. **Threat:** those who use the weakest form do not answer.
:::

::: aberto How much does separation reduce the damage?
**Method:** match incidents with the design that came before them, in a database kept by the supervisor. **Data:** the 99 incidents recorded up to September 2026 [@ref2026, p. 85] would be a start, if each house's design were known. **Threat:** houses that separate also do twenty other things.
:::

::: aberto Which floor should you choose?
**Method:** simulate, with each house's history, legitimate refusals and maximum loss for several floors, by hour and day of the week. **Data:** balance and outflows minute by minute. **Threat:** a past without attacks does not show the night of the attack.
:::

## What would make this lesson change
A new version of the manuals changes labels and dates: redo the table of thirteen lines. Official guidance on physical isolation ends the doubt about the dedicated machine. If Amazon changes what the product separates, prediction number one falls. And if someone shows that committees decide the same with or without the regulator's name, Pilar's scene loses its explanation, though not its price.

## Take this to your next meeting
1. Where is it written, and on what day did someone read it?
2. Is it a requirement today, or from a date?
3. Apart from the bridges on the list, what else gets in there?
4. Are the bytes you check the same ones you sign?
5. Which certificate from before the change still works?
6. Does the automatic top-up have a daily limit?
7. Which good proposal, in this house, gets through only when someone says it is mandatory?
