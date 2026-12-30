# ideia
## A text binds you through one of four doors
*Readings made on 29 December 2026, for study. Nothing here is legal advice. Confirm scope, wording and deadlines with whoever answers for this in your organisation.*

The first pass separated rules from references. The separation works, and it hides a question: **how** does a text nobody voted for become an obligation? The NIST CSF was born in the United States and ISO is a private organisation. Even so, there are Brazilian companies that have no choice about them. There are four doors.

| Door | How the obligation arrives | Example read for this lesson |
|---|---|---|
| **Law** | The text names whom it covers | The LGPD, Brazil's data protection law, tells those who process data to adopt security measures capable of protecting personal data [@lgpd2018, art. 46] |
| **Rule from someone with delegated power** | A law authorises a body to regulate a group | The Monetary Council (CMN) and the Central Bank (BCB), for authorised institutions [@cmn4893, art. 1] |
| **Borrowing** | A rule says to use a standard that lies outside it | The Central Bank requires certification "to an internationally recognised standard" from the providers that connect institutions to its network [@bcb498, art. 3, XI] |
| **Contract** | You signed | The customer asks for ISO 27001, and the clause accepts |

The third door is the misleading one. The international standard stays voluntary for the world, and compulsory for whoever is on that list. Brazil's Consumer Protection Code has a similar door, and a wide one: it forbids placing on the market a product or service that departs from the standards of official bodies or, where there are none, from those of ABNT, the national standards association, or an accredited entity [@cdc1990, art. 39, VIII]. When and how that applies to a digital service is a question for the lawyers. For the map, there is one consequence: do not write "voluntary" next to a document without saying **for whom**.

::: definicao Map of standards, in this lesson
A table in which each row links a requirement to a control, with five fields besides the names: which **door** the requirement comes through; whom it **covers**; what **type of relationship** exists between the requirement and the control; where the **evidence** is; and on what **date** the wording was read.
:::

The definition is the lesson's own. The new field is the type of relationship. Almost every map says "control 7 meets article 3" and stops there. Does it meet all of it or a piece? The rest of the lesson turns on that difference.

## Each document is made of a different kind of piece
Setting the documents side by side looks natural. They are not made of the same material.

| Document | What it is made of | What it does not do |
|---|---|---|
| ISO/IEC 27001:2022 | Requirements for a **management system**: establish, implement, maintain and improve [@iec27001] | The public page lists no controls. The text is paid for and was not read here |
| NIST CSF 2.0 | Desired **outcomes**, in six functions | It prescribes neither the outcomes nor how to reach them [@csf2, p. 1] |
| CMN 4.893 and BCB 85 | **Minimums**: policy, plan, controls, tests, contracts, keeping of documents | They do not reach anyone outside article 1 |
| LGPD | An **open duty**: "capable" measures | It does not say which measures |

The CSF has 6 functions, 22 categories and 106 subcategories, counted in the core published in 2024 [@csf2, p. 15-23]. The document warns that they are not a list of tasks and that the order does not indicate importance [@csf2, p. 3]. It also warns that it may be adopted voluntarily **or through government mandates** [@csf2, p. 2]. There is the third door again, stated by the author.

On ISO, the public page gives one piece of information that knocks down a habit. Whoever claims conformity may not exclude any of the requirements in clauses 4 to 10 [@iec27001]. "We follow 27001, except the management part" is not a light version of the standard. It is something else, and needs another name.

::: limite How we read ISO in this lesson
ISO's website refused automatic reading. We used the page of the IEC, which publishes the standard jointly with it. The title, the edition, the purpose and the sentence on the clauses come from there. No control from the standard is described here, because we did not have the text. Anyone who needs it should buy it or consult it in a library that subscribes to it.
:::

## Linking standards is terminology work before it is security work
Why is it so hard to compare two documents that speak of the same subject? NIST's guide on mappings looks for the answer in an unexpected discipline: **terminology science**, which studies how fields name their concepts. From it comes the idea that a concept never exists alone. It is defined by its position in a system, in relation to its neighbours [@nist8477, p. 5].

"Access control" helps to see it. In one text, it includes the door of the building. In another, the door is under "physical security", and "access" is only about systems. The word is the same, and the border has moved. Whoever compares by name finds an equality that does not exist and misses another, because the true pair has a different name.

The same guide recommends writing down, before the first pair, what the map is for: who will use it, to what end, what type of concept goes in, in which direction it is read and how complete it means to be [@nist8477, p. 6-7]. It takes ten minutes and changes the result. "Finding where to read more" and "proving it to the supervisor" call for different maps of the same documents. The second is not built from the first.

## "Up to 55 an hour" and "slowly" cost different people
The LGPD says "capable measures". The resolution says "at least once a year". Those are two ways of writing law, and legal theory has kept them apart for a long time. Louis Kaplow gave the economic version, with a road example: a law may forbid going over 55 miles per hour or may forbid excessive speed. He calls the first form a **rule**; the second, a **standard**. The difference, for him, is a single one: whether the content was decided **before** or **after** the person acted [@kaplow1992, p. 559-560].

From this comes an account of who pays. A rule costs more to write. A standard costs more for whoever has to interpret it before acting and for whoever judges afterwards. And, when a person can find out cheaply what the rule says about their case, behaviour tends to follow the text more closely [@kaplow1992, p. 557].

Apply it to the map. A rule row ("annual test") is answered with a report and a date. A standard row ("capable") is only answered with **reasoning** that has been kept: what we knew, what options there were, why we chose this one, for this data. Whoever fills in both with the same "yes" leaves the second without a defence, because its content will be decided later, by someone else, with the incident on the table.

Notice too who inherited the cost. While the ANPD, the data protection authority, sets no minimum standards, each organisation pays for the interpretation alone. The large ones have a team for it. The small ones buy a ready-made map.

## Why the regulator orders planning instead of ordering doing
CMN 4.893 asks for a policy, a plan, a responsible director, an annual report. That is a lot of management for a security rule. Why not say "use this technology" and be done?

Cary Coglianese and David Lazer named this style: **management-based regulation**. The regulator obliges the organisation to plan towards a public goal and leaves it the way of getting there. They studied cases in food safety, industrial safety and environmental protection, and concluded that the arrangement can work well when those regulated are very **different from one another** and when the result is **hard to monitor** [@coglianese2003]. We read the abstract.

Both conditions describe information security. A bank with millions of customers and a brokerage of 40 people do not fit the same list of technologies. And nobody measures "attacks that did not happen". The resolution itself asks for the policy to be compatible with size, risk profile and complexity [@cmn4893, art. 2, § 1].

The price is in the same abstract: this style demands a far more complex intertwining of public and private and lives with ambiguity about what "good management" is. Whoever builds a map of standards is working inside that ambiguity. It is not a defect of the text. It is how the text was made to work.

Notice that the style is not pure. In December 2025, the same resolution gained very concrete items: isolate the Pix environment, test for intrusion at least once a year, keep suppliers away from private keys [@cmn4893, art. 3-A and 22-A]. When a specific harm appears, the regulator leaves management and enters technology.

## Brazil has three floors, and one of them is being built
| Floor | Text | Situation on 29 December 2026 |
|---|---|---|
| Everyone who processes personal data | LGPD, arts. 46 to 50 | In force. The ANPD **may** set minimum technical standards [@lgpd2018, art. 46, § 1] |
| | The ANPD's minimum standards | Being drafted internally, with no public consultation held [@anpdagenda2026] |
| | Incident reporting | Resolution CD/ANPD 15, of 2024 [@anpd15] |
| Financial sector | CMN 4.893; BCB 85; BCB 498 | In force; changed in 2025 and 2026 |
| Federal government | National Information Security Policy | Decree 12.572, of 2025, replacing the one of 2018 [@decreto12572, art. 12] |
| | Instructions from the Institutional Security Office (GSI) | In force, some older than the new decree |
| | Privacy and Security Programme, PPSI | Ordinance 9.511, of 2025; 2026 guide [@portaria9511; @ppsi2026] |
| Any sector | Legal Framework for Cybersecurity | A **bill**: PL 4.752, of 2025, with the rapporteur in a Senate committee [@pl4752] |

The last row is in the table so that you avoid it. A bill binds nobody. It can stay on the radar, on another sheet. Other sectors have their own regulators, such as energy, telecommunications, insurance and capital markets. We did not read them for this lesson, and their absence here does not mean that no rules exist.

The row on minimum standards matters most to anyone who says "the LGPD requires encryption". It does not say that. It says "capable", and the body that could spell it out has not yet done so. What capable means in a given case depends on the nature of the data, the features of the processing and the state of technology, which are the criteria the law gives the regulator. What a company chooses today will be judged with those eyes.

```svg alt="Four boxes on the left, law, delegated rule, borrowing and contract, with arrows reaching the same organisation on the right" legenda="Read each row from left to right. Before writing voluntary on the map, check whether the text came in through one of the other doors."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Four doors to the same obligation</text><rect x="14" y="44" width="238" height="48" rx="9" fill="#43242a" stroke="#fb8b8b" stroke-width="2" /><text x="26" y="64" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Law</text><text x="26" y="83" font-size="15" fill="#e6edf3" text-anchor="start">LGPD</text><path d="M252 68H290" stroke="#fb8b8b" stroke-width="2.5" /><path d="M298 68l-10 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M252 68H290"/></circle><rect x="14" y="102" width="238" height="48" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="26" y="122" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Delegated rule</text><text x="26" y="141" font-size="15" fill="#e6edf3" text-anchor="start">CMN 4.893, BCB 85, BCB 498</text><path d="M252 126H290" stroke="#facc15" stroke-width="2.5" /><path d="M298 126l-10 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M252 126H290"/></circle><rect x="14" y="160" width="238" height="48" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="26" y="180" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Borrowing</text><text x="26" y="199" font-size="15" fill="#e6edf3" text-anchor="start">a rule says to use a standard</text><path d="M252 184H290" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M298 184l-10 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M252 184H290"/></circle><rect x="14" y="218" width="238" height="48" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="26" y="238" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Contract</text><text x="26" y="257" font-size="15" fill="#e6edf3" text-anchor="start">the client asked, you signed</text><path d="M252 242H290" stroke="#6aaeff" stroke-width="2.5" /><path d="M298 242l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.6s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M252 242H290"/></circle><rect x="300" y="44" width="86" height="222" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="343" y="148" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">You</text><text x="343" y="170" font-size="15" fill="#e6edf3" text-anchor="middle">with proof</text><text x="200" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">The dashed door misleads the most:</text><text x="200" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">the reference stays voluntary for others</text></svg>
```

How this set enters technology governance, with objectives and owners, is the subject of [aula:cobit]. Who decides how much risk to accept is in [aula:apetite], and what happens when governance exists only on paper, in [aula:governancareal]. Artificial intelligence has a map of its own, in [aula:riscoia].

# imagine
## What the kitchen teaches and what it hides
**Where it is right.** The inspector, the book and the badge answer different questions. The inspector can close you down. The book teaches. The badge convinces passers-by. Putting all three on the same shelf leads someone to answer the inspector with the book.

**Where it misleads.** In the story, the inspector brings a short, public list. In security, part of the list says "capable measures", and whoever decides whether they were capable looks after the accident. And the book can become law: there are rules that say to follow "a recognised standard", without writing which.

**What it hides.** The kitchen has one inspector. A bank that uses people's data has at least two authorities, each with its own clock. A federal body that hires a private company brings together three floors of rules. The hard work of the map lies where two texts speak of the same fridge with different temperatures.

# preveja
## The same word in six requirements asks for different things
Predict: the bank already requires a second factor from anyone coming in from outside the network. How many of the texts on second factors has it met?

Intuition answers "all of them, it is the same control". Read what each one asks.

| Text | What it asks about a second factor |
|---|---|
| CMN 4.893, art. 3, § 9, III | For access to the corporate network **from external environments** [@cmn4893, art. 3] |
| CMN 4.893, art. 3-A, I, "a" | For **administrative** access to the **Pix and STR** environments [@cmn4893, art. 3-A] |
| PPSI, measure 6.4 | For remote access to the network [@ppsi2026, p. 37] |
| PPSI, measure 6.5 | For **all** administrative accounts, on **all** assets [@ppsi2026, p. 37] |
| NIST CSF 2.0, PR.AA-03 | People, services and hardware are **authenticated** [@csf2, p. 19]. The word "factor" does not appear |
| LGPD, art. 46 | Capable measures. It does not mention factors [@lgpd2018, art. 46] |

STR is the system through which banks move their reserves. The PPSI applies to federal bodies, and it counts here because Banco Alameda, which is fictional, wants to sell a service to one of them.

Write each requirement as a set of pairs: **who** comes in and **through which door**. The bank's control is a set too. The query counts how many of each requirement's pairs it covers.

```sql rodar
create table requires(source text, who text, door text);
insert into requires values
  ('CMN 4.893, 3 § 9', 'all', 'outside'),
  ('CMN 4.893, 3-A', 'admin', 'Pix and STR'),
  ('PPSI, measure 6.4', 'all', 'outside'),
  ('PPSI, measure 6.5', 'admin', 'outside'),
  ('PPSI, measure 6.5', 'admin', 'inside'),
  ('PPSI, measure 6.5', 'admin', 'Pix and STR');
create table control(who text, door text);
insert into control values
  ('all', 'outside'), ('admin', 'outside');
select source, count(*) as parts,
  count(c.who) as covered,
  case when count(*) = count(c.who) then 'whole'
       when count(c.who) > 0 then 'partly'
       else 'nothing' end as answer
from requires e left join control c using (who, door)
group by source order by source;
```

Two whole answers, one partial and one **nothing**. The "nothing" is article 3-A, which protects the bank's most sensitive environment. Whoever works inside the building and administers Pix comes in with a password alone. The control exists, has the same name as the rule's and left out the case the rule wanted most.

Breaking it into pairs is a simplification by the lesson, done by hand. Someone else might separate services from people or emergency accounts from ordinary ones, and the count would change. That does not weaken the method. It shows where the discussion should happen: over the pairs, with names, and not over the word "MFA".

## Saying "it is related" helps less than it seems
Every ready-made map on the internet draws links. What do they assert?

NIST looked at existing mappings and made a hard criticism. Many do not characterise the relationship: they say that two concepts are linked and do not say whether they are equivalent, whether one helps the other, whether one is a prerequisite or whether they merely overlap. The user has to guess. Such maps save **a little** time by pointing to where to read, and the person still has to read both documents [@nist8477, p. 2].

Look at who is speaking. NIST publishes the references that link the CSF to other standards, and classifies those of CSF 1.1 and 2.0 as the most basic type: a crosswalk, which only says that a relationship exists [@nist8477, p. 10]. Using that file as proof that "complying with ISO complies with the CSF" asks of it what its author says it does not give.

The prediction worth keeping: the greener and more complete a bought map looks, the more questions you should ask about what green means.

## The most quoted certificate may belong to the neighbour
Who has ISO 27001? Mona Mirtsch, Jan Kinne and Knut Blind examined the websites of German companies, in a base of more than 900,000. They found 2,664 that mentioned the standard. Some of them were not certified: they pointed to certified **partners**, such as a data centre. Among the certified ones, almost half were in the information and communications technology sector, and the larger and more innovative were more likely to hold the certificate [@mirtsch2021]. We read the abstract.

The lesson for the map is the owner column. "ISO 27001: yes (cloud)" is a sentence about the cloud. It may support the physical control of the building, which the cloud performs. It does not support the access review, which is yours. How to answer a customer about an inherited control is in [aula:respostaseguranca].

## Certification should bring profit, and the study did not find it
Carol Hsu, Tawei Wang and Ang Lu expected companies certified to ISO 27001 to do better in business. They compared companies in the United States and European countries and **found no** gain in return on assets or on the stock market. The explanation they offer: good security management is seen as an obligation, and not as an advantage [@hsu2016]. We read the abstract. Other studies measure something else, the stock market's reaction to the announcement, and disagree with one another; they are in [aula:duedil].

Two cautions. Not finding an effect does not prove that there is none, and profit is not security. The study does not look at incidents. A review of research on the standard, by Giovanna Culot and colleagues, organises what has been studied into five foci, among them possible outcomes and the relation with other standards, and proposes a research agenda [@culot2021]. We read only the abstract of that one too. If someone says in a meeting that certification is "proven to reduce incidents", ask for the study. We did not find it in this search.

# rodar
## Three correct arrows can lead to a wrong conclusion
Bento has two ready-made maps. The first links ISO 27001 to the CSF. The second links the CSF to CMN 4.893. He proposes joining them: "if A links to B, and B links to C, then our certificate covers the resolution". When is that true?

NIST describes a style of map that lets us answer. Each requirement is treated as a set of things asked for, and the relationship between two of them is one of five: **equal**, **inside** (subset), **contains** (superset), **crosses** (they share a part, and each has something the other lacks) and **nothing in common** [@nist8477, p. 15-16].

::: teorema What survives when two maps are joined
Let $A$, $B$ and $C$ be non-empty sets.
1. If $A$ is inside $B$ and $B$ is inside $C$, then $A$ is inside $C$.
2. If $A$ is inside $B$ and $B$ has nothing in common with $C$, then $A$ has nothing in common with $C$.
3. If $A$ crosses $B$ and $B$ crosses $C$, **any** of the five relationships between $A$ and $C$ is possible.
:::

::: demonstracao
**1.** Take an element of $A$. It is in $B$, because $A$ is inside $B$, and therefore in $C$. Moreover, $B$ has something outside $A$, which is also in $C$; so $C$ is larger than $A$.

**2.** If there were an element common to $A$ and $C$, it would be in $B$, by being in $A$. It would then be common to $B$ and $C$, which the hypothesis forbids.

**3.** Five examples are enough. Always take $B = \{1, 2\}$. With $A = \{1, 3\}$ and $C = \{1, 3\}$, both cross $B$ and are equal. With $A = \{1, 3\}$ and $C = \{1, 3, 4\}$, $A$ is inside $C$; swapping the roles, $A$ contains $C$. With $A = \{1, 3\}$ and $C = \{1, 4\}$, they cross. With $A = \{1, 3\}$ and $C = \{2, 4\}$, they have nothing in common. In every case, $A$ and $C$ cross $B$: they have one element in it, one outside it, and lack another that belongs to it.
:::

The third part is what brings down Bento's proposal. Between documents written by different people, "crosses" is the most common relationship. Two "crosses" arrows in a row say **nothing** about the ends. The program checks this by brute force, with every set of up to four elements.

```python rodar
from itertools import combinations


def name(a, b):
    if a == b:
        return "equal"
    if a < b:
        return "inside"
    if a > b:
        return "contains"
    return "crosses" if a & b else "nothing"


def compose():
    base = range(4)
    parts = [frozenset(c) for n in range(1, 5) for c in combinations(base, n)]
    table = {}
    for a in parts:
        for b in parts:
            for c in parts:
                pair = name(a, b), name(b, c)
                table.setdefault(pair, set()).add(name(a, c))
    return table


t = compose()
for pair in (
    ("inside", "inside"),
    ("contains", "contains"),
    ("equal", "crosses"),
    ("inside", "crosses"),
    ("crosses", "crosses"),
):
    print(f"{pair[0]} + {pair[1]}:", ", ".join(sorted(t[pair])))
single = sum(len(v) == 1 for v in t.values())
print("combinations with one answer:", single, "of", len(t))
```

Of the 25 possible combinations, only 13 give a single answer, and nine of those involve "equal". NIST leaves a similar warning, in words, for another style of map: do not assume that the way A supports B is the same as the way B supports C [@nist8477, p. 12].

The practical rule: an intermediate map is for **finding** candidates. Each pair you mean to use as an answer has to be read directly, text against text.

```svg alt="Two panels with three circles each. In both, B touches A and C. In the first, A and C also overlap; in the second, they stay apart" legenda="Compare the panels. A map that goes through B cannot tell one from the other, and only reading A against C directly settles it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A crosses B, and B crosses C</text><rect x="12" y="44" width="184" height="208" rx="10" fill="#17202c" stroke="#2a3139" stroke-width="2"/><circle cx="104" cy="100" r="40" fill="#facc15" fill-opacity=".18" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="82" cy="150" r="42" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="126" cy="150" r="42" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="104" y="90" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="62" y="162" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="146" y="162" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">C</text><text x="104" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Case 1</text><text x="104" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">A and C cross</text><rect x="204" y="44" width="184" height="208" rx="10" fill="#17202c" stroke="#2a3139" stroke-width="2"/><circle cx="296" cy="120" r="40" fill="#facc15" fill-opacity=".18" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle cx="246" cy="146" r="36" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="346" cy="146" r="36" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="296" y="112" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="238" y="156" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="354" y="156" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">C</text><text x="296" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Case 2</text><text x="296" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">nothing in common</text><text x="200" y="280" font-size="15" fill="#facc15" text-anchor="middle">The map's two arrows are the same in both cases</text></svg>
```

::: limite A requirement is not quite a set
The model treats each text as a list of separable things. Legal texts have exceptions, principles and words such as "timely", which do not split like that. NIST itself deals with concepts in prose and says that they call for human interpretation, both in creating the map and in using it [@nist8477, p. 3]. The theorem holds for what you managed to split. The rest is still reading.
:::

## "Comply with the strictest" works until a ceiling appears
Another common shortcut: when two texts disagree, follow the more severe and be done. It is right under one condition, and it is worth knowing which.

The American Congress's audit office compared what four federal agencies required of the states with which they exchanged data. It found differing parameters in 49% to 79% of the requirements, depending on the agency [@gao2020, p. 12]. Two examples from its table [@gao2020, p. 14]:

| Agency | Password attempts before locking | Keeping the audit log |
|---|---|---|
| CMS (health) | 3 | 10 years |
| FBI (justice) | No more than 5 | 1 year |
| IRS (tax) | No more than 3 | 7 years |
| SSA (social security) | From 3 to 5 | 3 years, preferably 7 |

Treat each requirement as a range of accepted values. Meeting all of them means finding a value that lies in every range.

::: teorema When a value exists that suits everyone
Each requirement $i$ accepts values from $a_i$ to $b_i$. A value accepted by all exists if and only if the highest floor does not exceed the lowest ceiling: $\max_i a_i \le \min_i b_i$. If all of them have only floors, following the highest floor always works.
:::

::: demonstracao
If $x$ is accepted by all, then $x \ge a_i$ for every $i$, so $x \ge \max_i a_i$. Likewise, $x \le \min_i b_i$. Together, $\max_i a_i \le \min_i b_i$. In the other direction, if the inequality holds, take $x = \max_i a_i$. It is greater than or equal to every floor and exceeds no ceiling. If there are no ceilings, each $b_i$ is infinite, and the condition always holds.
:::

```python rodar
INF = float("inf")


def join(ranges):
    floor = max(f[0] for f in ranges)
    ceiling = min(f[1] for f in ranges)
    return (floor, ceiling) if floor <= ceiling else None


attempts = {
    "CMS": (3, 3),
    "FBI": (0, 5),
    "IRS": (0, 3),
    "SSA": (3, 5),
}
log = {
    "CMS": (10, INF),
    "FBI": (1, INF),
    "IRS": (7, INF),
    "SSA": (3, INF),
}
print("attempts:", join(attempts.values()))
print("years of log:", join(log.values()))
log["rule that says delete"] = (0, 5)
print("with a ceiling of 5 years:", join(log.values()))
```

The four password requirements, which the report counts as differing, have one value in common: three attempts. With the log, ten years satisfies all four. "The strictest" won because the requirements had only floors.

The last line adds a fictional rule, which says to delete after five years. The answer becomes **none**. This case is not exotic. Rules on security and oversight tend to say "keep at least". Rules on data protection tend to say "do not keep longer than needed". The first has a floor; the second, a ceiling. When they meet over the same data, following the stricter one stops making sense, because each is strict in its own direction.

The ways out are matters of design, and not of mapping: separate the personal data from the record, swap the name for a code, keep it in places with different periods. The legal grounds that allow keeping are in [aula:lgpd]. The map does its part when it shows the conflict **before** someone sets ten years on everything.

## Six texts call for fifteen maps or a translator in the middle
The Alameda group follows six documents. Linking each to every other gives $\frac{6 \cdot 5}{2} = 15$ maps. With ten documents, it would be 45. The number grows almost with the square, and each standard that changes forces a redo of every map it appears in.

The common way out is to put one document in the middle and link all the others to it: six texts, six maps. The CSF often takes that place, because it describes outcomes in general language. NIST describes the larger ambition, a single concept system linking many sources [@nist8477, p. 1].

The earlier theorem states the price. Going through the middle, two links of the "crosses" type allow no conclusion about the ends. The central document is for **navigating** and for speaking to senior management in six words. It is not for claiming that article 22-A was met because the matching ISO row was.

There is a better alternative for that purpose: put **your controls** in the middle, and not a standard. Each text is compared directly with what you do. It is the same six maps, each relationship is read once, and no answer depends on two arrows. That is the matrix the first pass chose. Now it has one more reason.

## Four houses, four maps
Scope comes first. All the houses are fictional. The reasoning is the lesson's, with the texts read on 29 December 2026.

| House | Comes in through the door of law or rule | Comes in through borrowing or contract |
|---|---|---|
| Banco Alameda, commercial bank | LGPD; CMN 4.893 | Whatever the contracts ask |
| Alameda Pagamentos, payment institution | LGPD; BCB 85 | Whatever the contracts ask |
| Ponte, a company that connects institutions to the Central Bank's network | LGPD; BCB 498 | Certification to a recognised standard, required by BCB 498 itself |
| Instituto Aroeira, a federal agency with a technology unit in the government's system | LGPD; Decree 12.572; GSI instructions; PPSI | CIS Controls, because the PPSI was built on it |

Two rows deserve a pause. Ponte is not a bank and does **not choose** whether it wants certification. For it, the sentence "ISO is voluntary" is false in practice, even though the standard remains voluntary.

And Instituto Aroeira must adopt the PPSI framework [@portaria9511, art. 14], whose security segment rests on the CIS Controls [@ppsi2026, p. 13 and 21]. The institute complies with CIS without ever having decided to use it. That is the complete path of a foreign reference to a civil servant's desk in Brasília.

One house that is not in the table teaches how to read exceptions. CMN 4.893 also excludes *administradoras de consórcio*, which run group savings plans, and sends them to the Central Bank's regulations [@cmn4893, art. 1]. The list in article 1 of BCB 85, in the wording we read, does not mention them [@bcb85, art. 1]. Whoever assumes that "out of one means into the other" is wrong. The answer is in another text, which we did not look for in this lesson, and the map's row should say exactly that: **not located, ask**.

# linhas
## The 14 items look like protection only, and the rule is larger than they are
The first pass mentioned the fourteen minimum controls in article 3 of CMN 4.893. Put each one in the CSF function where it falls most naturally. The list is the rule's [@cmn4893, art. 3, § 2], and the classification is the lesson's reading. Several would fit two functions; we chose one so as to be able to count.

| Function | Items of art. 3, § 2 | How many |
|---|---|---|
| Govern | None | 0 |
| Identify | VIII vulnerabilities; XIV threat intelligence | 2 |
| Protect | I authentication; II encryption; IV leakage; V malicious software; VI traceability; VII backups; IX access; X secure configuration; XI network; XII digital certificates; XIII integration through interfaces | 11 |
| Detect | III intrusion | 1 |
| Respond | None | 0 |
| Recover | None | 0 |

```svg alt="Horizontal bars by CSF function: identify 2, protect 11, detect 1; govern, respond and recover with zero" legenda="Length is the number of items, in this lesson's classification. The three empty functions are in articles 2, 6, 7 to 10, 19 and 20."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The 14 controls of art. 3, § 2</text><text x="112" y="65" font-size="15" fill="#e6edf3" text-anchor="end">Govern</text><rect x="122" y="46" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="65" font-size="15" fill="#a9b7c6" text-anchor="start">not in this list</text><text x="112" y="100" font-size="15" fill="#e6edf3" text-anchor="end">Identify</text><rect x="122" y="81" width="42" height="26" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="180" y="100" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="112" y="135" font-size="15" fill="#e6edf3" text-anchor="end">Protect</text><rect x="122" y="116" width="231" height="26" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="369" y="135" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11</text><text x="112" y="170" font-size="15" fill="#e6edf3" text-anchor="end">Detect</text><rect x="122" y="151" width="21" height="26" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="159" y="170" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="112" y="205" font-size="15" fill="#e6edf3" text-anchor="end">Respond</text><rect x="122" y="186" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="205" font-size="15" fill="#a9b7c6" text-anchor="start">not in this list</text><text x="112" y="240" font-size="15" fill="#e6edf3" text-anchor="end">Recover</text><rect x="122" y="221" width="26" height="26" rx="4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="160" y="240" font-size="15" fill="#a9b7c6" text-anchor="start">not in this list</text><text x="200" y="284" font-size="15" fill="#facc15" text-anchor="middle">The empty ones appear in other articles</text></svg>
```

Whoever stops here concludes that the resolution forgot half the subject. Read the other articles.

| Function | Where it really is |
|---|---|
| Govern | Policy approved by the board (arts. 2 and 9), responsible director (art. 7), annual report by 31 March (art. 8), annual review (art. 10), cloud contracting (arts. 11 to 17) |
| Detect | Audit trails and unusual events (art. 3, §§ 7 and 11) |
| Respond | Action and response plan (art. 6); notice to the Central Bank (art. 20, III) |
| Recover | Continuity tests (art. 3, V, "a"); time to resume (art. 20, II) |

Two lessons. An empty function on the map may be a gap in the **rule**, in the **control** or in the **reading**, and only going back to the text tells you which. And a numbered list draws the eye. Item XIV, on intelligence, has a number; the time to resume sits loose in an article almost nobody cites.

## Article 1 changes too, and changes who is inside
The first pass taught you to start with scope and to note the date. BCB 85 shows why the two go together. The compiled text keeps the three versions of the same article [@bcb85, art. 1].

| Wording | Who comes inside |
|---|---|
| April 2021 | Payment institutions |
| January 2024, effective 1 March | The same, plus securities brokers and distributors and foreign exchange brokers |
| March 2026 | The same, plus virtual asset service providers |

A foreign exchange broker complied with 4.893 in February 2024. In March, it came to comply with 85, without having changed anything it does. An authorised virtual asset company entered the map in 2026, when the category was added to the article.

The changes came in pairs: what left one rule, as a rule, entered the other. "As a rule" is the dangerous part, as the consortium case showed. And the thread is longer than it looks. CMN 4.893 repealed a 2018 resolution on the same subject [@cmn4893, art. 27], and BCB 85 repealed articles of a circular from the same year [@bcb85, art. 26]. If your control still cites "4.658", it was written for a rule that has not existed since 2021, even if the content is still good.

When you read a compiled text, go down to the **last** wording of each article. The earlier ones appear first, in full, and a reader in a hurry stops at the first.

## The LGPD's open duty, read slowly
Four articles in a row form the law's security core. Each adds something that maps tend to lose.

**Article 46.** Those who process data must adopt "technical **and administrative**" measures. Training people and defining who approves access are included. Paragraph 2 says that they apply from the **conception** of the product to its execution. A map row that only looks at the system in production covers half the time.

**Article 47.** The duty reaches any person who takes part in the processing and continues **after it ends**. The system you switched off in 2024, with its backup kept on a disk, is still on the map.

**Article 48.** It deals with the incident, and § 3 carries an incentive: when severity is judged, it counts whether there were measures that made the data **unintelligible** to whoever accessed it. The law does not order you to encrypt. It says that encrypting weighs in your favour on the worst day. Those are different sentences, and the map should keep the second.

**Article 49.** **Systems** must be structured to meet security requirements, good practice and the law's principles. It is the architect's article: it speaks of the design, and not only of behaviour [@lgpd2018, art. 46 to 49].

When it comes to sanctions, the law says to consider the demonstrated adoption of internal mechanisms able to minimise harm and the existence of a policy of good practice and governance [@lgpd2018, art. 52, § 1]. This is where ISO and the CSF come back through the rear door. They do not prove compliance. They may help to **demonstrate** care, if there is a record of what was done.

## The whole map of one control, with the type of relationship
The entries are fictional. Banco Alameda's control is: "restore rehearsal every six months, with the payments and accounts systems, on empty machines". Each row uses one of the five relationships, seen from the requirement's side: is what it asks **inside** what the control does?

| Requirement | What it asks | Relationship with the control | What is missing | Wording read on |
|---|---|---|---|---|
| CSF 2.0, PR.DS-11 [@csf2, p. 20] | Backups created, protected, maintained and **tested** | Crosses | Creating and protecting the backups; the control only tests | 29 Dec 2026 |
| CSF 2.0, RC.RP-03 [@csf2, p. 23] | Integrity of backups verified **before** using them to restore | Crosses | Verifying in a real recovery, and not only in the rehearsal | 29 Dec 2026 |
| CMN 4.893, art. 3, § 2, VII | **Management** of backups | Crosses | Policy, retention period, owner | 29 Dec 2026 |
| CMN 4.893, art. 3, V, "a" | Incident scenarios in continuity tests | Crosses | The rehearsal assumes a breakdown, and not an attack | 29 Dec 2026 |
| LGPD, art. 46 | Measures capable of guarding against loss and destruction | Helps | There is no way to say "meets" without looking at the case | 29 Dec 2026 |
| ISO/IEC 27001 | Text not read | Not assessed | Buy the standard | Not applicable |

No row says "meets". It is the most useful map the bank has ever had. The column of what is missing became a task list, and the last row admits an ignorance instead of painting it green.

The word "helps", in the LGPD row, is not one of the five relationships. It comes from another of NIST's styles, the supportive one, in which a concept contributes to achieving another, in whole or in part [@nist8477, p. 11]. An open duty has no parts to compare. Forcing it into a set would be inventing precision.

## Three dates in each row, and not one
The first pass asked for the date of the wording. A map that can defend an old decision needs three.

| Date | Question it answers | Example |
|---|---|---|
| When the rule came into effect | Should I already have complied on that day? | The proposal for the 2025 changes to 4.893 allowed for adaptation until 1 March 2026 [@votocmn88, p. 5] |
| When I read it | What did I know? | 29 December 2026 |
| When the control began | Since when have I complied? | Six-monthly rehearsal since June |

With all three, the question "were you in order on 10 February?" has an answer. With one, it becomes an argument about memory. Anyone who has seen [aula:adrvivo] will recognise the idea: the decision keeps the context of the day it was made.

We read the adaptation period in the vote that accompanied the change, and not in the amending resolution. The vote explains the intention; the rule governs. Before using a date like that, check the final article of the resolution itself.

## Why the rule changed, told by whoever changed it
The vote that proposed the 2025 change is published and states the reason plainly. In September, a resolution had tightened the requirements on providers that connect institutions to the financial system's network. An **asymmetry** was left: whoever connected through a provider was subject to more requirements than whoever connected on their own to the same network [@votocmn88, p. 3]. The change took the requirements to everyone.

The same document records that no regulatory impact analysis was made, under the exemption the law provides for acts that preserve the soundness of the market [@votocmn88, p. 5]. That is information for the map. Whoever looks for an official estimate of cost will not find one, and whoever has to justify a budget will need to do their own sums.

Reading the vote before the rule is a cheap habit. It tells you what problem the regulator wanted to solve, and that is the best clue for interpreting an ambiguous item.

## How to use a certificate inside the map
The first pass said that the certificate goes in as evidence for some controls. The way to do that fits in four questions, asked in order.

1. **Whose is it?** Yours, a group company's or a supplier's. It changes the owner column.
2. **What scope?** Copy the scope sentence, word for word, into the cell. "Development and operation of the accounts system, in São Paulo" does not cover the call centre.
3. **Which controls were applied?** The organisation should have a document that lists them. Ask the internal team to point out **which of them** supports each row.
4. **What did it show?** The certificate says that a management system was assessed. The assessment report, where there is one, says what was looked at. The "annual penetration test" row needs the test report, and not the certificate.

Write the result as a relationship: "the certificate **crosses** article 3; it covers the policy and the access review of the accounts system; it does not cover Pix, the penetration test or customer service". A sentence like that is worth more than the frame on the wall. Reading the certificate from the buyer's side is in [aula:duedil].

## The door decides the size of the problem when something fails
Two rows of the map may be red and have very different consequences. What each door brings, in the texts read:

| Door | What can happen |
|---|---|
| LGPD | From a warning to a fine of up to 2% of revenue in Brazil, limited to 50 million reais per infringement; publication of the infringement; blocking of data; suspension of the processing [@lgpd2018, art. 52] |
| CMN 4.893 and BCB 85 | The Central Bank may veto or restrict cloud contracting and set a deadline for adapting [@cmn4893, art. 26; @bcb85, art. 25]. There are other supervisory powers, in laws we did not read here |
| Contract | What the parties wrote: penalty, termination, compensation. See [aula:clausulas] |
| Reference used by choice | Nothing, in itself. The effect comes from having **told** someone you followed it |

The last row is a surprise. A voluntary reference creates risk when it appears in a proposal, on a website or in an answer to a customer. The sentence "we follow the NIST CSF" is a claim about the company and can be called in like any other. The cases are in [aula:respostaseguranca].

The consequence column is not for choosing what to breach. It is for ordering the work, and for stopping a noisy contract row from getting ahead of a silent legal one. How to give each a probability and a size is the subject of [aula:risco].

## Two clocks for the same incident
An attack copies Banco Alameda's customer data. Which clocks start running? Two, and they do not look alike.

| | ANPD | Central Bank |
|---|---|---|
| Who reports | The **controller** | The institution |
| What triggers it | An incident that may bring relevant risk or harm to people | A relevant incident that amounts to a **crisis situation** |
| Who defines the trigger | The regulation: significantly affecting rights **and** involving at least one criterion, such as sensitive, financial or children's data [@anpd15, art. 5] | The institution itself, which must establish and document the criteria [@cmn4893, art. 20, sole paragraph] |
| Time | Three working days from knowing that personal data was affected [@anpd15, art. 6] | "Timely" [@cmn4893, art. 20, III] |
| Who else | The people affected, also within three working days [@anpd15, art. 9] | |
| What to keep | A record of **every** incident, even one not reported, for at least five years [@anpd15, art. 10] | The crisis criteria and other documents, for five years [@cmn4893, art. 23] |

An example with dates. The bank confirms on Tuesday 12 January 2027 that personal data was affected. The third working day is Friday 15. If the organisation were a small-scale processor, the count would double, and the deadline would move to Wednesday 20 [@anpd15, art. 6 and 9]. Missing information can be completed later, with a justification, within twenty working days.

The most important difference is in the third row. On the first clock, the trigger is written by someone else. On the second, **you** write it, beforehand. A bank that never defined what a crisis is finds that out with the incident open, and any definition made that day will look made to measure.

A warning about the source. The Central Bank has other regulations with reporting rules, such as those on Pix. We did not read them here. The table compares two texts, and not everything a bank has to report.

## A small and true map in five days
Complete maps take months and age on the way. This route produces one that is already good enough to decide with. It assumes three people part-time: security, legal and someone who knows the systems.

| Day | What is done | What is ready |
|---|---|---|
| 1 | List the houses and each one's type of authorisation; read **only** the scope article of each text | The table of doors: who is covered, why, on what date it was read |
| 2 | Choose the ten controls that matter most, starting with those that protect money and people's data | One row per control, with an owner |
| 3 | For each control, read the requirements directly in the rule and break them into parts | The relationship column and the one on what is missing |
| 4 | Link the evidence that exists, with a date; leave blank what has none | The map with visible holes |
| 5 | Show senior management three things: the worst hole, the most uncertain row and what was not read | A decision, with a name and a deadline |

Day 1 is the one teams skip, and it is what avoids Carla's mistake in the first pass. Day 3 is the tiring one. Ten controls and six texts make 60 cells, and most stay empty because there is no relationship. That is a result too: write "nothing in common" instead of leaving a blank, so that nobody rereads the same pair three months from now.

After that, the map lives on two habits. Someone receives the regulators' notices of change and marks the rows affected. And every quarter one person draws five rows at random and redoes the reading from scratch, without seeing the earlier one. The disagreements show where the text is ambiguous or where the first reading was hurried.

## Two CSF profiles turn the map into a plan
The CSF brings a tool that goes well with the matrix: the **profile**. The current profile describes which outcomes the organisation achieves today and to what extent. The target profile says which it has chosen to achieve. The difference between the two is the action plan [@csf2, p. 6-7]. The document also suggests using the target profile to tell suppliers what is expected of them.

Here are three rows from Banco Alameda, with fictional entries.

| Outcome | Today | Target for December | What drives the target |
|---|---|---|---|
| ID.AM-02, inventory of software and services | Only what is in its own data centre | Includes cloud and contracted services | Internal decision |
| PR.AA-03, authentication | Second factor from outside the network | Second factor also for administering Pix and STR | CMN 4.893, art. 3-A |
| RC.RP-05, verified restoration | No verification | Six-monthly rehearsal with checking | Internal decision |

The last column is the lesson's addition, and it changes the conversation about money. When funds run short, the row driven by the rule is not on the cutting table in the same way as the other two. And the other two are no luxury: without the inventory, nobody can guarantee that the second factor reached everywhere.

The profile is good for talking and poor for proving. "Partly achieved" is an opinion until the cell points to the relationship and to the evidence.

## Ask the lawyers in a way that has an answer
Half the uncertain rows depend on someone who is not in technology. A badly made question comes back as "it depends", and rightly so.

::: exemplo The same doubt, two questions
**Before:** "Do we need to comply with the LGPD in the logs?"

**After:** "The access records of the accounts system keep the name, time and network address of staff and customers. Security wants to keep them for five years to investigate fraud. The contract with the processor asks for three. Is there a maximum limit for keeping them **with names**? If there is, would keeping them with a code in place of the name, and the linking table for two years, settle it? I need the answer by the 20th, because the setting changes on the 25th. What I read: articles 6, 15 and 16 of the law. What I did not read: the sector's rules."
:::

The second question hands over the fact, the two pressures, a proposal and the date. It also says what was read, which keeps the person from spending an hour repeating the law. And it can be answered with yes, no or "yes, if".

Keep the answer on the map, with a name and a date, next to the row. It is the evidence of the reasoning that an open duty demands. Six months later, nobody will remember the conversation in the corridor.

## "The LGPD doesn't allow it", and the conversation was over
Sometimes a rule enters the room to prevent the question. The LGPD is Brazil's data protection law. The scene is composite and fictional, with invented numbers. The law was read on 30 December 2026, and nothing here is legal advice.

A property management company looks after 64 buildings. On Tuesday 9 March 2027 somebody takes Dirce's bicycle from the garage. On Thursday she asks for two hours of camera footage. Evandro, who is responsible for compliance, answers in one line: "Unfortunately, the LGPD does not allow it".

Dirce insists, and the case joins the legal team's queue, with a deadline of ten working days. The answer will arrive on 25 March. The recorder erases everything after 15 days. **The footage disappears on the 24th.** Nobody decided to refuse. The calendar refused, with a day to spare.

### What the sentence lumped together
Read the sentence with this map's questions: which article, what relationship, for whom?

| What Evandro said | What the law says |
|---|---|
| "Does not allow" | It lists conditions under which processing may take place. Among them are the regular exercise of rights in proceedings and the legitimate interest of the controller **or of a third party**, except where the rights of the person filmed prevail [@lgpd2018, art. 7, VI and IX] |
| "The footage" | Only what the purpose needs: the garage, in those two hours, and not the lift for the whole week [@lgpd2018, art. 6, III] |
| (did not say) | If Dirce appears, she can ask for access to what is **hers**; the full statement has a deadline of up to 15 days [@lgpd2018, art. 18, II and 19, II] |
| (did not say) | Other people appear as well, and the law protects them |

The last row supports part of Evandro's fear. Handing the whole file to whoever asks may be wrong. What the law does not contain is the word he used. Between "hand over everything" and "no" there is room for four acts: **keep** the clip now, so that the decision stays possible; show it with the other faces covered; hand it to the police or under a court order; or refuse, with the reason and the article. The first discloses nothing to anybody. Which of the others fits is a question for the lawyers.

### Evandro learned to say no
Two years ago a doorman sent a resident's video to a messaging group. It was Evandro who wrote the apology, dealt with the family and heard from the company's owner: "never again". He heard nothing else. Since then, every "yes" has carried his name, and every "no" has carried the law's.

The numbers tell the rest. Of the 31 requests for footage last year, 27 got the same sentence. That is 87%. In none of them did anybody keep the clip. Not one privacy complaint was recorded, and management praised him.

Dirce hears something else: that the building is protecting whoever took the bicycle. Márcia, who chairs the residents' association, was the one who promised "we'll look at the cameras", and now she avoids the lift.

### Professionals enlarge the law too
There is a studied precedent. In the United States, a change in the courts allowed some dismissed employees to sue their employer. Lauren Edelman and colleagues compared the real risk, from the published cases in six states, with what personnel and law journals were writing about it. The threat the professionals described was **far larger** than the one in the cases [@edelman1992]. The study's conclusion: those who interpret the law for a company shape what the company believes the law requires.

We read the abstract. It is another country, another field and another decade, and nobody there measured data protection. Nor does the study say that the exaggeration is in bad faith. A large risk brings work and importance to whoever looks after it, and erring on the side of caution is seldom held against anyone. The opposite also exists, and this course has shown it: people who say "the law allows it" without having opened the article.

### Reopening without winning the argument
Dirce comes back with Márcia and a better question: "I am not asking you to give it to me. I am asking you to keep it. Does the law forbid keeping it for two more weeks?". Evandro opens the text in front of them both. It takes a while. "Forbid, no. I need a written reason, and I have one." The clip is set aside on Monday the 15th.

The way out charges all three. Dirce does not see the video that day, nor will she know whether it shows anything. The lawyers conclude that it will be handed to the police. Evandro takes on a task he did not have: 31 clips a year to keep, with restricted access, a time limit and disposal. And he loses the shelter of the sentence.

::: exercicio Swap the sentence for an answer
Write the reply Evandro could have sent Dirce on that Thursday, in six sentences at most. He has not yet spoken to the lawyers.
:::
::: solucao
One version: "I am sorry about the bicycle. I have already set aside the garage footage from 8 to 10 pm on Tuesday, so that it is not erased while we decide. It shows other people, and so I cannot send it to you today. The law provides for uses in defence of rights, and our lawyers will say which one fits here by the 25th. If you report the theft, the police can ask us for the clip directly. If the answer is no, you will have it in writing, with the reason and the article."

**Marking, from 0 to 5.** Preserves before deciding (2). Says what stands in the way today, without crediting the law with a prohibition it does not contain (1). Remembers the other people filmed (1). Gives a date, a route and the form of the reply (1). Lose one point for promising to hand it over.
:::

**One step up.** A principal adds to the map a column that hardly any map has: **what this rule does not forbid**. A director looks again at her own praise. "No privacy complaints" was achieved with 27 people sent away, and she was measuring only one side. As long as a "yes" has an owner and a "no" is free, every rule in the house will look stricter than it is.

## The public sector piles up layers, and some point into the void
Federal bodies follow the national policy, the instructions of the Institutional Security Office and, when they have a unit in the government's technology system, the PPSI. The PPSI guide does something rare and valuable: for each measure, it shows the **reference rules** that support it.

Look for the measures on second factors, for remote and administrative access. The guide answers: reference rules **not identified** [@ppsi2026, p. 37]. The same goes for keeping an isolated instance of recovery data [@ppsi2026, p. 48]. These are two of the most recommended protections in the world, and whoever wrote the guide found no federal rule asking for them by name.

That does not make them optional for these bodies, because the ordinance orders the framework to be adopted. It makes the chain shorter: if someone asks "which rule requires it?", the answer is the ordinance and the guide, and not an old instruction. Admitting "not identified" in an official document is an example to copy in your own map.

The other side of the coin is in the next part: the reference that existed and was left behind.

# quebre
## The instruction still points to a decree that no longer exists
Normative Instruction 1 of the Institutional Security Office, from 2020, tells each federal body how to organise information security. Article 4 says to observe Decree 9.637, of 2018, "which establishes the National Policy". Article 5 returns to it [@in1gsi]. That was the policy in force.

On 4 August 2025, Decree 12.572 established a new policy and **repealed** 9.637 [@decreto12572, art. 12]. In the consolidated copy the Office itself publishes, read on 29 December 2026, the instruction still cites the old decree.

What does this mean for whoever complies? The question is a legal one, and we will not answer it. There are known ways of treating a reference to a replaced text, and the new policy asks each body for much that is similar: a committee, a manager, its own policy, a compliance assessment [@decreto12572, art. 10]. There may also be a newer version of the instruction that we did not find.

For the map, the case teaches a check that almost nobody makes. Each row points to a text, and that text points to others. The validity of the first does not guarantee that of the rest. Once a year, follow the arrows to the end and note those that finish at a repealed text.

## The automatic summary swapped "no consultation was held" for "one was"
This error happened while the lesson was being prepared. We asked a search engine with automatic summaries about the ANPD's minimum security standards. It answered that a public consultation had been held from October to December 2025.

The official page of the regulatory agenda, opened right afterwards, says something else about that item: in progress, consultation **not held so far**, being drafted internally [@anpdagenda2026]. The likely explanation is that the summary mixed two rows of the same table. The text of the error was fluent, had dates and cited the right page.

Notice what would have happened. The map would gain the row "minimum standard: final phase, draft available". Someone would ask for the draft. A project would be planned around it. The rule we draw fits in one sentence: **the summary says where to read, and the map's row is only written with the official page open**. It holds for a search engine, for a colleague and for this lesson.

## The program that links standards gets the position right, and not the relationship
Do language tools help to build maps? John Bianchi and colleagues trained models to link cloud security controls to technical measures and to another standard's controls. They used 3,499 pairs from five European standards. The best result across standards reached 0.870 on a ranking measure that goes up to 1 [@bianchi2026, p. 1].

It is a good number, and it is worth understanding what it measures: whether the right candidates appear **near the top of the list**. It does not say whether the pair is equal, contained or crossed. And the answer key has an owner too: in one of the tests, 179 pairs were linked by experts [@bianchi2026, p. 6]. The machine learns the judgement of whoever made the map.

The honest use is the theorem's. The program spares you the reading of 2,000 useless pairs and delivers 20 candidates. The person reads the 20 and writes the relationship. Treating the list as a finished map means accepting "crosses" as if it were "equal", at speed.

## Two careful readers make different maps
How much of the map belongs to the text and how much to whoever read it? There is a way to measure it. Two people classify the same pairs without talking, and their agreement is compared with what chance would produce.

The example has 40 invented pairs, and three possible answers: "inside", "crosses" and "nothing". The rows are Bento's, and the columns, Regina's.

```python rodar
pairs = [
    [14, 5, 1],
    [3, 9, 2],
    [0, 2, 4],
]
total = sum(map(sum, pairs))
same = sum(pairs[i][i] for i in range(3)) / total
reader1 = [sum(row) for row in pairs]
reader2 = [sum(column) for column in zip(*pairs)]
chance = sum(a * b for a, b in zip(reader1, reader2)) / total**2
print(f"they agree on {same:.0%} of the pairs")
print(f"by chance, it would be {chance:.0%}")
print(f"agreement beyond chance: {(same - chance) / (1 - chance):.2f}")
```

Agreeing on 68% of the pairs looks reasonable. With chance taken out, agreement stands at 0.48, on a scale where 1 is perfect agreement and 0 is what chance gives. Almost a third of the map changes according to the person who writes it.

Trained readers do better. In the research by Rock Stevens and colleagues, who read three security standards line by line, agreement among the researchers was close to 0.8, on another measure of the same kind, after a process arranged beforehand [@stevens2020, p. 3]. The task was to find problems, and not to link standards. Even so, the path is the same: define the possible answers, train on a few cases, compare, talk about the differences and only then split the work.

A low number is no disgrace. The disagreements are the list of requirements that need an explicit decision, with the reason written down. What should not be done is to hide them behind a map signed by one person alone.

## The inventory exists, and the cloud is not in it
The first pass ended with a question: who has the list of our systems? Brazil's Federal Court of Accounts, the TCU, put that question to 377 federal organisations. That they had an inventory, to some extent, 332 said yes. Then came the next question, about what was inside it [@tcu1768, p. 7-8].

| The inventory includes | Of the 332 |
|---|---|
| Servers and network equipment | 307 |
| People's computers and phones | 225 |
| What is in the cloud or connected remotely | **141** |
| Review at least every six months | 148 |

On a map of standards, all 332 would tick "Identify: met". More than half of them cannot see the cloud. The answers are the managers' own statements, with no attachment checked in that round [@tcu1768, p. 6], so the real picture may be worse.

The defect has the same shape as the second factor that only covers access from outside. "Met" answers whether it exists. The relationship between sets answers **how much**.

## Do more rules protect more? It depends on what is measured
It is worth asking whether this whole building makes a difference to anyone. The evidence is thin, and there is one good study of a single piece of it: the obligation to **tell people** when their data leaks.

Sasha Romanosky, Rahul Telang and Alessandro Acquisti took advantage of the fact that American states adopted these laws in different years. With data from 2002 to 2009, they estimated that the laws reduced identity theft caused by breaches by 6.1%, on average [@romanosky2011]. We read the abstract. The effect exists and is small. For a rule that does not order anything to be protected, only disclosed, it may be more than expected. Carrying the number over to Brazil today would be a mistake: another law, another decade, another kind of fraud.

On the other side of the scales is the cost of too many rules. The American Congress's audit office counted, in June 2026, 117 federal regulations with cybersecurity requirements for private companies, from 37 agencies. Of these, 48 order incidents to be reported. In the financial sector alone, a company may be subject to as many as 15 [@gao2026, p. 4-5]. Participants it heard said that time spent on repeated requirements comes out of the time for responding to the incident [@gao2026, p. 4]. That is the opinion of those who are regulated, with an interest in the answer. The report calls the duplication **potential**, because it did not examine case by case.

The two pieces of evidence live together. One specific rule, which changes what the people affected are able to do, may help. Forty-eight versions of it, with different clocks, use up the breath of those who should be putting out the fire.

## Those who are punished are not a sample of those who err
The ANPD publishes its sanction cases, concluded or under appeal. We counted the list for 2023 and 2024, read on 29 December 2026: nine cases. **Eight involve public bodies** and one a private company [@anpdsancoes2026]. The 2026 list brings two more, still in progress: a digital platform and a city council.

Does this prove that public bodies protect data worse? No. The list shows cases that reached the end, and not how many exist. Public bodies may be reported more, may notify more or may defend themselves differently. The number is far too small for any rate.

It proves something else, useful for anyone who works in government and has heard that "the LGPD does not bite here". Fines do not in fact apply to public bodies; warnings, publication of the infringement, blocking and suspension do [@lgpd2018, art. 52, § 3]. A public body's map cannot treat the law as advice.

## Who is left out when the map only serves the large
Antonio João Gonçalves de Azambuja, in a master's dissertation at the Catholic University of Brasília, proposed a maturity model for federal bodies based on three foreign models, NIST's among them. He invited 32 organisations and 18 took part [@azambuja2017, p. 53]. In all nine domains assessed, the most frequent level was **zero** [@azambuja2017, p. 101]. The worst picture was in governance, and he points to the small involvement of senior management [@azambuja2017, p. 98]. The study dates from 2017, with a small, self-reported sample, and much has changed since then.

What does not change is the question it leaves. A model made for those who have a security team, applied to those who do not, produces a row of zeros. The row is true and useless: it does not say where to start.

The rules read here have doors for proportion, and the map should use them. The CMN asks for compatibility with size and risk. The ANPD doubles the time for small-scale processors. The PPSI guide marks each measure with an implementation group, so as to start with the basics. A small credit co-operative that copies a large bank's map inherits 200 rows and no order.

And there is a human cost that appears in no column. A map of standards tends to land in one person's lap, the same person who looks after incidents. When senior management asks for "all green by Friday", they learn to paint. If you lead, ask for the opposite: "show me the three rows that worry you most".

# agora
## Exercises, from scope to the examination case

::: exercicio 1. Through which door?
Say through which of the four doors each text reaches the organisation, or whether it does not. All are fictional. (a) A bakery keeps customers' phone numbers in an app; LGPD. (b) The same bakery; CMN 4.893. (c) A software company signed a contract that requires "alignment with the NIST CSF"; CSF. (d) A provider that connects institutions to the Central Bank's network; ISO/IEC 27001. (e) A federal agency with a unit in the government's technology system; CIS Controls.
:::

::: solucao
(a) Law. It processes personal data. Size changes deadlines and simplifications, and not scope.

(b) It does not reach it. Article 1 speaks of institutions authorised by the Central Bank.

(c) Contract. And the contract has a problem: "alignment" with a document that prescribes nothing can hardly be verified. Ask for the clause to say which outcomes, with what evidence and by what date.

(d) Borrowing. The rule asks for certification to an internationally recognised standard. It does not write "27001". Confirming that this standard qualifies is a row of the map with an owner.

(e) Borrowing, in two steps: the ordinance orders the framework to be adopted, and the framework rests on CIS.
:::

::: exercicio 2. Classify the relationship
Requirement $E$: "review all access permissions, in particular those of third parties, periodically". Controls: (a) the quarterly review of all accounts, with third parties first; (b) the annual review of staff accounts; (c) the password change every 90 days. Write each control's relationship with $E$ and what is missing. Treat "periodically" as satisfied by a fixed, written interval.
:::

::: solucao
(a) $E$ is **inside** the control, or equal to it. What is missing is keeping the evidence and the criterion for "periodically", which is yours and has to be defensible.

(b) The control is **inside** $E$: everything it does is asked for, and part is missing. The third parties are missing, which the text singles out. It is the worst piece to be missing.

(c) **Nothing in common.** Changing a password reviews no permission at all. Both speak of access, and the likeness of the word is what makes this pair appear in automatic maps.
:::

::: exercicio 3. Prove it or give a counterexample
Let $A$, $B$ and $C$ be non-empty. (a) If $A$ contains $B$ and $B$ contains $C$, then $A$ contains $C$. (b) If $A$ contains $B$ and $B$ crosses $C$, then $A$ crosses $C$. (c) The control covers the whole of requirement 1, and requirement 2 is inside requirement 1. So it covers the whole of 2.
:::

::: solucao
(a) True. It is part 1 of the theorem read backwards: $C$ is inside $B$, $B$ is inside $A$, so $C$ is inside $A$.

(b) False. Take $B = \{1,2\}$, $C = \{2,3\}$ and $A = \{1,2,3\}$. $B$ crosses $C$, and $A$ **contains** $C$. What is left standing is weaker: $A$ and $C$ have something in common, because $B$ and $C$ do and $A$ contains $B$.

(c) True. If everything 1 asks for is in the control, and everything 2 asks for is in 1, everything 2 asks for is in the control. It is the only safe shortcut of an intermediate map, and it requires both relationships to be of inclusion, in the right direction.
:::

::: exercicio 4. Ranges that do not meet
A fictional company has four requirements on keeping access records with people's names: contract A, at least 1 year; contract B, at least 3 years; internal policy, at most 5 years; opinion of the data protection officer, at most 2 years for the record **with names**. (a) Is there a period that suits all of them? (b) Propose a design that does.
:::

::: solucao
(a) The highest floor is 3, and the lowest ceiling is 2. Since $3 > 2$, there is none.

(b) The 2-year ceiling applies to the record with names. Keep two records: one with names, for 2 years; another with a code in place of the name, for 3 to 5 years, and destroy the table linking code and name at the end of the 2 years. First, read contract B: if it requires the person to be identified in the third year, the code does not settle it, and the way out is to renegotiate the contract or revisit the opinion. The design may end the conflict or only move it elsewhere. If the code still allows someone to be re-identified, the data is still personal.
:::

## Qualifying case: the co-operative that bought a map
Cooperativa Serra Azul is fictional, and the numbers are invented. It is a credit co-operative with 60 people, authorised by the Central Bank. It wants to offer contactless Pix and to sell a grant payment system to a **state** department. The situation in March:

1. A consultancy delivered a map with 212 rows. All say "meets" or "does not meet". None has a reading date.
2. The map was built by linking ISO 27001 to the CSF, and the CSF to CMN 4.893.
3. The row "Resolution CMN 4.893, art. 22-A" says "meets: the data centre's ISO certificate".
4. The row "PPSI" says "compulsory", because of the state department.
5. The most recent penetration test is 14 months old and was done by the co-operative's own team.
6. The map has no row for the criteria of a crisis situation.
7. Internal rule: keep all access records for ten years, "to be on the safe side".
8. The person who looks after security also does user support. They have one day a week for it.
9. The board asks: "with 87% on 'meets', are we doing well?".

::: exercicio 5. What do you answer the board?
In up to one page: what is wrong with each item, what to do in the next 30 days with the time there is, what to say about the 87% and which row you would take to the lawyers first. Say what would make you change your mind.
:::

::: solucao Commented solution
**The answer in one sentence.** "We do not know, and the map cannot tell us; in 30 days we will know about the ten points that matter most."

**The 87%.** The average adds up rows of different weights and a relationship the map does not define. One "does not meet" in the Pix environment outweighs fifty "meets" on clear desk policy. And the percentage depends on how the rows were cut: splitting a met requirement into three makes the score rise.

**Item 2.** Two links of unknown type in a row. By the theorem, they support no conclusion. The CMN rows have to be read directly.

**Items 3 and 5, together.** The article asks for a test at least once a year, with independence and impartiality, by a person or specialist company hired for the purpose. The certificate belongs to another company and speaks of something else. The existing test is out of date and was internal; the rule allows an internal test as a complement. It is the clearest hole in the map and has a known solution: hire one.

**Item 4.** Probably wrong. The PPSI covers federal bodies in the government's technology system. The department belongs to a state. It may have a rule of its own or may ask for the PPSI in the contract. The row becomes "not covered by the ordinance; ask the department". This is the one that goes to the lawyers first, because it changes the cost of the proposal.

**Item 6.** The rule tells the institution itself to establish and document the criteria. It is cheap, fits in one meeting and is worth a great deal at the first incident.

**Item 7.** Ten years with people's names is a floor without a ceiling. Someone has to say for what purpose. Reduce it or separate the name, according to the legal reading.

**Item 8.** This is the plan's real limit. One day a week gives four days in a month. The 212 rows do not fit; ten do. The board decides whether it accepts that pace, and the decision is written down as an accepted risk, in the format of [aula:registrorisco].

**The 30 days.** Week 1: the scope of each text and the crisis criteria. Week 2: the ten rows linked to Pix, keys and administrative access, read in the rule. Week 3: hire the test and confirm the department's situation. Week 4: take to the board the worst hole, the most uncertain row and the list of what was not read.

**Another defensible answer.** Suspend contactless Pix until the ten rows have been read. It is safer and costs revenue. It makes sense if week 2's reading shows the Pix environment mixed with the rest.

**A weak answer.** Asking the consultancy to "update the map" without changing the columns. Or throwing the map away and starting another of 212 rows.

**What would change the position.** An original map from the consultancy with the relationship types and the dates, which were merely not delivered: then it is worth recovering. A letter from the supervisor asking about a specific topic: it moves to week 1.

**Marking criteria (10 points).** Refuses the 87% with a reason (1.5). Points out the composition of maps (1.5). Reads article 22-A and separates certificate, internal test and independent test (2). Corrects the scope of the PPSI (1.5). Includes the crisis criteria (1). Sees the ceiling on keeping data (1). Fits it into the person's time (1). Says what would change the position (0.5).
:::

## A research project that fits in six months
**Question.** Does asking for the type of relationship, instead of "meets or does not meet", raise agreement among people who build maps of standards?

**Method.** Recruit 40 security and legal professionals. All read the same 30 pairs of requirement and control, taken from public texts. Half, drawn at random, answer "meets, does not meet". The other half use the five relationships and write what is missing.

**Measures.** Agreement beyond chance in each group; time per pair; and, on ten pairs with an answer key agreed by three experts, the share of errors in favour of "meets".

**Analysis.** The groups use different scales, and five answers tend to lower agreement. So compare also after reducing the five to two, with the rule defined beforehand: only "equal" and "inside" count as met.

**Threats to validity.** The answer key holds three people's opinion. Pairs chosen for being clear favour everyone. Those who take part are interested in the subject.

**Care.** No paid text is reproduced. Participants do not use their employers' maps.

# lembrar
## What is in dispute
**Unify, or let each regulator speak?** The pressure for a single text is strong, and the American numbers show why: 48 regulations with a duty to report incidents [@gao2026, p. 5]. The opposite argument is serious too. When it compared the four agencies, the audit office recognised that part of the differences may be justified by each one's mission [@gao2020, p. 13]. Tax data and health data do not call for the same years of keeping. The problem it pointed to was not the difference: it was the lack of anyone to coordinate and explain it.

In Brazil, the bill under discussion proposes a legal framework and a national authority [@pl4752]. If it becomes law, it may remove layers or add one. The map does not change until then.

**Open duty or minimum list?** If the ANPD sets minimum technical standards, small organisations gain clarity. The risk is a known one: the minimum becomes the maximum, and the list ages before the next review. Kaplow's theory does not pick a side. It says that a rule pays when the same situation repeats a lot, with common features. His example is the disposal of a dry cleaner's chemicals; for a rare substance, a standard works out better [@kaplow1992, p. 563]. A second factor for remote access looks like such a case. "Proportionate measures for a new health system" does not.

**Is the map a tool or a shield?** A well-made map shows holes. That makes it useful inside and dangerous outside: it documents that the organisation **knew**. Some react by not writing. The lesson's reading is different: knowing and dealing with it, with a date and a decision, is a better story than not having looked. How much of that story should be protected by professional privilege is a conversation to have with the lawyers before, and not after.

## Open problems and how to tackle each
| Question | How to investigate | Main threat |
|---|---|---|
| Do two experts build the same map? | Pairs drawn at random, independent reading, agreement beyond chance | Those who agree to take part are already careful |
| Does certification reduce incidents in Brazil? | Compare similar organisations, with and without a certificate, by incident reports | Those with a certificate may report more |
| How many federal rules cite repealed texts? | Collect the references in a set of instructions and check the status of each | Consolidated versions out of date at the source |
| Does the ANPD's list of sanctions represent the infringements? | Cross it with reports received and complaints, by sector | Unpublished data |
| Do language programs favour "meets"? | The same requirements and controls, with parts removed on purpose | Artificial examples are clearer than real ones |

The review by Culot and colleagues treats research on ISO 27001 as a field with many open questions and proposes an agenda [@culot2021]. The questions above were formulated by the lesson, from the limits of the works read. We did not look for answers to all of them.

## What would change this lesson
- An ANPD resolution with minimum standards would turn part of the open duty into a rule, and the section on article 46 would have to be rewritten.
- The passing of PL 4.752 would create a new floor on the map.
- An updated version of the Institutional Security Office's instruction would end the reference to the repealed decree.
- All the readings are from 29 December 2026. Resolution CMN 4.893 has already changed twice, and BCB 85, three times. The next change will not notify this page.

## Questions for Monday
1. What type of authorisation does each of our companies hold, and who has read the scope article?
2. Which row of the map says "meets" without saying **how much**?
3. Which answer of ours depends on two arrows in a row?
4. Where do we have a floor and a ceiling for the same data?
5. What are our written criteria for a crisis situation?
6. Which text of ours points to a rule that has already been repealed?
7. What did we not read, and is it written somewhere that we did not read it?

**When to do less.** A small company, outside a regulated sector, with little data about people: one sheet with the LGPD, ten controls, the evidence for each and the date. A map of six standards only once the second standard really appears, by law, by rule or by contract. And, at any size, the most honest row is still the one that says "we have not read it yet".
