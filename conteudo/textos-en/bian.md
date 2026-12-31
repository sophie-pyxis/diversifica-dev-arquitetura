# ideia
## A reference map answers "what is this called?", not "what should we have?"
The first pass showed Helena reading four names out loud. It looks like a small gesture. It assumes something large: that somebody outside that bank has already divided banking work into parts, named each one and published the list. This part asks what kind of object that list is, because the longest arguments about BIAN come from expecting it to do a job it does not do.

::: definicao Reference map, in this lesson
A list of an industry's responsibilities, with a **name**, a **definition** and a **release**, made by people outside your organisation to serve many. It answers "what is this called?" and "is there something like this that I have not looked for?". It does not answer "do we do this well?", "is it worth it?" or "who ought to do it?".
:::

The 2020 guide describes the Service Landscape as an arrangement that helps you find and select domains [@bianguia, p. 26-27]. The current page says much the same: a structure for ease of access [@bianmapa]. That is how the maker of an index speaks.

The same guide, a few pages earlier, promises more. It pays to separate the promises, because each one can be checked in its own way.

| What the guide claims | Where | What kind of statement it is | Where this lesson examines it |
|---|---|---|---|
| The parts do not overlap and together cover the bank's work | p. 12, 19 and 22 | A building rule, declared by the builders | "Line by line" |
| The role of each part is stable over time | p. 13 | A prediction, which the releases let you measure | "Line by line" |
| The definition works the same for any bank | p. 13 and 15 | An ambition, which depends on who reads it | "Break it on purpose" |
| The list came from testing candidates in real situations | p. 15 | An account of a method, with no data published in the guide | "Break it on purpose" |

The fourth row deserves a pause. The guide calls the technique empirical: a part is proposed, tried out in scenarios, and its definition is adjusted [@bianguia, p. 15]. It is an honest way to work. It also means that the map holds the experience of whoever was in the room. Work that nobody there did was never tested.

The shape of each domain on the inside, with its record and its pattern of behaviour, belongs to [aula:sd] and [aula:registrocontrole]. Here a domain is a point on the map, with a name and a definition.

## The idea is decades old, and the evidence arrived slowly
BIAN belongs to an old family in information systems research: **reference models**. Peter Fettke and Peter Loos use a lean definition: a model that supports the making of individual models for a class of companies [@fettke2004, p. 1]. The word that matters is "supports". The house model still belongs to the house.

In 2004 the two of them gathered more than 80 papers on how to evaluate such models and arranged them in 15 perspectives [@fettke2004, p. 4, 6]. The picture teaches by what is missing. The authors knew of no economic evaluation of a reference model, no laboratory experiment and no field study of them [@fettke2004, p. 16-18]. They cite a German survey in which 10 out of 42 companies used reference data models [@fettke2004, p. 16].

The text is more than twenty years old, and our search for this lesson did not redo the full review. It serves to set the tone: the idea is old and useful, and the question "how much does it return?" was born without an answer. Anyone who states a percentage saved should show where it came from.

## Three floors that share the name architecture
Elena Rogante, Robert van Wessel and Henk de Vries interviewed 19 experts on reference architectures and separated three floors that meetings tend to mix up [@rogante2022, p. 12, 17].

| Floor | What it brings | Example |
|---|---|---|
| General framework | How to describe any architecture | TOGAF |
| Reference architecture | A model solution for a niche | BIAN, for banks |
| House architecture | What this organisation has and wants to have | Banco Alameda's map |

Responsibility lives on the ground floor. The first teaches you to write, the second lends you words, and only the third makes claims about a bank that exists. "We follow BIAN" is a sentence from the second floor. It says nothing about the third until somebody fills in the sheet.

```svg alt="Three stacked bands: general framework, with TOGAF; industry reference, with BIAN; and the house, with Alameda's map. Only the bottom one has an owner and a date" legenda="Read from top to bottom: each band says more about fewer people. The bottom one is the only one that can be wrong about your bank."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="14" width="376" height="78" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="38" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">General framework</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">TOGAF: how to describe</text><text x="200" y="81" font-size="15" text-anchor="middle" fill="#a9b7c6">for any organisation</text><path d="M200 92V97" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 106l-6 -9h12z" fill="#a9b7c6"/><rect x="34" y="106" width="332" height="78" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="130" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Industry reference</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">BIAN: what it is called</text><text x="200" y="173" font-size="15" text-anchor="middle" fill="#a9b7c6">for any bank</text><path d="M200 184V189" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 198l-6 -9h12z" fill="#a9b7c6"/><rect x="56" y="198" width="288" height="78" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="222" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">The house</text><text x="200" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">who looks after it, dated</text><text x="200" y="265" font-size="15" text-anchor="middle" fill="#a9b7c6">for Alameda only</text><text x="200" y="312" font-size="15" text-anchor="middle" fill="#e6edf3">Only the bottom one is about your bank.</text></svg>
```

## Four honest counts for the question "how many domains?"
Somebody always asks about size. For release 14.0 there are at least four right answers, and all of them come from official sources.

| What is counted | How many | From where |
|---|---|---|
| Domains on the map | 322 | Table in the release notes [@bian14, p. 6] |
| API files in the repository | 258 | This lesson's count, on 30 December 2026 [@bianrepo] |
| Files with at least one operation | 242 | Release notes, and the count agrees [@bian14, p. 6, 23] |
| New names announced in this release | 18, of which 12 have a file | Notes, checked in the repository [@bian14, p. 10; @bianrepo] |

The four can live together because a domain goes through stages. First it gains a name and a role. Then it gains the parts of its record. Then, operations. Only then can anyone ask it for something. Whoever says "BIAN has 322 services ready to use" has merged the first row with the third.

Past numbers move too. BIAN's page speaks of 322 domains in release 11.0 [@bianmapa]; the tables in the notes for 12.0 and 14.0 give it 326 [@bian12, p. 6; @bian14, p. 6]. The 12.0 notes gave 326 domains to release 12.0 itself, and the 13.0 notes changed that to 327 [@bian12, p. 6; @bian13, p. 6]. It is no scandal. It is what happens to any living catalogue counted on different days, and it is the reason to write **the release, the source and the date** next to the number.

::: limite The sum that does not close
Release 13.0 had 327 domains. The 14.0 notes list 18 new ones, 7 marked as obsolete and 1 replaced by another [@bian14, p. 10-11]. That does not add up to 322. There may be departures the document does not list, or different counting rules. We do not know, and the notes do not explain. If your report depends on the total, cite the table and do not try to work it out from the list.
:::

## What stays with the neighbouring lessons
How the map's shelves are arranged, and why they do not say who is in charge, is in [aula:areabian]. Linking an action to an operation belongs to [aula:bianapi]. Following a case across domains belongs to [aula:biancenario]. Laying BIAN, contexts and system drawings over one another belongs to [aula:lentes]. What BIAN leaves open is in [aula:bianlimite], and what to ask of a supplier, in [aula:contratobian]. Business capability, which is a relative of the domain and not its twin, is in [aula:capacidade].

# imagine
## The tooth exists before the number; the domain does not
**Where it works.** The tooth's number settles the conversation between two people who have never met. Nobody argues over whether 21 is a nice number. They argue over what to do with it. A domain name is for this: it takes the argument about the word off the table and leaves the argument about the work.

**Where it misleads.** The tooth is in the mouth. If the numbering system vanished, it would still be there, with the same size and the same root. A domain is an agreed cut. "Evaluate fraud" and "examine a suspicion of fraud" are two parts because a group decided to separate them. Another group, with other experience, might have joined them.

**What it hides.** The chart with the number was written by someone, on a particular day, looking into the open mouth of a person who may have been afraid. So was Helena's sheet. Whoever reads "that is mine" there does not see the speaker hesitate. That part returns in "Break it on purpose".

# preveja
## "Nobody answered, so nobody does it"
In the first pass, the silence over fraud evaluation became a gap, and the gap had people inside it. Was that bad luck? You can estimate how often it happens.

Suppose that, before asking, you think 20% of the names read out have nobody in the bank. Suppose too that when there is somebody, that person stays silent 30% of the time: they missed the meeting, did not recognise the name or chose not to speak. Both numbers are invented. The chance that the gap is real, given the silence, is:

$$ \Pr(\text{gap} \mid \text{silence}) = \frac{0.20}{0.20 + 0.80 \times 0.30} \approx 45\% $$

Less than half. Whoever writes "gap" after asking once is tossing a coin slightly worse than an ordinary one.

Ask again by another route, with another person and with the definition read in plain words. If the chance of silence is again 30%, and if the two occasions are independent, the figure rises:

$$ \frac{0.20}{0.20 + 0.80 \times 0.30^2} \approx 74\% $$

| People who exist stay silent | After 1 silence | After 2 |
|---|---|---|
| 10% of the time | 71% | 96% |
| 30% of the time | 45% | 74% |
| 50% of the time | 33% | 50% |

The last row is the most serious. If half the people who do the work do not come forward, two silences are still worth a coin toss. The best investment there is not to ask a third time. It is to find out why people keep quiet. "Independent" is a strong assumption too: the same fear silences both meetings.

## "Asking what each team does amounts to the same"
Helena read the names and asked whose they were. The opposite route looks equivalent: ask each team for a list of what it does, then search the catalogue.

The psychology of memory gives a reason to doubt it. In 1966, Endel Tulving and Zena Pearlstone showed students lists of words grouped in categories. Those who were given the category name when recalling retrieved more words than those who recalled freely. The authors separated what is **stored** from what is **accessible** at that moment [@tulving1966]. We read only passages of the abstract.

The bridge to the bank is this lesson's own. "What does your team do?" asks for free recall, and the answer brings whatever filled last week. "Who tests transactions for signs of fraud?" offers the cue.

The price of a cue is well known to survey researchers: a list also sets limits. Nothing in the catalogue asks about registering keys for Pix, Brazil's instant payment system, and so nobody will mention it. Do both readings. The one from the catalogue finds what you forgot. The one from the teams finds what the catalogue does not know.

## "If it is in the official catalogue, it is right"
Reference models are reviewed by many people, and that inspires confidence. Jan Mendling and colleagues used a program to examine the 604 process models in SAP's reference model. At least 34, or 5.6%, had a formal error of the kind that stops the process from completing along some path [@mendling2008sap, p. 14, 27]. The method catches only one kind of defect, so the authors treat the number as a floor [@mendling2008sap, p. 2-3].

BIAN is something else: it describes responsibilities, not sequences, and that program does not apply to it. What the case teaches is the attitude. "Published by many" reduces error and does not remove it. The 14.0 notes have a domain name with a typing mistake in the list of new entries [@bian14, p. 10]. Copy names from the repository, not from running text.

## "The name I wrote down will last"
The fourth prediction divides people. Those who know technology bet that everything changes. Those who have read the guide bet on stability. Before reading the answer in "Line by line", write down yours: out of every 100 names with a file in release 10.0, how many still have a file in 14.0?

# rodar
## Three ways to find a name, and a late instalment to test them
Reading the whole catalogue takes a day and leaves nothing behind. People who navigate well have a question in hand. The one Rui, Helena's colleague, had was: "who looks after a customer who is ten days late with a loan instalment?".

**By subject.** He searched the 14.0 file names for words about debt collection and found four candidates. He read the opening sentence of each one [@bianrepo]. The summary is ours.

| Domain | What the sentence says it looks after | Does it fit the ten days? |
|---|---|---|
| DelinquentAccountHandling | Late accounts, usually cards, until they are cancelled and move to collection | Almost: it speaks of cards |
| AccountRecovery | A loan in distress, once ordinary recovery has been exhausted | No: it is too early |
| CardCollections | Amounts on cards already cancelled | No |
| Collections | Selling assets to cover losses | No |

**By neighbourhood.** If the name does not turn up, look for whoever would sit beside it. The loan lives in ConsumerLoan, whose sentence speaks of setting up the credit and carrying out its scheduled tasks. Is a ten-day delay a scheduled task that failed? Somebody in the bank has to decide.

**By case.** Rui wrote the story in six lines, from the due date to renegotiation, and marked where the work changes hands. From day 1 to day 15, the loans team sends reminders. From day 16 on, the collections centre telephones. They were two pieces of work, with a cut on day 15 that nobody had written down.

The final row: "ConsumerLoan up to day 15; DelinquentAccountHandling from day 16, **as a house extension**, because BIAN's sentence speaks of cards. Checked in 14.0, in the repository."

The map had no ready answer, and it was very useful. It made Rui say **when** the work changes owner. The three ways have different costs: subject takes minutes and fails when the word is another; neighbourhood requires you to know a piece already; the case is the slowest and the only one that finds the cut. The map's shelves, which are a fourth way, are left to [aula:areabian].

## A row on the sheet has more than two states
The sheet in the first pass had three kinds of note: one owner, two owners, nobody. After a week of work, Helena found that she needed more words. These are the ones that stayed. The bank is fictional; the domain names were checked in the release 14.0 files on 30 December 2026 [@bianrepo].

| Domain | Who said they look after it | What was shown | State |
|---|---|---|---|
| CurrentAccount | Nelson, core | The opening and closing screen | Confirmed |
| PaymentOrderInitiation | Nelson, core | Only payments made at a branch | **Partial**: those from the app are missing |
| PartyAuthentication | Davi and Socorro | Two ways of signing in, for different people | Two owners, with a reason |
| FraudEvaluation | Yara, risk | The next-day spreadsheet | Done by hand |
| FraudDiagnosis | Yara, risk | One person, three afternoons a week | Done by hand |
| CustomerCase | Customer service | A mailbox read by two teams | **Disputed** |
| Correspondence | A supplier | The contract ends in March | Outsourced |
| RegulatoryReporting | Nobody answered | Two questions, two routes | Silence, to be looked into |

Six states or more, not two. "Confirmed" requires someone to **show** the work. "Partial" prevents the most expensive mistake, which is to treat something half done as covered. "Done by hand" protects people who work without a system. "Outsourced" is a reminder that the bank still owns the risk. "Silence" differs from "gap": it says how many times the question was asked.

The last row became a sum. With two silences by different routes, the chance that the work did not exist was 74%, on the figures from "Predict". Helena did not write "we do not have it". She wrote: "asked on 3 and 10 March, in two areas; next attempt with accounting". That was the place. One person had been putting the compulsory report together for six years.

```svg alt="Six boxes with the states of a row: confirmed, partial, two owners, done by hand, outsourced and silence, each with a question beside it" legenda="Read each row as a pair: the state on the left and the next question on the right. No state closes the conversation on its own."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="78" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">state</text><text x="278" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">the next question</text><rect x="12" y="36" width="132" height="36" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="78" y="59" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">confirmed</text><path d="M146 54H161" stroke="#34d399" stroke-width="2.5"/><path d="M170 54l-12 -7v14z" fill="#34d399"/><text x="180" y="59" font-size="15" text-anchor="start" fill="#e6edf3">check again when?</text><rect x="12" y="82" width="132" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="78" y="105" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">partial</text><path d="M146 100H161" stroke="#facc15" stroke-width="2.5"/><path d="M170 100l-12 -7v14z" fill="#facc15"/><text x="180" y="105" font-size="15" text-anchor="start" fill="#e6edf3">what is missing, and whose?</text><rect x="12" y="128" width="132" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="78" y="151" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">two owners</text><path d="M146 146H161" stroke="#6aaeff" stroke-width="2.5"/><path d="M170 146l-12 -7v14z" fill="#6aaeff"/><text x="180" y="151" font-size="15" text-anchor="start" fill="#e6edf3">a case only you handle?</text><rect x="12" y="174" width="132" height="36" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="78" y="197" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">done by hand</text><path d="M146 192H161" stroke="#c084fc" stroke-width="2.5"/><path d="M170 192l-12 -7v14z" fill="#c084fc"/><text x="180" y="197" font-size="15" text-anchor="start" fill="#e6edf3">what stops on holiday?</text><rect x="12" y="220" width="132" height="36" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="78" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">outsourced</text><path d="M146 238H161" stroke="#a9b7c6" stroke-width="2.5"/><path d="M170 238l-12 -7v14z" fill="#a9b7c6"/><text x="180" y="243" font-size="15" text-anchor="start" fill="#e6edf3">who answers for it here?</text><rect x="12" y="266" width="132" height="36" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="78" y="289" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">silence</text><path d="M146 284H161" stroke="#fb8b8b" stroke-width="2.5"/><path d="M170 284l-12 -7v14z" fill="#fb8b8b"/><text x="180" y="289" font-size="15" text-anchor="start" fill="#e6edf3">who else can we ask?</text></svg>
```

## Map domains, or complete journeys?
The challenge in the first pass told you to count how many journeys each domain appears in and to start with the most cited. The rule is good if you are going to study three domains. If you are going to spend the whole budget, it has a flaw that shows only in the arithmetic.

A journey supports a decision only when **all** its domains are mapped. Four out of five do not let you say what it costs to repair. Value arrives in blocks and cost arrives per domain, with one advantage: a domain paid for once serves every journey that passes through it.

Suppose five journeys, 14 domains in total and money for eight. The value of each journey is an invented score given by the board. The program compares the most-cited rule with the best possible choice.

```python rodar
from itertools import combinations

TABLE = """
open account: 30: sign-in, file, terms, account, letters
pay: 50: sign-in, account, fraud, order, rail
dispute: 35: sign-in, case, fraud, diagnosis, letters
borrow: 40: sign-in, file, account, score, loan
ask for card: 20: sign-in, score, bank card, access key, letters
"""
LIMIT = 8

journeys = {}
for line in TABLE.strip().splitlines():
    name, value, items = line.split(": ")
    journeys[name] = (int(value), set(items.split(", ")))


def union(names):
    return set().union(*(journeys[n][1] for n in names))


def total(names):
    return sum(journeys[n][0] for n in names)


every = sorted(union(journeys))


def times(domain):
    return sum(domain in s for _, s in journeys.values())


order = sorted(every, key=lambda d: (-times(d), d))
cited = set(order[:LIMIT])
done = [n for n in journeys if journeys[n][1] <= cited]
print("the most cited:", ", ".join(order[:LIMIT]))
print("whole journeys:", done, "value", total(done))

fit = [g for k in range(1, 6) for g in combinations(journeys, k) if len(union(g)) <= LIMIT]
best = max(fit, key=total)
print("best set:", best, "value", total(best))
print("domains used:", len(union(best)), "of", len(every))
```

The first six on the list appear in two or more journeys. The last two got in through an alphabetical tie-break, because eight domains were level with one appearance. The rule completed only the least valuable journey: 20, against 90 for the best choice.

The tie-break does not rescue the rule. With the first six fixed, there are 28 ways to choose the other two. We checked them all: in 12 of them no journey is completed, and the luckiest reaches 70.

The reason fits in a sentence. **The most cited domains are the corridors of the house, and nobody lives in the corridor.** Authentication appears in everything and finishes nothing on its own.

::: limite What is hard about this problem
Choosing sets that share parts, under a weight limit, is known as the set-union knapsack problem. Olivier Goldschmidt, David Nehme and Gang Yu showed that it is NP-hard even in very restricted cases [@goldschmidt1994]. In 2016 Richard Taylor proposed an approximate method and said he knew of no earlier approximation result for it [@taylor2016, p. 1].

This is less frightening than it looks. With five journeys there are 31 combinations, and the program tries them all. With 15 there are 32,767, and it still copes. No bank takes 40 journeys to a budget meeting. The hard problem here is another one: agreeing on the value scores.
:::

The most-cited rule stays useful in one situation: when the question is **what a change might break**. A domain that appears in five journeys, if it stops, stops all five. Those are two lists, for two questions.

## What it costs to keep the rows alive
The first pass budgeted 60 hours to create 30 rows. The map asks for payment again when BIAN publishes a release, and once more each time the bank changes on the inside.

From 13.0 to 14.0, 11 of the 250 names with a file left the repository [@bianrepo]. If Alameda's 30 domains were a random draw from those 250, the expected number of rows to redo would be $30 \times 11/250 \approx 1.3$. The chance of at least one is 76%.

A random draw is a poor assumption, and it is worth knowing in which direction. Of the 11 names that left, 8 are about payments. A map that covers the paying journey sits right on top of the area that changed most.

| Work per year | Sum | Hours |
|---|---|---|
| Check the 30 names in the new release | 30 × 5 minutes | 2.5 |
| Redo 3 changed rows | 3 × 2 hours | 6 |
| Reconfirm the owners, twice | 60 × 10 minutes | 10 |
| Total | | 18.5 |

The times are invented; replace them with yours. Notice that BIAN accounts for less than half. What ages fastest on the map is the column of people. At 18.5 hours a year, maintenance reaches the 60 hours of creation in a little over three years. For the full catalogue, the equivalent sum exceeds 190 hours a year. Before approving a complete map, ask who has them.

::: exemplo A row that can defend itself
*PaymentOrderInitiation, release 14.0. Looked after by: Nelson, core, confirmed on 12 March, with a screen. Partial: payments made in the app do not pass through here. In 13.0 it was called PaymentInitiation. Decision this row supports: replacing the payments engine or not, April meeting. Check again: when the next release comes out, or if the core changes supplier.*

Five short pieces of information. The one that does most for the life of the map is the fourth: **which decision this supports**. A row without that sentence is a candidate for removal.
:::

## Three suppliers on the same sheet
Alameda turned down an in-house vocabulary because it will compare three suppliers this year. This is the use in which the map helps most, and the one that spoils fastest. The team asked each company to mark the 30 domains of the two journeys. The data are invented.

| | Supplier A | Supplier B | Supplier C |
|---|---|---|---|
| Marked "covered" | 28 | 21 | 24 |
| Showed it working, on request | 15 | 19 | 14 |
| Showed the whole cycle | 9 | 17 | 11 |

On the first row, A wins comfortably. On the third, it comes last. The three companies answered the question they heard: "is it covered?" is a catalogue question, and "show it from start to finish" is a work question. The shared name did its part, which was to let the three columns sit side by side. The judgement came from the demonstration.

The sheet also helps whoever loses. B could see the four domains in which it fell short on the whole cycle or on the demonstration, under the name the industry uses and not under a house nickname. How to write that requirement into a contract belongs to [aula:contratobian].

## A vocabulary is worth what others know of it
A word that only you know saves no conversation. The map gains value with the number of partners who also use it, and economics calls that a network effect. Rogante and colleagues recall that it pushes towards one dominant standard; in their interviews, however, it came only 12th among the factors mentioned [@rogante2022, p. 3, 21].

You can do the sum for your own house. Creating and keeping the map costs 78.5 hours in the first year. Suppose each conversation with a partner who knows the names saves 3 hours of explaining. The number of conversations $n$, with a fraction $p$ of partners who know BIAN, has to meet:

$$ 3 \times n \times p \ge 78.5 \quad \Rightarrow \quad n \times p \ge 26.2 $$

With half the partners familiar with it, that is 53 conversations in the year. With one in ten, 262. From the second year on, only maintenance counts, and the break-even falls to a little over 6 useful conversations. The 3 hours are invented, and they are the first number to measure.

The sum shows why the same map pays in a bank that buys from many people and weighs on a cooperative with four suppliers. It also shows a way out: make it pay through the **decision** the map supports inside the house, which does not depend on anyone outside knowing BIAN.

# linhas
## The "two owners" row: yes and no hide two questions
The sheet marks who looks after each domain. It is tempting to read in it the two things the board most wants to know: where work is repeated and where there is a hole. The yes-and-no sheet contains neither answer, and that can be proved.

Call $T_d$ the set of tasks of a domain $d$, and $C_s$ the tasks that system $s$ does. The sheet marks "yes" for the pair $(s, d)$ when $s$ does **at least one** task of $d$, that is, when $C_s \cap T_d \neq \emptyset$.

::: teorema The yes-and-no sheet does not tell repetition from division, or coverage from a hole
There are three banks with the same sheet such that: in the first, both systems repeat all the domain's work; in the second, they repeat nothing and together do everything; in the third, one of the domain's tasks is done by nobody.
:::

::: demonstracao
Take a domain with two tasks, $T_d = \{a, b\}$, and two systems. In the first bank, $C_1 = C_2 = \{a, b\}$: everything repeated. In the second, $C_1 = \{a\}$ and $C_2 = \{b\}$: nothing repeated and nothing missing. In the third, $C_1 = C_2 = \{a\}$: task $b$ is not done. In all three, each system does at least one task of $d$, and the sheet marks "yes" for both. The sheets are identical.
:::

The login case is the second bank, not the first. Davi confirms people who sign in with a phone in their hand. Socorro confirms people who stand at the counter with a document. "Cut one" would treat as repetition what was division.

The way out has a price. To tell the three cases apart, somebody has to go down to the level of tasks, and only in the domains where there is a decision. The question that does it in five minutes is: **"tell me about a case that only you handle"**. If both sides have one, it is division. If neither has, look into repetition. If both describe the same difficult case and say that nobody solves it, you have found the hole.

```svg alt="Three banks with two systems each. In the first, both do A and B. In the second, one does A and the other B. In the third, both do only A, and B is empty" legenda="All three rows produce the same sheet. Only by looking at the tasks, A and B, can you see the difference."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="178" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">system 1</text><text x="320" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">system 2</text><text x="12" y="72" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">repeats</text><rect x="118" y="40" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="152" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><rect x="260" y="40" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="294" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="324" y="50" width="44" height="30" rx="6" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="346" y="71" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><text x="12" y="138" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">divides</text><rect x="118" y="106" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="116" width="44" height="30" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="152" y="137" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="116" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="260" y="106" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="116" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="324" y="116" width="44" height="30" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="346" y="137" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">B</text><text x="12" y="204" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">B missing</text><rect x="118" y="172" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="130" y="182" width="44" height="30" rx="6" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="152" y="203" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="182" y="182" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><rect x="260" y="172" width="120" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="272" y="182" width="44" height="30" rx="6" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="294" y="203" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">A</text><rect x="324" y="182" width="44" height="30" rx="6" fill="none" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">On the sheet all three look alike: yes, yes.</text></svg>
```

## The name row: 94 in every 100 stayed
Back to the prediction. Among the names with a file in release 10.0, 229 of 243 still had a file in 14.0: 94% [@bianrepo]. Those who bet on stability won, on average.

The average tells half the story. We counted release by release.

| From | To | Names that left | Names that came in | Stayed |
|---|---|---|---|---|
| 10.0 | 11.0 | 2 | 3 | 241 of 243 |
| 11.0 | 12.0 | 3 | 5 | 241 of 244 |
| 12.0 | 13.0 | 2 | 6 | 244 of 246 |
| 13.0 | 14.0 | 11 | 19 | 239 of 250 |

Three calm passages and a busy one. Anyone who had measured between 10.0 and 13.0 would conclude that names hardly change, and would have been startled in February 2026. Short, calm series mislead planners.

What happened to the 11 that left in the last one? The notes let you follow them one by one [@bian14, p. 10-11].

| Outcome | How many | Example | What to do with your row |
|---|---|---|---|
| Changed name | 4 | PaymentInitiation became PaymentOrderInitiation | Change the name and reread the definition |
| Replaced by another domain | 1 | ProductBrokerAgreement gave way to PartnerAgreement | Reread the definition before changing |
| Obsolete, with a successor announced | 5 | PaymentExecution, due to be replaced by PaymentSettlement | Decide whether to wait or to move |
| Obsolete, with no successor stated | 1 | DirectDebitsService | Ask who does this today, in your house |

The difference between the first row of the table and the others matters most. A change of name is settled by search and replace. A replacement touches the **cut**: the work that was under one name may have been shared out. Changing the name without rereading is the shortest way to a spotless and false spreadsheet.

## The source row: two official clocks
There is a detail that catches even careful people. The map and the repository are published by the same association and do not keep the same pace.

The notes for release 11.0, from December 2022, announce five new domains, among them one for legal advice and one for loan syndication [@bian11, p. 9]. We looked for the API files. One of them, ProcessingOrder, appears in the 12.0 folder. The other four appear only in the 13.0 folder, from June 2025 [@bianrepo]. From the name on the map to the contract in the repository, it took two and a half years.

Release 14.0 repeats the pattern. Six of the 18 new names have no file in that release's folder, and five of them are about payments, such as PaymentSettlement and CustomerConsent [@bian14, p. 10; @bianrepo]. At the same time, the two domains that PaymentSettlement and PaymentConfirmation will replace have already left the folder, although the notes speak of replacement "in the next release". Anyone mapping payments from the files finds, today, a space between those that left and those that have not arrived.

```svg alt="Timeline from December 2022 to June 2025. Above, five names appear on the map in 2022. Below, one file appears in November 2023 and four in June 2025" legenda="The upper line is the map; the lower one, the repository. Between the marks, the name existed and the contract did not."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">On the map</text><text x="12" y="134" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">In the repository</text><path d="M20 74H384" stroke="#6aaeff" stroke-width="2.5"/><path d="M20 182H384" stroke="#34d399" stroke-width="2.5"/><circle cx="50" cy="74" r="15" fill="#6aaeff"/><text x="50" y="79" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><text x="78" y="62" font-size="15" text-anchor="start" fill="#e6edf3">five new names</text><circle cx="190" cy="182" r="15" fill="#34d399"/><text x="190" y="187" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><text x="190" y="160" font-size="15" text-anchor="middle" fill="#e6edf3">one file</text><circle cx="350" cy="182" r="15" fill="#34d399"/><text x="350" y="187" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><text x="388" y="160" font-size="15" text-anchor="end" fill="#e6edf3">four files</text><text x="50" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Dec 2022</text><text x="50" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">11.0</text><text x="190" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Nov 2023</text><text x="190" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">12.0</text><text x="350" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">Jun 2025</text><text x="350" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">13.0</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M72 74H350V165"/></circle><text x="200" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">From name to contract: up to two and a half years.</text></svg>
```

There is also the round trip. ATMNetworkOperations and SystemsAdministration have a file in 12.0, have none in 13.0 and return in 14.0. CollateralAssetAdministration disappears in 12.0 and returns in 13.0 [@bianrepo]. The notes for 12.0 and 13.0 say that no domain was deleted in them [@bian12, p. 9; @bian13, p. 9]. **Leaving the folder is not leaving the standard.**

Hence the note-taking rule that Alameda adopted: each row states the release **and** where the name was checked, on the map or in the repository. The map's portal for 14.0 asks for name, email, company and country before it opens [@bianmapa]. We did not register for this lesson. Everything we say about release 14.0 comes from the notes and the public files, and a domain may have a description in the portal that we have not seen.

## The promise row: "no overlaps, and everything covered" is a sentence you can test
The guide uses a consultants' expression to describe the list: the parts would be mutually exclusive and, together, exhaustive [@bianguia, p. 19]. Users of the map can treat the sentence as a hypothesis and test it in their own house in an afternoon.

**Exhaustive.** Draw 60 real activities of the bank at random: diary tasks, tickets, reports. For each one, look for a domain. Suppose 4 end up without a place. The estimate is 6.7%, and with 60 cases the 95% confidence interval runs from 2.6% to 15.9%, by Wilson's method. If none ends up without a place, you still cannot say that the map covers everything: with zero in 60, the true rate may be as high as 4.9%.

**Exclusive.** Give the same 60 activities to two people, separately. When one of them puts "telephone the customer with a late instalment" in one domain and the other puts it in another, there are two explanations: the definition has slack, or the activity is two. Write down which before blaming the map. The index that corrects for chance is in [aula:capacidade].

The test gives a by-product better than the score. The activities without a place are the list of what is **yours**: a Brazilian rule, a habit of the house, work that nobody asked for. And the divided ones are the list of conversations to arrange.

::: limite What the test does not prove
Sixty activities from one bank speak of that bank. And whoever draws the sample chooses where to draw from: if the source is the list of systems, manual work never enters the hat.
:::

## The definition row: read it aloud, and stop at the verbs
Socorro and Davi agreed on a name in three seconds. Real agreement comes from the definition. A short routine, which fits into ten minutes per domain:

1. Read the definition in ordinary words, without saying the official name. Listeners should not be agreeing with a handsome word.
2. Stop at the **verbs**. "Tests", "examines" and "handles" separate the three fraud domains of the first pass.
3. Ask for the latest real case. "Tell me about the last time you did this."
4. Ask where the work **begins** and where it **ends**. The guide says that each domain answers for the full cycle of what it does [@bianguia, p. 12 and 20]. If the person looks after only the middle, the row is "partial".
5. Write their sentence, not the guide's, in the column "what was shown".

The full-cycle rule is the best tool BIAN offers to people who map. It turns "that is mine" into a question with an answer. Whoever opens the case and does not close it does not look after the case.

## The row that does not match: five explanations for the same difference
Sooner or later, the map says one thing and the house does another. Timm's thesis offers a list worth pinning to the wall. He compared the reference model with what a German bank did, in a two-day workshop with the people who looked after compliance, and found five reasons for the differences [@timm2021, p. 263]. We have adapted each one to the vocabulary of this lesson.

| Reason for the difference | What to do | Who is "wrong" |
|---|---|---|
| The subject did not come up in the conversation | Ask again | Nobody |
| There was a misunderstanding in the room | Reread the definition with a case | Nobody |
| It does not apply to this bank | Mark "does not apply", with the reason | The map is general, and that is fine |
| The bank does something the model does not have yet | Record it as an extension | The model is behind |
| The bank could improve | Open the conversation about investment | Perhaps the house |

Only the fifth reason is the one a sponsor hopes to hear. Whoever skips the first four turns a listening problem into a project. The author remarks that the best discussions came from that fifth group, when the participants themselves, unprompted, began to ask whether they should change [@timm2021, p. 263]. It was one bank and two people from it. The list serves as a guide for questions, not as a statistic.

## The silence row: three explanations before "gap"
On the sheet, "Nobody else spoke" took up a line. Before it becomes a conclusion, silence goes through three questions, from the cheapest to the most expensive.

- **Was the right person in the room?** Yara arrived late. Check the attendance list before the map.
- **Did the name make sense?** Read the definition and change the example.
- **Was there any risk in speaking?** This is the one nobody writes down. It is where the next part begins.

# quebre
## "If I say it is mine too, does my team disappear?"
Socorro asked this in the corridor, ten minutes before the meeting. Helena answered: "of course not, it is only a map". It was the most expensive sentence of the quarter. (The case and the amounts are invented.)

In the meeting, Nelson looked at the two logins and said "there is our saving, cut one". He was not being cruel. The old core has been pointed at as a cost for five years, and for the first time the map showed waste somewhere else. Davi agreed at once: his team is always short of people and would inherit the budget. On Friday, the sheet went into the board papers with one line added: "duplicated authentication, potential of £1.2 million". Nobody asked Helena where the number came from. It came from the whole cost of Socorro's team: nine people.

On Monday, the reading of names went on with other areas. Of the 12 domains read out, 7 got no answer. The week before it had been 2 out of 11.

Go back to the sum in "Predict". When people who exist stay silent 30% of the time, a silence is worth 45%. If fear takes that number to 70%, the same silence becomes worth:

$$ \frac{0.20}{0.20 + 0.80 \times 0.70} \approx 26\% $$

The map had not only become sadder. It had become **wrong**. Three in every four "gaps" that Monday had somebody inside them, at home, counting the months. The numbers are invented; the direction of the effect is what matters.

### What the research says, at the size it has
Kimberley Breevaart and colleagues followed, for five weeks, 97 professionals who worked in various organisations in Chile and were taking an MBA. In weeks when a person felt less secure about their job, they reported needs that were less fulfilled at work, such as autonomy and competence. That, in turn, went with fewer suggestions and more information kept to oneself, in the same week and the next [@breevaart2020, p. 4-5 and 7-9 of the PDF].

Two cautions. The effect they found is **indirect**: the authors saw no direct link between insecurity and silence, and they report that earlier studies contradict one another [@breevaart2020, p. 11 of the PDF]. And everything was answered by the person concerned. The study supports "a perceived threat, even one that is still a rumour, changes what gets told". It does not support the 70% in our example.

### The promise that was not hers to make
What did Helena get wrong? Not the mapping. She guaranteed something she does not control. She decides what goes on the sheet. What is done with the sheet is decided by the board, which had not even heard about the conversation in the corridor. On Monday afternoon, with seven silences on the table, she had four ways forward.

**Take Socorro's name off the row.** It protects one person and falsifies the map. When somebody finds out, and somebody does, none of Helena's rows will be worth anything, including the ones that protect people.

**Carry on and record the silences.** That is what the plan says. The result would be a list of seven holes that do not exist, with her signature underneath.

**Ask the board for a rule of use, before the next reading.** It costs a week and the risk of hearing no. It also makes somebody with power say out loud what they intend to do.

**Stop the map.** Honest, and it leaves the fraud decision without support. The money that goes out before Yara's check keeps going out.

She chose the third, and began with herself. Her message to Socorro said: "I told you it was only a map. I had no right to promise that, and Friday's number did not come from me, but it came out of my sheet. I have asked the board for a rule on how it is used. Until there is one, I will not ask your team anything else. I want you to read the row before anyone else does."

To Otávio, the director who sponsors the work, she took one page with a rule and a price:

- The sheet records **responsibility**. It carries no cost, no headcount and not the word "duplication".
- If the bank wants to cut something on the strength of it, it opens another piece of work, under its own name, and tells the teams concerned beforehand.
- Each team reads its row 48 hours before anyone else.
- **The price:** the map is two weeks late, and the board loses the quick saving it had already mentioned to someone.

Otávio cut the second rule in half. "I will not promise not to cut. I promise not to find out from the sheet, and to talk to the team before I talk to the board." Helena thought it was too little. Socorro, when she heard it, thought it was the first honest sentence in weeks, and began to answer again. Another manager did not.

Nobody comes out whole. The director pays in time. Davi loses a budget he had already imagined spent. Nelson is still the usual cost, and he is right to complain that only his is discussed in public. Helena lost a colleague who may never trust her again.

::: exercicio Answer out loud, in one minute
Before your mapping workshop, a colleague asks: "can I trust that this will not become a list of cuts?". You do not know the answer. Record yourself, without a script.
:::

::: solucao
An answer that stands up: "I do not know, and I will not pretend to. What I control is the sheet: it will carry no cost and no headcount, and you read your row before anyone else. What I do not control is the board's decision. I will ask Otávio by Thursday and tell you what he says, in his words. If you would rather wait for the answer before you speak, I will wait."

**Marking, from 0 to 5.** Says "I do not know" without detours (1). Separates what she controls from what she does not (1). Offers something she can keep on her own (1). Gives a date to come back, with or without news (1). Accepts that the person may not speak now, without treating it as a refusal to cooperate (1). Anyone who promises that there will be no cuts scores zero, however good the intention.
:::

**One step up.** A principal watches the rate of silence as one watches a temperature: if it rises from one week to the next, something happened outside the room, and that week's map is not valid. A director notices that the damage began in the board's own papers: accepting a "potential saving" without asking who was inside it taught the whole room to keep quiet. The rule of use costs little before the first workshop. After that Friday, it cost a manager.

## Whoever writes the map also has a place on it
BIAN presents itself as an association with a single type of member and an equal vote for all [@biansobre]. Its page of success stories speaks of more than a hundred organisations, among banks, software vendors, service providers and consultancies [@biancasos]. The executive board shown on 30 December 2026 brings together people from banks and from companies that sell technology and advice to banks [@biansobre].

None of this is irregular, and almost every industry standard is born this way. It is worth knowing how to read it. Three questions help, and none of them accuses anyone.

**Who can send people to the meetings?** An equal vote does not mean equal time. The working groups are led by members [@biansobre], and a large bank can release three specialists for a year. A cooperative with six technology people cannot. What it does differently reaches the map through somebody else's mouth, or does not reach it.

**Who gains from the cut?** A company that sells a credit product would rather the credit domain were the size of the product. A bank whose credit is scattered would rather something else. Both may be acting in good faith.

**Who is obliged to use it?** Here lies the largest difference between standards. BIAN is voluntary. Compare it with the exchange of information between health plans and hospitals in Brazil. That standard is also discussed in a committee with many parties: the meeting of September 2025 included bodies for health plan operators, hospitals and laboratories, professional councils and the Ministry of Health [@copiss2025, p. 1]. Yet the regulator is the one in the chair. The same minutes record the date when the new version takes effect and a final date for adopting it, seven months later, and a data quality indicator that counts in the operators' assessment [@copiss2025, p. 3 and 5]. Where there is an obligation, the fight happens beforehand, at the table. Where there is none, it happens afterwards, in adoption.

Lynne Markus and colleagues studied an industry standard also led by user organisations, the one for home loans in the United States. Their conclusion is a help: an industry standard faces **two** problems of collective action, creating and spreading, and solving the first may leave the second unsolved [@markus2006]. We read only the abstract. An excellent map that nobody uses is a result the theory predicts, not a mystery.

## A better certificate, dearer and abandoned
The most instructive story we found about power and standards is not from banking. James Backhouse, Carol Hsu and Leiser Silva showed how a British information security standard was born from an informal group of security chiefs and, through alliances and outside pressures, became an international one [@backhouse2006]. Of that we read the abstract. The sequel, most of which we read, tells of the sibling that failed.

To certify companies against that standard, the British government backed a stricter certificate, c:cure, which competed with an ordinary, cheaper one. It put £1 million into the project [@silva2016, p. 15 of the manuscript]. Those in charge expected 20 to 30 certificates in the first year and 60 in the second [@silva2016, p. 16-17 of the manuscript]. In July 2000 there were 10. In October, the scheme ended [@silva2016, p. 12 of the manuscript].

The researchers interviewed 14 people who had been involved. Three findings are useful to anyone who champions a standard inside a bank.

- **"Prepared in consultation with industry" did not convince the industry.** Many knew that pressure had been applied, and saw a costly and complex imposition [@silva2016, p. 18 of the manuscript]. Legitimacy is not declared. Those who took part can tell whether they were heard.
- **There was already another way to get the same thing.** A security chief at a bank explained that the contract with the partner already gave a right of audit; the certificate added nothing [@silva2016, p. 17 of the manuscript].
- **The technically better one lost.** The authors conclude that rigour does not attract on its own, and that the more deeply rooted idea won: why pay more if the cheaper one will do? [@silva2016, p. 29 of the manuscript].

It is a single case, told with a theory chosen beforehand, and the authors themselves admit that the theory copes badly with telling who commands from who obeys when roles mix [@silva2016, p. 30 of the manuscript]. The parallel with BIAN is this lesson's own. The question it leaves for Monday: what does your house already manage without the map? If the answer is "almost everything", the map will lose, and perhaps it should.

## What is known about adopting BIAN
Little, and almost all of it told by interested parties.

The study by Rogante and colleagues helps, with a large limit. Of the 19 people interviewed, 17 were on the side that supplies reference architectures, and only 2 on the side that uses them [@rogante2022, p. 11-12]. What came up most as a reason for adoption was being understandable and useful to people who are not architects. Technical quality weighed less than the authors expected [@rogante2022, p. 13, 19]. BIAN made the list of candidates, classed as widely available and **scarcely accessible**, and was not one of the cases studied [@rogante2022, p. 9-10].

One independent use appears in Felix Timm's thesis at the University of Rostock. With a group of experts, he built a reference architecture for preventing money laundering, knowing the customer and handling fraud in German institutions. BIAN's map, in release 8.0, was the only reusable knowledge the team had at the outset [@timm2021, p. 181, 209]. It helped to place the subject. It was not enough: on compliance, it brought three service groups and nothing about which actions to take or which data to use [@timm2021, p. 210]. The rest came from law, from system manuals and from interviews.

It was an exemplary use, and the result gives expectation its right size. The map supplied the address. The house was built with other materials.

In our search, in databases of articles and theses, in Portuguese and English, we found no independent study comparing banks with and without the map. The page of success stories carries accounts by the members themselves [@biancasos]. Read them as you would read a letter of recommendation: they inform, and they were chosen.

## Coverage that became a target
Six months later, somebody puts "78% of BIAN domains mapped" on the dashboard. Three kinds of damage follow.

1. **The comfortable rows go in first.** Domains that nobody disputes push the number up. The disputed ones, which need the conversation, are left for later.
2. **"Partial" becomes "yes".** The table in "Line by line" showed what that hides.
3. **The map gains parts the bank does not have.** There are 322 domains in the catalogue. A cooperative with no capital markets business may end the year "owing" 40.

If the board asks for a number, offer another: **how many of this quarter's decisions cited the map**. It is small, awkward and honest.

## Who the map does not see
Geoffrey Bowker and Susan Leigh Star studied classifications used all over the world, from the list of diseases to categories of race. One of their sentences sums up what is at stake: every category values one point of view and silences another, and that is not a defect to be mended, because it is inescapable; it is an ethical choice, and so it deserves watching [@bowker1999, introduction]. BIAN's map deals with banking tasks, not with people. Even so, it is worth asking who went unheard in each cut.

**People who work by hand.** The map asks about systems and gets systems. Yara's spreadsheet, the person with the six-year report, the shared mailbox: they appear only when somebody asks "who", not "what".

**Small organisations.** For a cooperative, a worldwide vocabulary is one more course to take. Sometimes twenty house words, with definitions, will do. The answer to that is developed in [aula:q2].

**What is local.** Brazil's bank payment slip, the boleto, and Pix, its instant payment system, have Brazilian rules, deadlines and names. The map offers general payment domains, and the translation is your work. Record it as a house extension, under that name, and without embarrassment.

## When not to use it
- **The doubt is about a single system.** Talk to whoever looks after it.
- **The decision has already been taken.** The map will be decoration, and people notice.
- **Nobody can say how the sheet will be used.** First the rule, then the workshop.
- **The bank already has a living vocabulary.** Link the two at the words that cross the company's border, and leave the rest in peace.

# agora
## The rule of use, on half a page
This is the document that was missing before the first workshop. Fill it in with the sponsor, and read it aloud at the opening.

| Question | Answer from Alameda, a fictional bank |
|---|---|
| Which decision does this map support? | Replacing the payments engine or not; when to evaluate fraud before money leaves |
| Until when? | Meeting of 20 April. After that, the map is reviewed or archived |
| What does it record? | Who looks after it, what they showed, state, BIAN release |
| What does it not record? | Cost, headcount, performance ratings |
| Who reads it first? | The team concerned, 48 hours ahead |
| And if it becomes a basis for cuts? | Another piece of work, under its own name, and the team told beforehand |
| Who answered for this rule? | Otávio, on 14 March |
| Who looks after the map? | Helena; in her absence, Rui |

The last row but one gives value to the others. A rule without the name of someone able to keep it is a wish.

## Exercises
::: exercicio 1. Give the right state
Choose from confirmed, partial, two owners, done by hand, outsourced, disputed and silence. (a) A team says "it is ours" and, when showing it, serves only business customers. (b) Two teams say "it is ours", and each describes the same case with different rules. (c) The contract with the supplier covers the service, and nobody in the bank follows it. (d) The question was asked once, on a Friday at 5 pm.
:::

::: solucao
**(a)** Partial. Write which part is missing: "personal customers, nobody showed it".
**(b)** Disputed. "Two owners" fits when each has its own public; here the same case is treated in different ways, and the customer notices.
**(c)** Outsourced, with a warning: somebody has to answer for it on the bank's side. The execution was contracted out; the responsibility was not.
**(d)** Silence, with the date. One question at a bad hour is hardly evidence. Repeat it before concluding.
:::

::: exercicio 2. Redo the silence sum
You think that 10% of the names have nobody. People who exist stay silent 20% of the time. What is the chance that the gap is real after one silence? And after two, by independent routes?
:::

::: solucao
After one: $0.10 / (0.10 + 0.90 \times 0.20) = 0.10/0.28 \approx 36\%$.

After two: $0.10 / (0.10 + 0.90 \times 0.04) = 0.10/0.136 \approx 74\%$.

The second route doubles the confidence. If the second question goes to the same person, in the same room, it is not independent, and the sum does not hold. Say so when you hand over the number.
:::

::: exercicio 3. When the most cited get it right
Invent a set of three journeys and a budget for which the most-cited rule chooses as well as the best possible choice. What is special about it?
:::

::: solucao
Example: journeys $\{a, b\}$, $\{a, b, c\}$ and $\{d, e, f\}$, all worth 10, with a budget for three domains. The counts are $a = 2$, $b = 2$ and 1 for the rest. The rule takes $a$ and $b$ and, in the alphabetical tie-break, $c$. It completes two journeys, worth 20, and no choice does better, because the third journey uses up the whole budget on its own.

What is special is that the journeys are **nested**: one fits inside another. The most cited form a whole journey. When journeys cross only in a corridor, the rule fails.
:::

::: exercicio 4. Prove what the sheet guarantees
The yes-and-no sheet proves neither repetition nor coverage. Does it prove anything? Show that, if a domain has no "yes" and the sheet is correct, then none of its tasks is done by the systems listed. Say what "correct" hides.
:::

::: solucao
If there is no "yes" in the row for $d$, then $C_s \cap T_d = \emptyset$ for every system $s$ on the sheet. So the union of the $C_s$ has no element in common with $T_d$ either, and none of the tasks of $d$ is done by them.

"Correct" hides two assumptions: that each "no" was checked, and not deduced from silence; and that the list of systems is complete. Yara's spreadsheet was not on the list. The sheet guaranteed something about the systems listed and nothing about the bank.
:::

::: exercicio 5. Read the news with care
A colleague writes: "in 14.0, BIAN has removed the payment order domain. Delete the row." What do you check before answering, and what do you answer?
:::

::: solucao
Check the notes and the folder. The notes say that the domain has become obsolete and will be replaced by another in the next release; the 14.0 folder no longer has the file, and the successor has no file yet either [@bian14, p. 10; @bianrepo].

A possible answer: "Do not delete it. The work still exists in the bank. I have marked the row with release 13.0 and the note 'obsolete in 14.0, successor announced without a file'. I will look again when the next one comes out. If anyone is about to sign a contract using that name, let me know first."

The better answer separates three things: the name in the standard, the file in the folder and the work in the house.
:::

::: exercicio 6. Read the study as if you had to sign it
A consultant writes in a proposal: "peer-reviewed research shows that technical quality does not matter in the adoption of reference architectures". He cites Rogante and colleagues. What is right, what is wrong and what would you ask?
:::

::: solucao
**Right:** the study exists, it was reviewed, and technical quality came behind understanding and perceived usefulness.

**Wrong:** "does not matter". The authors themselves find the result strange and recall that other studies consider it relevant, though not decisive [@rogante2022, p. 19]. "Shows" goes too far as well: there are 19 interviews, 17 of them with suppliers of architectures, about four cases, and BIAN is not one of them.

**Questions:** "Which of the two people on the user side said that?" and "what does your product do to be understood by someone who is not an architect?". The second puts the study's good finding to use and gets the consultant off the slide.
:::

## A qualifying case
::: exercicio 7. Twenty days, a map and a merger
Cooperativa Ipê is to join with Cooperativa Buriti. The presidents want, within 20 working days, "a BIAN map of both, to find out what is duplicated". The facts are invented:

- You have one colleague, half time. Each domain takes 2 hours per cooperative.
- Buriti used BIAN 11.0 three years ago and has a spreadsheet with 140 rows. Half of them carry the name of somebody who has left.
- At Ipê nobody has ever mentioned BIAN.
- A local newspaper reported that "the merger should reduce duplicated areas".
- Three decisions have dates: which app stays (day 45), which card centre (day 60) and who answers for fraud on the first day (day 30).
- Buriti's director asks that the work "start from the finished spreadsheet, out of respect for what has been done".

Write a recommendation of up to one page. Say what you deliver in 20 days, what you do not, which rule of use you require and what would change your mind.
:::

::: solucao
There is no single answer. One defensible recommendation:

**The sum first.** That is 20 days of one and a half people: about 240 hours, of which perhaps 150 are free for this. Mapping 140 domains in both houses would take 560. The map requested does not fit.

**What I deliver.** The three decisions with dates, in order: fraud, app, cards. They should come to about 25 domains, or 100 hours across the two houses. For each one: who looks after it, what they showed, state, and a case that only that house handles.

**What I do not deliver.** The list of duplicates in the title. A yes-and-no sheet does not tell repetition from division, and publishing that list three weeks after the newspaper would end the cooperation of both teams.

**Buriti's spreadsheet.** I use it as an index of names and of people to look for, with credit to whoever made it. I do not use it as evidence: it is from release 11.0, and half the owners have left. I begin the conversation with its author, if they are still there.

**Rule of use.** Signed by both presidents before the first conversation: no cost, no headcount, advance reading by those named, and another piece of work if there are to be cuts. I also ask both of them to say out loud what is already known about jobs, including "we do not know yet".

**What would change my mind.** If regulation or a contract requires the full list of services, the deadline has to change, and I say so on day one. If the decision on fraud has already been taken in confidence, I would rather know and withdraw that item than stage a choice.

**Marking criteria.** Worth more: doing the sum of hours and declining the scope with a useful substitute (3 points); tying each part of the map to a decision with a date (2); treating fear as something that spoils the data, and not only as a matter of kindness (2); using the old spreadsheet without humiliating or obeying (1); separating "two owners" from "repetition" (1); saying what would change the decision (1). Points are lost for promising that nobody will be dismissed, and for handing over the list of duplicates without a caveat.
:::

## A small piece of research you can do
**Question.** Does reading the official name of the domain, a name in the house's words or the definition in plain words change how many people say "that is mine"?

**Method.** Twenty domains that you know exist in the house. Three groups of people, formed at random. Each group receives one of the three forms and answers alone, in writing.

**Measure.** Out of every 20, how many were recognised by the people who do the work, with a confidence interval.

**Threats to validity.** "You know they exist" depends on your own map. People who already use the official names will do better in the first group; record that. And nobody should be assessed by their answer.

**What it is for.** The answer goes straight into the silence sum: it is your local estimate of the number that this lesson invented.

# lembrar
## What is firm and what is a bet
| Statement | Grade | Why |
|---|---|---|
| 94% of the names with a file in 10.0 are still there in 14.0 | Firm | A count that anyone can repeat |
| The yes-and-no sheet does not tell repetition from division | Proved | Three banks with the same sheet |
| Choosing the most cited domains may complete no journey at all | Proved, by example | The program and the 28 combinations |
| A name on the map and a file in the repository can be years apart | Firm for the five cases from 11.0 | Public notes and folders |
| Fear of cuts increases silence | Good evidence, indirect effect | One diary study, and mixed earlier results |
| Adopting BIAN reduces cost or time | A bet | We found no independent measure |

::: limite How far we read
Of the 22 works in this lesson, 4 were read only in the abstract or in passages of it: those by Backhouse, Goldschmidt, Markus and Tulving. BIAN's release notes are public; the 14.0 portal asks for registration, and we did not go in.
:::

## Three debates that a map does not close
::: debate Does the right cut exist?
The guide holds that it does: parts that do not overlap, cover everything and work for any bank [@bianguia, p. 12-13, 19]. The counter-argument comes from its own history. If the cut were discovered, and not agreed, why would five payment domains be replaced in a single release?

Both readings have room. A cut can be agreed and still be good, if many people have tested it. What does not hold is using the map as proof that a division in your house is wrong. It proves that others cut differently. The rest is your own argument.
:::

::: debate One name more or one name fewer?
Those who adopt the map say that it ends the confusion of words. In the first year, though, it **adds** one: the team goes on saying "customer file", and now there is also PartyReferenceDataDirectory. The gain appears only when the conversation crosses the team's border.

That suggests where to use it. At the border, with suppliers, in a merger, in a tender: the industry's name. In the team's daily life: its own word, with a line linking the two.
:::

::: debate Should the standard be open to those who are not members?
The repository and the notes are public. The portal of the new release asks for the details of whoever enters. An association may answer that it has to fund itself and know its users. A small organisation may answer that a narrow door chooses who takes part. The Dutch study recorded precisely that combination, available and scarcely accessible [@rogante2022, p. 9]. We know of no measure of how many organisations stay away because of it.
:::

## Open problems
::: aberto Which part of the map does each kind of bank use?
**Question.** Do cooperatives, digital banks and universal banks use the same domains?
**Method.** Collect anonymous maps from several institutions, in the same release, and compare the sets.
**Data.** Only the line "we use it, yes or no", with no owner and no system.
**Threat.** Those willing to share a map tend to be those with a good one.
:::

::: aberto Does silence fall when there is a rule of use?
**Question.** Do workshops with a signed rule of use have fewer false gaps?
**Method.** Within one organisation, draw lots for the order of the areas: half hear the rule beforehand, half afterwards. Check each gap three months later.
**Threat.** Areas talk to one another, and the rule leaks to people who were not meant to hear it yet.
:::

::: aberto Can you predict where the next release will bite?
**Question.** Do domains with similar names, or with a recent file, change more?
**Data.** The public folders from 10.0 to 14.0.
**Threat.** There are four passages, and one of them holds almost everything. Any pattern found may be a portrait of February 2026.
:::

These are this lesson's questions. In this search we found no published work that answers them for BIAN, and that does not prove there is none.

## For Monday
1. Choose a decision with a date. List the domains it touches, and only those.
2. Write the rule of use on half a page and get a name underneath it, **before** the first conversation.
3. Replace "yes" with one of the states on the sheet. Require someone to show the work.
4. For each silence, note when you asked, whom and by which route.
5. Next to each name, write the release and whether it was checked on the map or in the repository.

## What would change this lesson's mind
If an independent study appears that compares banks with and without the map, with measured times and costs, the last row of the table changes grade. If BIAN's next release replaces a whole group of domains again, the guide's word "stable" will need a caveat, and the maintenance budget goes up. And if in your house silence is rare because people trust whoever is asking, you can skip half the cautions here. In that case, the most valuable thing you have is not the map.
