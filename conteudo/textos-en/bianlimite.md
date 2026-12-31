# ideia
## A reference decides when it does not leave two answers standing
The first pass taught you to ask "if I open this source, will I find this?". That question catches the wrong citation. A finer one is missing: when the source does speak about the subject, does it **decide**, or does it only **limit**?

Think of everything Banco Alameda could build to receive a payment. There are many designs. A reference crosses some of them out. What remains may still give different answers to the same question.

::: definicao Decide, limit and stay silent
Let $D$ be the set of designs under study and $R$ the part of them that respects a reference, with at least one design in it. Let $q$ be a question that every design answers, for example "in how many services?".

The reference **decides** $q$ when every design in $R$ gives the same answer. It is **silent** on $q$ when every answer possible in $D$ still appears in $R$. It **limits** in the cases between: it crosses out some answers and leaves two or more.
:::

Applied to the example: BIAN decides that the domain's name is `PaymentRail` in release 14.0. It is silent on the 2 seconds. And the bank's deadline, which is no reference at all, limits the number of services without choosing one.

The definition takes the subject out of the realm of opinion. Whoever says "BIAN requires it" is making a claim that can be tested: **show me two designs that respect BIAN and answer differently**. If they exist, it does not require it. The definition is this lesson's own, and the proof of what it lets you conclude is in "Line by line".

## The guide itself lists what it leaves open
The best argument against "it is in BIAN" is usually BIAN. The 2020 guide is frank about its limits. We read the parts that deal with them and put them in one table, in our own words.

| Question | What the guide says | Page | Effect |
|---|---|---|---|
| What responsibility is this, and what is it called? | Each domain covers a function repeated in no other | 12 | Decides, for those who adopt the map |
| May a lookup change the record? | No, in no respect | 37 | Decides |
| Is the answer immediate or slow? | Both are possible | 37 | Silent |
| Which protocol, and in what order do they talk? | Nothing is presumed | 37 | Silent |
| What format does the customer's identifier have? | It may be a sector standard or a key of your own | 44 | Silent |
| What happens on errors? | Left to the builder | 57 and 80 | Silent |
| What performance and what security? | Not part of the conceptual description | 80 | Silent |
| Which domains live in the same application? | It depends on so many factors that prescribing is hard | 85 and 86 | Silent |
| Centralise, or repeat by country? | There are two patterns, depending on the situation | 85 | Limits |
| May two domains share storage? | It can happen, with controlled access | 97 | Silent |
| Are the published scenarios mandatory? | They are examples, outside the formal standard | 26 | No obligation |

Source: [@bianguia], on the pages in the table; the "effect" column is the lesson's reading. The guide is six years old, and release 14.0 is from 2026. The release notes change names and operations, and we found no promise in them to decide these questions [@bian14].

Look at the second row. BIAN does decide one thing about **behaviour**: looking up does not alter. Anyone who sums up this lesson as "BIAN only gives names" errs in the other direction. The safe path is to open the page, every time.

## Four tools of different kinds
The four references look like siblings because they appear on the same slide. They answer different kinds of question, and mixing up the kinds is the origin of almost every quarrel about "which one to use".

| Reference | Kind | Who wrote the content | What changes from one bank to another |
|---|---|---|---|
| BIAN | A model of the sector's content | The association and its members | Which domains to use and how to group them |
| DDD | A way of modelling with people who know the business | Your team, in conversation | Everything: the language is local |
| C4 | A way of drawing what runs and what stores | Whoever maintains the system | The whole drawing |
| TOGAF | A way of working and a list of deliverables | The organisation that adapts it | The steps kept and what they are called |

Only the first row arrives filled in. The other three are **ways of asking**. Eric Evans defines the bounded context as the description of a boundary, usually a subsystem or the work of one team, within which a model applies [@evans2015, p. vi]. Simon Brown defines the container as something that has to be running for the system to work [@c4container]. Neither sentence says where Alameda's boundary lies or how many programs it runs.

TOGAF does the same on a larger scale. It describes itself as a generic framework, to be adapted to each organisation, and accepts that its deliverables may be replaced by more specific ones from another reference [@togaf10, section 3.15]. The BIAN guide offers the bridge from the other side: it compares the Service Domain to TOGAF's solution building blocks [@bianguia, p. 13]. In 2013 the two organisations published a joint paper on using method from one and content from the other [@opengroup2013]. So it has been said by those who write them: **content and method add up**.

```svg alt="Four boxes. BIAN is filled with colour, with ready-made content. DDD, C4 and TOGAF are empty: ways of asking, of drawing and of working" legenda="Read the coloured column. Only BIAN brings sector content already written; the other three are ways of working that wait for the house's own content."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">What each one delivers</text><rect x="12" y="44" width="112" height="46" rx="9" fill="#6aaeff" fill-opacity="1" stroke="#6aaeff" stroke-width="2.5"/><text x="68" y="73" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">BIAN</text><text x="138" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">ready-made content</text><text x="138" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">names and responsibilities</text><rect x="12" y="102" width="112" height="46" rx="9" fill="#34d399" fill-opacity="0" stroke="#34d399" stroke-width="2.5"/><text x="68" y="131" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">DDD</text><text x="138" y="122" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">a way of asking</text><text x="138" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">the boundary comes from talk</text><rect x="12" y="160" width="112" height="46" rx="9" fill="#c084fc" fill-opacity="0" stroke="#c084fc" stroke-width="2.5"/><text x="68" y="189" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">C4</text><text x="138" y="180" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">a way of drawing</text><text x="138" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">the maintainers fill it in</text><rect x="12" y="218" width="112" height="46" rx="9" fill="#facc15" fill-opacity="0" stroke="#facc15" stroke-width="2.5"/><text x="68" y="247" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">TOGAF</text><text x="138" y="238" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">a way of working</text><text x="138" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">the house adapts the steps</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#a9b7c6">Solid: arrives filled in. Empty: you fill it in.</text></svg>
```

## The file that answers for DDD without having asked
Here the story gets more interesting. Since release 12.0, BIAN's public repository has carried two families of files. One uses the association's own object model. The other is extended with ISO 20022 and **annotated for DDD** [@bianrepo].

We opened the 258 REST files of the second family, in release 14.0. The same phrase appears in the description of all 258: this Service Domain is also a *Bounded Context*. Each part of the control record is marked as an *Aggregate*, and each operation as a *Service*. There are exactly 1,000 annotated aggregates, with a median of 4 per file. The count is the lesson's, made on 30 December 2026 [@bianrepo].

So does BIAN decide the DDD boundary? Read the label with Evans's definition beside it. He tells you to set the boundary in terms of how teams are organised, how parts of the application use the model, and physical forms such as code bases and database schemas [@evans2015, p. 2]. A file published in Frankfurt does not know Alameda's teams, or its code bases, or its schemas. The label may be a good **first guess**. It cannot be the finding.

There is a second reason, to do with information. A label exists to tell things apart. If every item carries the same one, it separates nothing from anything. Knowing that `FraudEvaluation` was annotated as a context tells you nothing that is not also true of the other 257. The question that matters to the team is untouched: do Alameda's fraud people and Alameda's ordering people use the word "payment" in the same sense?

Vlad Khononov supplies the missing ruler. The bounded context is the **widest** boundary that still protects a coherent model; the microservice is the **narrowest** that still stands up. Every microservice fits in a context, and not every context is a microservice [@khononov2021, p. 226 and 231]. At the start, he suggests erring on the wide side, because changing a logical boundary costs less than changing a physical one [@khononov2021, p. 161]. It is a book of practice, not an experiment. The advice contradicts anyone who reads the file's annotation as "258 contexts, therefore 258 services".

## An idea thirty years old: building the method out of pieces
Combining references has a name in research. **Situational method engineering** was born in the 1990s out of a similar problem: no method fitted any project whole. The proposal was to break methods into pieces kept in a store and to assemble, in-house, the method for each situation.

Brian Henderson-Sellers and Jolita Ralyté, in a review of the field, distinguish two sizes of piece. The **fragment** is a single element, of process or of product. The **chunk** joins a piece of process with the product it generates [@hendersonsellers2010, p. 427]. The distinction explains a common defect. If Alameda takes only the drawing of the phases from TOGAF, it has taken process without product. If it takes only the list of domains from BIAN, it has taken product without process: it has the names and does not know who decides to use them.

The same authors record the field's weakness: back in the 1990s people were already lamenting the lack of empirical data, and what came later was mostly case studies [@hendersonsellers2010, p. 429]. Keep that for "Break it on purpose". Assembling from pieces is common practice and well described. That one assembly gives a **better result** than another is a separate claim.

## What belongs to the neighbouring lessons
Separating the three lenses and tying a part to each is the subject of [aula:lentes]. Finding the boundary with the team is in [aula:contexto2]. The levels of the drawing are in [aula:c4], and how many boxes run, in [aula:c4cont]. The TOGAF cycle belongs to [aula:togaf], and removing steps without losing protection, to [aula:tailoring]. The price of splitting into services is in [aula:micro]. The twelve decisions missing from **one** operation were counted in [aula:bianapi]. Holding a supplier to alignment is in [aula:contratobian]. What stays here is the join: who answers what, what happens when two references speak together and what to do when none does.

# imagine
## The guide gets the subject right and misleads about the size of the silence
The travel bag gets two things right. Each object solves a part, and the budget comes in none of them. It also gets the gesture right: opening the guide, together, instead of arguing from memory.

It misleads in three places. **First**, it makes what is missing look small, a note beside the bag. At work, the part outside is the larger one: in the table in the idea, the guide was silent on seven of the eleven questions. **Second**, the objects in the bag do not quarrel. A map never contradicts a phrase book. Two architecture references can contradict each other, and a BIAN file already carries a DDD label. **Third**, on a trip everyone gains if the hotel is good. In a bank, the phrase "it is in the guide" sometimes protects someone. Whoever erases it touches that person, and the bag does not show this.

Use the image to introduce the idea. Swap it for the question "what other design would also respect this guide?" when the decision is a serious one.

# preveja
## "If the guide is silent, we are free"
This is the most common prediction after the first pass, and half of it is right. The silence of **one** reference obliges nobody to anything. But nobody decides with a single reference.

Try it. Alameda is discussing what to do if the outside channel stops. There are three designs: keep the requests in a queue, hire a second channel or do nothing. The bank's continuity rule says: "an accepted request is not lost". It accepts the queue and the second channel, and is silent on which. The budget says: "there is no money for another contract". It accepts the queue and doing nothing, and is silent as well. Anyone who has read the two rules separately answers "neither tells us to use a queue", and is right.

The two together do. Only the queue respects both. **Two silences can add up to a decision.** The proof is in the next part. The practical consequence is modest and useful: before you write "our choice", cross the constraints. Sometimes the choice has already been made by two people who have never spoken.

## "More references, more safety"
Quoting four standards instead of one looks four times as solid. Consider what each one adds. If the second says the same as the first, it added nothing. If it is silent, the same. If it restricts, the space shrank, and that may be good or bad. If it contradicts, the space is **empty**: no design will do.

An empty set of designs has an uncomfortable property. Since it holds no counterexample, any sentence about "every design that respects the rules" becomes true. Those who want the queue prove that the rules demand the queue. Those who do not, prove the opposite. That is why the definition asked for at least one design in $R$. When two references clash, the way out is not to quote a third. It is for someone with the authority to say which one holds, and to write it down.

## "It is the industry standard"
Ícaro used the phrase to defend the queue. It mixes three claims, and each needs a different proof.

| The phrase means | What would support it |
|---|---|
| A document of the sector demands it | The page in the document |
| Most people do it this way | A survey with its sample described |
| People I respect recommend it | Their names and the reason they gave |

All three are legitimate. The defect lies in using the force of the first for a belief of the third kind. Steven Greenberg showed how far this goes. He mapped 242 papers and 675 citations around a biomedical hypothesis and found papers with no data at all that amplified the belief, contrary results that were seldom cited, and hypothesis that turned into fact **through citation alone** [@greenberg2009]. It was science, with peer review. A decision sheet does not have even that. The study is from one field of medicine, and the step to architecture is ours.

## Before you go on, risk a number
Six domains, the demand that none be split and freedom to group them as you like. How many different designs respect BIAN? Write down a guess. Almost everyone writes something between 6 and 40. The answer opens the next part.

# rodar
## BIAN leaves 203 designs standing
Go back to the six domains of the payment journey. BIAN asks each to be a whole responsibility. It does not say which of them live together. So every way of dividing six items into groups respects the guide. There are 203. A neighbouring lesson reaches the same number by another road, by looking at what falls together: [aula:c4cont].

The program below lists all 203 and adds, one by one, facts that only Alameda knows. The facts are invented. Swap them for your own.

```python rodar
def group(items):
    """Every way of putting the items into services."""
    if not items:
        return [[]]
    first, *rest = items
    result = []
    for groups in group(rest):
        result.append([[first], *groups])
        for i, g in enumerate(groups):
            new = [first, *g]
            result.append([*groups[:i], new, *groups[i + 1 :]])
    return result


def together(design, a, b):
    return any(a in g and b in g for g in design)


def keep(designs, holds):
    return [d for d in designs if holds(d)]


domains = "access account order fraud position rail".split()
designs = group(domains)
print("BIAN gives the names. Left:", len(designs))

facts = [
    ("deadline: up to 4 calls in a row", lambda d: len(d) <= 4),
    ("account and position change together", lambda d: together(d, "account", "position")),
    ("access belongs to another team", lambda d: ["access"] in d),
    ("the team looks after up to 3", lambda d: len(d) <= 3),
]
for name, holds in facts:
    designs = keep(designs, holds)
    print(f"{name}: {len(designs)} left")

alone = [d for d in designs if ["fraud"] in d]
print("with fraud on its own:", len(alone))
for d in alone:
    print(" | ".join(" + ".join(g) for g in d))
```

Read the output as a funnel. The respected name, on its own, left 203 answers. The deadline removed only 16. The hardest worker was a fact with no glamour: account and position change together. It brought the total down from 187 to 51. The bank's four facts left eight designs, and the three-service sheet from the first pass is one of them.

```svg alt="Five shrinking bars: 203 designs with BIAN alone, 187 with the deadline, 51 with account and position together, 14 with access separate and 8 with the team's limit" legenda="From top to bottom, each bar adds one fact about the bank. The biggest cut comes between the second and the third. The numbers are the program's."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Designs that still fit</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">BIAN alone</text><rect x="12" y="66" width="300" height="18" rx="4" fill="#6aaeff"/><text x="322" y="81" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">203</text><text x="12" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">+ deadline: up to 4 calls</text><rect x="12" y="116" width="276" height="18" rx="4" fill="#34d399"/><text x="298.355" y="131" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">187</text><text x="12" y="158" font-size="15" text-anchor="start" fill="#a9b7c6">+ account and position change together</text><rect x="12" y="166" width="75" height="18" rx="4" fill="#34d399"/><text x="97.3695" y="181" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">51</text><text x="12" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">+ access belongs to another team</text><rect x="12" y="216" width="21" height="18" rx="4" fill="#34d399"/><text x="42.6897" y="231" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">14</text><text x="12" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">+ the team looks after up to 3</text><rect x="12" y="266" width="12" height="18" rx="4" fill="#facc15"/><text x="33.8227" y="281" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">8</text></svg>
```

Two lessons follow. The first: **the right question in a review is seldom "what does the standard say?"**. It is "which fact of ours cuts the most?". The second is on the last line. If someone demands that fraud run alone, **one** design is left, and in it the account and the payments sit in the same service. Few people would expect that. The demand looked small, and it decided the rest.

::: limite What the funnel does not prove
The model accepts or refuses, with nothing in between. "The team looks after up to three" is an opinion with a number in it, and changing it to four changes the result. The deadline assumes calls in a row at a fixed 25 milliseconds. In parallel, the sum is another. And being the only design left does not make a design good: it makes it the only one that respects what you wrote. If it looks bad, suspect one of the facts.
:::

## A decision with three owners, from request to sheet
The corrected sheet said "the bank's choice, with reason, owner and date". The whole form is still to be seen. The decision is now a different one: **where to keep the balance a person sees after paying**. Read the right-hand column before the middle one.

| Part of the decision | What was written down | Where it came from |
|---|---|---|
| Names | `CurrentAccount` and `PositionKeeping`, release 14.0 | BIAN |
| Does looking up the balance alter anything? | No | BIAN, 2020 guide, p. 37 |
| What does "balance" mean? | For the account: available now. For the position: the sum of the entries | Conversation with both teams, 12 May |
| One model or two? | One context, with two different words for the two balances | The teams, after three examples that gave different figures |
| What runs | One service and one database | The bank's choice, shown in a C4 drawing. Reason: the two change in the same act |
| Who approves | The owner of the current account; architecture consulted | The bank's own rite, inspired by TOGAF |
| How late may the balance be? | Zero for whoever paid a moment ago; up to 1 minute on the statement | The bank's choice. Reason: 214 calls in April asking whether the Pix had gone |
| When to review | When the position needs its own pace of release, or on 30 November | The bank's choice |

The numbers are invented; Pix is Brazil's instant payment system. Count the origins: two rows come from BIAN, two from conversation, one from the rite and three are signed choices. C4 does not appear as an origin: it showed the choice and did not make it. The proportion is typical of the exercise, and not a statistic.

The most valuable row is the third. BIAN separates the two domains, and the label in the file would say "two contexts". The teams found that they were using one word for different things, and that they had to change both in the same act. They settled on one context and two words. Another bank, with teams in different cities, might settle on two. Both would respect the guide.

## The order in which you ask changes what you find
The four references have no compulsory order. The order you choose, though, decides who speaks first, and whoever speaks first usually fixes the vocabulary.

| Start with | You gain | You run the risk of |
|---|---|---|
| BIAN | A ready list, comparable with suppliers and other banks | Designing a generic bank |
| A DDD conversation | What is peculiar to the house appears early | Giving a local name to something the sector has already named |
| A drawing of what runs | Feet on the ground: what exists today | Calling accumulated accident an architecture |
| An approval rite | Clear sponsorship and authority | Three months of documents without a decision |

Alameda learned to start from **the decision that is stuck** and to use the lens that frees it. If the quarrel is about a name, BIAN. If two areas use the same word and disagree, conversation. If nobody knows what falls together, a drawing. If everyone agrees and nothing moves, the rite.

Bank Albilad, in Saudi Arabia, reports a similar path. The bank already used TOGAF and ArchiMate and concluded that they look after method and notation, without bringing a map of banking services. It took BIAN for the content, alongside the others. Instead of cataloguing the whole bank, it began with four high-value journeys, and wrote a glossary between BIAN's terms and the local names of its products, keeping the differences small [@albilad2026, p. 2]. It is an account sent in for an award run by the association itself, with figures reported by the bank. It shows that the combination exists. It does not measure whether it was better than another.

## Ten working days to use all four without drowning anyone
The plan below is the lesson's proposal, for a team of six and **one** decision. The times are estimates, and the right-hand column is the one that prevents excess.

| Day | Work | Lens | Stop when |
|---|---|---|---|
| 1 | Write the decision in one sentence, and who will be affected | None | Someone from outside understands the sentence |
| 2 | Find the names of the domains involved, with the release | BIAN | There is a name for each responsibility, or "local" |
| 3 and 4 | Two conversations with real examples, one hard word at a time | DDD | Three examples in a row bring no surprise |
| 5 | Draw what runs today and the two alternatives | C4 | Whoever maintains it says "that is it" |
| 6 | Gather the house's facts: deadline, failures, team, money | None | Every fact has an origin |
| 7 | Cross sources and facts; look for clashes and redundancy | This lesson's ruler | The "together" field is filled in |
| 8 | Show it to those affected, before publishing | None | Corrections of fact are in |
| 9 | Decide, with whoever has the authority | A rite, TOGAF's or the house's | There is a signature |
| 10 | Publish the sheet and set the review | The rite | The date is in someone's diary |

Four of the days use no lens at all, or only the ruler. That surprises people who expected a method. It is the point of the lesson put into a calendar: the references help on days 2 to 5, 9 and 10. Days 1, 6 and 8 are yours.

## What the references delivered in another house
OTP, a Hungarian group with twelve banks, tells a story in which BIAN's limit shows through what it **did well**. In Serbia, the team mapped four modules of a 25-year-old system. Out came 77 domains, 23 of them present in more than one module [@otp2026, p. 2]. The map showed what the bank was building twice.

Now look in the account for who decided **what to do** about the 23. It was not the map. A consolidation queue was created, with priorities. Agreement between countries took local contacts, eight cross-group workshops and a shared evaluation kit. The board's attention came when a fit score entered the quarterly review that releases money [@otp2026, p. 2]. The group names four obstacles and says that none was technical.

It is the table of kinds at work. The sector's content produced a **list**. Turning a list into change took method, people and a budget.

# linhas
## Rows 1 to 4, reread with the ruler
Ícaro's sheet had four rows. The first pass marked two as right and two as wrong. With the definition of deciding, limiting and staying silent, each calls for its own treatment.

**Row 1, the name.** BIAN decides, with a condition that was missing: the **release**. `PaymentRail` exists in 14.0. In 13.0, the file was called `PaymentRailOperations` [@bianrepo]. Without the release, the same sentence is true for one reader and false for another.

**Row 2, the boundary.** DDD decides nothing here, and the sheet quoted it as if it did. It gave the way of finding. The team decided, in three conversations. The honest form is "decided by the team, using questions from DDD, notes attached".

**Row 3, the deadline.** The guide allows for an immediate answer and for a slow one [@bianguia, p. 37]. It is wholly silent. The right source is Benedita.

**Row 4, the queue.** The guide includes queues in a list of resources to consider, and imposes none of them [@bianguia, p. 87]. This is the treacherous case: the word **is** on the page. Whoever searches for "queue" will find it. Quoting a list of suggestions as if it were an order is a mistake that a word search does not catch. You have to read the verb in the sentence.

## Four verbs separate the order from the idea
Row 4 teaches a way of reading that works for any standard. Before you quote, copy onto the sheet the source's **verb**, and not its subject.

| The text says | Force | How to quote it |
|---|---|---|
| must, is mandatory | Decides or limits | "The standard demands..." |
| is recommended | Limits, with a justified way out | "We follow the recommendation" or "we depart from it because..." |
| may, consider, for example | Silent | "The idea came from...; the choice is ours" |
| does not deal with the subject | Silent | Do not quote it |

The BIAN guide separates its own levels. The formal standard is the domains and their operations; the scenarios and the screen drawings serve as illustration and may be changed by those who use them [@bianguia, p. 26]. To quote a published scenario as "the BIAN way to open an account" is to promote an example to a standard.

## What can be proved about joining references
The three statements that follow hold for any reference, and not only for these four. They use $D$, $R$ and $q$ from the definition.

::: teorema A decision taken stays taken
If reference $R$ decides $q$ with answer $a$, and $S$ is another reference such that $R \cap S$ has at least one design, then $R \cap S$ decides $q$ with the same answer $a$.
:::

::: demonstracao
Every design in $R \cap S$ is also a design in $R$. Every design in $R$ answers $a$. So every design in $R \cap S$ answers $a$. Since there is at least one, $R \cap S$ decides $q$, and the answer is $a$.
:::

In words: adding a reference never gives back a freedom that another took away. If one rule binds you, quoting a second does not release you. You are released only by changing the first or departing from it in writing.

::: teorema Two silences can add up to a decision
There exist $D$, $q$, $R$ and $S$ such that $R$ is silent on $q$, $S$ is silent on $q$, and $R \cap S$ decides $q$.
:::

::: demonstracao
Let $D$ be made of three designs: queue, second channel and nothing. Let $q$ be the question "does it use a queue?". The possible answers are yes and no. Take $R$ with queue and second channel: both yes and no appear in it, so $R$ is silent. Take $S$ with queue and nothing: both yes and no appear, so $S$ is silent. The intersection has a single design, the queue, and there the answer is yes. So $R \cap S$ decides.
:::

```svg alt="Two overlapping circles. The continuity one holds second channel and queue; the budget one holds queue and nothing. Only the queue is in both" legenda="Cover one circle at a time: two options remain. Uncover both and look at the middle."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><circle cx="150" cy="130" r="92" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="2.5"/><circle cx="250" cy="130" r="92" fill="#c084fc" fill-opacity=".18" stroke="#c084fc" stroke-width="2.5"/><text x="92" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">lose no request</text><text x="308" y="26" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">spend no more</text><text x="104" y="126" font-size="15" text-anchor="middle" fill="#e6edf3">second</text><text x="104" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">channel</text><text x="200" y="136" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">queue</text><text x="296" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">nothing</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">Each circle accepts two answers.</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">The two together accept one.</text></svg>
```

It is the example from "Predict", now with the certainty that it was no trick. The corollary matters to whoever reviews: checking the sources **one by one**, as Zuleica did, is necessary and not sufficient. You also have to ask what they say together.

::: teorema Opposite answers cannot be reconciled by quoting
If $R$ decides $q$ with answer $a$, and $S$ decides $q$ with an answer $b$ different from $a$, then no design respects both.
:::

::: demonstracao
Suppose there were a design in $R \cap S$. Being in $R$, it answers $a$. Being in $S$, it answers $b$. A design gives a single answer to $q$, and $a \neq b$. Contradiction. So $R \cap S$ is empty.
:::

The converse is false, and worth knowing. Two references can be incompatible without either deciding anything on its own: each limits from one side, and what is left over never meets. That clash is the hardest to find, because neither page looks guilty. Exercise 5 asks for an example.

::: limite Where the model is tidier than life
Standards contain vague sentences, and sometimes there is no telling whether a design respects them. The model assumes a clear answer, yes or no. It also assumes that $D$ was listed well. The best way out may be a fourth design nobody thought of. If the intersection turns out empty, look for a new design before you fight over the rule.
:::

## Which sources deserve to stay on the sheet
Ícaro's sheet sinned by quoting wrongly. The opposite defect exists, and is more elegant: quoting **too much**. A decision with seven sources looks solid, and the reader cannot tell which one bears the weight. If one falls tomorrow, does the decision fall with it?

::: definicao Minimal justification
A set of sources is a minimal justification of question $q$ when, together, they decide $q$, and when removing any one of them leaves $q$ open.
:::

::: teorema Every supported decision has a minimal justification inside
If a finite set of sources decides $q$, some subset of it is a minimal justification of $q$.
:::

::: demonstracao
Start with the whole set, which decides $q$. If there is a source whose removal still leaves $q$ decided, remove it and repeat. At each step the set loses an element, and it is finite, so the process stops. When it stops, the set still decides $q$, and no removal preserves the decision. That is the definition of a minimal justification.
:::

The proof is also a recipe for a review: cover one row of the sheet with your hand and ask whether the decision would still stand. If it does, that row is context, and not a reason.

The program does this with the six domains. This time there is a stronger security demand, invented: access and fraud run alone, each in its own service.

```python rodar
from itertools import combinations


def group(items):
    if not items:
        return [[]]
    a, *rest = items
    result = []
    for d in group(rest):
        result.append([{a}, *d])
        for i, g in enumerate(d):
            result.append([*d[:i], {a, *g}, *d[i + 1 :]])
    return result


D = group("access account order fraud position rail".split())
sources = {
    "BIAN": lambda d: True,
    "deadline": lambda d: len(d) <= 4,
    "transaction": lambda d: any({"account", "position"} <= g for g in d),
    "security": lambda d: {"access"} in d and {"fraud"} in d,
    "team": lambda d: len(d) <= 3,
}


def answers(names, question):
    left = [d for d in D if all(sources[n](d) for n in names)]
    return {question(d) for d in left}


def minimal(question):
    found = []
    for size in range(len(sources) + 1):
        for c in combinations(sources, size):
            bigger = any(set(m) <= set(c) for m in found)
            if not bigger and len(answers(c, question)) == 1:
                found.append(c)
    return found


questions = {
    "how many services?": len,
    "account lives with order?": lambda d: any({"account", "order"} <= g for g in d),
    "fraud lives with access?": lambda d: any({"fraud", "access"} <= g for g in d),
}
for name, q in questions.items():
    full = sorted(answers(sources, q))
    print(name, "answer with everything:", full)
    for m in minimal(q):
        print("   needs to quote:", " + ".join(m) or "nothing")
```

The result is uncomfortable, which is what we want. For "account lives with order?", the true reason is security added to the size of the team. The sheet would have quoted BIAN, because the subject is domains, and the transaction, because it mentions the account. Neither appears in the list. BIAN appears in no list at all: it gave the names in which the question was asked, which is valuable, and it held up no answer.

There may be more than one minimal justification for the same answer. That is good news: the decision has two independent supports, and losing one does not bring it down.

## The fraud row: when the file's label is quoted as a boundary
Imagine that the sheet comes back with a new row: "Boundary: `FraudEvaluation` is a separate context. Source: BIAN 14.0 DDD file, description line". Zuleica opens the file, and **there it is**. The rule "will I find this?" approves.

This is where this lesson's ruler works harder than the first pass's. Three questions take the citation apart without offending whoever brought it.

1. **Could the source know?** The definition of a context speaks of your teams and your code bases. The association does not know them.
2. **Does the label separate this item from the others?** No: all 258 carry the same one.
3. **Which design does it cross out?** None. The guide says an application usually combines several domains [@bianguia, p. 85]. Fraud kept with the order still respects BIAN.

The conclusion is not "ignore the file". The annotation is a free hypothesis: it suggests starting the conversation on the assumption of two models. Write it like this: "initial hypothesis taken from the file; confirmed, or not, in the conversation of such a day".

## What splits and what joins, once the reference has fallen silent
If BIAN leaves 203 designs, by what criteria do you choose? Neal Ford and his co-authors organise the answer into two lists. There are six reasons to **split**: unrelated functions, parts that change at different rates, parts that grow at different rates, failures that must not spread, stricter security in one part and planned expansion. And there are four to **join**: a single transaction, constant conversation between the parts, shared code and data that will not come apart. The frequent mistake, they say, is to look only at the first list [@fordhardparts2021, p. 187, 188 and 197].

Apply it to Alameda's account and position. The reason to split: the position grows more, at the end of the month. The reason to join: the two change in the same act. The sheet gave the transaction more weight than the growth, and said so. Another bank may weigh it the other way and be right.

Notice what the list does not contain: "they are different domains in the catalogue". The reason "unrelated functions" comes close, and it asks about what **your** service does.

```svg alt="Scales with two pans. The joining pan, with the change in the same act, is lower; the splitting pan, with different growth, is higher. Outside the scales, dashed: they are two domains" legenda="The lower pan weighed more in this house. Below, dashed, the argument often used, which does not enter the sum."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Account and position: together or apart?</text><path d="M200 48V196M150 200H250" stroke="#a9b7c6" stroke-width="4"/><path d="M70 86L330 64" stroke="#a9b7c6" stroke-width="4"/><path d="M70 86V108M330 64V86" stroke="#a9b7c6" stroke-width="2.5"/><rect x="8" y="108" width="150" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="83" y="130" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">join</text><text x="83" y="150" font-size="15" text-anchor="middle" fill="#a9b7c6">they change in</text><text x="83" y="170" font-size="15" text-anchor="middle" fill="#a9b7c6">the same act</text><rect x="242" y="86" width="150" height="74" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="317" y="108" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">split</text><text x="317" y="128" font-size="15" text-anchor="middle" fill="#a9b7c6">they grow at</text><text x="317" y="148" font-size="15" text-anchor="middle" fill="#a9b7c6">different rates</text><text x="83" y="204" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">weighed more</text><text x="317" y="182" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">weighed less</text><rect x="60" y="222" width="280" height="36" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="245" font-size="15" text-anchor="middle" fill="#a9b7c6">“they are two domains”: no weight</text></svg>
```

## A complete citation fits on one line
Each reference ages in its own way, and the citation has to say which portrait it means.

| Reference | What changes | How to quote it |
|---|---|---|
| BIAN | One release a year; names and operations change | "BIAN 14.0, such-and-such family of files, `PaymentRail`" |
| BIAN guide | We read the 2020 edition; newer versions may exist | "Semantic API guide 8.1, p. 37" |
| TOGAF | Editions, with parts that move | "TOGAF, 10th edition, introduction, section 3.15" |
| DDD | The book and the 2015 reference are stable; **your** boundary changes | "Conversation of 12 May, notes attached" |
| C4 | It is a website, with no release number visible on the page we read | "c4model.com, read on 30 December 2026" |

The DDD row is different on purpose. What you quote there is not the author of the method. It is the conversation in which the team decided. To quote Evans as the source of your boundary is like quoting a grammar as the source of what you said.

## The missing row: who signs when nobody decides
Every question on which the references are silent has to land on someone. Otherwise it lands on whoever is writing the code at six o'clock on a Friday.

| Silent question | Who usually has the data | Who signs |
|---|---|---|
| How long does the person wait? | Customer service and product | The product owner |
| What happens if it goes down? | Operations and risk | Whoever answers for continuity |
| Together or apart? | The teams that maintain it | Solution architecture, with the teams |
| In what technology? | Engineering | Engineering, within what the house already runs |
| Who may see the data? | Privacy and security | Whoever the law or the policy names |

The table is the lesson's proposal. Real levels of authority are the subject of [aula:alcada]. The point is another: **a reference's silence is a question with an addressee**. Alameda's sheet gained a column for that person.

# quebre
## "One service per box" has defenders, and they deserve to be read
Alameda's team copied the map and broke the deadline. It would be comfortable to treat that as a beginner's slip. There are people who defend the rule "one box of the model, one microservice" with an argument and a prototype.

Fabiana Caravieri, in a master's dissertation at Unesp, in Brazil, proposed automating business processes with **one microservice for each activity** in the model. The reason is correspondence: when the business area changes an activity, you know which program to change. She built an extra controlling service, with a cache to avoid cost and network congestion, and applied the procedure to three practical cases [@caravieri2019, p. 72, 112 and 113]. The path worked in her cases. And notice the extra service: it is the price of correspondence, paid up front.

On the other side, Philip Warfvinge studied a large pharmaceutical company, with 8 interviews and data from 110 repositories. People perceived more work when services were finer: releasing, and arranging things with other teams. They also said that, in services whose requirements change quickly, they put off splitting on purpose, because splitting is work [@warfvinge2024, p. 8, 11 and 33]. It is a single company, and perception is not a stopwatch.

Famke Driessen tried to measure. In three projects, she compared six metrics with the judgement of those who made the changes. The one that best pointed out services to **join** was a plain one: which of them change in the same batch of alterations. In systems with few services, the metrics became less reliable [@driessen2023].

The three pieces of work disagree less than it seems. They answer different questions: can it be done, what does it cost to live with, how do you know afterwards. None used BIAN. And none authorises "the map splits it like this, so I split it like this".

What research knows as a whole is little. Fredy Vera-Rivera and colleagues started from 326 papers on microservice size and kept 29. Almost half validated their proposal on made-up cases. The properties measured were mostly to do with running, such as performance; maintenance appeared less. Their conclusion uses the image of the Wild West: there is no shared definition and little comparison between methods [@verarivera2021]. The search dates from July 2020 and has aged. Whoever quotes "the literature recommends" for the size of a service needs to say which of the 29.

## Combining is the rule, and we do not yet know whether it helps
Paolo Tell and colleagues analysed an international survey on development methods, with 1,467 responses. Of the 845 that ticked the methods in use, 792 ticked more than one. That is 94%. Combined use showed no relation to company size or to sector [@tell2019, p. 5]. Combining, then, is a sign neither of confusion nor of sophistication. It is normal.

Three cautions. The survey is about development methods, such as Scrum and Kanban, and not about BIAN and TOGAF. It is a convenience sample, and the authors say so [@tell2019, p. 9]. And it measures **use**, without saying whether those who combine deliver better.

In Brazil, Rodrigo Espindola put both questions to organisations in a survey about nine quality instruments, among them COBIT, ITIL and CMMI. He found company: among those implementing ITIL, 28.3% were implementing COBIT; among those with no plan to adopt ITIL, 5.3% [@espindola2011, p. 233]. When he went to see whether an instrument came with fewer management problems, the answer was weak. In the case of PNQ, Brazil's national quality award model and one of the nine, the data did not allow him to claim an association with less lack of an integrated view [@espindola2011, p. 236]. References travel together. That shows fashion, customer demand or usefulness, and the number does not tell the three apart.

His thesis was born of another discomfort, one that suits this lesson well: each standard is written by a different group, for whom combining with the others is not a priority. Hence vocabularies, levels of abstraction and granularities that do not fit [@espindola2011, p. 28]. The fit does not come from the factory. Someone pays for it in each organisation.

## When each rule is right and the set does harm
The best study we found on adding references together is not about architecture. It is about medicine, where the problem has a body.

Siobhan Dumbreck and colleagues took 12 national clinical guidelines in the United Kingdom, each good on its subject, and asked: what happens to someone who has two diseases and follows both? Starting only from the guideline on type 2 diabetes, they found 133 potentially serious interactions between the medicines it recommends and those the others recommend. With the one on heart failure, there were 111. With the one on depression, 89. Few were flagged in the guidelines themselves [@dumbreck2015].

Ten years earlier, Cynthia Boyd and colleagues had done the same exercise with a hypothetical patient of 79 with five common diseases. Most guidelines did not say how to adapt the recommendation to someone with several diseases [@boyd2005]. We read only the abstract.

Three things carry over to our lesson, and one does not. The **origin of the clash** carries over: each document is written by a group looking at one thing at a time. The **place of the clash** carries over: it appears in the person who receives everything together, and never in the committee that wrote one part. The **remedy** Dumbreck suggests carries over: those who write should look at the most frequent combinations. The size does not carry over. These are *potential* interactions, counted in documents, and not harm that was measured. None of it says how many clashes there are among your bank's rules.

In a bank, the one who receives everything together is the team of six that delivers every fortnight. It follows the security rule, the continuity rule, the data rule, the purchasing rule and the BIAN map. Each owner of a rule approves their own part. The field "what they say together" exists so that someone looks at the patient.

## Reading an award the way you read a CV
In 2026, BIAN published case studies that came out of an award run by the association itself. They are the best open source we found on recent use, and they have an obvious filter: nobody enters the project they abandoned. Read three sentences with a pencil.

**"The reuse rate rose from 15% to 20%."** It is Bank Albilad's, with the word "approximate" in the text itself [@albilad2026, p. 3]. That is five points, in a programme that combined BIAN, training, automatic tests and review at the point of release. How much is BIAN's? The account does not separate it.

**"About 30% less integration effort."** It is Keppri's, in a pilot for three countries. The association had the honesty to note it: baseline and method were not given, and nobody measured from outside [@keppri2026, p. 3]. A number without a base is neither small nor large.

**"One slower sprint saved months."** It is Keppri's too, and it is the most useful part. The old APIs did not have BIAN's granularity. Instead of bending the model or rewriting the system, the team put a facade of meaning in front of what existed [@keppri2026, p. 2]. The decision on **where** to put the facade was not in BIAN. It was in the conversation with those who maintained the old systems. The pattern for this is in [aula:acl].

Standard Bank, in South Africa, adds a limit of subject. By the bank's own assessment, BIAN covered close to 80% of the insurance capabilities it needed and carried no formal insurance products. Instead of inventing at home, the bank asked for the extension and took on the work [@stdbank2026, p. 1 and 2]. Release 14.0 added three domains in the area [@bianland]. It is one more answer to a reference's silence, besides deciding at home: **help to fill it**. It takes years, and suits those with the size for it.

## The wrong source that kept the peace
The payment sheet was corrected in the first pass. Ícaro replaced "BIAN" with "the bank's choice" and wrote the reason: "if the outside channel stops, the requests are kept". Two days later, he looks for Zuleica in the corridor.

**Ícaro:** "I need to tell you something. I knew it was not in BIAN."

**Zuleica:** "Then why did you write it?"

**Ícaro:** "Because the real reason is that the channel went down eleven times in the quarter. The channel is looked after by Celso's team. When I put that in the draft, he rang me. The auditors read the sheets. 'BIAN' was the only source that hurt nobody."

The scene is composite and fictional, and the number is invented. It moves the problem somewhere else. The wrong citation was not ignorance. It was a **peace agreement**, made without anyone calling it that.

Celso, when Zuleica listens to him, has a side too. The channel contract was renewed on the cheapest plan, with support in office hours only. He gave written warning. The choice was made by the cost committee. The eleven failures appear in his report, under his name, and the choice of plan appears nowhere. "Write there that the channel goes down, and in six months I am the manager of the channel that goes down."

Zuleica wants the sheet to be true, because that is her job, and because she has already seen the consequence: the year before, someone removed a safeguard from another system believing it was there only "to follow the standard". Nobody here is acting in bad faith. Ícaro is protecting a colleague and the delivery. Celso is protecting himself from carrying alone a decision made by others. Zuleica is protecting whoever reads the sheet in 2029.

**What research says, on both sides.** Eric Eisenberg argued, in 1984, that total clarity is not always the best measure of good communication inside organisations. Ambiguity used on purpose lets people with different aims work under the same phrase, and makes change smoother. The same text states the price: it also **preserves privileged positions** [@eisenberg1984]. We read only the abstract. "BIAN" did both things: it let the queue be built and it hid from the cost committee the effect of its saving.

John Meyer and Brian Rowan described, in 1977, organisations that adopt structures for the legitimacy they give. The structures come loose from everyday work, and in place of inspection there is confidence that all is well [@meyer1977]. Here too we read the abstract. The step to a decision sheet is ours, and it fits: a respected standard is the cheapest legitimacy in the room.

**The ways out Zuleica considered**, each with its price:

Leaving "BIAN" protects Celso today. The sheet stays false, and the queue may be removed by someone who thinks it decorative.

Writing "the bank's choice", with no reason, is true and teaches nothing. It will do for a week, with a date. It becomes a hiding place if it stays.

Writing "Celso's channel goes down" is true and unfair, because the sentence points at the last person in the chain.

She chooses a fourth. The reason goes in as a **fact with its origin and with the decision that came before it**: "The outside channel was unavailable eleven times in the quarter (incident log). The plan contracted does not provide support outside office hours (decision of the cost committee, 8 February). So the request has to survive the failure." Celso reads the sentence **a day before** it is published, may correct the fact and may not delete it.

There is a price. The cost committee is annoyed and asks why a technical sheet quotes its minutes. The sheet comes out a week late. Celso accepts and does not say thank you: the failure report still carries his name. And Ícaro has to say, at the review, "I put down a source I knew to be wrong". Zuleica agrees with him that the sentence will be his, said before anyone asks.

If the sheet dealt with a security weakness, the answer would be different: the detail goes into the restricted record, and the sheet points to it. If Celso were facing retaliation, the matter would leave the sheet and go to the house's proper channel.

**One step up.** Those who direct the areas would read something else. The same document serves for learning and for holding people to account, and people have noticed. That is why the truth became expensive and the name of the standard became cheap. As long as the auditors read the sheets looking for names, others will say "BIAN". The repair that only the directors can make is to separate the two readings and to record **their own** decisions with the same rigour: the channel's sheet should have been born in the cost committee.

## The same map, read in four ways, can work
So far ambiguity has appeared as a problem. Its defence is missing. Susan Leigh Star and James Griesemer studied a zoology museum in the early twentieth century, where scientists, amateur collectors and administrators worked together without agreeing on what the work meant. Part of the explanation lies in what they called **boundary objects**: things flexible enough for each group to use in its own way and firm enough to keep the same identity among them all [@star1989]. We read the abstract.

The BIAN map on the wall can be that. Purchasing reads a list for comparing suppliers. Engineering reads responsibilities. The board reads investment. Nobody needs the same reading to point at the same box.

So where is the limit? In the passage from **pointing** to **deciding**. While the map serves to let everyone talk about the same box, the slack helps. When someone uses the box to conclude who loses their team, which service will be switched off or which deadline holds, the slack becomes a trap, because each person signed something different. The lesson's practical rule: for a conversation, the name will do; for a decision, the name comes with the verb, the page and the signature.

## When the sheet becomes a rubber stamp
The four-part sheet solves one problem and can create another. Three signs that it has died:

- **Every row has a source and none has a doubt.** A living sheet carries at least one "hypothesis, check by".
- **The reason is the same on different sheets.** "Scalability" on twelve services is the new "BIAN".
- **Nobody went to the source.** Draw one row a month and open the page in front of everyone. If the source is silent, correct it without looking for a culprit.

## Who pays when the reference speaks in place of people
**Those who do not read English or know the model.** "It is in BIAN" ends the conversation for whoever serves at the counter. Benedita had the answer from the start and nobody asked her, because there was a citation where the question should have been.

**Those who disagree with good reason.** Against a person you can argue. Against "the industry standard" you look stubborn. The empty citation spends the reputation of whoever asks.

**Those who come later.** They inherit a rule with no author and do not know whether they may change it.

## When not to use all four
- **One team, one system, no supplier.** A drawing of what runs and three lines of reasons are enough to start.
- **The law has already answered.** The regulation is the source, and none of the four replaces it.
- **The decision can be undone in an afternoon.** The record costs more than the mistake.
- **The meeting wants a judge.** If two areas ask for "BIAN to decide" whose fraud is, the problem is one of authority. Take it to whoever has it.

# agora
## The sheet that says who answered, filled in
This is Alameda's model after the conversation with Celso. The case is fictional. Use it on a decision that is stuck now, and not on all of them.

| Field | Example filled in |
|---|---|
| Decision, in one sentence | The payment request enters a queue before it goes to the outside channel |
| What each reference says, with the verb | BIAN, 2020 guide, p. 87: queues **to consider**. It does not demand them |
| What they say together | Continuity ("is not lost") plus budget ("no second channel") leave only the queue |
| Our facts, with their origin | Eleven failures in the quarter, incident log |
| Decision that came before this one | Plan without support at night, cost committee, 8 February |
| Alternative turned down, and why | Second channel: it would solve it better, no money this year |
| Who signs and who was heard | The owner of payments signs; operations read it a day before |
| What would make us review it | Money for the second channel, or three months with no failure |

The field that yields the most is the third. It obliges you to cross the sources, and not only to check them.

## The two-minute question for any citation
When someone says "the standard requires it", ask three questions, in this order and with real curiosity:

1. "Will you show me the page?" Read it together. Copy the verb.
2. "Which design does it forbid us?" If none, the source was silent.
3. "What made us want this before we found the page?" The reason is usually here.

The third question may touch a peace agreement. If the person hesitates, stop, and look for them later, in private.

## Exercises
::: exercicio 1. Decides, limits or silent?
Classify each one with the lesson's definition. The set under study is the designs for a balance screen. (a) The BIAN guide on whether a lookup may alter the record. (b) The BIAN guide on how many milliseconds the lookup may take. (c) An internal rule that says "customer data only in an approved region", with three approved regions, on the region. (d) The context label on `CurrentAccount` on how many services to build.
:::

::: solucao
(a) Decides: the answer is no, in every design that respects the guide. (b) Silent: any time appears among the designs that respect it. (c) Limits: it crosses out the regions not approved and leaves three. If only one were approved, it would decide. (d) Silent: an application may combine several domains, and the label crosses out no grouping.

If you answered "limits" in (d), you may have been thinking that a domain should not be split. That is a good point. It limits what goes **inside** a service, and not how many there are.
:::

::: exercicio 2. Redo the funnel
In the funnel program, the team grows and can now look after up to four services. The deadline and the other facts stay. Without running it, answer: does the number of designs go up or down? Which fact stops cutting? Then check against the output already shown.
:::

::: solucao
It goes up. The fact "up to four services" no longer cuts anything, because the deadline already imposed up to four. The total stays where it was before that cut: 14 designs, the access line.

The lesson is in the redundancy. Two facts can say the same thing in different words, and the sheet looks better founded than it is. When the deadline changes, though, the team fact goes back to work. That is why both stay on record.
:::

::: exercicio 3. Find the verb
A colleague writes: "We shall use a state machine, as BIAN requires". You open the guide and find the state machine in a list of approaches to consider, on page 87. Rewrite your colleague's sentence. Then say in what case the original would be right.
:::

::: solucao
"We shall use a state machine for the life cycle of the request. The BIAN guide suggests it among several approaches; we chose it because of the two state errors in March, and the owner is the payments team."

The original would be right if **another** rule of the bank said that every suggestion on page 87 is mandatory. Then the source would be that rule, and not BIAN. An organisation may turn into a rule what the sector suggests. It has to say that it did.
:::

::: exercicio 4. The letter to the person who was protected
Write Ícaro's message to Celso, in up to 90 words, before the sheet is corrected. It has to say that the source will change, which sentence will go in, what Celso may correct and by when.
:::

::: solucao
One possible answer: "Celso, on the queue sheet I wrote 'BIAN' as the reason, and it is not true. I will correct it on Thursday and say at the review that the mistake was mine. The new sentence is below: it quotes the eleven failures and also the decision on the plan, of 8 February, so that nobody reads this as your team's failing. If a number is wrong or context is missing, tell me by Wednesday at 5 pm. The fact stays; the form I will adjust with you. Shall I ring you?"

**Marking, from 0 to 5.** One point for each item: owns the mistake without explaining too much; shows the exact sentence; says what can and cannot change; gives a deadline; quotes the earlier decision, so that the blame does not fall on the last person. Take one point off if the message apologises on someone else's behalf or promises that nobody will ask.
:::

::: exercicio 5. The clash with no culprit
Give an example of two references that allow no design in common and in which **neither** alone decides the question "how many services?". Then explain why this clash takes longer to find than two opposite answers.
:::

::: solucao
Take designs with 1, 2, 3 or 4 services. The operations rule says "at most two". The security rule says "at least three, to separate access, account and payment". The first leaves 1 and 2. The second leaves 3 and 4. Neither decides, because each allows two answers. The intersection is empty.

It takes longer because each owner of a rule is right to say "I am not imposing a number". Two opposite answers are visible on one row of the sheet. Limits that never meet only appear when someone sets the two rules side by side. If your sheet has a field "what they say together", that is where it shows.
:::

::: exercicio 6. Prove it, and limit it
Prove that, if $R$ is silent on $q$, then every reference $S$ that contains $R$, that is, that allows at least the same designs, is silent too. Say what this means for someone who wants to swap a strict standard for a looser one.
:::

::: solucao
Let $a$ be an answer that appears in $D$. Since $R$ is silent, there is a design in $R$ that answers $a$. That design is also in $S$, because $S$ contains $R$. So $a$ appears in $S$. This holds for every answer $a$, and therefore $S$ is silent.

In words: if the stricter standard already did not answer, the looser one will not. Whoever is unhappy with BIAN's silence on performance does not solve the problem by adopting a still more general document. They need a more specific one, or a decision of their own.
:::

::: exercicio 7. Cover one row with your hand
A sheet says: "The statement runs apart from the account. Reasons: (1) they are different domains in BIAN; (2) the statement receives twenty times more lookups and has already brought the account down twice; (3) modern architecture recommends small services; (4) the statement team releases every week, and the account team every month". Find a minimal justification and say what to do with the other rows.
:::

::: solucao
Cover row 1: the decision stands. Cover 3: it stands. Cover 2 and leave only 4: there is still a reason to split, the different pace. Cover 4 and leave only 2: there is one too, the failure that spreads. So (2) alone and (4) alone are two minimal justifications, **if** the organisation accepts either of them as sufficient. You have to ask.

Row 1 becomes context: "names from BIAN 14.0". Row 3 goes. It quotes no source and would serve any decision. And row 2 deserves the exact number and the date of the two failures, because it is the one somebody will contest.
:::

## A qualifying case
::: exercicio 8. Three opinions on fraud
Banco Alameda has bought Cooperativa Ipê, a credit cooperative. Both have fraud evaluation. The committee wants to know, in two weeks, whether there will be one service or two. Three opinions arrive. All the facts are invented.

**Opinion A, from the consultancy:** "BIAN has a single `FraudEvaluation` domain. Therefore, one service." It attaches the DDD file from release 14.0.

**Opinion B, from Ipê:** "We are another context. In farm credit, 'suspicious operation' includes the harvest and the season." It attaches 40 cases, 12 of which would be judged differently by Alameda's rule.

**Opinion C, from operations:** "One service fewer saves 90 thousand reais a year." The footnote says the sum assumes the same team in both cases.

**Other data.** The response time of Alameda's service rises at the end of the month. Ipê has three fraud people; two may leave if they "lose" the service. The director who sponsored the purchase promised "a single platform". Privacy has not yet given its view on joining the data.

Write a recommendation of up to one page. Say what each opinion decides, limits or is silent on; what you recommend; what is missing; and how to treat the director's promise.
:::

::: solucao
There is no single answer. One that can be defended:

**What each opinion does.** A is silent. The single domain says that the responsibility is one per installation of the model, and the guide itself foresees repeating a domain in parts of the organisation, with a centre or with consolidation [@bianguia, p. 84 and 85]. B limits: 12 cases in 40 show two models, if the sample was not chosen for that purpose. Ask how the 40 were drawn. C is silent on meaning and brings a number that depends on a hidden assumption.

**Recommendation.** Two evaluation rules, with a shared entrance and a shared record. Whether they run in one service or two is decided after measuring the end of the month and hearing from privacy. Both have the same name in BIAN, and that is no contradiction.

**What is missing.** A drawn sample of cases from both sides, judged by both rules. C's sum redone with the loss of two people. Privacy's position before any copy is made.

**The promise.** "A single platform" can be kept with one entrance and one record. Tell the director **before** the committee, with the sentence they will be able to use, and with what it does not mean. Do not let them find out in public.

**The three people at Ipê.** They hold the knowledge that opinion B revealed. The recommendation has to say who looks after the farm rule, and with what authority.

**Marking criteria.** Separating what each source decides from what it is silent on (3 points); using the 12 in 40 with care about the sample (2); treating people and knowledge as part of the design (2); finding C's assumption (1); looking after the promise without lying (1); saying what would change the decision (1). Whoever decides by citation, for or against, loses a point.
:::

## A small piece of research you can do
**Question.** In an organisation's decision sheets, how many citations of a standard are supported by the page cited?

**Method.** Draw 40 citations from sheets of the last two years. Two people, without talking, open the source and classify: decides, limits, silent, not found. Work out their agreement. Discuss the differences and record the reason.

**What to expect.** More "silent" than "not found". The word is usually on the page, with another verb.

**Threats.** Archived sheets are the most careful ones. Whoever classifies may have written some of them. And the release of the source may have changed: use the one of the time.

**Care.** Do not publish authorship. The aim is to improve the sheet. If the result becomes a mark against a person, next time the sources will be vaguer.

# lembrar
## What is firm and what is a bet
| Statement | Degree | Why |
|---|---|---|
| The 2020 guide sets no protocol, time, format or performance | Firm | It is written, with a page |
| The 258 files of the DDD family call the domain a context | Firm for 14.0 | A count anyone can repeat |
| Adding a reference gives back no freedom; two silences can decide | Proved | It follows from the definition |
| Using several methods together is common practice | Good evidence, on another subject | 1,467 responses about development |
| Rules that are good one by one can clash together | Proved as a possibility; measured in medicine | The lesson's theorem and 12 clinical guidelines |
| A finer service gives teams more work | A sign | One case study and three projects |
| Combining BIAN, DDD, C4 and TOGAF improves the result | A bet | We found only accounts by those who did it |

**How far we read.** Of the 27 works in the long text, 4 were read only in the abstract: Boyd, Eisenberg, Meyer with Rowan and Star with Griesemer. Of the others we read parts, stated in the note on each. The BIAN files were read by a program, and few of them in full, with the eyes.

## Should BIAN decide more?
**For.** Each bank answers the same questions alone, and the answers do not match. A standard that set formats, errors and times would give the change of supplier that everyone wants.

**Against.** The guide itself describes the dilemma: if the specification is too general, the meaning becomes ambiguous; if it is too detailed, it imposes limits that some suppliers cannot meet [@bianguia, p. 75 and 76]. And a standard that decides performance also decides who has the money to follow it.

**Where each side is right.** Between institutions, when there is an authority, deciding more works. Brazil's Open Finance sets what BIAN leaves open, and the comparison is in [aula:bianapi]. Inside one bank, the silence is room for strategy. The useful question is **who should fill this silence**, and it is not always the association.

## A machine that quotes the standard with confidence
Language assistants write "according to BIAN" as fluently as they write everything else. Two reasons call for special care here. The domain's name usually exists, and that lends credit to what comes after it. And the file now carries DDD labels, which the machine may repeat as if they were your boundary.

The remedy is the same as Zuleica's: the page, the verb, the design forbidden. Ask the machine for all three. Then open the page yourself. This advice is the lesson's, and we have not tested it with a measurement.

## Open problems
::: aberto How much does a combination of references help?
**Question.** Do teams that record the origin of each choice reverse fewer decisions through misunderstanding?
**Method.** Two groups of teams in the same company, one with the sheet and the other with the usual record, for a year. Draw lots for who starts.
**Data.** Decisions redone, with the reason classified by someone who does not know the group.
**Threat.** The sheet may change only what is told, and not what happens.
:::

::: aberto Can a program find the clashes between rules?
**Question.** If each internal rule becomes a filter on designs, can a program find the empty intersections before the project does?
**Method.** Translate twenty rules of an organisation into filters and compare with the conflicts people already know.
**Threat.** Translating a vague sentence into a filter is already deciding. The error may lie in the translation.
:::

::: aberto Does the context label help or hinder?
**Question.** Does showing BIAN's DDD annotation before the conversation change the boundary the team finds?
**Method.** Two groups model the same case, one with the file on the table from the start and the other only at the end.
**Threat.** Whoever is given a guess tends to stay near it. That is the very effect to be measured, and it mixes with people's experience.
:::

These are the lesson's questions. In our searches we found no study that answers them for BIAN, and that does not prove there is none.

## For Monday
1. Take a recent decision that says "in line with the standard". Open the page and copy the verb.
2. Choose a question on which your references are silent and write beside it the name of whoever answers.
3. Cross two of the house's rules that never appear in the same meeting. Look for what they decide together.
4. Check whether a wrong source is protecting someone. If it is, talk to that person first.
5. Put the release beside every BIAN name.

## What would make this lesson change its mind
If a future release of BIAN sets times, formats or groupings, the table in the idea changes a row, and "it is in BIAN" becomes an answer to more questions. If a study appears with a comparison showing that one combination beats another, the word "bet" goes. And if your bank adopts BIAN as an internal rule, with exceptions approved by someone, the source changes its name: it becomes the house's rule, which may decide what the association left open.
