# ideia
## Access is a sum, and almost every surprise comes from one term
The first pass brought together four paths to a sale. The documentation sorts the paths into four types of **grant**: explicit, by group membership, inherited and implicit [@sfpordentro, p. 3 and 4]. Write that as a sum, and the lesson's rules become consequences.

::: definicao Effective access
For a record $r$ and a person $p$, let $M(p, r)$ be the set of reasons that open $r$ to $p$. The person reads field $c$ of $r$ when three things hold together: they can read the object; $M(p, r)$ is not empty; they can read field $c$.
:::

Within the record, the word is **or**: one reason will do. Between the layers, the word is **and**: all three have to open. Almost every access mistake swaps one for the other. "I shared it and she can't see it" forgot the *and*. "I removed the share and she still sees it" forgot the *or*.

The fourth type is the one that shows up least in reviews. Whoever can see an opportunity can see the account it belongs to, and whoever has access to the account can have access to its opportunities, cases and contacts [@sfpordentro, p. 4]. Nobody configured that: it comes built in. At the publisher, opening a sale to a colleague also opens the school's record.

## What decides the start
Before any share there is the **organisation-wide default**, which says what everyone can do by being a user. Shares only matter when that default is private or read only. With read and write for everyone, the platform does not even keep the object's sharing table [@sfpordentro, p. 3 and 4]. A review that reads the sharing table of an open object finds zero rows and may conclude the opposite of the truth.

Notice the asymmetry. The default is chosen per **object**, for everyone. The exception is created per person. That is why you start closed: opening later means adding a term; closing later means finding them all.

## Neighbours that look the same
| Question | Where the answer lives |
|---|---|
| Who are you? | authentication; not in this lesson |
| What can your job do? | roles and attributes, in [aula:rbac] |
| What do you need, and how do you prove it? | [aula:menorpriv], with the review that approves everything and the safe cut |
| Who sees **this record**, and why? | this lesson |
| Who **saw** this record? | an access log, which is other data |
| Does one company see another? | separation between tenants, in [aula:sforg] |

The word **role** misleads here. In much of the literature, a role is a set of permissions. In Salesforce, the role is a position in a tree, and it serves to decide records. Object and field permissions come from profiles and permission sets. Someone who arrives from another product and looks for "the role that gives access to the margin" will not find it.

# imagine
## What the museum teaches, and what it hides
Room, drawer and strip get the three-layer sum right. They hide four things.

- **The drawer may have several keys.** Taking one back does not close the drawer. In the museum you would count the copies. Here they have different shapes: a group, a manager, a rule, a shared school.
- **The key changes hands when the letter does.** If the letter passes to another researcher, keys lent by the previous one stop working. That happens without anyone asking, and you are about to predict the effect.
- **The strip covers the line, and not what can be worked out.** An address blacked out, with the district and the neighbour's name on show, is not hidden.
- **Whoever looks after the keys has keys too.** No visitor asks about those. That is the scene in the practical part.

# preveja
## "Changing the owner changes one line"
Sale S1 is Rita's, in the South team. She shared it with Igor by hand. A rule opens the South team's sales to Marketing. Rita goes on holiday, and the sale passes to Eva, in the North team. One person swapped for another. Predict how many people lose S1.

```sql rodar
CREATE TABLE role_of (person VARCHAR, role VARCHAR);
INSERT INTO role_of VALUES ('Rita', 'South'), ('Eva', 'North'),
  ('Carla', 'South lead'), ('Dora', 'Director');
CREATE TABLE above (lead VARCHAR, below VARCHAR);
INSERT INTO above VALUES ('South lead', 'South'),
  ('Director', 'South'), ('Director', 'North'),
  ('Director', 'South lead');
CREATE TABLE rule (owner_role VARCHAR, opens_to VARCHAR);
INSERT INTO rule VALUES ('South', 'Marketing');
CREATE TABLE manual (sale VARCHAR, owner VARCHAR,
  person VARCHAR);
INSERT INTO manual VALUES ('S1', 'Rita', 'Igor');

WITH scene(moment, owner) AS (
  VALUES ('1 before', 'Rita'), ('2 after', 'Eva')
), who AS (
  SELECT moment, owner AS name, 'owner' AS reason FROM scene
  UNION ALL
  SELECT moment, c.person, 'hierarchy' FROM scene
  JOIN role_of AS p ON p.person = owner
  JOIN above AS a ON a.below = p.role
  JOIN role_of AS c ON c.role = a.lead
  UNION ALL
  SELECT moment, r.opens_to, 'rule' FROM scene
  JOIN role_of AS p ON p.person = owner
  JOIN rule AS r ON r.owner_role = p.role
  UNION ALL
  SELECT moment, m.person, 'manual' FROM scene
  JOIN manual AS m ON m.owner = scene.owner
)
SELECT moment, string_agg(name || ' (' || reason || ')', ', '
         ORDER BY name) AS who_sees
FROM who GROUP BY moment ORDER BY moment;
```

There were five accesses and two are left, and only one of them is the same. Rita lost it because she stopped being the owner. Carla, because she leads the South. Marketing, because the rule speaks of sales **from the South**. Igor, because a manual share disappears when the owner changes. The guide tells a case like this one, with other names, and marks every field that an apparently small swap affects [@sfpordentro, p. 13].

The consequence is about people. A change of portfolios on Monday produces, on Tuesday, calls from people who "lost access for no reason". The reason exists and nobody told them. Before a mass change, run the before and the after, as here, and send the list to those who will lose.

## "Whoever has the higher post sees more"
They see what is **below** them in the role tree, and that is not the same as having a high post. Jonathan Moffett and Emil Lupu dealt with this risk in 1999: decisions made from a position in a hierarchy can conflict with the organisation's own control principles. The abstract concludes that the hierarchy is less useful for deciding access and more for **limiting the changes** that are allowed [@moffett1999].

An example from this lesson: the sales director has no need to see the legal team's opinion about her own team. If the opinion sits in a record whose owner is below her, she sees it. For objects created by the company, inheritance through the hierarchy can be switched off [@sfapex, p. 227]. Somebody has to remember to ask.

## "The field is hidden, so the margin is secret"
The `margin` field is closed to Rita. Her commission is open, because it is her pay: 5% of what is left over from each sale.

```sql rodar
CREATE TABLE sale (id VARCHAR, amount INTEGER,
  margin INTEGER, commission DECIMAL(10, 2));
INSERT INTO sale VALUES
  ('S1', 20000, 12, 120.00), ('S2', 8000, 30, 120.00);

SELECT id, amount, commission,
       round(100 * commission / (0.05 * amount)) AS worked_out_margin
FROM sale ORDER BY id;
```

One division gives the margin back. Nothing was got round, and no log will flag it: Rita read two fields that are hers. The field permission protects a **column name**. A business secret is a piece of information, and it escapes through sums, formulas, filters and reports. When you close a field, ask which other fields it can be worked out from, and by whom. Here the honest conversation may be a different one: if the commission depends on the margin, the seller has a right to check the sum.

# rodar
## Removing an access means cutting every path
The list of reasons from the first pass looks like a reporting detail. It is what makes repair possible.

::: teorema One reason is enough to see, and only cutting them all prevents it
Suppose $p$ can read the object. If $M(p, r)$ holds the reasons $m_1, \dots, m_k$, then removing a subset $S$ of reasons takes away $p$'s access to $r$ if, and only if, $S$ contains every $m_i$.
:::

::: demonstracao
After the removal, $M(p, r) \setminus S$ remains. By the definition, $p$ sees $r$ when that set is not empty. It is empty exactly when every $m_i$ is in $S$.
:::

The proof takes one line, and practice gets it wrong every day, because whoever removes looks at a single path. The program shows three people after somebody takes "view all" away from the whole publisher.

```python rodar
paths = [
    ("Nara", "S2", "view all"),
    ("Nara", "S2", "Month end group"),
    ("Rita", "S2", "Shared schools rule"),
    ("Igor", "S1", "manual"),
    ("Dora", "S2", "hierarchy"),
    ("Dora", "S2", "view all"),
]


def sees(person, sale, cut):
    return [m for p, v, m in paths if (p, v) == (person, sale) and m not in cut]


for person in ("Nara", "Rita", "Dora"):
    left = sees(person, "S2", {"view all"})
    print(f"{person}: without view all, still sees by", left)

print("For Nara to lose S2, cut:", sees("Nara", "S2", set()))
```

Nara still sees S2, through a group created for the month end. So does Dora, through the hierarchy, and she **should** go on seeing it. The same cut was useless in one case and right in the other. Only the reason tells the two apart.

```svg alt="Nara and Dora each reach S2 by two paths. The view all path is cut for both; the month group remains for Nara and the hierarchy for Dora" legenda="The X marks what was removed. The yellow path is a leftover to cut; the green one is an access that should stay. The cut was the same, and the next step is different."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="62" width="74" height="44" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="47" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Nara</text><rect x="316" y="62" width="74" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">S2</text><rect x="130" y="40" width="140" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="65" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="400">view all</text><path d="M86 76L128 60M272 60L314 76" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M296 56l14 24M310 56l-14 24" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round"/><rect x="130" y="92" width="140" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="117" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">month group</text><path d="M86 94L128 110" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M128 110L121.1 102.7L118.0 110.9z" fill="#facc15"/><path d="M272 110L314 94" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M314 94L304.0 93.1L307.1 101.3z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M86 94L128 110H272L314 94"/></circle><rect x="10" y="192" width="74" height="44" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="47" y="219" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Dora</text><rect x="316" y="192" width="74" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="219" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">S2</text><rect x="130" y="170" width="140" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="195" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="400">view all</text><path d="M86 206L128 190M272 190L314 206" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M296 186l14 24M310 186l-14 24" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round"/><rect x="130" y="222" width="140" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="247" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">hierarchy</text><path d="M86 224L128 240" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M128 240L121.1 232.7L118.0 240.9z" fill="#34d399"/><path d="M272 240L314 224" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M314 224L304.0 223.1L307.1 231.3z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M86 224L128 240H272L314 224"/></circle><text x="200" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">one path cut, another remains</text><text x="200" y="152" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Nara: should no longer see it</text><text x="200" y="284" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Dora: should go on seeing it</text></svg>
```

Keeping the reason also solves a problem that the American standard for roles had. Ninghui Li, Ji-Won Byun and Elisa Bertino showed a case. A project manager inherits the tester's role, by a permanent decision. For a launch, somebody creates a temporary link between development and testing. When the temporary one is deleted by the standard's own operation, the permanent one **disappears with it**, because the model stores only the resulting relation, and not where each part came from [@li2007, p. 9]. Salesforce records the reason on each sharing row, in the `rowCause` field [@sfapex, p. 228 and 229]. If you build your own access control, copy that idea before any other.

## One row per person or one row per group
The platform does not redo the whole sum for each screen. It calculates when the **configuration** changes, and stores the result [@sfpordentro, p. 3]. What it stores decides how much it costs to change.

Imagine that each record has an owner, with $h$ people above her in the hierarchy. Storing one row for each person who sees gives $n(1 + h)$ rows for $n$ records. The alternative: each record points to the owner's **group**, and another table says who belongs to each group. That is $n$ rows plus the memberships. The program compares the two with 7,000 people and five levels above each of them.

```python rodar
def rows(records, people, above):
    per_person = records * (1 + above)
    per_group = records + people * (1 + above)
    return per_person, per_group


print("   records      row per person     row per group")
for records in (100_000, 1_000_000, 10_000_000):
    a, b = rows(records, 7_000, 5)
    print(f"{records:10,} {a:17,} {b:17,}")

portfolio, above = 2_000, 5
print("moving one person to another team:")
print("  row per person:", portfolio * above * 2)
print("  row per group: ", (1 + above) * 2)
```

With 10 million records, it is 60 million rows against 10 million. The bigger difference is in the last sum. Moving one person with 2,000 records to another team touches 20,000 rows in the first design and 12 in the second. That is why the guide describes separate tables for shares and for groups, and recommends sharing with groups and not with people [@sfpordentro, p. 4 to 6]. The lesson's model is simpler than the real one: portal roles and shares on child records can force rows to be rewritten all the same [@sfpordentro, p. 15 to 17].

```svg alt="On the left, three sales linked directly to four people by 12 lines. On the right, the three sales link to one group, and the group to four people, with seven lines" legenda="Each line is a stored row. Replace one person and count what changes: three lines on the left, one on the right."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="98" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">row per person</text><text x="302" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">row per group</text><path d="M200 12V236" stroke="#475569" stroke-width="1.5"/><rect x="10" y="48" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="71" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><rect x="210" y="48" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="71" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><path d="M73 66L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 66L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 66L302 128" stroke="#34d399" stroke-width="2.5"/><rect x="10" y="110" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><rect x="210" y="110" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><path d="M73 128L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 128L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 128L302 128" stroke="#34d399" stroke-width="2.5"/><rect x="10" y="172" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="41" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><rect x="210" y="172" width="62" height="36" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="241" y="195" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">sale</text><path d="M73 190L150 62" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 104" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 146" stroke="#fb8b8b" stroke-width="1.8"/><path d="M73 190L150 188" stroke="#fb8b8b" stroke-width="1.8"/><path d="M273 190L302 128" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="62" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="62" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 62" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="104" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="104" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 104" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="146" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="146" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 146" stroke="#34d399" stroke-width="2.5"/><circle cx="162" cy="188" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><circle cx="376" cy="188" r="12" fill="#322a46" stroke="#c084fc" stroke-width="2"/><path d="M338 128L363 188" stroke="#34d399" stroke-width="2.5"/><circle cx="320" cy="128" r="19" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="320" y="133" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">G</text><text x="98" y="262" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">12 rows</text><text x="302" y="262" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3 + 4 = 7 rows</text></svg>
```

::: limite Two official texts, two sentences that seem to clash
The document on records says that inheritance is stored in group tables, calculated **in advance** [@sfpordentro, p. 4]. The Apex guide says that access through the hierarchy is not kept in the sharing rows and is derived **at run time** [@sfapex, p. 227]. This lesson's reading is that both describe the same design from different sides: group membership is prepared beforehand, and the join between share and group happens in the query. What matters for your audit does not change: the sharing table, on its own, does not show the managers.
:::

# linhas
## Line 4: the hierarchy is a choice, and it has an age
The join on line 4 uses a ready-made table, with Dora above Rita. Somebody built the tree one day, for that day's company. Two questions age well: which role exists because of a person who has already left? Which role was placed high up to settle a request, and not because it runs that team?

Moving a person to another branch is not a data edit. The guide lists what happens when a seller changes team: groups rebuilt, shares on child records adjusted, rules that cite the old role or the new one recalculated [@sfpordentro, p. 15 to 17]. In large organisations, this takes time. Schedule the change for a quiet hour and tell the people who depend on it.

## Line 6: rule, by hand and by program
| Share | Who creates it | Does it disappear when the owner changes? |
|---|---|---|
| by rule | administration | it is recalculated: it goes if the new owner is not in the rule's group |
| by hand | the owner, whoever is above her, or whoever can modify everything | yes |
| by program | code, with a reason of its own | no |

Sources: [@sfapex, p. 227 and 228; @sfpordentro, p. 13]. The third row explains a common find: an access that survives every change of team. A program created it years ago, and the reason has the name somebody chose. Look for the reasons that nobody recognises.

The second column answers another question, a more uncomfortable one: who **may come to see**?

## Who sees today, and who could see tomorrow
An audit takes a photograph. But Rita can share S1 right now, without asking. Michael Harrison, Walter Ruzzo and Jeffrey Ullman gave this doubt a form in 1976, under the name of the **safety** of the protection system: in a given situation, can a person come to acquire a certain right? The article's abstract holds both halves of the result. In restricted cases, an algorithm exists. In general, under surprisingly weak assumptions, it does not [@hru1976].

The publisher is a small, restricted case, and you can answer it in your head.

::: exemplo Who could see S1 without administration doing anything
A manual share can be made by the owner and by whoever is above her. The target can be any user. But seeing also requires reading the object. So the set of people who *could* see is the set who read sales: Rita, Eva, Carla, Dora and Nara. Igor stays out until somebody lets him read the object, and only administration does that.
:::

A useful division of labour comes out of this. The **object** permission is the wall that people cannot move by themselves. The **record** share is the gate they open in daily work. If a piece of data must not leak even by a well-meant mistake, it should not depend on shares alone: it needs an object of its own, readable by few people.

## Line 8: the permission that switches the sum off
Whoever has **view all** on an object reaches every record in it, without looking at shares [@sfpordentro, p. 2]. In the formula, it is a reason that holds for every $r$. And some systems **require** it. To receive change events for an object, the user who subscribes to the channel has to see every record of that object [@sfcdcguia, p. 69]. The integration in [aula:sfcdc] is, by definition, a total reader. No review of shares reaches it. What you can close are the fields and the destination.

## Line 12: the code, and the layer it forgets
Up to version 66.0 of the API, an Apex class ran by default in system mode, which ignores object and field permissions. From 67.0 on, the default is user mode [@sfapex, p. 222]. Also from 67.0, a class with no sharing declaration now runs with sharing [@sfapex, p. 92].

The detail lies in *compiled at which version*. A ten-year-old organisation has classes of many versions side by side, and each follows its own rule. Updating a class's version changes who sees what, without changing one line of code. The guide recommends declaring the mode in writing [@sfapex, p. 91]. Make it an item in code review, with a test that runs **as** a person without access.

# quebre
## The rule that takes away, and why it does not rescue the design
Everything we have seen so far adds. There is one part that subtracts: the **restriction rule**. It filters what the person has already reached by default, rule or share [@sfrestricao, p. 2 and 3].

```python rodar
RECORDS = {"C1": "South", "C2": "South", "C3": "North"}


def sees(shares, restriction, view_all=False):
    if view_all:
        return sorted(RECORDS)
    return sorted(r for r in shares if restriction is None or RECORDS[r] == restriction)


print("no restriction:     ", sees({"C1", "C3"}, None))
print("restricted to South:", sees({"C1", "C3"}, "South"))
print("one more share:     ", sees({"C1", "C2", "C3"}, "South"))
print("with view all too:  ", sees({"C1", "C3"}, "South", True))
```

The third line shows that the adding goes on inside: a new share only appears if it passes the filter. The fourth shows the limit. Whoever has view all ignores the restriction [@sfrestricao, p. 10].

Before you design with it, read what the guide for version 68.0, Winter '27, says in smaller letters:

- it exists for objects created by the company, contracts, quotes, tasks, events and a few others [@sfrestricao, p. 2]. **Opportunity is not on the list**. The publisher could not solve its sales case this way, unless the sales live in an object of their own;
- there are up to two active rules per object in Enterprise edition and up to five in Unlimited [@sfrestricao, p. 10];
- only one should apply to each person. If two apply, only one is observed, and the platform does not warn you about the conflict [@sfrestricao, p. 3];
- it does not apply to code in system mode [@sfrestricao, p. 10];
- and the official query that answers "can this person access this record?", `UserRecordAccess`, does **not** take restrictions into account [@sfrestricao, p. 10].

The last point breaks the audit from the other side. With shares, looking at a single table showed too little access. With restrictions, the tool made to answer may show too much. The sum you can trust is the one you test: sign in as the person, in a test environment, and open the record.

## The old access on a new document
The order of changes matters as well. The Google team that described Zanzibar, the authorisation system used by many of the company's products, calls the error that comes from ignoring that order the **new enemy**. Alice removes Bob from a folder and asks Charlie to put new documents there. If the check uses an old list, Bob sees what was created **after** he left [@pang2019, p. 35].

At the publisher, the same design appears with no machine fault at all. On Monday, administration takes Igor out of the group. The recalculation is in the queue. On Monday afternoon, Rita records a school's new terms. If the recalculation has not finished, Igor may see what was written when he had already left. In the documentation we read, we found no guaranteed time for the recalculation. The remedy fits in one sentence of the leavers' checklist: **confirm that the access has closed before writing what the person must not see**.

## Haste opens doors that nobody comes back to close
A 2017 study of how administrators resolve "access denied" cases found insecure configuration in 38.1% of the solutions, as cited by a later paper [@shen2023, p. 1]. That paper, from 2023, went further: it gave 20 people five real cases to resolve. Without help, 44% of the fixes were insecure. With a tool that shows the possible ways out and what each one opens, 2% [@shen2023, p. 1].

These are servers and files, not CRM, and the tool is the authors' own. The reason they give holds for any system: whoever was shut out **complains**. Whoever received too much access does not [@shen2023, p. 1]. The signal that reaches support is always the one from the closed door. That is how Nara got "view all" in March.

::: debate One role for everything, or the relationship of each record?
One tradition organises access by roles: fewer things to manage, a review that can be done. In hospitals, it runs into the particular case. A 2004 thesis from the University of São Paulo proposed deciding with the role **and** the context of the moment, to know whether the person has the right and the need to open that patient record. The abstract reports routine use at InCor, a São Paulo heart hospital, by about 2,000 users [@motta2004]. Zanzibar chose the other extreme: store relationships between people, groups and objects, and calculate from them [@pang2019, p. 34]. Salesforce mixes: roles in a tree, relationships per record, attributes in the rules. The mixture gives strength and demands explanation. If nobody on the team can say in one sentence why Rita sees S2, the model has gone too far, whatever the tradition.
:::

# agora
## The list on which your name comes first
You are Bento. You and a colleague administer Salesforce at Página Viva. Tomorrow at 9 am Dora, who directs sales, receives the first monthly review. She asked for "the list of who sees too much". The query returned this:

| Who | What they have | Since | Who asked | Until when |
|---|---|---|---|---|
| Bento | view and modify everything, on all objects | installation | Bento | |
| Dora | view all, on sales and author contracts | two years ago | Dora | |
| Nara | view all, on sales | March | Dora | |

It is 11 pm. The list has 11 more rows, all of people who will not be in the room. You know three things that the table does not say.

Dora already sees every sale through the hierarchy. Her "view all" only makes a difference on the author contracts, which hold the advances paid to each writer. She asked for it after a difficult phone call, "so as not to depend on anyone".

Nara uses hers once a month. Without it, the month end goes from two hours to two days, until somebody builds the right report. That is 16 hours of **your** work.

And you were never asked about the first row. Administering takes a lot of access, everybody knows that. You can remove the row with a filter, "exclude administrators", and nobody will find it strange.

**Decide before you read on.** Does the list go with three rows, with two or with one? Write the sentence that would open the meeting.

### What is at stake for each person
**Nara** has the least power in the room and the use that is simplest to defend. If only her row falls, the review will have taught that control is for people who cannot complain.

**Dora** signed the contract that promises schools that only those who serve them see the terms. She also feels that losing the access means losing standing. Nobody in the room will say so, which is why somebody should think of it beforehand.

**Lia**, from legal, will answer to the first school that asks. For her, a list without the administrators is worse than none, because it looks complete.

**You** are afraid of the next question: "if even Bento doesn't need it, why don't we take his?". And of the consequence: every task of yours getting slower.

### What Bento did
He sent the whole list at 11.40 pm, with his own name at the top and one sentence: *"The first row is me. I have a proposal for it, and I would like to start there."*

In the meeting, he proposed two accounts for whoever administers. The everyday one reads only what the work asks for. The other, with everything, is used for tasks with a date and a reason, and **Lia**, who is not on his team, reads its usage log once a month. Cost: some ten minutes a day for him and half an hour a month for her.

Dora was silent and then asked: "And if an author rings me, angry, at eight in the evening?" The answer was not "raise a ticket". It was an emergency access to the contracts: she switches it on herself, it lasts four hours, and Lia receives a notice. Dora counted on her fingers. She had needed it three times in two years. She accepted, and asked for the notice to say "consulted by the director", and not "alert".

Nara's stayed for another **two months**, with a date in the table, because the new report does not exist. Bento did not like proposing the exception. Pretending that the 16 hours had already been done would have been worse.

### Who paid, and the other answer
Bento works more slowly. Dora lost the key that made her feel she depended on nobody. Nara gained time and lost the chance to answer on the spot a question that nobody foresaw. For two months the schools have one access more than the contract allows, and Lia wrote that in a risk register, with the name of the person who accepted it: Dora.

There was a second defensible answer: cut all three that morning. It meets the contract at once. The month end runs late, and the team learns to ask for "view all" in secret, from somebody else, at the next emergency. If a school had already complained, it would be the right one, and the late month end would be the price of keeping the promise.

The weak answer is the filter. A list without Bento is wrong even if he is the most honest person at the publisher. What is being protected is **trust in the list**.

### What research helps you see
A Canadian team interviewed 12 security professionals about access review. One of them said that managers are sent enormous, cryptic reports, and that they guess, or answer that the person needs it all [@jaferian2014, p. 303]. Dora is not negligent for asking for a short list. It is Bento who has to translate: "view all on contracts" becomes "opens each author's advance".

In the same study, 340 people used three screens to review access. The one that showed the context, with current and past jobs and who approved, was faster in five of seven tasks. **Accuracy** improved in one task and got worse in another [@jaferian2014, p. 301]. The participants were recruited on the internet and played the part of managers. A good screen speeds things up. It does not guarantee the right decision.

Lujo Bauer and colleagues listened to 13 people who look after access in five organisations and found a separation that the scene repeats: those who **decide** the policy are seldom those who **carry it out** [@bauer2009, p. 1]. The study did not include for-profit companies [@bauer2009, p. 3]. Dora's discomfort has a literature of its own: Graham Brown, Thomas Lawrence and Sandra Robinson describe how people treat spaces, roles and relationships at work as **territory**, and how that affects conflict and commitment [@brown2005]. We read the abstract. Applying the idea to a system permission is this lesson's reading.

**One step up.** A director looking at the scene from outside would notice the order of the requests. The publisher's first exception was Dora's own, two years ago, with no end date. After it, any "no" from Bento would sound like discourtesy, and in March he did not even try. Nobody in management ordered the control to be relaxed. They showed how it is done. The cheapest lever a director has here is not a new policy: it is putting a date on her own access, in front of the others, at the first meeting.

::: exercicio The 11.40 pm sentence
Write the message that goes with the list, in up to six sentences, to Dora, Nara and Lia. Two of them are on the list, and the third answers for it to the schools.
:::

::: solucao
*Here is the complete list, with 14 rows. The first is me, and I have a proposal for it. Dora, yours is here too: you already see every sale through your post, so what is under discussion is the author contracts. Nara, your access has a clear use; what is missing is a report, and the delay on it is mine. Nobody did anything wrong: an end date was missing, and I never asked for one. Tomorrow I need three decisions, one per row, and I will bring the cost of each.*

One point per item, up to five: the list is said to be complete and includes the writer; each person knows before the meeting what will be discussed about them; the text separates **having** access from having done something wrong; the author takes responsibility for his part; it ends by asking for decisions, and not for opinions. Lose two points for warning Dora in private and letting Nara find out in the room.
:::

## Exercises
::: exercicio 1. Which layer?
Name the layer and the repair: (a) Igor received the share and cannot find the sale in the search; (b) Eva opens the sale and does not see the margin; (c) Rita sees the record of a school that was never shared with her; (d) after a change of teams, Marketing lost 300 sales.
:::

::: solucao
(a) Object: he cannot read sales. Before you grant it, ask whether a trainee should read sales. (b) Field, and it may be right. (c) Record, by implicit access: she sees a sale to that school [@sfpordentro, p. 4]. There is nothing to repair, unless the school's record holds something that the sale does not justify; in that case, move the data out of the record. (d) Record, by rule: the rule speaks of the owner's group. Decide whether the rule should cite the new group or whether Marketing should no longer see them.
:::

::: exercicio 2. The smallest cut
A person sees a record through: group G1, group G2 and the hierarchy. G1 gives access to 4,000 records and is used by 30 people; G2 gives access to 10 and is used by her. She has changed jobs and should no longer see that record. What do you do, and in what order?
:::

::: solucao
By the theorem, all three paths have to fall. Take the **person** out of G1 and G2, and not the records out of the groups, so as not to affect the other 29. The hierarchy falls when her role changes. Start with the role, which reflects the change of job and may already undo some rules. Then the groups. Last, check by signing in as her: a fourth path, one that the list did not bring, only shows up that way.
:::

::: exercicio 3. Prove that adding never closes
Show that, without restriction rules, adding a share, a rule or a permission set never takes away anyone's access to a record. Say where the proof fails when there is a restriction and when the change is a new owner.
:::

::: solucao
Adding a reason replaces $M(p, r)$ with $M(p, r) \cup \{m\}$, which contains the earlier one; if it was not empty, it still is not. A permission set only adds object and field reads. The three conditions in the definition, once true, stay true. With a restriction, the record condition becomes "some reason **and** the filter accepts", and creating the rule can make false what was true. Changing the owner is not adding: it removes reasons and puts others in. The consequence for work: changes that only add can go live without fear of stopping anyone; the others call for a before and after. The question "did it open too much?" still applies to all of them.
:::

::: exercicio 4. The test that raises the alarm
Write three automatic tests for Página Viva that fail when somebody opens too much access, and say what each one does not see.
:::

::: solucao
(1) As Igor, query sales: expect zero. It does not see what he reaches through somebody else's report. (2) As Rita, read the margin field: expect a refusal or an absence. It does not see the margin worked out from the commission. (3) Count who has "view all" and compare with a short list of names with dates: expect no difference. It does not see code in system mode. Tests of **refusal** have to be written on purpose, because no user complains when the door is open.
:::

::: exercicio 5. What the reorganisation costs
The publisher is going to merge South and North. There are 40 sellers with 500 sales each. In the design with one row per person, with three managers above, how many inheritance rows are rebuilt? And in the design by group?
:::

::: solucao
Per person: $40 \times 500 \times 3 = 60{,}000$ rows deleted and as many created, 120,000. By group: each seller leaves $1 + 3$ memberships and enters as many, $40 \times 4 \times 2 = 320$. The sum leaves out the rules that cite the old roles, which are recalculated, and the shares on child records. It serves to compare designs, and not to predict hours.
:::

## Qualifying question
::: exercicio 6. Two rival shops in the same CRM
A fictional seed distributor serves co-operatives that compete with one another. Each consultant looks after about 20. Management wants the consultants to **learn from one another** and proposes open reading of all technical visits. The contract with two of the largest co-operatives forbids rivals from knowing their planting plan. The consultants cover for one another's holidays. The text of the visit is free, and sometimes holds the name and phone number of farm workers. Administration is one person, part time.

Recommend an access model on one page. Say what gets worse.
:::

::: solucao
Two ways out are defensible.

**Private by default, with learning by another route.** Private visits, a rule per region, holiday cover through a group with a date. The exchange of experience goes to a separate object, "field lesson", written with no co-operative and no person in it. What gets worse: somebody has to write twice, and that tends to die without time set aside for it.

**Open, with the planting plan in an object of its own.** Visits stay open; what the contract protects comes out of the text and goes to an object that only the consultant and her manager read. What gets worse: the free text can still carry the secret, and nobody reviews thousands of visits.

Marking, from 0 to 10. **Two** for noticing that free text gets past any field permission. **Two** for handling holidays with an end date. **Two** for separating the goal, learning, from the means, opening everything. **One** for fitting one part-time person. **One** for the workers' phone numbers: purpose and lawful basis are a conversation with whoever looks after data protection, and [aula:lgpd] prepares you for it. **One** for saying how to test. **One** for saying what gets worse without disguise. Lose two for proposing a restriction rule without checking that the object accepts it.
:::

## A research project that fits in one term
**Question.** Does including the reviewer on the list change what managers decide about the other rows?

**Method.** Build a fictional review with 20 accesses, four of them improper. Assign 80 volunteer managers at random to two groups. One receives the list in which the first row belongs to whoever sent it, with a proposed cut. The other receives the same list without that row. Register the analysis plan beforehand.

**Measure.** How many of the four improper accesses are removed, how many legitimate ones fall with them, and the time.

**Threats.** Deciding in an exercise costs nothing, and in a company it costs a conversation. Volunteers may be interested in the subject. The effect may come from having one more row: a third group, with any other row at the top, separates the two explanations.

# lembrar
## What is firm and what carries a date
| Statement | What supports it |
|---|---|
| removing access means cutting every reason | proof, from the definition |
| adding shares never closes | proof, without restriction rules |
| storing by group makes a change of team cheaper | a sum in a simple model; the guide describes the same design |
| changing the owner deletes manual shares | Winter '27 documentation |
| 67.0 changes Apex's default | documentation for version 68.0 |
| 44% and 2% of insecure fixes | an experiment with 20 people, on servers, by the makers of the tool |
| managers tend to certify without understanding | interviews; they illustrate, and do not measure |

How far we read: of the 14 works in this lesson, five were read only as abstracts. They are the 1976 one on protection, the 1999 one on hierarchies, the 2005 one on territory, the 2011 one on wrongful denials and the thesis from the University of São Paulo. Where they appear, the text says only what the abstract says.

## The debate: hiding by default has a cost that nobody invoices
::: debate Close more, or trust more?
This lesson's advice is to start closed. It has a price that is hard to see. Lujo Bauer, Scott Garriss and Michael Reiter treated the rule that **denies** a legitimate access as a configuration error, with time lost by whoever waits, and used the history of accesses to predict what to correct, always with the consent of whoever administers. In the system they studied, 43% of the delays would have been avoided [@bauer2011]. A sales team in which nobody sees the others' work repeats visits and makes the same mistake twice with the same customer. The private default is justified when there is a harm to avoid that you can name: a contract, a law, a person exposed. With no named harm, open access with a log of reading may be the better answer, and it asks for less administration.
:::

## Open questions
::: aberto Can an access be explained in one sentence?
Platforms answer "yes" or "no" better than "why". A 2023 paper showed a large gain from presenting the possible directions of repair and the effect of each [@shen2023, p. 1]. It remains to be known whether the same idea helps managers, who are not administrators, to decide better, and not only faster.
:::

::: aberto How much of a secret passes through permitted fields?
Working out the margin from the commission is an invented case. Measuring this in a company means listing the closed fields and looking, among the open ones, for combinations that come close to them. It is work to do with written authorisation, on test data.
:::

## What would make this lesson change its advice
Restriction rules available for opportunities; an official query that adds up every path and the restrictions; a published time for the recalculation; or another change in Apex's default. The official texts were read on 30 December 2026, in the Winter '27 editions. Check at each edition.

## Five questions for Monday
1. Is the name of whoever does the review on the list?
2. Which broad accesses have no date, and who asked for each?
3. Which sharing reason does nobody on the team recognise?
4. What does a person lose when a record's owner changes, and who tells them?
5. Which closed field can be worked out from two open ones?
