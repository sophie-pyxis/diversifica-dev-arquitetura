# ideia
## A role joins two lists, and a group has only one
When Davi writes "registry" in the system, he creates something with two sides. On one side are the people. On the other, the permissions. Ravi Sandhu and colleagues, in the 1996 article that put the subject in order, use this difference to separate a role from a **group**. A group is usually a list of people, and what it can do is scattered across the files and tables of the system. A role brings both lists into one place [@sandhu1996, p. 5 of the NIST copy].

The difference sounds like vocabulary until the day of the audit. Helena asks "what can this job do?". With a role, the answer sits on one page. With a group, somebody walks through the whole system to put it together.

::: definicao The state of a role-based control
Four sets and two links. $U$ is the people, $R$ the roles, $P$ the permissions and $S$ the sessions. The link $UA \subseteq U \times R$ says who holds which role. The link $PA \subseteq P \times R$ says what each role can do. A person $u$ reaches permission $p$ when there is a role $r$ with $(u,r) \in UA$ and $(p,r) \in PA$.
:::

**Sessions** are the piece almost everybody forgets. In the model, someone with three roles signs in and activates the ones needed at that moment [@sandhu1996, p. 7 of the NIST copy]. Many systems skipped this part: the person signs in and takes everything at once. Keep the detail in mind. It returns when we reach holidays and cover.

The name belongs to the 1990s, and the practice came before the name. In 1990 Dresdner Bank switched on a system of its own in which access came from the combination of position and function, because it found nothing ready to buy [@schaad2001, p. 2 of the author's copy]. Academia met the bank eleven years later and wrote the case. It is one of the few portraits of a large system with numbers in it, and we will use it throughout the lesson.

## An attribute is a fact somebody promised to keep right
In ABAC, the decision comes from comparing data: about the person, about the object and about the situation. The NIST guide defines it that way, and adds a sentence people tend to read quickly: roles and groups are attributes too, only chosen in advance [@nist800162, p. vii]. In that sense, RBAC is ABAC with a single attribute called role.

What changes, then, is where the trust comes from. In a role, somebody took a decision: "Rute joins the registry". In an attribute, somebody recorded a fact for another purpose: HR wrote down Rute's campus to pay her travel allowance. Five years later, a rule starts to use that field to open the table of marks. The person in HR does not know they have become a doorkeeper.

NIST itself wrote a second guide about this alone. Its central sentence is dry: if somebody is given the wrong value, "whether through complacency, error, delay, or malice, the result is the same", an improper access [@nist800205, p. 1]. The rule may be perfect.

::: definicao Access attribute
A name and value pair about a person, an object or a situation, with three promises attached: **who** maintains it, **how quickly** it follows reality, and **what to do** when it is missing.
:::

The three promises are ours. Without them, what you have is a field on a form.

## Neither of them can say more than the other
There is a common argument in meetings: "RBAC cannot express that". At one frozen instant it is false, and the proof is short.

::: teorema In a snapshot, both say the same
Given a finite set of people and permissions, every access situation that can be written with roles can be written with attributes, and the reverse also holds.
:::

::: demonstracao
From roles to attributes: give each person an attribute whose value is the set of their roles, and each permission the set of roles that contain it. The rule "the two sets share an element" returns exactly the original access.

From attributes to roles: fix the instant, with the values of that moment. For each person $u$, work out the set $P_u$ of permissions the rule gives them. Create one role for each different set that appeared, and put each person in theirs. The access is the same. The number of roles is at most the number of people.
:::

Read what the proof leaves out. It freezes time. The roles it creates have no name, and nobody could explain them to Helena. The next day somebody changes campus, and the translation has to be done again.

So the choice between the two is not about what can be said. It is about **three costs**: the cost of changing, of explaining and of being wrong. The rest of the lesson measures those three.

| when... | with roles | with attributes |
|---|---|---|
| a campus opens | somebody creates and reviews roles | somebody registers one value |
| the auditor asks what a job can do | reads the list | works it out, for one person, one object and one hour |
| a person moves | somebody changes their role | nobody does anything, if the record keeps up |
| the record is wrong | the role is still right | the door opens or shuts for the wrong person |

## There is a third family, and it answers another question
"Who can see this document? Whoever the owner invited." There is no role or attribute in that sentence. There is a **relationship** between a person and a thing.

That is the design of Zanzibar, the authorisation system Google described in 2019. It stores short sentences such as "person 11 is a member of the engineering group" and "members of engineering can read this document". There were more than two trillion of them, with millions of questions a second [@pang2019, p. 1 and 3]. The family is called relationship-based access control.

At Davi's university, the relationship shows up where a lecturer enters marks only for **their own classes**. One role per class would be absurd. An attribute "classes" on the lecturer's record works, and is already a list of relationships under another name. When the natural question is "what is this person **to this** thing?", think of a relationship.

Recent languages have joined the three. Cedar, published in 2024 by researchers from Amazon and from universities, writes role, attribute and relationship in the same rule [@cutler2024, p. 4]. In practice, the quarrel between families is turning into a design question: which fact lives where?

## Sometimes the right depends on what you have already read
One case is missing, in which neither role, nor attribute, nor relationship is enough alone. David Brewer and Michael Nash described it in 1989, starting from the firms that analyse companies for the financial market. An analyst may study any oil company. After reading the internal data of one, she may no longer read a competitor's. Today's permission depends on her **history** [@brewer1989]. They called it the wall policy.

Two analysts with the same role, the same sector and the same hour get different answers. You can write that with an attribute, "companies already consulted", as long as somebody updates it at every reading. It is an attribute that access itself changes, and so the dictionary table has to treat it with more care.

At the university the case exists on a small scale. A member of the panel that judges an appeal should not have entered the mark under discussion. Nobody in the role "panel" is wrong. What is wrong is the combination with the past. When a request brings the word "already", as in "whoever has already assessed does not reassess", look for the history before creating a role.

## People who study the subject disagree about the destination
Three positions, with good authors in each.

**The role at the centre, attributes to tighten it.** Richard Kuhn, one of the fathers of RBAC, with Edward Coyne and Timothy Weil. The role sets the ceiling of what is possible, and attributes only take away. You lose flexibility and gain the answer to Helena's question [@kuhn2010, p. 3 of the NIST copy]. It is the university's choice in this lesson's case.

**The attribute at the centre.** The 2014 NIST guide describes control by identity and by roles as laborious, and not enough for real-world policies, above all when organisations share data [@nist800162, p. vii]. The same guide warns that it does not compare cost with the other models, and that developing and maintaining ABAC may cost more than it returns in the long run [@nist800162, p. vii and 19].

**Many roles, and no harm done.** Aaron Elliott and Scott Knight find ABAC insufficient on its own, because it becomes very hard to say what a person can do. And they find the fear of explosion exaggerated: with good structure, having more roles than people is manageable [@elliott2015, p. 2 and 3].

Notice that the first and the third disagree about **quantity**, and the second starts from another scene: organisations that do not know each other's people. Always ask which scene the author is talking about.

## The word "role" arrived with baggage
Before it was a table, a role was an idea in sociology. Bruce Biddle, in a 1986 review, counts at least five strands that use the word. They agree on little: there are social positions, and there are expectations about whoever holds them [@biddle1986]. One of the four themes he highlights is **role conflict**, when the same person receives expectations that do not fit together.

The access system takes only a slice of that. It keeps the position and forgets the expectation. When Vera, a coordinator, covers for a colleague in the bursary for two weeks, the organisation expects two things of her at once. The system adds up the permissions and does not notice that she can now enter a discount and approve it.

That leaves a rule for reading. On the organisation chart, a role is what is **expected** of someone. In the system, a role is what is **allowed**. Whoever copies one into the other without thinking gives the director the key to the safe, because "she is the boss".

## What stays with the neighbours
How to write the policy sentence and test it: [aula:politicaacesso]. How to reduce a permission that is already broad: [aula:menorpriv]. How network and device enter the sum: [aula:zerotrust]. Roles in a container cluster: [aula:rbac8s]. Who answers for the data: [aula:donos]. Here there is one question: in an organisation that is growing, **which part of access becomes a role, which part becomes an attribute, and who pays for each**.

# imagine
## The wristband and the pass tell the story of whoever is on the door
**Where it is right.** The wristband settles the decision before the party, and the door only looks at the colour. The pass leaves the decision to the door, which has to compare. That is the central trade of the lesson: one spends work on preparation, the other spends it on the spot.

**Where it misleads.** At the festival, the pass was printed yesterday, for that party. In a company, the "pass" is the HR record, printed three years ago for another purpose. And the person on the door sees the face of whoever arrives. The rule sees only the field.

**What it hides.** Somebody decided there would be three colours and who would wear each. That conversation was the hard part, and the wristband does not show it. Neither does the pass: it gives the impression that nobody decided anything, that "it is the rule". Somebody chose which facts count.

One question to take home from the festival: if the blue wristband tears at ten at night, who does the person talk to? In an access system, that question needs a name and a telephone number.

# preveja
## We predict far more people than roles
Ask someone how many roles an organisation of 1,000 people has. The picture that comes is a bank branch: hundreds of cashiers, one cashier role. The answer usually falls between 10 and 100.

There are few published measurements, and they contradict each other in an instructive way.

| organisation | people | roles | roles per 100 people |
|---|---|---|---|
| Dresdner Bank, 2001 [@schaad2001, p. 3 of the author's copy] | about 40,000 | about 1,300 | 3 |
| a university under a changed name, 2015 [@elliott2015, p. 5 and 11] | the article gives only the ratio | the same | 160 |

The bank confirmed an estimate spoken aloud at a conference the year before: 3% to 4%. The number became a reference. Fifteen years later, Elliott and Knight opened up a university's system and found 160%, more roles than people, with some people holding more than a hundred. And they noticed an irony: the textbook examples in the articles that assumed 3% or 10% also came to 160% when somebody counted the roles in the drawing.

There is no contradiction, there are two worlds. At the bank, many people did the same work. At the university, each course, project and committee asks for a combination of its own. **Before predicting the number of roles, ask how many people do exactly the same work.** At Davi's university, 216 roles for 900 people gives 24 per 100: halfway along.

::: limite Two measurements are not a law
These are two systems, counted by different criteria. The bank's figure leaves out temporary staff and consultants, who were managed separately [@schaad2001, p. 3 of the author's copy]. The university's figure includes technical roles that no person sees. In this search we did not find a sample with dozens of organisations.
:::

## We predict the whole product, and it almost never happens
The other mistake runs the opposite way: multiplying and taking fright. The bank had 65 positions and 368 functions. The product gives 23,920 possible roles. About 1,300 existed, because nobody is a secretary and a member of the board [@schaad2001, p. 3 of the author's copy]. That is 5.4% of the ceiling.

The sum in the short part, 6 × 12 × 3 = 216, is a ceiling for the same reason. If only two jobs touch high secrecy, the real number drops. Before taking "the explosion" to a meeting, count the combinations that **have somebody in them**. If there are 70, the argument changes, and Davi avoids hearing from Helena that the scare was made of paper.

## We predict that whoever manages more should be able to do more
It sounds logical: the manager inherits everything the team can do, and a little more. The academic model even has a mechanism for it, the **role hierarchy**, in which the role above receives the permissions of the ones below.

The bank had no inheritance at all. Schaad, Moffett and Jacob examined whether it should. The saving in writing would be real. But inheritance can give the manager an access they do not need, and can join in one person the two halves of a task that was split on purpose. Their example is a software company: the project manager should not inherit from the senior programmer the access to code that has not been released, because he might order it shipped too soon [@schaad2001, p. 5 and 6 of the author's copy].

A manager needs **authority** over the work, and not access to the data of the work. The director can order a mark to be corrected. She does not need a button that corrects marks. Come back to this sentence when somebody in the leadership asks for "access to everything, to keep an eye on things".

## We predict that one day everything will fit into roles
Whoever starts a project like this imagines the end: every access in the house going through roles. The same American study we are about to see asked people who had already tried. In accounting systems, half used roles as the main mechanism. In web services, 20%. Attributes were the main mechanism in between 2% and 7% of cases, depending on the kind of system [@oconnor2010, p. ES-7].

Three barriers came up again and again in the answers: combinations of people and work that form no role at all; old systems with no fine division of rights; and the size of the investment, which competes for people with other projects [@oconnor2010, p. ES-7 and ES-8]. The authors conclude that there will always be a share of access for which defining and keeping roles costs too much.

The numbers are from 2010 and have aged, those on attributes above all. What has not aged is the shape of the answer. **Plan for the part that will stay outside.** A project that promises 100% spends its second year fighting over the last 15%. One that promises 80%, with the rest listed and given a review date, finishes.

## We predict that the saving lies in creating access faster
An RBAC project is usually sold with a picture of fewer tickets in the queue. Alan O'Connor and Ross Loomis studied the economics of RBAC for NIST, with a questionnaire to American companies of more than 500 people, in 2010. For a hypothetical financial firm of 10,000 people, the yearly gain looked like this [@oconnor2010, p. ES-8]:

| where the gain comes from | per year |
|---|---|
| fewer hours for those who administer access | US\$ 23,800 |
| fewer hours of people idle while waiting for access | US\$ 298,000 |
| fewer hours to maintain and **review** the policy | US\$ 1,107,400 |

What gets sold is the first line, with less than 2% of the total. The bulk is in the review. The sentence that sums it up came from a respondent: the advantage was to tie access to business roles that the people who authorise can understand [@oconnor2010, p. ES-9].

That changes the criterion of choice. If the largest gain from a role is being **readable**, a system of 216 roles that nobody reads has already lost almost everything RBAC promised. And an ABAC with no way of answering Helena throws away the same thing by another route.

::: limite What this number is
The study measured those who had adopted RBAC and were willing to answer. The companies heard employed 2 million people, 4.5% of the total for the size studied [@oconnor2010, p. ES-5]. It was paid for by the body that helped to create the standard, and the authors say so. Use the **proportion** between the lines, and not the dollars.
:::

# rodar
## How many roles are needed, at the least?
Davi inherits an organisation in which each person received permissions one at a time. He wants to replace everything with roles, without changing what anybody can do. What is the smallest number of roles that does it?

The program settles the case of four people. It builds the sets of permissions that some people share and looks for the smallest collection that rebuilds everybody.

```python rodar
from itertools import combinations

has = {
    "Rute": {"read mark", "fix mark"},
    "Iago": {"read mark", "read bill"},
    "Vera": {"read mark", "fix mark", "read bill"},
    "Luan": {"read bill", "settle bill"},
}


def candidates():
    groups = set()
    names = list(has)
    for k in range(1, len(names) + 1):
        for g in combinations(names, k):
            shared = frozenset.intersection(*(frozenset(has[n]) for n in g))
            if shared:
                groups.add(shared)
    return sorted(groups, key=lambda p: (len(p), sorted(p)))


def works(roles):
    for rights in has.values():
        fits = [p for p in roles if p <= rights]
        if set().union(*fits) != rights:
            return False
    return True


def smallest():
    pool = candidates()
    for k in range(1, len(pool) + 1):
        for roles in combinations(pool, k):
            if works(roles):
                return roles


for role in smallest():
    who = [n for n in has if role <= has[n]]
    print(sorted(role), "->", ", ".join(who))
```

Four people, three roles, and Vera's has vanished: she is the sum of two. That already teaches something. The right role is rarely "what Vera does". It is a part that repeats.

Is three really the minimum? You can prove it without trying every collection.

::: teorema Pairs that cannot be joined count roles
Choose $k$ pairs of person and permission, all granted, such that, for every two pairs $(u,p)$ and $(v,q)$, at least one of the swaps $(u,q)$ or $(v,p)$ is **not** granted. Then any system of roles that reproduces the access has at least $k$ roles.
:::

::: demonstracao
Each granted pair $(u,p)$ exists because of some role that $u$ holds and that contains $p$. Suppose the same role served two pairs, $(u,p)$ and $(v,q)$. Then $u$ and $v$ hold that role, and it contains $p$ and $q$. So $u$ reaches $q$ and $v$ reaches $p$, both swaps would be granted, and that contradicts the choice. Therefore different pairs use different roles, and there are at least $k$ of them.
:::

```svg alt="A three by three grid. Rute fixes marks, Iago reads bills, Luan settles bills. For each two of the highlighted pairs, at least one crossed cell says no" legenda="Pick two yellow cells and look at the two corners that complete the rectangle. One of them always says no. A single role could not hold both pairs, so at least three roles are needed."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Three people nobody can merge</text><text x="160" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">fix mark</text><text x="256" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">read bill</text><text x="352" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">settle</text><text x="20" y="101" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rute</text><rect x="116" y="74" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="160" y="100" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">yes</text><rect x="212" y="74" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="256" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="308" y="74" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="352" y="100" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="20" y="149" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Iago</text><rect x="116" y="122" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="160" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="212" y="122" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="256" y="148" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">yes</text><rect x="308" y="122" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="352" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="20" y="197" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Luan</text><rect x="116" y="170" width="88" height="40" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="160" y="196" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><rect x="212" y="170" width="88" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="256" y="196" font-size="15" text-anchor="middle" fill="#34d399">yes</text><rect x="308" y="170" width="88" height="40" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="3"/><text x="352" y="196" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">yes</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">Any two of the yellow pairs</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">have a “no” in a corner.</text></svg>
```

The proof gives you a trick for meetings. When somebody says "two roles will do", look for three people who cannot be merged. Find them, and the argument is over.

Finding the minimum in general is another story. Jaideep Vaidya, Vijayalakshmi Atluri and Qi Guo showed that the problem is NP-complete [@vaidya2007]: nobody knows a method that solves every large case in reasonable time. A year later, Alina Ene and colleagues found the bad and the good news together. Even approximating it is hard in the worst case, and yet the examples that turn up in practice were solved in minutes, with a fast method that used on average 2% more roles than the optimum [@ene2008].

::: limite The smallest is not the best
The program returns `read bill` with `read mark` as a role. It is a coincidence between Iago and Vera, and not a job anybody would recognise. If Iago changes job tomorrow, the role loses its meaning. Role mining finds **candidates**. Those who give a name, and refuse whatever has none, are people who know the work.
:::

## The role as a ceiling: the guarantee that lets Helena sleep
The university chose "a role for the job, an attribute for the reach". Kuhn and colleagues describe the exact form of that: the final permission is the **intersection** between what the role gives and what the rule allows [@kuhn2010, p. 3 of the NIST copy]. The intersection brings a guarantee that fits in three lines.

::: teorema A condition on a role only cuts
If a person's access is $P \cap A$, where $P$ comes from the roles and $A$ from the attribute rule, then, for any value of the attributes, right or wrong, the access stays inside $P$.
:::

::: demonstracao
Every element of $P \cap A$ belongs to $P$, whatever $A$ is. As the attributes enter only through $A$, no value of theirs adds anything to $P$.
:::

```svg alt="Three nested boxes: the registry role outside, same campus inside it, label within reach at the centre" legenda="Read from the outside in. Whoever audits the outer box already knows the most that can happen, even without knowing the attributes of the day."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The role is the ceiling</text><rect x="20" y="44" width="360" height="176" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="36" y="70" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">registry role: read and fix</text><rect x="52" y="86" width="296" height="118" rx="12" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><text x="68" y="112" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">same campus</text><rect x="92" y="128" width="216" height="60" rx="12" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="200" y="154" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">label within reach</text><text x="200" y="175" font-size="15" text-anchor="middle" fill="#e6edf3">what Rute can do now</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Each condition cuts. None adds.</text></svg>
```

Helena can read six roles and sign a strong sentence: "no registry officer deletes marks, even if the record is wrong". What she **cannot** sign is "no registry officer from the South reads marks from the North". That depends on the attribute.

Compare it with the form in which role and attribute enter the same rule side by side, as equals. The guarantee goes, because a rule may grant access with no role. Kuhn, Coyne and Weil put a price on it: with each attribute that enters, administration gets less simple, and it becomes hard to say what a job is exposed to [@kuhn2010, p. 3 of the NIST copy].

## The middle path, in numbers
The same authors do a sum worth repeating. Ten yes-or-no conditions. Four almost never change, such as position and place of work. Six change all the time, such as hour and device. With roles alone, there would be up to $2^{10} = 1{,}024$ roles. With rules alone, up to 1,024 cases to consider. Putting the four still ones into roles and the six moving ones into rules leaves up to $2^4 = 16$ roles and $2^6 = 64$ cases [@kuhn2010, p. 3 of the NIST copy].

Why is the drop so large? Because $2^{4+6} = 2^4 \times 2^6$. Dividing turns a product into a sum: 16 + 64 = 80. It is the same reason why the sum in the short part went from 216 to 21. **The gain does not belong to the attribute. It comes from separating what changes slowly from what changes quickly.**

All three are upper limits. We have already seen that reality tends to sit far from the ceiling. The proportion is what matters.

## When the attribute pays for itself
Go back to the numbers in the case: 18 hours of roles per new campus; or 10 hours to write the rule, once, and 5 hours of labels per campus. The attribute wins at the very first campus, by 15 to 18. Too good. One cost is missing that nobody budgeted: **repairing records**.

```python rodar
def roles_only(campuses):
    return 18 * campuses


def role_and_attribute(campuses, minutes=3, repair=0):
    return 10 + campuses * (100 * minutes / 60 + repair)


for repair in [0, 10, 14]:
    turn = next(
        (n for n in range(1, 201) if role_and_attribute(n, 3, repair) < roles_only(n)), None
    )
    print(
        f"{repair:2} h of repair per campus:", f"pays off from {turn}" if turn else "never pays off"
    )
```

With no repair, it pays off at the first campus. With ten hours of repair per campus, the turning point moves to the fourth. With fourteen, the attribute never catches up with the role, however many campuses there are. Fourteen hours is less than two days of somebody asking "is Rute still in the North?".

The conclusion is not "do not use attributes". It is that an ABAC project has two halves: the rule, which appears in the budget, and the records, which do not. Whoever presents only the first half will hear, a year later, that "the tool did not work".

## Closing when in doubt changes what people write on the label
The new rule shuts a table that has no label. It is the right default, and it has an effect nobody draws: there is now a reason to label **fast**, and not a reason to label **well**.

Put yourself in the place of whoever publishes a summary at five o'clock on a Friday. Mark it "high", and half your colleagues cannot open it, and the phone rings. Mark it "low", and everybody can. Call $c$ the nuisance of marking it right, $q$ the chance that somebody checks, and $F$ the cost of being corrected.

::: teorema When labelling downwards pays
Whoever looks only at their own nuisance marks "low" a table that is "high" whenever $c > qF$.
:::

::: demonstracao
Marking it right costs $c$. Marking it wrong costs $F$ with chance $q$, or $qF$ on average. The person compares the two and chooses the smaller.
:::

With $c$ at two hours of phone calls and $F$ at one hour of awkward conversation, not even checking everything helps: $qF$ never goes above 1. Raising the punishment is the way out that comes to mind first, and it is the worst: people start hiding the summary in a spreadsheet. Work on $c$. A label inherited from the source arrives ready, at no cost. A request for an exception answered within an hour makes "high" hurt less. And checking twenty tables a month, drawn by lot, shows whether the share of "low" has been growing since the rule came in.

It is a toy model. Many people label things right because it is right. It serves to find where you are asking for heroism.

## How many people have the wrong campus right now?
You can estimate it without an audit. If 180 people change campus a year, and the record takes $L$ days to catch up, the average number of people with the wrong field on any given day is $180 \times L / 365$. It is Little's law, the same one as in the queues of [aula:little]: how many arrive a day, times how long each one stays.

```python rodar
people = 900
movers_a_year = 180

cases = [("nobody tells", 180), ("monthly review", 15), ("HR tells that day", 1)]
for name, days in cases:
    wrong = movers_a_year * days / 365
    chance = 1 - (1 - wrong / people) ** 20
    print(f"{name:17} {wrong:5.1f} people with the wrong campus; chance of one in 20: {chance:.0%}")
```

The last column is the one to take to the meeting. Draw twenty people by lot and ask where they work. If the record runs six months late, the chance of finding at least one wrong is 87%. Whoever doubts it can run the test there and then, with the attendance list.

::: experimento The test of twenty people
Choose an attribute that opens a door. Draw twenty people by lot and ask **them** for the right value. Zero mistakes in twenty is still compatible with up to 14% of error, because $0.86^{20} \approx 0.05$. One mistake is already reason to look at the process. Do not use the list to press whoever answered: the mistake belongs to the path between the systems.
:::

Dresdner's system solved this with a load that ran every night from HR to access [@schaad2001, p. 2 of the author's copy]. The delay was one day. Whoever left the company lost everything that same night. The most effective piece of architecture in that system was not the model of roles. It was the **link to whoever knew first**.

# linhas
## Six jobs, and three different owners for each line
Line 2 of the case says that a role joins job, campus and secrecy. What the line does not say is **who writes each piece**. In the Dresdner system, three areas wrote, and none saw the whole [@schaad2001, p. 4 of the author's copy]:

1. **HR** created people, positions and functions, and linked one to the other.
2. **The administration of each application** defined the rights inside it, with two people: one changes, the other confirms.
3. **The access administration** linked role to application. It saw numbers, such as "right 203", and did not know what they meant.

It is a careful design. Giving somebody an improper access would take three areas acting together. And it had a hole that the authors point out plainly: consultants and temporary staff were not in HR, there were hundreds of them, and the access administration itself registered them. For that group, three hands became one [@schaad2001, p. 3 and 4 of the author's copy].

Look for the equivalent in your own house. There is almost always a group that does not take the pretty path: interns, contractors, system accounts, the company you have only recently bought. An access design is as good as **their** path.

## A role card that Helena will sign
Six roles are worth having only if each fits on a card. This is the registry's.

| field | registry |
|---|---|
| why it exists | to record enrolment and correct a mark at the request of whoever gave it |
| can | read and correct marks; read enrolment |
| **cannot, and why** | delete a mark, because a correction has to leave a trace |
| never together with | bursary, because whoever enters a discount does not approve it |
| limited by | campus and secrecy, through rule 1 |
| who decides who joins | the campus coordination |
| who decides what it can do | the office of the Pro-Rector for Teaching |
| people today | 74 |
| last review, and what changed | March; "export full list" was removed |

Two lines are usually missing from the cards that exist. The "cannot" line stops somebody adding the permission next year in the belief that it was forgotten. The "what changed" line shows whether the review thought or stamped. If nothing has changed in three years, distrust the review, and do not take pride in the role.

## The dictionary of attributes, one line per promise
NIST arranges the confidence in an attribute into five concerns: preparation, veracity, security, readiness and management [@nist800205, p. iv and v]. In practice, they fit in a table somebody can keep up to date.

| attribute | comes from | who answers for it | delay accepted | if missing | who is told |
|---|---|---|---|---|---|
| campus where the person works | campus timetable | coordination | 1 day | refuse | the person and the coordination |
| secrecy of the table | publishing form | whoever publishes | at once | refuse | whoever published |
| end of training | course system | HR | 1 day | refuse | the person, 15 days ahead |
| time of the request | server clock | infrastructure | seconds | refuse | on-call engineer |

The "if missing" column looks repetitive, and it matters most. An empty field is a **normal** case, and not a rare one. Jason Crampton, Charles Morisset and Nicola Zannone studied what policy languages do when an attribute does not arrive, and argue that the decision produced does not always match what could happen if the value turned up [@crampton2015]. In other words: if you do not write what to do with the gap, the tool will choose for you, and perhaps not in the way you imagine.

That is what happened in the part of the lesson called "Break it on purpose". "No label" became "no secrecy", and nobody had decided it.

## Who may change who may
Every card has two hidden questions: who puts people into the role, and who changes the role. If it is Davi for everything, thirteen campuses wait for one person. If it is any coordination for everything, within six months there are new roles named after people.

The literature calls this role administration, and there is a public exercise that shows the size of the task. Karthick Jayaraman and colleagues started from the branch in the German case and designed the administration of a fictional bank with 18 branches. There are 33 roles per branch, 594 in all. Each area has five operational roles, and the separation rule says that nobody holds more than three of them [@jayaraman2011, p. 1 to 3]. Writing down who may give which role to whom, without breaking that rule, took pages of conditions. The study is a design, and not a bank that was observed.

For the university, the division that holds up is this. **The campus coordination adds and removes people** in the roles that exist: it knows who has arrived and who has left. **The Pro-Rector who owns the data changes what the role can do**: that office answers for the marks. **Davi does neither**. He keeps the path working and holds the record of who changed what. And nobody gives a role to themselves, not even Davi.

## Role, attribute, relationship or prohibition: four questions in order
Faced with a new request, ask the questions in this order and stop at the first that fits.

1. **Is it a prohibition?** "Whoever enters does not approve." That is neither a role nor an attribute: it is a constraint between roles, and it outranks any permission.
2. **Does it depend on what the person is to this thing?** "The lecturer of the class." A relationship.
3. **Does it change several times a year, or depend on the hour?** An attribute, with a line in the dictionary.
4. **Does it describe a stable job, with a name everybody uses?** A role, with a card.

If nothing fits, it is an exception: it has a name, a reason and an end date. If three equal exceptions turn up, go back to question 1.

## Separating duties inside the model
The "never together with" line has a theory behind it. David Clark and David Wilson wrote, in 1987, that the commercial world protects itself from fraud and error by different means from the military, and that the centre is the integrity of the data, and not its secrecy [@clark1987]. Separating whoever enters from whoever approves comes from that tradition, which is the tradition of accounting.

In RBAC, separation becomes a list of forbidden pairs. It seems little, until you count. Six roles form $6 \times 5 / 2 = 15$ pairs. Two hundred and sixteen roles form $216 \times 215 / 2 = 23{,}220$. Nobody reviews 23 thousand pairs. **It is one of the best reasons to have few roles**, and it almost never appears in the project.

Ninghui Li, Mahesh Tripunitara and Ziad Bizri went to the bottom of the matter. Checking whether a system respects a list of forbidden pairs is quick. Checking whether that list **guarantees** the policy you wanted, such as "nobody completes the task alone", is intractable in the general case [@li2007]. Here is the warning for whoever audits: "no forbidden pairs are active" is a sentence about the list. "Nobody can pay themselves" is a sentence about the world, and needs someone to follow the path of the money.

Then there are holidays. The bank's system allowed up to four roles per person, to cover for illness, and had no sessions: whoever signed in received everything at once [@schaad2001, p. 2 and 3 of the author's copy]. The authors themselves tie this to problems with separation. Cover is the day your design is tested. Write the rule beforehand: whoever covers receives the role **in place of** their own, and not **on top of** it, with a return date.

## The rule, written in a policy language
This is the university's rule in Cedar. It is not executed here: it is for reading.

```cedar
// 1. The role gives the action; attributes limit the reach.
permit (
  principal in Role::"registry",
  action in [Action::"read", Action::"fix"],
  resource
) when {
  resource has secrecy &&
  resource.campus == principal.campus &&
  resource.secrecy <= principal.reach
};

// 2. A prohibition wins, even if another rule permits.
forbid (principal, action == Action::"fix", resource)
when { resource.student == principal };
```

Three details deserve attention. The line `resource has secrecy` asks whether the label **exists** before using it. With no rule that permits, the request is denied. And a `forbid` rule beats any `permit`; so the second serves as a guard rail, as the authors describe it [@cutler2024, p. 5]. It stops a registry officer who is also a student from correcting her own mark.

The same publication takes Helena's question seriously. The rules were made so that they can be translated into logic and checked by a program, which answers, for example, whether a rewrite changed any access [@cutler2024, p. 1 and 3]. The lack of analysis was always the fairest criticism of ABAC. For languages with that property, it is getting smaller.

## Show the difference, and not the rule
Until that reaches your tool, there is a modest resource that works today. For few dimensions, list **every** possible request and compare the old rule with the new one. Kathi Fisler and colleagues called this change-impact analysis, in work from 2005 [@fisler2005]. The program does the paper version.

```python rodar
from itertools import product

role = {"registry": {"read", "fix"}, "visitor": {"read"}}
level = {"low": 0, "medium": 1, "high": 2}
reach = {"registry": 2, "visitor": 0}


def before(job, action, same_campus, secrecy):
    blocked = job == "visitor" and secrecy == "high"
    return action in role[job] and same_campus and not blocked


def after(job, action, same_campus, secrecy):
    return (
        action in role[job] and same_campus and secrecy is not None and level[secrecy] <= reach[job]
    )


actions = ["read", "fix", "delete"]
secrecies = ["low", "medium", "high", None]
cases = list(product(role, actions, [True, False], secrecies))
print(len(cases), "possible requests")
for case in cases:
    b, a = before(*case), after(*case)
    if b != a:
        print("OPENS " if a else "CLOSES", case[0], case[1], "| secrecy:", case[3])
```

Out of 48 requests, four change. Three were the intention: with no label, nobody reads. The other one, a visitor reading **medium** secrecy, nobody asked for. The new rule compared levels and shut a door the old one left open. Perhaps that is right. Perhaps it stops the information desk on Monday. The program does not know. It only makes sure the question is asked beforehand.

Take that list to Helena instead of the rule. She does not need to learn a policy language to say "this line I do not understand".

## Migrating without a big Sunday
1. **Freeze new roles.** From a given date, no role with a campus in its name.
2. **Switch the rule on in warning mode**, beside the roles. It decides, takes notes and does not block.
3. **Read the differences every week**, with whoever works at the desk. Each is a mistake in a label, in a record or in the rule, and each kind has an owner.
4. **Turn over one campus at a time**, starting with one that wants to, and not with the smallest.
5. **Delete the old roles** on a date set on the first day. Without step 5, the university keeps both systems and the work of both.

# quebre
## Two hands in the same role, and a bank more than 230 years old
In February 1995 Barings, a London bank, collapsed because of trades made in a subsidiary in Singapore. The total cost reached 927 million pounds, according to the Australian central bank's summary of the official British report [@rba1995].

The technical cause fits on one line of the role card. The manager of the subsidiary controlled **both sides**: the desk that traded and the back office that recorded. He could trade without authority and then alter the record. The two halves that should have checked each other held the same key.

The rest of the story is what makes it a case of architecture, and not of one culprit.

- **Somebody had seen it.** An internal audit in August 1994 pointed to many of those weaknesses. Its recommendations were not acted on in time, or not at all.
- **Nobody owned the question.** He answered to different managers along different lines. With responsibility divided, each could suppose the other was looking.
- **The good result silenced the doubt.** The profit declared was too high for a low-risk activity, and the leadership did not ask why.

The lesson the report drew is dry: clear segregation of duties is fundamental to any control system [@rba1995]. Ours is a little different. The double role was not born from a mistake in a record. It was born from a small branch, where it was practical for the same person to look after everything. Every organisation has a branch like that. Does yours have a name?

::: limite What we read
The official 1995 report is published as images, and we did not read it. The source here is the summary published that year by the Australian central bank. It does not describe system permissions. The link to the role card is ours.
:::

## When the exception becomes the road
A hospital cannot leave a doctor outside. So many systems have an exception button: she states the reason and goes in. Lillian Røstad and Ole Edsberg studied the logs of a hospital that made heavy use of this. The exceptions were too frequent and too widespread to deserve the name. The log grew so large, with such vague reasons, that auditing it for abuse was not feasible [@rostad2006].

The good part is usually forgotten. The reasons that were **well written** served as a starting point for finding out which access was missing. The exception is free field research.

In Brazil, two studies started from the same tension. At the University of São Paulo, Gustavo Motta proposed roles with contextual authorisation for the patient records of a heart hospital, where about 2,000 people used it day to day [@motta2004]. At the Federal University of Santa Maria, Gerson Soares, looking at the university hospital, argued that access should consider, at the least, the frequent change of shift and of duty [@soares2007, p. 14 and 15]. Both came close to the design in this lesson out of necessity: in a hospital, the role does not change at seven in the evening, and the right does.

## The group nobody can explain any more
Diana Smetters and Nathan Good looked at more than ten years of use of a document system in a research centre. People seldom touched permissions: 95% of objects kept what they inherited from the folder. But when people did touch them, the rules they created were complicated [@smetters2009, p. 1 and 9].

There were empty groups, groups with wrong names inside, and one whose name made sense only to its own members. That has a double consequence. Whoever grants puts the person in the wrong group. Whoever uses it releases the document to people they do not imagine.

Look for three signs in your own system: a role named after a person who has left, a role with "temp" or "new" in its name, and two equal roles under different names. Each one is a decision that has lost its owner.

## The quarrel over the "campus" field
Rute moved from the North to the South in May. In June, the new rule went live at the Coast campus, using the `campus` field from the HR record. In July, she lost access to the marks of the South, where she works, and kept those of the North, which she had left. Davi opened a ticket. Three weeks later, there was a meeting.

```svg alt="The field campus at the top splits into three boxes: payroll, where the job is registered; timetable, where Rute works this week; access, whose marks she handles" legenda="The quarrel between areas started here. Each one was right about its own box, and the rule read the wrong one."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">One field, three meanings</text><rect x="130" y="42" width="140" height="42" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="200.0" y="68.0" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">campus</text><path d="M200 84L69 122" stroke="#6aaeff" stroke-width="2.5"/><rect x="8" y="124" width="122" height="92" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="69" y="150" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">payroll</text><text x="69" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">where the job</text><text x="69" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">is registered</text><path d="M200 84L200 122" stroke="#34d399" stroke-width="2.5"/><rect x="139" y="124" width="122" height="92" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="150" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">timetable</text><text x="200" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">where Rute</text><text x="200" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">works this week</text><path d="M200 84L331 122" stroke="#f472b6" stroke-width="2.5"/><rect x="270" y="124" width="122" height="92" rx="10" fill="#3d2033" stroke="#f472b6" stroke-width="2"/><text x="331" y="150" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">access</text><text x="331" y="176" font-size="15" text-anchor="middle" fill="#e6edf3">whose marks</text><text x="331" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">she handles</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">Same word in three systems.</text></svg>
```

Nivaldo, from HR, arrives with a printed copy of the employment rules. His campus is the one in the contract, and it changes only with an amendment. "I cannot write South if the paper says North. Payroll comes out of that field."

Cleide coordinates the registry in the South and has a queue at the door. "Then your field is wrong, because she is sitting next to me."

Quirino, from the office of the Pro-Rector for Finance, who paid for the tool, wants HR to answer for everything: "it is the official base of people". Amália, from the office of the Pro-Rector for Teaching, wants the decision to be hers, because the marks are hers.

Nobody there is being petty. Nivaldo has heard, in other words, that any delay of his will open a door and that the blame will carry his name. He did not get one extra person for it. Cleide answers for the queue. Quirino has to show that the purchase was useful. The year before, Amália lost the definition of "active student" to Finance, and she remembers it.

Davi had prepared a slide on RBAC and ABAC. He does not open it. He writes a question on the board: **"what is this field about?"**. Within ten minutes, three answers appear: where the contract was signed, where the person is this week, whose marks she handles. It was one word, in three systems. Each area was right about its own box.

From there, there are at least two honest ways out.

**Create a new field, "campus where the person works", kept by the coordination.** Nivaldo breathes, and Cleide starts to answer for something that belonged to others: if she forgets to remove someone, the door stays open. It costs training thirteen coordinations, and one of them will be late.

**Keep the HR field and open an exception for those on loan.** It creates no new work for anybody this week. In a year, the list of people on loan will be longer than the record, and nobody will remember why.

They choose the first, with a request from Cleide that Davi did not expect: that every Monday the system send **her** the list of people in the South, with a button for "no longer here". And a request from Nivaldo: that the document say, in writing, that HR does not answer for this field. Quirino does not like it. His tool had no such record, and the cost comes out of the Teaching budget. Amália agrees to pay, and takes the decision about the marks. Quirino leaves with the task of measuring how many tickets go away.

What does research say about meetings like this? Lujo Bauer and colleagues interviewed thirteen people who managed access in large organisations. Three things came up that the tools ignored: policy is made by **several** people; whoever decides is not whoever carries it out; and the system cannot always do what was decided [@bauer2009]. That is thirteen interviews, and we read only the abstract. The scene above is invented and has all three.

::: exercicio The message to Nivaldo
On the eve of the meeting, Nivaldo writes to Davi: "If you put my field into a security rule, I want that signed by the rector". Write Davi's reply, in up to five sentences. Then say what you did **not** write, and why.
:::
::: solucao
One possible reply: "Nivaldo, you are right to want this in writing. I used your field without asking what it is for, and that was my mistake. I think it is not even the right fact: yours says where the contract is, and the rule needs to know where the person works. Would you help me show that difference tomorrow? If in the end somebody has to answer for a field that opens a door, it will go into the document with the name of the area and the hours of work it costs."

What stayed out: that Rute has been without access for three weeks. It is true, and on the eve it would sound like pressure. It belongs in the meeting, said as a fact.

**Marking, from 0 to 5.** Recognises his risk as real (1). Owns what was Davi's (1). Puts the difference in meaning at the centre, and not the dispute (1). Invites him into a part in the meeting (1). Promises something Davi can deliver (1). Take one point away if the reply cites Quirino's support as an argument: it wins the sentence and loses the person.
:::

**Someone at principal level** hears "who owns the field?" and notices that the question comes too soon. First, the meaning. The owner of an ambiguous word becomes the culprit on duty. **Whoever runs** the university has something more uncomfortable to notice: the tool was bought by one office, the rule was written by an analyst, and the risk fell on people who were in neither conversation. The budget had the licence. It did not have Cleide's hours.

## The director who needs to "see everything"
There is a request that arrives in every rollout, usually by telephone. The new pro-rector wants read access to everything, "to keep an eye on things". Whoever receives it thinks of two answers, and both are bad. Give it, because she is the boss. Or quote the manual.

Look at what she wants. It is almost never to read one student's mark. It is usually to depend on nobody when the rector asks a question. A panel with totals by campus, which she opens on her own at seven in the evening, solves that better than the table. Offer **first what solves it**, and only then state the limit: "marks with names stay with whoever corrects marks. I do not have it myself".

The last sentence matters. A rule that Davi also obeys sounds like a rule. If he has general access "because he administers the system", the conversation ends there. And if she insists after hearing this, the decision has a path that is not the corridor: the office of the Pro-Rector for Teaching decides about marks, in writing, with a deadline. Davi does not need to win. He needs the request to get **the same treatment** it would get if it came from the front desk.

## Whoever creates the role does not pay for the role
If everybody knows that too many roles get in the way, why do they multiply? Because each one, on its own, was a good decision.

Do the sum from the point of view of whoever asks. A new, made-to-measure role solves her problem in one hour. Adapting the role that exists means talking to two other areas, and takes three days. She asks for the new one. The role stays. Every year, Helena spends some ten minutes on it, and a little more when it turns up in an investigation. In ten years, one hour of relief has cost almost two of review, paid by someone else. And a late review is paid for by everyone.

Economists call a cost that falls on whoever did not take part in the choice an externality. The name helps because it points to the repair. Speeches about discipline do not change the sum for whoever asks. These do:

- **a deadline**: a new role is born with an end date, and renewing it takes one sentence;
- **an owner who appears on the list**: the review starts with whoever asked, and not with Helena;
- **a shorter path to the right thing**: if adjusting the existing role takes one day, many people stop asking for another.

Notice that Davi took part in every creation and was never asked about it. His target was to close tickets. Whoever wrote the target made part of the 216 roles.

## The attribute nobody can contest
A role has a quiet moral advantage: the person knows they have it. They can read the list, find it odd, complain. With attributes, they are refused by a field they do not see, kept by an area they do not know, with a value that may have been wrong for two years.

Three measures give the voice back:

- **State the reason for the refusal** and whom to ask for the correction. The solution to the lesson's exercise does that with Rute.
- **Let people see their own attributes.** It is also a cheap way to find mistakes: nobody checks Rute's campus better than Rute.
- **Refuse any attribute that has nothing to do with the work.** Age, neighbourhood, religion, state of health, performance rating. If a field like that enters a rule "because it was available", stop and call the person in charge of data protection. Access is no place to judge anyone. The law is in [aula:lgpd].

## When not to use attributes
**The organisation fits in one room.** Twenty people and four roles. A rule with attributes is one more thing to break.

**The record has no owner, and will not have one.** With nobody to keep the field, a role assigned by hand is wrong less often than an automatic attribute with old data.

**Nobody can answer Helena.** If the tool cannot list what a person can do, solve that before switching the rule on.

**The roles already work.** Seventy roles read in one afternoon are a success. Changing model because the other one is newer spends people's patience on a problem they do not have.

# agora
## Ninety minutes on Monday
1. **Count.** People, roles, and how many roles have fewer than three people. Ten minutes.
2. **Choose the five roles with the most people** and ask two colleagues to say, without looking, what each is for. Where they disagree, start there.
3. **Look for three odd names.** A role named after someone who left, one with "temp", one almost equal to another.
4. **Run the test of twenty people** with a record field that opens a door.
5. **Ask about the group that does not take the pretty path.** Contractors, interns, system accounts.
6. **Write one role card**, only one, with the "cannot, and why" line.
7. **Show the card to whoever audits** and ask: "what would you still need to ask me?".

::: exemplo The message Davi sent afterwards
"I counted: 216 roles, 70 with somebody in them. Out of 20 people drawn by lot, 3 had the wrong campus, none of them through their own fault. I propose three things: six roles with cards, a new field kept by the coordination, and a list every Monday for each campus to check. Cost: 15 hours of mine and half an hour a month from each coordination. What I do not know: whether the Coast campus represents the others. I will say in 30 days."
:::

## Exercises
::: exercicio 1. Role, attribute, relationship or prohibition
Classify each and justify it in one line. (a) A doctor sees the records of the patients she is treating. (b) Whoever registers suppliers does not approve payments. (c) Interns sign in only on working days. (d) The cashier records sales. (e) The author of a report may invite readers.
:::
::: solucao
(a) Relationship: "is treating" links one person to another and changes at every appointment. (b) Prohibition between two roles. (c) Attributes: kind of contract and day. (d) Role: a stable job with a known name. (e) Relationship: authorship. In (a), whoever answered "doctor role" gave the whole hospital access to every record; it is the most expensive mistake on the list.
:::

::: exercicio 2. The ceiling and the real number
A chain has 8 positions, 30 shops and 4 product lines. (a) What is the ceiling of roles? (b) There are 240 combinations with somebody in them. What share of the ceiling is that? (c) With attributes, how many values are there to register? (d) A shop opens. What grows in each design?
:::
::: solucao
(a) $8 \times 30 \times 4 = 960$. (b) $240/960 = 25\%$. (c) $8 + 30 + 4 = 42$. (d) At the ceiling, $8 \times 4 = 32$ roles; in reality, only the ones with people, perhaps 8, if the shop repeats the average of $240/30$. In the attributes, one value. The honest argument in a meeting uses 8, and not 32.
:::

::: exercicio 3. Find the three who cannot be merged
Ana reads and approves orders. Bento reads orders and registers prices. Cida registers prices and issues invoices. Show that two roles are not enough, using the theorem of pairs.
:::
::: solucao
Take the pairs (Ana, approve), (Bento, read) and (Cida, issue). Ana with Bento: Bento does not approve. Ana with Cida: Cida does not approve. Bento with Cida: Cida does not read orders. In each couple there is a denied swap, so at least three roles are needed. And three are enough: {read, approve}, {read, register price}, {register price, issue}. Check that nobody gained anything new.
:::

::: exercicio 4. Prove the limit of the ceiling
The guarantee "access stays inside the role" holds for $P \cap A$. (a) Show with an example that it falls if the attribute can also **choose** the role, as in "whoever is on call receives the on-call role". (b) Which sentence can Helena still sign in that design?
:::
::: solucao
(a) Let Rute hold the registry role. The field "on call" is ticked by mistake, and the rule gives her the on-call role, which deletes records. Now $P$ depends on the attribute, and access has gone beyond {read, correct}. (b) "Anybody's access stays inside the **union** of the roles the rule can give them." It is weaker, and still useful if the list of reachable roles is short and written down. Kuhn and colleagues call this design dynamic roles [@kuhn2010, p. 2 of the NIST copy].
:::

::: exercicio 5. The price of cover
In a team with six jobs, there are four forbidden pairs. During holidays, a person receives a second role, drawn from the other five. (a) What is the chance of landing on a forbidden pair? (b) With eight covers a year, what is the chance that it happens at least once? (c) What changes if the rule is "in place of", and not "on top of"?
:::
::: solucao
(a) Drawing the person and the second role, each of the 15 pairs is equally likely: $4/15 \approx 27\%$. (b) $1 - (11/15)^8 \approx 92\%$. (c) The chance of **holding** both roles at once falls to zero. What remains is the risk that the same person entered something last week and approves it this week. A forbidden pair of roles does not see that; a rule about the **request** ("whoever entered this one does not approve this one") does.
:::

::: exercicio 6. Answer whoever wants to buy
A supplier says: "with our platform, you eliminate roles and the audit becomes automatic". Write four questions, in order of importance, and say which answer would make you walk away.
:::
::: solucao
(1) "Show me, now, the list of everything Rute can do and of everybody who can read this table." If it can only answer one request at a time, walk away: without that, there is no audit. (2) "What happens when an attribute is missing?" If the answer is "it depends", ask to see the setting. (3) "Where do attributes come from, and who repairs them?" If it is "from your HR", ask for the cost of repair in the proposal. (4) "How do I compare the new rule with the old one before switching it on?" The fifth is for you, and not for them: who will read that list?

**Marking, from 0 to 4.** One point for each question about listing access, missing data, the owner of the record, and change. A question about price scores nothing here: it is necessary, and it does not separate a good design from a bad one.
:::

## A qualifying case: two hospitals become one
::: exercicio 7. Who can do what on the morning of the merger?
Hospital Serra and Hospital Porto, both fictional, will run as one in 90 days. The facts:

1. Serra has 1,100 people and 60 roles, with cards. The last review removed 9 permissions.
2. Porto has 700 people and an attribute rule on department, shift and contract. Nobody can list what a person can do; the supplier promises it "in the next version".
3. At Porto, 38% of last month's accesses to patient records used the emergency button. At Serra, 2%.
4. Porto runs the region's emergency department. Serra does planned surgery.
5. Porto's clinical director says that roles "kill people". Serra's head of security says that the 38% are "a disgrace".
6. The unified HR starts in 60 days. Until then, the two records use "department" for different things.
7. There is one architect, you, and two people per hospital, half time.

Write one page for the leadership: what holds on day 1, what will not be unified yet, which number has to be investigated before it becomes an argument, and what you would say, separately, to the clinical director and to the head of security.
:::
::: solucao
**What a good text notices.** The 38% and the 2% cannot be compared. An emergency department sees people who were not booked, and Porto's rule depends on shift and department, which change in the middle of the night. The number may say that the rule is wrong, that the record is late, that the work is emergency work, or that there is abuse. Those are four different repairs, and only the reasons written at the button separate one from another.

**One defensible page.** *Day 1:* each building keeps its own design for its own patients. Whoever works in both receives a small set of common roles, with cards, perhaps five. The emergency button now exists in both, with a short reason and a weekly reading. *What waits:* the single rule, until there is a single definition of "department". Unifying on day 60 over a field with two meanings repeats Rute's story, with ill people in it. *To investigate:* one hundred uses of the button at Porto, drawn by lot, read by one person from the clinic and one from security **together**.

**To the clinical director:** "The button stays. I want it to appear less because the right door opened, and not because somebody became afraid to use it. Could you lend me someone who works nights for two hours?" **To the head of security:** "The 38% worries me too. If I take it to the leadership as a lack of discipline and it turns out to be a late record, we lose the clinic for a year. Read a hundred with me first."

**Another answer that can be defended.** Take Serra's roles to Porto on day 1, with the button open, because they are the only ones that can be audited. It gains readability. It pays with a month of very high exceptions, and it has to tell the leadership so **beforehand**.

**Criteria, from 0 to 10.** Refuses to compare 38% with 2% out of context (2). Proposes reading the reasons, with both areas (2). Keeps patient care out of danger on day 1 (2). Sees the problem of the word "department" (1). Uses the card and the list as a written condition for the supplier (1). Speaks to each person from what they fear losing (1). Says what is not known (1). Choosing a model "because it is the most modern" or "because it is the standard" scores nothing.
:::

## A research project that fits in one term
**Question.** Does showing people their own access attributes reduce the time those attributes stay wrong?

**Method.** In an organisation that agrees, split the units by lot. In half, each person receives a short monthly message: "the system thinks you work at X; is that right?". In the other half, nothing changes. Measure, on a random sample in both, the share of wrong values at the start and after four months.

**Data.** About 40 units, with 25 people drawn in each measurement. The draw is by unit, because people in the same room talk.

**Threats.** The measurement depends on asking, and asking already corrects. Use different people in each round. The message may tire people and stop being read; record who opened it. Agree beforehand that no result will be used to assess people or departments.

# lembrar
## What is firm and what is a bet
**Firm.** At a frozen instant, roles and attributes say the same: there is a short proof. A condition on a role only cuts, never adds: there is a proof. Finding the smallest set of roles is NP-complete [@vaidya2007]. Checking whether a list of forbidden pairs guarantees separation is intractable in general [@li2007].

**Measured, in few places.** The ratio of roles to people runs from 3% to 160% depending on the organisation [@schaad2001; @elliott2015]. The economic gain of RBAC lies more in the review than in the creation of access, in a study commissioned by NIST [@oconnor2010].

**Our own choice.** A role for the job and an attribute for the reach. Good authors defend other orders. The limit of five conditions per rule is also ours.

**How far we read.** Of the 27 works in this lesson, 13 were read only in the abstract, among them the two complexity results and the hospital study. What we say of them does not go beyond what the abstract says.

## Today's quarrel: readable by people or checkable by machine?
For twenty years, the best argument in favour of roles was this: a person can read them. New languages bring another: a **program** can prove properties of the whole rule [@cutler2024]. If that works, the question "who can read this table?" will have an exact answer even with a thousand attributes.

Those are two different kinds of trust. The proof guarantees that the rule does what is written. It does not guarantee that what is written is what the university wanted, or that the `campus` field is right. Helena is still needed. Her work changes: from reading roles to writing, in plain language, the sentences that can never be false. "Nobody corrects their own mark" is an excellent first sentence.

## Open problems
- **How many roles do organisations have, after all?** We know of two published portraits with a measured ratio. A sample of thirty organisations, with the same way of counting, would change the conversation. The difficulty is secrecy: nobody likes to publish this.
- **How to describe the rule nobody wrote.** Zhongyuan Xu and Scott Stoller proposed a method for extracting attribute rules from the access that already exists, and showed that this problem is also hard in the general case [@xu2015, p. 1 and 3]. The tests used small policies written by hand and generated data. What happens with twenty years of real exceptions remains to be seen.
- **With the rule standing still, can you predict where it leads?** A result from 1976 showed that, in a general model in which permissions can create other permissions, no procedure always says whether somebody can come to obtain a right [@harrison1976]. The models used in practice escape this by limiting what can be delegated. In Brazil, Eduardo Ueda attacked a version of the problem for roles, simulating policies with Petri nets [@ueda2012]. How much can be delegated without losing the forecast is still a design choice.
- **What refusal does to the work.** We know how to count improper access. We found almost no measurement of how much legitimate work is left undone because asking for access is tiring.

## What would make this lesson change its advice
A tool that listed, on the spot and in ordinary language, everything a person can do under attribute rules, tested with auditors. Then roles would lose their greatest advantage. Or a study of many organisations showing that many small roles go wrong **less** than few roles with a rule. Elliott and Knight bet on something close to that, with one university as proof.

## To take away
- A role keeps a **decision**. An attribute reuses a **fact**. Ask who holds each one up.
- Separate what changes slowly from what changes quickly. That is where the saving comes from.
- The greatest gain of a role is being read. A role nobody reads has already lost its point.
- Before the owner of the field, agree the **meaning** of the field.
- With no label, nobody goes in. With a refusal, somebody explains.
