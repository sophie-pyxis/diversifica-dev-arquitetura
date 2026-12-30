# ideia
## The original pattern promises less than its reputation
Gregor Hohpe and Bobby Woolf described the canonical model in 2003, in a catalogue of messaging patterns. Their question is modest: how do you reduce the dependencies between applications that use different formats? The answer is a model **independent of any application**, used in the messages they exchange [@hohpewoolf2003, p. 355-356].

Notice what the text does not say. It speaks of "several applications" that will work together, and not of the whole company. It speaks of messages, and not of databases. And it warns that, with few applications, the pattern may complicate more than it helps [@hohpewoolf2003, p. 356]. The chapter also warns that the model only needs to cover the part of the data that goes into messages, and that most companies have already failed at least once with an enterprise data model [@hohpewoolf2003, p. 358]. The ambition of a single model for everything came from somewhere else.

In the same year, Martin Fowler described that other place. In almost every large company he found a group in charge of a conceptual model of the whole business. His observation: such a model is very large, or very abstract, or both, and either way few people understand it. When integration moves to messages, you can have **several** canonical models, which may overlap and which cover only what is communicated [@fowler2003].

::: definicao Canonical exchange model
A set of message types, with written meaning, that serves as a crossing point between the models of two or more systems on **one subject**. Nobody is obliged to use it inside. It has an owner and a version.
:::

The definition is the lesson's. It joins the two sources and adds the owner and the version, which the next parts justify.

## Four different things answer to this name
Much argument about canonical models is between people who are talking about different objects. Before you agree or disagree, find out which of them is on the table.

| What is on the table | Where it lives | What it obliges | Where the course covers it |
|---|---|---|---|
| Shared message format | Between the systems | To translate at the border | This lesson |
| Company data model | In a document | To think alike | Here, in "Break it on purpose" |
| Tables shared by everyone | In a single database | To write in the same place | [aula:bancocomum] |
| Glossary of terms | On a page | To speak alike | [aula:glossario] |

The first is cheap to abandon: delete the translation and the system goes on working. The third is expensive, because the data lives there. A good decision about the first becomes a bad one when somebody carries it out as if it were the third.

The layer that protects each system from the language of the others is the subject of [aula:acl]. Why the same word has different legitimate meanings is in [aula:linguagem], and the choice between conforming and translating is in [aula:mapa].

Domain-driven design has two more close relatives. In a **shared kernel**, two teams share a piece of the model and of the code itself, small and changed only together [@evans2015, p. 31]. In a **published language**, they share no code at all: they translate to and from a documented language, and many industries adopt one in the form of interchange standards [@evans2015, p. 36]. The canonical exchange model is the second case. When somebody distributes it as a library that everyone imports, it slides into the first without anyone having decided so. Twelve systems come to depend on the same version of the same file, and the independence that the message gave them goes away.

## The database field wanted to unite everything, and then stepped back
The idea of a single schema is older than messages. In 1986, Carlo Batini, Maurizio Lenzerini and Shamkant Navathe compared the methods that existed for joining several schemas into one **global, unified schema**. Their starting point was a principle of the field: a database allows a single representation, without repetition, of everything an organisation manages [@batini1986].

Four years later, Amit Sheth and James Larson worked with another assumption. They studied federated databases: systems that cooperate and remain **autonomous** and possibly different from one another [@sheth1990]. The change of word is a change of design. In the first text, the difference between schemas is the problem to eliminate. In the second, it is a permanent condition, and the work is to make cooperation fit inside it.

In 2004, Arnon Rosenthal, Len Seligman and Scott Renner looked at the whole and complained about something else. Almost all the published research helped to discover correspondences between systems that were **already finished**. They argued for acting earlier, guiding the choices of meaning in new systems [@rosenthal2004]. That is the good half of the canonical idea: agreeing early costs less than translating for ever. The risk is agreeing too early, about conversations that do not exist yet.

## Two problems travel together, and only one has an automatic solution
In 2001, one of those authors had already separated the two things that must happen for one system to understand another's data. Scott Renner was writing about the United States Department of Defense, and the separation serves the airport without a comma changed.

The first step is the **semantic match**: the two people need to be talking about the same thing in the world. The second is dealing with the **representation mismatch**: name, structure, unit. Miles and kilometres are a representation mismatch, and a program resolves it. "Arrival" is a missing semantic match, and no program resolves it, because the solution happens in the heads of the people talking [@renner2001, p. 1-2].

Renner goes further, and the sentence bothers people who like documents. What counts is shared **knowledge**, and not shared documentation. Two people may approve the same definition, "an aircraft is a vehicle that moves through the air", while one of them is thinking of balloons [@renner2001, p. 2]. The written definition helps. It is neither necessary nor sufficient.

This changes what you should expect from a shared format. It removes a lot of representation work. On meaning, it offers only an occasion: the meeting where somebody asks "arrival of what?".

## The format has three floors, and the fight is usually on the wrong one
Standards that last separate what is meant from how it is written. Three examples, from fields that did not copy each other:

| Floor | ISO 20022, financial messages | EN 16931, European invoice | Health in Brazil |
|---|---|---|---|
| What exists and what it means | Business concepts and processes | Semantic model, with numbered terms | Information model |
| How it is organised | Logical messages, made of components | Binding of each term to a syntax | (together with the one above) |
| How it is written | Syntax, such as XML | Two accepted syntaxes | Computational model |

Sources: the report of the Central Bank of Brazil on the ISO standard [@bcb2017, p. 8], the page of the European Commission [@ceen16931] and article 232 of the rule of the Brazilian Ministry of Health, in its 2020 wording [@ms2020].

The European case shows the advantage clearly. Term BT-27 is the seller's name, with a one-sentence definition and the rule that it appears exactly once. It is written one way in one syntax and another way in the other. Whoever reads either of them must understand the **same** definition [@ceen16931].

```svg alt="Three floors joined by arrows: the meaning, with the sentence aircraft touches the runway; the organisation, with the rule of one landing or none; and the writing, in JSON" legenda="Read from top to bottom. The top floor is decided by people who know flights. The bottom one can have several versions without changing the other two."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="14" y="14" width="372" height="66" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="28" y="41" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">What it means</text><text x="28" y="65" font-size="15" text-anchor="start" fill="#e6edf3">landing: aircraft touches the runway</text><path d="M200 80V94" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 99l-6 -9h12z" fill="#a9b7c6"/><rect x="14" y="100" width="372" height="66" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="28" y="127" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">How it is organised</text><text x="28" y="151" font-size="15" text-anchor="start" fill="#e6edf3">a flight has one landing, or none</text><path d="M200 166V180" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 185l-6 -9h12z" fill="#a9b7c6"/><rect x="14" y="186" width="372" height="66" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="213" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">How it is written</text><text x="28" y="237" font-size="15" text-anchor="start" fill="#e6edf3">{"landing": "14:10-03:00"}</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M372 40V220"/></circle></svg>
```

When two teams argue over whether the field is called `at_gate` or `gateTime`, they are on the bottom floor, and a program resolves the difference. When they argue over whether the aircraft has "arrived", they are on the top one. Ask which floor the conversation is on before you book the second meeting.

::: limite What this lesson read
From Hohpe and Woolf, we read the pattern's chapter in the book. ISO 20022 and EN 16931 are paid standards, and we describe them through what the Central Bank of Brazil and the European Commission publish. Of the articles from 1986, 1990 and 2004, we read the abstract.
:::

# imagine
## The radio is right about size, and the real airport has already tripped over "arrival"
**Where it is right.** The radio vocabulary looks after one subject, and outside it people speak as they wish. That is the reach this lesson defends for a shared format.

**Where it misleads.** On the radio, both the speaker and the listener have been trained. A program that receives a message does not ask for it to be repeated. It accepts a plausible number and acts.

**What it hides.** The analogy suggests that the agreement came ready-made. Somebody had to discover that one word was carrying two facts. And that really happened.

The European manual on collaborative decision-making at airports, published by Eurocontrol, has a list of acronyms that looks as if it had been written for flight SC 210. The **ALDT**, the actual landing time, is equivalent to what air traffic control calls ATA, actual time of arrival. The **AIBT**, the actual time when the aircraft stops at its stand, is equivalent to what the airline and the ground handler call... ATA [@eurocontrol2017, p. XI-XII]. The same acronym, at the same airport, for two moments.

Their solution was Olívia's: retire the divided word and give each fact a name. In the list of 16 milestones of a flight, landing is the sixth and the stop at the stand is the seventh [@eurocontrol2017, p. 3-17]. The manual says why it took the trouble: without this, partners take decisions that collide, because they receive information "that has diverging meaning" [@eurocontrol2017, p. 1-1].

```svg alt="Timeline of a flight with the landing at 14:10 and the stop at the gate at 14:28; control and the airline call both moments ATA, and the new names are ALDT and AIBT" legenda="At the top, the same acronym for two facts. At the bottom, one name for each. Acronyms from the Eurocontrol manual; times from the lesson."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">One acronym, two moments</text><path d="M30 130H370" stroke="#94a3b8" stroke-width="3"/><circle cx="80" cy="130" r="9" fill="#6aaeff"/><circle cx="310" cy="130" r="9" fill="#34d399"/><text x="80" y="162" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">14:10</text><text x="310" y="162" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">14:28</text><text x="80" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">landing</text><text x="310" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">at gate</text><rect x="24" y="48" width="126" height="46" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><rect x="240" y="48" width="140" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="87" y="67" font-size="15" text-anchor="middle" fill="#a9b7c6">control says</text><text x="87" y="87" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“ATA”</text><text x="310" y="67" font-size="15" text-anchor="middle" fill="#a9b7c6">airline says</text><text x="310" y="87" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">“ATA”</text><path d="M80 94V119M310 94V119" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="80" y="216" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">ALDT</text><text x="310" y="216" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">AIBT</text><text x="195" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">new names</text><text x="195" y="120" font-size="15" text-anchor="middle" fill="#fb8b8b">18 min</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 130H310"/></circle></svg>
```

There is a detail that will please anyone who fears the giant model. The same manual states that no technical standard for collaborative decision-making exists. What it demands is a minimum: agreement among all those involved on the format and the conventions of the messages exchanged [@eurocontrol2017, p. 7-8]. Each partner's systems remain different, with filters and converters at the border [@eurocontrol2017, p. 3-6].

# preveja
## Who only speaks and who only listens changes the sum
The sum of 132 against 24 assumes that everyone sends to everyone. The lesson [aula:soa] has already shown that you must count only the pairs in use. One adjustment is missing, and it holds for almost any airport, shop or bank: usually one system **produces** the fact and the others consume it.

Call $e$ the number of systems that send that subject, $r$ the number that receive it and $m$ the pairs in use, with $m \le e \cdot r$. The direct translations are $m$. With a shared format, they are $e + r$: one per sender and one per receiver.

::: teorema A single sender does without the neutral format
If $e = 1$, the shared format never reduces the number of translations.
:::

::: demonstracao
With one sender, $m \le 1 \cdot r = r$. The translations with a shared format are $1 + r$, and $1 + r > r \ge m$. So there is always at least one more.
:::

The runway is the only one that reports the landing. For that field alone, a neutral format would add one translation and remove none. What the other eleven need is for the **runway** to publish the landing in a stable format, with a definition and notice of change. It is a language published by whoever owns the fact, and the subject returns in [aula:contrato].

The theorem counts today's translations. Hohpe and Woolf point to a gain it doesn't see: replacing a system later costs far less when the others speak to the common format, and not to that system [@hohpewoolf2003, p. 357]. Suppose the runway system is replaced. With eleven direct translations from its internal format, eleven are redone. With a format that isn't the internal one, one is redone. The stable contract published by the runway gives the same shelter, as long as it is **not** a copy of its tables.

The neutral format wins when there are several senders of the same subject: three airline systems that report the gate, two for baggage, the flight plan. With $e = 4$ and $r = 9$, it is up to 36 direct translations against 13.

In some industries, both sides are huge. Brazilian health plans are obliged to use one exchange standard with those who provide care, the TISS. Rigoleta Dias's thesis counts about 1,500 insurers and 200 thousand service providers [@dias2011]. The maximum number of pairs reaches 300 million. With the shared format, there are some 200 thousand connections to it. Nobody argues over whether it pays. The thesis argues over something else, which is how to make the standard **evolve**, and it proposes separating a generic, stable reference model from the concepts that change [@dias2011]. It is the same separation between floors that we saw in "The idea".

::: exemplo The question that saves a project
Before you propose a canonical model, draw a table with the facts in the rows and the systems in the columns. Mark **S** for those who send and **R** for those who receive. If each row has a single S, you need good owners and good contracts. If many rows have several S marks, you need a neutral format for them.
:::

## What everyone shares shrinks fast
The second guess that fails is this one: "we are in the same trade, almost everything will be shared". A small model shows why not. Suppose each system uses a given field with chance $p$, with no relation to the others. The chance that the field is used by **all** $n$ of them is $p^n$.

| Systems | $p = 0.8$ | $p = 0.95$ |
|---|---|---|
| 2 | 64% | 90% |
| 5 | 33% | 77% |
| 12 | 7% | 54% |

Even with very popular fields, the part shared by twelve systems is small. The assumption of independence is false in practice, because similar systems use similar fields. It serves to show the direction, and the direction has been measured.

Xin Song and three colleagues compared the 2020 reports of Chinese listed companies, written in XBRL, a worldwide format for financial statements. The question: what share of the elements do two or more companies have in common? With two companies from different industries, close to half. As more companies join, the number falls, and with 112 it is below 0.2 [@song2022].

The same study looked at the standard's side. Of the 225 monetary elements of the main statements, about 44% were used a lot, 36% were used little and almost 19% did not appear in any company. At the same time, companies reported things that the standard did not foresee, such as precious metals [@song2022]. The format had too many fields **and** too few.

::: limite How to read this study
The sample is large, with 3,699 companies in the study of use. The text gives different ranges for the result within one industry: 0.25 to 0.40 in the charts it describes and "around 0.19" in the conclusion. Use the direction of the finding, and not the second decimal place. And a financial statement is not an operational message: there, people want to compare companies, and not only to exchange data.
:::

## Three guesses to check before the meeting
**"The name is the same, so the data is the same."** The airport and Eurocontrol answer for this lesson. The measured version of this mistake, in people, is in [aula:linguagem].

**"An optional field costs nothing."** Each optional field is a question that somebody will answer later, alone and in the middle of a shift. The sum is in "Line by line".

**"If there is an industry standard, the integration is done."** Industry standards come with options, and each party chooses its own. In health, payments and invoices this has been measured or audited, and the three cases are in "Break it on purpose".

# rodar
## There is a good group size, and it is not the largest
Olívia cut the airport model from 60 fields to seven. How much should be cut? Renner proposed a line of reasoning that can be turned into a sum. A group that agrees definitions becomes more valuable as it grows. The cost of keeping the agreement also grows, and from a certain point it grows **faster** than the value. He admits he has no formula for the best point and offers a rule of thumb: everyone in the group should understand all the definitions. When that looks too hard, divide [@renner2001, p. 5].

The program builds a minimal version of this idea. There are 12 systems, divided into groups of the same size. Three costs, in days of work, with numbers invented for the lesson:

- each system writes two translations, at 5 days each;
- inside a group, each pair needs to come to an understanding about the definitions, at 2 days per pair;
- between two groups, somebody maintains a bridge where the subjects touch, at 8 days.

```python rodar
SYSTEMS = 12
TRANSLATION = 5
MEETING = 2
BRIDGE = 8


def pairs(n):
    return n * (n - 1) // 2


def cost(size):
    groups = SYSTEMS // size
    translate = SYSTEMS * 2 * TRANSLATION
    agree = groups * pairs(size) * MEETING
    link = pairs(groups) * BRIDGE
    return translate, agree, link


for size in (2, 3, 4, 6, 12):
    translate, agree, link = cost(size)
    total = translate + agree + link
    print(f"groups of {size:2}:", end=" ")
    print(f"{translate} + {agree:3} + {link:3} = {total}")
```

One group of twelve costs the same as six groups of two: 252 days. In the first, the money goes into meetings. In the second, it goes into bridges. The best is in the middle, with three groups of four. And all of them beat the direct path, which at 3 days per translation would cost 396.

```svg alt="Stacked bars for groups of 2, 3, 4, 6 and 12 systems, with totals of 252, 192, 180, 188 and 252 days; the lowest total is for groups of 4" legenda="Each bar adds up three costs. The grey one is the same in all of them. Yellow grows with the group, and purple grows with the number of groups. Invented numbers."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Days of work, by group size</text><rect x="30" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="30" y="150.2" width="46" height="7.4" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="30" y="75.8" width="46" height="74.4" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="53" y="68.75999999999999" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">252</text><text x="53" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">2</text><rect x="104" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="104" y="142.7" width="46" height="14.9" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="104" y="113.0" width="46" height="29.8" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="127" y="105.96000000000001" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">192</text><text x="127" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">3</text><rect x="178" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="178" y="135.3" width="46" height="22.3" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="178" y="120.4" width="46" height="14.9" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="201" y="113.4" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">180</text><text x="201" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">4</text><rect x="252" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="252" y="120.4" width="46" height="37.2" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><rect x="252" y="115.4" width="46" height="5.0" fill="#c084fc" stroke="#0f1419" stroke-width="1.5"/><text x="275" y="108.44" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">188</text><text x="275" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">6</text><rect x="326" y="157.6" width="46" height="74.4" fill="#475569" stroke="#0f1419" stroke-width="1.5"/><rect x="326" y="75.8" width="46" height="81.8" fill="#facc15" stroke="#0f1419" stroke-width="1.5"/><text x="349" y="68.75999999999999" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">252</text><text x="349" y="252" font-size="16" text-anchor="middle" fill="#a9b7c6">12</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">systems in each group</text><rect x="14" y="288" width="14" height="14" fill="#475569" stroke="#94a3b8"/><text x="34" y="301" font-size="15" text-anchor="start" fill="#e6edf3">translating</text><rect x="150" y="288" width="14" height="14" fill="#facc15" stroke="#94a3b8"/><text x="170" y="301" font-size="15" text-anchor="start" fill="#e6edf3">meeting</text><rect x="268" y="288" width="14" height="14" fill="#c084fc" stroke="#94a3b8"/><text x="288" y="301" font-size="15" text-anchor="start" fill="#e6edf3">bridging</text></svg>
```

::: limite What this model says and what it does not say
It does not say that four is the right number. Lower the cost of the meeting from 2 days to 1, and the best becomes two groups of six. Lower the bridge from 8 to 2, and four groups of three win. What holds is the **shape**: when agreement costs per pair and separation costs per bridge, both extremes are expensive. The model also assumes that any division is possible. In real life, the border follows the subject, and not the arithmetic.
:::

Defenders of the single model usually present only the cost of translation. Critics present only the cost of meetings. An honest conversation puts the three numbers on the same sheet.

## Whoever changes the format sets everyone else's diary
The shared format has a cost that direct translations do not have: it **synchronises**. If the runway changes something that only cleaning uses, the direct change involves two teams. If the field is in the shared format and the change breaks the old reading, it involves twelve.

Count with invented numbers. Each of the 12 systems asks for 1.5 changes a year: that is 18 requests. Suppose a third of them break compatibility, six a year, and that each system spends 2 days adapting.

| How to publish | Days a year | Average wait of those who asked |
|---|---|---|
| One version for each breaking request | $6 \times 12 \times 2 = 144$ | Short |
| Two fixed windows a year | $2 \times 12 \times 2 = 48$ | 3 months |

The second row assumes that adapting to three changes together costs the same as adapting to one, which is optimistic. Even so, it explains why widely used formats end up with a **calendar**.

The Brazilian payment system shows both extremes in the same document. In December 2026, the Central Bank announced the dates for version 5.14 of the message catalogue of the financial system. The deadline for requests, the day of publication, the testing and the start in production are set months ahead [@bcb2026].

The passage about Pix, the instant payment system, is the most instructive. For the messages that settle the payment, versions 5.13 and 5.14 coexist in production for **12 hours**: from midnight to noon on 27 June 2027. In that interval, everyone needs to know how to **receive** both, and each participant chooses which one to **send** [@bcb2026].

Now compare with payments between countries. A committee of the Bank for International Settlements, the CPMI, published a set of rules for the use of ISO 20022 in 2023. The old format and the new one were coexisting on the Swift network, with an end set for November 2025. To **align the use** of the new format alone, after that, the committee gave two more years, until the end of 2027 [@cpmi2023, p. 1].

| | Pix, version 5.14 | Payments between countries |
|---|---|---|
| Time allowed | 12 hours of coexistence | Two years to align the use |
| What changes | One version of the same format | The way of filling in a format already adopted |
| Who decides | A regulator, for those it authorises | Nobody obliges: the committee recommends |

The last row is written in the report: the rules are not a regulatory requirement, and a payment that does not follow them is not rejected [@cpmi2023, p. 1, 4].

Coexistence is neither good nor bad in itself. It is proportional to the difficulty of gathering everyone on the same day. The useful question for your format is: **who has the authority to set noon?** If the answer is "nobody", plan for months. The number of versions this leaves alive is the sum in [aula:soa].

::: exemplo The order that avoids the stoppage
First, everyone learns to **read** the new version. Only then does someone start to **write** in it. The Central Bank's announcement follows this order: the obligation is to receive both, and sending is free during the window. Reverse it, and the first to move brings the others down. The general step-by-step is in [aula:paralela].
:::

## The price of changing goes up with each new member
There is a third cost, which appears only with time. In the first month, two systems use the flight format, and changing a name is a corridor conversation. In the third year, there are twelve, plus two airlines that nobody knows in person.

Hanseth and colleagues call this accumulating weight the **installed base**. The resistance does not come only from programs. It grows with the number of people and organisations involved, and there is a risk that everybody waits for somebody else to begin [@hanseth1996].

A sum helps you choose the moment. Suppose changing a name costs 2 days per system and the confusion caused by the bad name costs 1 day a month, in total. With two systems, changing costs 4 days and pays for itself in 4 months. With twelve, it costs 24 days and takes two years. The defect is the same, and the right decision changed because people waited.

Hence a rule that looks contradictory: **be slow to include a field and quick to correct it at the beginning.** The first months are the only cheap season. Spend them with two systems and the most awkward case there is, and only then invite the third.

## The 18 minutes, seen by whoever designs the format
Go back to gate 6. What could the format have done at each moment?

| Moment | What happened | Which part of the format would have helped |
|---|---|---|
| Somebody created "arrival" | Two facts, one name | The defining sentence, written before the type |
| The runway filled it in | Used its own meaning | The name of who reports it, beside the field |
| The message went through | Correct type and format | None: a type check does not see meaning |
| Cleaning read it | Used its own meaning | An example with both moments in the same flight |
| The team waited | 18 minutes | An alert when the wait repeats itself over several flights |

The third row deserves a pause. Validation checks **representation**. Almost all the investment in format tools goes there, and the most expensive mistake happens in the row above and in the row below.

# linhas
## What a format needs to distinguish: the exact condition
The team's sheet has a defect in lines 5 and 6. You can say in one sentence when a shared format has this defect, and the sentence holds for any subject.

Call $X$ the set of possible situations of a flight. A target $j$ needs to know something about them, and that is a function $t_j$: for cleaning, $t_j(x)$ is the time when the aircraft stops. The shared format is another function, $e$, which takes each situation to a message. The target sees only the message. The question is whether it can recover what it needs.

::: teorema The format serves a target when it does not confuse what the target distinguishes
There is a translation $d_j$ with $t_j = d_j \circ e$ if, and only if, for all situations $x$ and $x'$,
$$ e(x) = e(x') \;\Rightarrow\; t_j(x) = t_j(x') $$
:::

::: demonstracao
**One way.** Suppose $d_j$ exists. If $e(x) = e(x')$, then $t_j(x) = d_j(e(x)) = d_j(e(x')) = t_j(x')$.

**The other way.** Suppose the implication. For each message $m$ that $e$ produces, choose any $x$ with $e(x) = m$ and define $d_j(m) = t_j(x)$. The choice does not matter: another situation $x'$ with the same message gives the same $t_j$, by hypothesis. So $d_j(e(x)) = t_j(x)$ for every $x$.
:::

The program looks for counterexamples. It compares the flights two by two and reports when the message is the same and the need is different.

```python rodar
from itertools import combinations

flights = {
    "SC 210": {"landing": "14:10", "gate": "14:28"},
    "SC 318": {"landing": "14:10", "gate": "14:19"},
    "SC 455": {"landing": "15:02", "gate": "15:20"},
}
needs = {"radar": ["landing"], "cleaning": ["gate"]}
formats = {
    "arrival only": ["landing"],
    "two fields": ["landing", "gate"],
}


def view(flight, fields):
    return tuple(flights[flight][f] for f in fields)


def confuses(carries, wants):
    return [
        f"{a} and {b}"
        for a, b in combinations(flights, 2)
        if view(a, carries) == view(b, carries) and view(a, wants) != view(b, wants)
    ]


for name, carries in formats.items():
    for target, wants in needs.items():
        found = confuses(carries, wants) or "nothing"
        print(f"{name} -> {target}: confuses", found)
```

With the "arrival" field filled in with the landing, flights 210 and 318 produce the same message. No translation, however careful, gives the nine-minute difference back to cleaning. The information was gone **before** their program began.

Three practical consequences come out of the theorem.

**The smallest sufficient format is defined by the targets.** It needs to separate two situations when some target separates them, and only then. A field that no target uses improves nothing. It is the exact version of Fowler's advice, to cover only what is communicated [@fowler2003].

**The future is a target.** Auditing, next year's statistics and the system that does not exist yet also want things. Write down who they are. "It might be useful" is not a target; "the regulator asks for the landing time every month" is.

**A poor middle spoils the rich.** If two systems with detailed data talk through a coarser format, the conversation becomes the size of the format. The CPMI records this in payments: translation between the old Swift network standard and each country's own standards sometimes cuts data, delays processing and makes it dearer [@cpmi2023, p. 2].

## Going back is harder than going
And if cleaning wants to return the message to the runway, with no loss? Research on mappings between schemas has studied this question for more than twenty years. The central result, reviewed by Marcelo Arenas and three colleagues, is discouraging: it is **rare** for a mapping to have an inverse in the strict sense [@arenas2009, p. 6].

Their example fits on one line. If the source has pairs $(x, y)$ and the target keeps only $x$, there is no way to rebuild $y$ [@arenas2009, p. 5]. The authors then study weaker notions of going back, which recover what can be recovered and leave the rest open.

Composing also surprises. Translating from A to the shared format and from the shared format to B ought to be the same as translating from A to B. Yet, in a language widely used to write these rules, the composition of two permitted rules may **not** be writable in the same language [@arenas2009, p. 3]. For a designer, the lesson is one of caution: test the whole path, source to target, and not each half. The laws of the round trip and the test that checks them are in [aula:tradutor].

## An optional field is a decision that somebody will take without you
If the format has $k$ optional, independent fields, there are $2^k$ valid shapes of the same message.

| Optional fields | Valid shapes |
|---|---|
| 1 | 2 |
| 3 | 8 |
| 7 | 128 |
| 10 | 1,024 |

The receiver needs to know what to do with each of them. Nobody tests 1,024. What really happens is that each team tests the three it has already seen and treats the rest as an error, or as nothing.

The problem is not that the field is missing. It is that it is missing **without a reason**. An absent gate time may mean that the aircraft has not stopped yet, that the sensor failed, that the flight was cancelled or that the sender does not know the field. Four different actions, one message. In the health standard FHIR, the extension most used across 125 implementation guides was the one that explains the reason for an absence, *data-absent-reason*, with 49 uses among the official extensions [@kramer2022].

A rule that fits on the wall: **every optional field has a sentence that says what its absence means.** If nobody can write the sentence, the field is not ready.

## Core, restriction and extension: three moves, and only one keeps the conversation
Large standards survive because they let each community adjust. There are two ways to adjust, and they have opposite effects.

The European invoice gives both a name. A **usage specification** (CIUS) only tightens: it makes mandatory what was optional, or forbids a value. Every message valid under the specification remains valid under the core. If it does not, what was made is an **extension** [@ceregistro]. The flight data exchange model, FIXM, uses the same division: a core with data valid worldwide and extensions for the needs of each community [@fixm].

The restriction looks safe. After all, everyone remains inside the standard. The next theorem shows where the trap is.

::: teorema Two conforming parties may be unable to exchange anything
Let $N$ be the set of messages valid under the core. There are restrictions $P \subseteq N$ and $Q \subseteq N$ with $P \cap Q = \emptyset$ whenever the core has an optional field.
:::

::: demonstracao
Let $f$ be the optional field. Define $P$ as the messages of $N$ with $f$ present and $Q$ as the messages of $N$ with $f$ absent. Both are legitimate restrictions: one makes $f$ mandatory, the other forbids it. No message has $f$ both present and absent. So the intersection is empty, and whoever accepts only $Q$ refuses everything that comes from $P$.
:::

This has already happened at the scale of countries. In the 1980s and 1990s, the network standards of the OSI model came with so many options that each government published its own "profile", with its own choice. Ole Hanseth, Eric Monteiro and Morten Hatling conclude that two national profiles were **more likely to be incompatible than to match** [@hanseth1996].

The condition that guarantees the exchange is another one. Call $S$ what the sender may send and $A$ what the receiver accepts. You need $S \subseteq A$. "Both follow the standard" says only that $S \subseteq N$ and $A \subseteq N$, and nothing follows from that. Ask for the pair, and not for the certificate.

```svg alt="A rectangle, the core, contains two ellipses that do not touch, profiles P and Q; a dashed rectangle, the extension, crosses the edge of the core" legenda="P and Q are inside the standard and exchange nothing with each other. P requires an optional field and Q forbids it. The extension carries messages that anyone who knows only the core does not understand."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="14" y="38" width="290" height="184" rx="14" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="159" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Core: everything that is valid</text><ellipse cx="88" cy="106" rx="64" ry="52" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><ellipse cx="230" cy="106" rx="64" ry="52" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="88" y="100" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Profile P</text><text x="88" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">requires it</text><text x="230" y="100" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Profile Q</text><text x="230" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">forbids it</text><path d="M159 60V152" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 5"/><text x="134" y="196" font-size="15" text-anchor="middle" fill="#fb8b8b">nothing in common</text><rect x="256" y="168" width="134" height="48" rx="10" fill="#2a1f3d" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="323" y="188" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Extension</text><text x="323" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">crosses the edge</text></svg>
```

## The hardest field is the one that says which flight you mean
Six of the airport's seven fields describe the flight. One of them **identifies** it, and that is where shared formats usually break first. "SC 210" exists every day. The partner airline sells the same aircraft under another number. If yesterday's flight was delayed until today, there are two "SC 210" on the same morning.

That is why the date is among the seven fields. And the date needs a card too: of departure or of arrival, in which place's time zone? A shared identifier needs three guarantees.

1. **One value points to one fact only.** Number plus departure date, in the time of the airport of origin, solves almost every case.
2. **The value does not change during the life of the fact.** If the flight is rescheduled, the date in the identifier stays the original one, and the new one goes in another field.
3. **Somebody issues it.** If two systems can create the flight, both will create the same flight with different names.

Renner calls the first step of any exchange finding a thing in the world that interests both sides [@renner2001, p. 1]. The identifier is where that step is recorded. When it is wrong, all the other fields are right about the wrong flight.

The national registry of people in the Brazilian public health system, SUS, shows the same at the scale of a country: much of the effort lies in identifying each citizen uniquely before exchanging any data about them [@ms2026, p. 3].

## Sometimes it is the system that has to change
The count of translations assumes that every translation is possible. Laylla Cerqueira's dissertation, at the Federal University of Espírito Santo, shows a case where it was not. She used an ontology, which is a formal model of the concepts of a domain, as an **interlingua** between software development tools [@cerqueira2016, p. 14].

One of the tools tracked problems reported by users. The interlingua distinguished eight phases in the life of a problem, such as assessed, solved and reviewed. The tool, as it came, did not. New statuses, a new flow and new fields had to be created in it, so that what the common language asked for had somewhere to live [@cerqueira2016, p. 93-94].

By the theorem, it was predictable: the source did not distinguish what the target needed. The fix left the translator and ended up in somebody's working process. The assessment was made by the author herself and outside a real environment, a limit that she declares [@cerqueira2016, p. 119-120]. Keep the question: **does this field exist at the source, or are we asking someone to start working in another way?**

## Lists change more than the format
The flight's "status" field accepts a few values: scheduled, landed, at gate, cancelled. Is this list part of the format? It looks so, and treating it so is expensive.

The European invoice gives the measure. The standard with the terms dates from 2017. The **code lists** that it uses, such as currencies and types of tax, came out in a first version in March 2019 and were at number 18 in November 2026 [@ceartefatos]. That is 18 versions of the list for one of the model. They even have a calendar: as a rule, one date in May and another in November.

The CPMI recommends the same for payments: use **external** code lists, kept separately, instead of values locked inside the message [@cpmi2023, p. 11].

For the airport, the practical rule has three parts. The list lives in a place of its own, with a version of its own. The reader needs to know what to do with a value it does not recognise, and "treat it as an error" is almost always the worst choice. And a value never changes its meaning: retire the old one and create another. If "landed" comes to mean "at gate", the 18 minutes return without any field having changed.

## The card for one field fits in seven lines
The airport's fix was to write a sentence and a person in charge. A complete card has a little more.

| Line of the card | Example: "at gate" |
|---|---|
| What happened | The aircraft stopped at its stand, with the chocks in place |
| What it is **not** | It is not the landing time, nor the expected one |
| Who reports it | The apron; failing that, the gate sensor |
| When it arrives | Up to 1 minute after the fact |
| How it is written | Date and time with zone, `2026-12-29T14:28-03:00` |
| What its absence means | The aircraft has not stopped yet, or the flight was cancelled: see the status |
| Who uses it today | Cleaning, baggage, displays |

The card is the lesson's. The second line prevents more fights than all the others. The last one is what keeps the format small: when it becomes empty, the field can leave.

The Eurocontrol manual does something similar for each of the 16 milestones, with the origin, the moment, the expected quality of the data and the effect of each one [@eurocontrol2017, p. 3-17 to 3-24]. The real example is longer than ours and asks the same questions.

## Who is in charge of the format, and for how long
Eric Evans warns of a danger that explains why the shared format should not be anybody's internal model. A model used as an interchange language becomes **frozen**: it can no longer follow the needs of the system that created it [@evans2015, p. 36]. If the runway lends its tables as the airport's format, the runway loses the right to touch its own tables.

So the format belongs to nobody, and it needs somebody. Renner proposes a panel with those who use, those who build and people trained in writing definitions. The panel's work ends only when everyone who exchanges the data **knows** the definitions. And existing systems are not obliged to change inside: each person in charge decides by cost and benefit [@renner2001, p. 4-5].

Three entry rules sum up this way of looking after it:

1. A field comes in when two systems already exchange it, or have a date to do so.
2. A field comes in with its card filled in.
3. A field goes out when the line "who uses it today" has been empty for two versions.

The first rule is the harvest that Fowler speaks of: the shared model grows out of conversations that already exist, instead of being planned whole at the start [@fowler2003].

# quebre
## The plan for the whole company has been studied, and the score is bad
Olívia's first proposal, with 60 fields, has distinguished relatives. In the early 1990s, researchers studied a method that several companies had adopted, **strategic data planning**: map the functions of the business, derive the data needs and design an architecture for everything.

Dale Goodhue and three colleagues analysed four cases in detail and summarised five reported earlier. The argument in favour was strong on paper. Field research found **more evidence of problems than of success**. They concluded that the method does not suit every situation. And that it may not be the best path even for designing a data architecture, for four reasons: it demands talented people for a long time, it costs a lot, it makes mistakes and it delivers a result that is too abstract [@goodhue1992].

The United States Department of Defense lived through its own version. The policy of standardising the data of the whole organisation gave good results in some pockets, and did not deliver integration of the whole. The way out that Renner proposes begins by denying the premise: **do not assume a single standard**, and work through communities of interest, each with the subject it needs to exchange [@renner2001, p. 1].

These are case reports, from different decades and sectors, and bad cases attract more study than good ones. Even so, in this search we did not find a study with measurement showing a single model for a whole company working as promised.

::: debate "It is a horrible idea" or "it was never done properly"?
**Stefan Tilkov**, a consultant, wrote the most quoted attack in 2015. Person and Contract are different things in different contexts, and this is reality, and not a defect of implementation. The process of agreement produces a format full of optional fields, because everyone insists on their own, and with oddities inherited from old systems [@tilkov2015].

**Hohpe and Woolf** show the gain he leaves aside: with six applications that all talk to each other, it is 30 translators against 12, with a tie at three [@hohpewoolf2003, p. 357]. The book says the number grows exponentially [@hohpewoolf2003, p. 356]; by its own sum, $n(n-1)$, the growth is quadratic. Its advice is to stay with the common model unless performance rules it out, because each message goes through two translations [@hohpewoolf2003, p. 358]. This lesson adds one more exception: a subject with a single sender.

**Where the two agree.** Tilkov accepts a shared model with three precautions: let the independent parts be defined by those who answer for them, standardise **small pieces** instead of the world, and let teams **pull** what serves them, with no push from the centre [@tilkov2015]. That is very close to what this lesson calls a format per subject.

**The lesson's reading:** the fight is about reach, and the texts are the opinion of experienced people, with no measurement. What decides your case is how many senders there are on the same subject and who will look after the cards.
:::

## Healthcare tried three times, and each attempt corrected the last one too much
The organisation HL7 has created standards for exchanging health data for decades. Its history is the best laboratory there is on the size of a shared model.

**Version 2: loose and widely used.** It spread through hospitals. But each installation demanded a lot of local adaptation, and the same message ended up with different meanings from one place to another [@mandel2016].

**Version 3: complete and heavy.** The answer was a reference model able to express any clinical statement consistently. It took about 15 years. It was criticised for being inconsistent even in its own documentation, complex and expensive to implement [@bender2013]. The complexity led to incompatible systems [@mandel2016]. The model that was going to end the difference produced more difference.

**FHIR: a small core and planned extension.** The third design starts from concrete pieces, such as Patient and Prescription, and covers what most people use. The rest comes in through profiles and extensions. The rule of thumb became known as 80/20.

One researcher went to measure whether the rule holds. Mark Kramer analysed almost three thousand profiles, from 125 implementation guides. The real proportion is closer to **65/35**: a third of what the guides consider essential is not in the core [@kramer2022]. The proliferation of profiles even earned a nickname. And the lack of a place to look for what already exists takes its toll: in the published version of the study, he found 31 different extensions for recording sex at birth.

::: limite What the 65/35 allows you to say
The measure counts elements that the guides marked as must-support, and not every guide uses that mark. The author himself recalls that the 80/20 rule was never meant as a statistic. The study shows how much is customised. It does not measure how many exchanges failed because of that.
:::

The Brazilian national health data network also chose FHIR, with an adaptation of its own [@ufgrnds, p. 16, 30]. The lesson of the three attempts is not that the third design won. It is that **a small core demands a lost-property office for extensions**, with people looking after it. Without that, the looseness of version 2 comes back through the side door.

## An in-house format, well made, that was abandoned
The same period has a case that is told less and is more useful to anyone who works in a company. In 2010, a team from Harvard and Boston Children's Hospital wanted medical applications to run on any electronic health record. A format was missing for exchanging small pieces of data, such as a prescription or a blood pressure reading. The team looked at the standards of the day, found none that served and created its own models [@mandel2016].

The work was lean and open. From 2011 to the middle of 2013, the suppliers of health records **were not interested**. Among the reasons they gave, one had nothing to do with technique: the model had not been made together with the standards community of the field [@mandel2016].

In the second half of 2013, the team took a rare decision. It dropped its own models and adopted FHIR, which was still a draft and covered more subjects. It kept what was its own: the way to open the application, the authorisation and a **minimal** set of profiles [@mandel2016]. The project grew after giving up its model.

These are the authors telling their own story, with the care that calls for. Even so, two questions go from here to your meeting. Does the format we are creating exist because the industry's one does not serve, or because we did not look properly? And did those who need to adopt it help to write it?

## When standardisation itself produces disorder
For three years, Ole Hanseth and three colleagues followed the standardisation of the electronic patient record in a hospital in Norway. What they observed goes against the intuition that more standard gives more order. The complexity generated side effects that **undermined the very aims** of the standardisation [@hanseth2006]. Whoever forces one format onto different practices pushes the difference somewhere else, where nobody is looking.

Jan Damsgaard and Duane Truex had come close to this in 2000, with trading messages between companies. The title of the article compares the standard to the bed of Procrustes, the bandit of mythology who cut or stretched his guests to fit the bed. For them, these standards work like a living language: they need to mean different things at the level of the institution and at the local level, and they will never be an "Esperanto". Their recommendation is to offer a basic grammar that each relationship adjusts [@damsgaard2000].

The version with numbers comes from financial statements in the United States. Roger Debreceny and colleagues examined the extensions created by companies between April 2009 and June 2010. **Forty per cent were unnecessary**: the standard already had an element with the same meaning [@debreceny2011]. The person did not find it, or did not recognise it, and created another. The format grew larger without saying anything new.

## Brazil exchanged 257 messages where 13 would fit
In 2017, a group coordinated by the Central Bank of Brazil, with banks, associations and infrastructure operators, compared the Brazilian message standard with ISO 20022. The scope was the transfer of funds.

For the same processes, the domestic standard used **257 messages**. The international one needed **13** [@bcb2017, p. 14, 16]. The report explains the difference without blaming anyone, and the explanation is a lesson in modelling.

**The Brazilian standard was designed by system.** Asking for a transfer between customers was message STR0008 in one infrastructure and PAG0108 in another. The request is the same. The international one was designed by **function**, and would use pacs.008 in both cases [@bcb2017, p. 16].

**Each purpose earned a message.** A court deposit, one. A salary account, another. In the design by function, the message is the same, and the purpose is one of its fields [@bcb2017, p. 16].

**The same role received many names.** Whoever receives the money appeared as credited customer, credited party, assignor, addressee and investor, in separate fields with the same function [@bcb2017, p. 18]. And the opposite also happened: a single field carried different information depending on how it was filled in [@bcb2017, p. 19].

```svg alt="257 small red squares above 13 green ones; below, messages STR0008 and PAG0108 point to a single one, pacs.008" legenda="Each square is a type of message for transferring funds, in the 2017 study. Below, an example: two systems, a single request. Data from the Central Bank of Brazil; drawing by the lesson."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Domestic standard: 257 messages</text><rect x="16" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="36" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="46" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="56" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="66" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="76" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="366" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="376" y="86" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="16" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="26" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="36" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="46" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="56" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="66" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="76" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="86" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="96" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="106" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="116" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="126" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="136" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="146" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="156" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="166" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="176" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="186" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="196" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="206" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="216" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="226" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="236" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="246" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="256" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="266" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="276" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="286" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="296" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="306" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="316" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="326" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="336" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="346" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><rect x="356" y="96" width="7" height="7" rx="1.5" fill="#fb8b8b"/><text x="14" y="134" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">International standard: 13 messages</text><rect x="16" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="26" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="36" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="46" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="56" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="66" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="76" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="86" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="96" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="106" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="116" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="126" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><rect x="136" y="146" width="7" height="7" rx="1.5" fill="#34d399"/><path d="M14 172H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="196" font-size="15" text-anchor="start" fill="#a9b7c6">The same request, designed by function</text><rect x="14" y="208" width="100" height="34" rx="7" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="64" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">STR0008</text><rect x="130" y="208" width="100" height="34" rx="7" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="180" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">PAG0108</text><path d="M236 225H270" stroke="#a9b7c6" stroke-width="2.5"/><path d="M280 225l-10 -6v12z" fill="#a9b7c6"/><rect x="286" y="208" width="100" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="336" y="231" font-size="16" text-anchor="middle" fill="#e6edf3">pacs.008</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M236 225H280"/></circle></svg>
```

Now the part that a hurried reading skips. The group did **not** recommend the change. Assessing cost and benefit was outside the work. Market participants said that the domestic standard served them well and that they were worried about the cost of changing. The larger benefit would be in operations between countries [@bcb2017, p. 37-38]. The survey also counted 26 rules that would need adjustment [@bcb2017, p. 33].

What happened later helps to complete the story. The system that settles Pix, built from scratch, uses messages from the international standard, among them pacs.008 [@bcb2026]. The older services carried on with the catalogue they had. **A new system joins the industry standard; an old system changes when there is another reason to change.** The sentence is the lesson's, and the case agrees with it.

And the lesson from the report that serves any company is another one. The greatest gain reported was having written down the processes and discovered messages that nobody used any more [@bcb2017, p. 31, 37]. Much of the value of a shared model lies in taking the inventory.

## Adopting the industry standard does not close the matter
ISO 20022 is already used or planned by 78% of the 56 payment system operators that answered a survey in 2021 [@cpmi2023, p. 2]. It looks like the end of the story. The same report spends more than 60 pages explaining why it is not: each country uses the standard in its own way, and the variation may undo the benefit [@cpmi2023, p. 3].

An example. The standard has a message of its own for returning a payment. Some markets prefer to use the one for an ordinary transfer, with a private code that means "this is a return" [@cpmi2023, p. 11]. The message is valid. The meaning exists only for those who know the code.

The remedy was a standard **on top of** the standard, with 12 usage requirements. And the most useful detail is what was left out. Three proposals fell after the public consultation. One created a field only to mark that the payment is between countries. Another added a time stamp. The third, a sign of conformity. Those who answered thought that the cost was greater than the gain. For the first two, fields that already existed would do. The third seemed unnecessary for the time being [@cpmi2023, p. 7].

A committee that manages to say no to three of its own fields is working. If yours has never refused one, be suspicious.

The European invoice went down the same road. The standard received 600 comments in consultation and was approved unanimously [@ce2017, p. 3]. The official assessment praised its flexibility and warned in the same breath that it may lead to an excessive proliferation of specifications and extensions, which should be monitored and limited [@ce2017, p. 5]. The more extensions, the higher the cost and the lower the benefit of the standard [@ce2017, p. 6]. The public registry lists 21 of them: 14 restrictions and 7 extensions, several stacked on top of others [@ceregistro]. Registration is voluntary, so the real number may be higher.

## In Brazil, the rule learned not to carry the layout
The electronic invoice may be the most used shared format in Brazil. It is mandatory, covers a single subject and changes all the time. The official page of the agreement that created it lists **43 amendments** since the 2017 republication [@confaz2005]. In May 2026, one more technical note included fields and checks for the new taxes of the tax reform [@crcsp2026].

How does a format survive that? The legal rule does not describe the fields. It says that the invoice follows the layout in the taxpayer's guidance manual [@confaz2005]. What is stable stays in the rule, and what changes stays in the manual.

The Ministry of Health reached the same separation the hard way. In 2026, a technical note proposed to establish the information model of the national registry of people of the SUS. The first version carried a table with all the fields, domains and rules inside the ordinance. The new version replaced the table with a description of the blocks of data, and sent the detail to a website, so that it could be updated without redoing the rule each time [@ms2026, p. 5].

It is worth copying at any scale. In the committee's minutes, write the subject, the owner and the rules for change. The fields go in a file with a version. Remember that the second document also has power: whoever edits the website changes other people's systems, and needs to give notice.

There is also a Brazilian example of growth by harvest. The test result model of the national network was born in 2020 for covid-19 only. It gained other diseases as they became necessary. In 2025, the official presentation recorded the agreement between federal, state and municipal governments on a revision that opens it to any laboratory test [@ms2025]. It began with an urgent question, and not with the map of all medicine.

## The committee takes longer when there is money in the choice
Why does agreeing one field take months? One part is complexity. Another is interest. Timothy Simcoe measured this in internet standards between 1993 and 2003. For each extra percentage point of company participation in a committee, the standard took 7.8 days longer than documents with no dispute. The whole case, with its limits, is in [aula:tecnicapolitica]. Here, what matters is his conclusion: the delay grows when participants have a preference for one solution and little with which to compensate the others [@simcoe2010, p. 1-2].

In the airport meeting, "which name to use" is cheap to give up. "Whose system reports the official time" may be worth a contract. When the discussion about a field gets stuck, ask what each side loses if the other definition wins. The answer is usually outside the dictionary.

## Who the format leaves out
A mandatory field is a statement about the world: every case has this. When the statement is false, the one who pays is the person who does not fit.

The technical note on the SUS registry brings the clearest example. The preferred identifier of people is the CPF, the Brazilian taxpayer number [@ms2026, p. 2]. But there are people with no civil birth registration, and therefore no CPF. The same proposal that creates the model includes a **provisional** identifier, to guarantee that these people have access to care [@ms2026, p. 4, 6]. The exception was written into the model, and not left for the receptionist to solve.

Whoever designs the format is almost never the one left out of it. Three questions help you notice earlier:

- Which real person, product or situation does **not have** this piece of data?
- What does the system do with them today: refuse, invent a value or record the absence?
- Who would complain, and does that person have a way to reach us?

There is also the opposite mistake, of sending too much. A format with all the fields hands every target data that only one of them uses. When it is data about people, this meets a legal limit: the LGPD, the Brazilian data protection law, restricts processing to the minimum necessary for the purpose [@lgpd]. The line "who uses it today" on the card answers both questions, the one about size and the one about the law. If a field with personal data reaches twelve systems and three use it, there are nine copies to explain. The decision on each case calls for the person in charge of data protection.

Values invented to get past validation are the most common way for a shared format to lie. The field is full, and the quality dashboard turns green.

## "Line: 99": the form that teaches people to lie
It is six in the evening. Wilma is registering a viola, a ten-string Brazilian guitar, that took 190 hours to make. The shared format asks for the product line, from 01 to 40. None fits, and she types 99, "other". It asks for the model, and she types 0000. It asks for the hours of manufacture per unit, and accepts 8 at most. She types 8. The system says thank you.

The instrument factory, the workshop and the numbers in this scene are fictional. The factory makes 41,000 pieces a year. Last year it bought a workshop of six people who make 52. The "Product" format already existed, with nine systems connected to it, and it was extended to the workshop without changing a field.

### What the report saw
| In the year | Factory | Workshop, by the format | Workshop, in reality |
|---|---|---|---|
| Revenue | 28.7 million reais | 754,000 reais | 754,000 reais |
| Hours of manufacture | 61,500 | 416 | 9,880 |
| Revenue per hour | 467 reais | 1,812 reais | 76 reais |

In the second column of numbers, the workshop looks almost four times as productive as the factory. Cleusa, the director, did what the report suggested: she doubled the target to 104 instruments, with the same six people. That would be 3,293 hours per person in the year, twice what each already works.

Nobody set out to lie. Wilma obeyed the field.

### The 8-hour limit had a good reason
Aderbal looks after the format and belongs to the factory. The limit was born after someone typed 80 instead of 8, and planning stopped a line for a day. Every field that changes costs two days in each of the nine systems, or 18 in all. When he hears "the workshop is different", he remembers that the factory's five shops have all said the same sentence, and that in four of them it wasn't true.

The format committee has six votes: five for the factory and one for the workshop. Wilma proposed changing the limit once. She lost by five to one, in four minutes, and didn't raise it again.

### Not fitting costs, but it depends on who is looking
Ezra Zuckerman studied American companies on the stock market, from 1985 to 1994. Those not covered by the analysts who specialised in their industries were worth less [@zuckerman1999]. Whoever doesn't fit the evaluator's drawer pays a discount, even without having done anything wrong.

Lionel Paolella and Rodolphe Durand looked at law firms in London, New York and Paris and found the **opposite**: those that spanned categories were better evaluated, and more so when the combination was more inclusive. Their proposed explanation lies in clients who expect sophisticated service and value the mixture [@paolella2016]. We read both abstracts. The stock market and the law are not forms. The pair leaves a useful question: who will read this field, and with what drawer in mind?

### Three repairs, three bills
**Open line 41, "one-off piece", and remove the limit.** That is 18 days from Aderbal's side, and the mistake of the 80 becomes possible again for all 41,000 pieces.

**A workshop extension, with the right hours.** Three days. The directors' report doesn't read extensions, and the target of 104 would still stand.

**Take the hours out of the format for the workshop.** Sales and stock stay shared, because there the two worlds are alike. For the hours, the workshop sends "not applicable", and the report shows that in words, in place of the 8.

Wilma and Aderbal put forward the third. It has a price that both say out loud. Cleusa loses the single table that compares everything. Wilma starts delivering a report of her own, every month. And the true number is there for all to see: 76 reais an hour, against 467. The false 8 protected the workshop from that conversation, until the day it became a target. Someone may ask whether it is worth keeping six people making violas. Wilma would rather answer that question than go on hiding in "other".

::: exercicio Ninety seconds with one vote in six
You represent the small area on the format committee, and the last proposal fell in four minutes. **Speak**, without reading, for up to a minute and a half. Record it and listen.
:::
::: solucao
A possible speech: "I've brought a viola. It took 190 hours. In our system it took 8, because the field won't accept more, and that 8 is mine: I'm the one who typed it. With it, the report says we yield almost four times what the factory yields, and our target has doubled to something that doesn't fit in a year. I know why the limit exists, and it protects you from a mistake that once stopped a line. So I'm not asking to change it. I'm asking for the workshop's hours to leave this format and for the report to say 'not applicable'. It costs one person three days. What you lose is the direct comparison, and today it is wrong. Does anyone here use those hours for something I don't know about?"

**Marking, from 0 to 5.** Shows the harm in one concrete case (1). Admits your own part, without grovelling (1). Recognises the reason for the rule (1). Asks for something of known size and says what the others lose (1). Ends with a question that could change the proposal (1). Going over time costs a point, and "you never listen to us" costs another.
:::

**One step up.** A principal looks for the 99s and the 0000s in every format. They are the places where someone gave up on warning you. Cleusa had a quality target: "100% of fields filled in". She got it. She also accepted that weight on the committee should follow volume, which looks fair and guarantees that the exception always loses. The workshop's impossible target was written with a number that she herself had ordered into existence.

# agora
## A plan for Monday
Choose **one** subject that several systems exchange. A week is enough for the first five steps.

1. **List the messages that exist.** Do not ask what each system has. Ask what it sends, and to whom.
2. **Build the table of S and R.** Facts in the rows, systems in the columns. Set aside the facts with a single sender: for those, ask the owner for a contract and stop.
3. **Look for the divided word.** For each field with more than one sender, ask two people from different areas to write, alone, what it means. Compare.
4. **See whether the industry already has a standard.** If it does, start from it, even if you use a small part.
5. **Write the cards for what is left.** If there are more than 15 fields, you have joined two subjects.
6. **Connect two systems.** Only two, with the most awkward case you know.
7. **Book the first review.** A date, an owner, and the question "which field did nobody use?".

The number 15 is the lesson's alarm, and not a research result. It exists to provoke the conversation.

## The page that the owner of the format keeps
A shared format needs a short document that anyone can find. This is the airport's, filled in.

| Item | What is written |
|---|---|
| Subject | Flight operations: from landing to leaving the gate |
| Outside the subject | Staff, shops, passengers, price |
| Owner | Olívia, from integration; in her absence, Benedito |
| Senders | Runway, apron, 3 airlines |
| Readers | Cleaning, baggage, displays and 6 others |
| Identifier | Flight number and departure date, in the time of the origin |
| Fields | 7, each with a card |
| Industry standard used | Names of the Eurocontrol milestones, translated |
| How to ask for a field | The sender and the reader ask together |
| When it changes | March and September; urgent corrections, with 5 days' notice |
| Coexistence | The old version is read for 90 days |
| If they disagree | The director of operations decides within 10 days |

The line "how to ask for a field" does half of the governance work alone. Whoever wants a field needs to bring the other end of the conversation. Staff and shops had nobody to bring.

The names and deadlines are invented. Keep the page shorter than one screen. If it needs a manual to be read, the format has already grown.

## When the shared format is not the answer
| Situation | Better path |
|---|---|
| Two or three systems | Direct translation, tested on both sides |
| One sender and many readers | A contract published by the owner of the fact; see [aula:contrato] |
| There is an industry standard, and the partner already uses it | The standard at the border, and your own model inside |
| The systems belong to the same team | A shared module, at the cost described in [aula:modular] |
| The goal is a single report | An analytical layer with definitions; see [aula:glossario] |
| Two areas do not even agree on what they disagree about | A vocabulary workshop before any format; see [aula:linguagem] |

The fifth row deceives many people. A report wants to compare the whole past. A message wants to act on the next minute. A format that tries both becomes too large for the message and too unstable for the report.

## How to leave a single model that already exists
Perhaps you inherited the 60-field model, in use for eight years. Deleting it is not an option, and complaining does not help. A sequence that respects those who depend on it:

1. **Measure the use.** Count, for a month, which fields arrive filled in and which targets read them. It is the XBRL table made at home.
2. **Freeze the entrance.** No new field in the old model. New requests become formats per subject.
3. **Cut out the first subject.** Choose the one with the most senders and a willing owner. Take only the fields in use.
4. **Publish both for a while.** The new format comes out of the old one by translation. Compare the values and keep the differences.
5. **Move the readers, one at a time.** The reader decides the date, within an agreed deadline.
6. **Remove the orphan fields.** In batches, with notice.
7. **Stop when it stops being worth it.** A small, stable remainder may stay where it is.

Step 1 usually changes the conversation. The argument over whether the model is good or bad becomes a list, with names and numbers. The technique of living with two versions is in [aula:paralela], and the layer that protects the new system from the old vocabulary is in [aula:acl].

## A conversation about one field, in twenty minutes
Two people, one field, one sheet. This script serves the moment when somebody says "but everyone knows what that means".

- **"Tell me about the last time you used this data."** A story, with a time and a place. The definition comes later.
- **"What would have happened if the value had been different?"** It shows which decision depends on it.
- **"Is there a case where it does not exist?"** Here come the cancelled ones, the foreign ones, those with no documents.
- **"Who would know before you that it is wrong?"** It points to the true owner.
- **"If we could send only half, which half?"** It separates the fact from the convenience.

Write the line "what it is not" together. If it comes out in less than a minute, you already agreed. If it takes fifteen, the meeting has paid for itself.

## Exercises
::: exercicio 1. Senders and receivers
A network of libraries has 3 systems that record loans and 7 that consult them. Of the 21 possible pairs, 15 are in use. The exchange "new address of the person" goes from a single system to 6 readers. How many translations does the shared format save on each subject? What do you recommend?
:::

::: solucao
**Loans:** direct, 15. With a shared format, $3 + 7 = 10$. It saves 5. **Address:** direct, 6. With a shared format, $1 + 6 = 7$. It is worse by 1, as the theorem says.

Recommend a shared format for loans and a contract published by the owner for the address. A single format for both subjects would hide the fact that only one of them pays. And the address is personal data: check which of the 6 readers need it.
:::

::: exercicio 2. Does the format serve?
The "appointment" format of a health centre carries the date and the status, which may be *held* or *not held*. The diary needs to know whether the slot became free in advance. Management needs to know how many people missed it without warning. Use the theorem to say whether the format serves each of them. Fix it with the minimum.
:::

::: solucao
Take two situations: the person cancelled the day before, and the person did not turn up. Both produce the same message, *not held*. The diary distinguishes them, because in the first case the slot became free in advance. Management distinguishes them too. The format serves neither, and no translation solves it.

Minimal fix: replace the status with three values, *held*, *cancelled* and *missed*, and add the moment of cancellation. The diary needs the moment; management needs only the three values. Notice that the reason for cancelling does not come in: nobody asked for it, and it may reveal health data.
:::

::: exercicio 3. Conforming and mute
The core of an order format has the optional fields *voucher* and *gift message*. Shop A makes the voucher mandatory. Shop B forbids the voucher and makes the message mandatory. Carrier C accepts any order in the core. Who can send to whom? How many valid shapes does the core have?
:::

::: solucao
The core has $2^2 = 4$ shapes. A sends the 2 shapes with a voucher. B sends the only shape with no voucher and with a message. C accepts all 4.

A can send to C, and so can B, because what they send is contained in what C accepts. A and B exchange nothing with each other, if each accepts only what it sends: the intersection is empty. All three are "conforming to the standard". The right certificate is per pair: *A sends to C, version 3, tested on such a date*.
:::

::: exercicio 4. The shape of the curve
In the program's model, change the cost of the bridge from 8 to 20 days. Without running it, say whether the ideal group size goes up or down. Then check. What would make the bridge expensive in your company?
:::

::: solucao
An expensive bridge favours fewer groups, and therefore larger ones. The sum: groups of 4 cost $120 + 36 + 3 \times 20 = 216$; groups of 6 cost $120 + 60 + 20 = 200$; the single group stays at 252. The best moves from 4 to 6.

Bridges become expensive when the subjects touch at many points, when the identifier is different on the two sides or when the teams do not talk. If the bridge between two groups is a lot of work, suspect the border: perhaps it is a single subject.
:::

::: exercicio 5. Critical reading
A supplier shows the Brazilian report from 2017 and says: "ISO 20022 reduces messages by 95%, so adopting it cuts integration costs by 95%". What is right and what is wrong?
:::

::: solucao
**The count of messages is right.** $1 - 13/257 \approx 0.949$.

**The conclusion does not follow.** The number of message types does not measure work. The information that was in 257 types still exists, now as values of fields, and somebody needs to handle it. The report says in so many words that it did not assess cost and benefit. The participants had exactly that doubt.

**The scope also matters.** The comparison is about the transfer of funds, and not the whole catalogue.

**What to tell the supplier:** "the report shows that designing by function avoids repetition. How much that is worth to us depends on how many messages we use and on who else already speaks the standard. Do you have a customer who measured it?".
:::

::: exercicio 6. Qualifying question: the hospital network
The fictional Aurora Network bought five hospitals in four years. There are 14 clinical systems from 6 suppliers. The test result comes out of 4 systems and is read by 11; of the 44 pairs, 31 are in use. The admission comes out of 5 systems, one per hospital, and is read by 9. The board asks for "a single model of the patient", with 180 fields, in 18 months. Two suppliers already export in the FHIR standard; one charges 90 thousand reais for each new interface. The laboratory team wants to start now, with a 12-field format of its own. The largest hospital does not use the CPF for newborns and for people without documents, and creates an internal number. There are 3 people in integration. Write the recommendation in two pages, with what would change your mind.
:::

::: solucao
**One defensible answer: two formats per subject, on top of the industry standard, and an agreement on identification before anything else.**

*Sum.* Tests: 31 direct translations against $4 + 11 = 15$. Admission: up to 45 against 14. Both subjects pay. The patient with 180 fields is not a subject; it is the union of many.

*First month: identity.* Without knowing that two people are the same, everything else goes wrong. Adopt the CPF when it exists, a provisional network identifier when it does not, and a rule for linking the two later. The largest hospital's case is not an exception to eliminate. It is a requirement.

*Months 2 to 6: tests.* Use the FHIR resource with a network profile, starting from the laboratory's 12 fields. The team gets the quick start it asked for, and the network does not get an orphan format. Test per pair, sender with receiver.

*Months 7 to 12: admission.* The same recipe, with the cards written by people from all five hospitals.

*Money and people.* Three people cannot maintain 180 fields. Negotiate the interface of the supplier that charges 90 thousand as part of renewing the contract.

*How to talk to the board.* The wish behind the request is to see the whole patient. That is a **screen** or a report, which joins subjects that have owners, and not a message with 180 fields.

*What would change my mind.* If the hospitals are going to replace all their systems with one within two years, most of the translations are disposable, and only identification is worth the effort. If the industry standard does not cover one hospital's tests well, a temporary format of its own is better than waiting.

**Marking criteria.** A sum per subject, with pairs in use (2 points). Identification handled first and with the people without documents included (2). Use of the standard without assuming that it solves everything (2). An answer to the board's request that does not dismiss it (1). A plan that fits three people (1). A condition for change that can be checked (2). Defending the single model is possible, provided the answer says who maintains the cards and how it avoids optional fields without a reason.
:::

## A small, viable research project
**Question.** In a shared format in use, what proportion of the fields has a reader?

**Why it is worth it.** The Chinese study measured what those who write fill in. In this search we did not find an equivalent measure of what those who **read** use, inside companies.

**Method.** Choose a format with at least five readers. For four weeks, record which fields are filled in across a sample of the messages. In the readers, look in the code for which fields are read. Classify each field: written and read, written and not read, read and never filled in.

**Data.** Only names of fields and counts. No values, so as not to collect personal data.

**Threats to validity.** Code that reads the whole message and stores it looks like a reader of everything; treat it as a separate category. A rare field may be vital, such as the notice of cancellation: ask before you call it useless. A single company does not allow you to generalise.

**What would change a decision.** If most fields have no reader, the first action is to remove, and not to standardise more.

# lembrar
## What is known, with the degree of certainty of each thing
| Statement | What kind of support exists |
|---|---|
| With many senders, a shared format reduces translations | Arithmetic; it always holds |
| With a single sender, it does not | This lesson's proof |
| The format needs to distinguish what the targets distinguish | Proof; the principle is old in the field |
| Data models for the whole company give more problems than results | Case studies and reports, published in 1992 and 2001 |
| The part shared by everyone shrinks with the number of participants | Measured in financial statements |
| Small cores end up heavily extended | Measured in health profiles |
| One format per subject works better in companies | Professional opinion; no measurement that we found |

The last row is the lesson's central recommendation, and it is the one with the weakest support. It agrees with the cases and with the sum of the groups. A study that compared the two choices in similar companies could bring it down.

## No format is ever finished
Enrico Coiera, who studies health informatics in Australia, proposed a conjecture: in an open system, which changes and receives things from outside, **it is not possible to create a single, persistent and definitive standard** [@coiera2023, p. 5]. He wrote it so that it can be brought down: find standards that go a reasonable time with no update, no variants and no competitors.

If he is right, the question stops being "how do we make the right format?". It becomes "how much adjustment will we need, and where does it happen?". The text offers three arrangements.

| The world of the conversation is... | Arrangement | At the airport |
|---|---|---|
| Stable and similar everywhere | Everyone uses the same standard | The flight format |
| Varied, with moderate change | Adapters in the middle | The partner airlines |
| Very varied or unpredictable | Each side adjusts on the spot | A request never seen before, by phone |

The table follows Coiera's classification [@coiera2023, p. 14-15], and the examples are the lesson's. The most provocative idea comes at the end: standardising helps people work together, and **you can work together without standardising** [@coiera2023, p. 2]. The total cost is the sum of what is agreed before and what is adjusted later. Zero on one side is expensive on the other.

Hanseth and colleagues reached a similar point from the side of networks. A widely used standard becomes hard to change, because the change needs to reach everyone. And a standard that cannot change dies. The way out is to prepare for change from the beginning, with small pieces and borders that let you replace one without touching the others [@hanseth1996].

## Will language models retire the shared format?
The argument is tempting. If a program translates any format into any other, the sum of 132 translations loses its force. What has been measured so far calls for calm.

**When the task is narrow, it goes very well.** Yikuan Li and colleagues asked a model to turn excerpts of clinical text about medicines into FHIR records. The exact match with human annotation was above 90% for every element, in 3,671 cases [@li2023]. The authors themselves warn that the model may invent a code that does not exist when it does not find a similar one.

**When the task is to find matches between schemas, it goes so-so.** Álvaro Riquelme and colleagues tested the mapping of a hospital's tables to FHIR. The type of resource came out right in every case. The right field, between 67% and 74% of the time, in the best scenario [@riquelme2025]. Marcel Parciak and colleagues compared ways of asking. The result gets worse with too little context **and** with too much, and the use they recommend is helping a person to get started [@parciak2024].

The difference between the studies has an explanation. In the first, the target and the meaning were fixed, with examples. In the others, the meaning had to be **discovered** from names and descriptions. It is Renner's separation again. Representation is becoming cheap. The semantic match still depends on somebody knowing what "arrival" means there.

The lesson's reading: these models change the sum in favour of **more formats, and smaller ones**, because the bridge becomes cheaper to write. They do not change the theorem. If the information is not in the message, no translator gives it back, and a translator that writes well may return a plausible value in its place. Demand that the program answer "there is no way to know".

## What is still open
**How much to standardise before and how much to adjust later?** Coiera treats the choice as a research problem and asks for measures of the performance of standards in use [@coiera2023, p. 7, 14]. *How to investigate:* follow two similar formats, one rigid and one flexible, and add up the hours of agreement and the hours of repair. *Threat:* different teams choose different formats for reasons that also affect the repair.

**How do you make an extension findable?** Kramer proposes a curated registry, published faster than the standard itself [@kramer2022]. *How to investigate:* measure how many new extensions repeat an existing one, before and after such a registry. *Threat:* judging whether two extensions say the same thing is, once more, a problem of meaning.

**Can you measure the quality of a format before adopting it?** The Chinese study measures surplus and missing fields in relation to use [@song2022]. *How to investigate:* apply the same measure to message formats. *Threat:* what is missing from the format also disappears from the sample, because nobody can record it.

## Five questions for an architecture review
If you have only ten minutes with whoever proposes a canonical model, use these. They come, in order, from the sum, from the theorem, from the profiles, from the cases and from the person who is left out.

1. How many systems **send** this subject today?
2. What decision does each reader take with the message, and does the format distinguish what that decision needs?
3. Is the test per pair, or for "conformity with the standard"?
4. Which field have you already refused, and why?
5. Which real case does not fit the format, and what happens to it?

Good answers to the fourth and the fifth are worth more than a pretty diagram. They show that somebody has already lived with the format.

## What would change this lesson's conclusion
I would recommend a broader model if a study appeared with several companies, measured before and after, in which the single model reduced integration time **and** the number of optional fields stayed stable. I would recommend less shared formatting if automatic translations came to say, with known accuracy, when they do not know.

Until then, the sentence that fits in your pocket is the one from the beginning, with three amendments. Standardise the conversation about **one** subject, **when more than one is speaking**, with **somebody who looks after the words**.
