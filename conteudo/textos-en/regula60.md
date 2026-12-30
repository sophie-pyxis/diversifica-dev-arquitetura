# ideia
## A sentence that brings a regulation into the design has five parts
*Regulations read on 30 December 2026, for study. Nothing here is legal advice. Scope, wording and deadlines are confirmed with whoever answers for them in your organisation.*

The first pass linked article, requirement, choice and evidence. In an interview you have about a minute to make that link out loud, and most answers lose one of the parts along the way. The loss nearly always happens in the same place: the person states the regulation and the design, and hides the fact that there was a **reading** between the two.

::: definicao A demand said out loud, in this lesson
A demand has been said when the sentence brings five parts:

1. **Source**: which text, which passage, read on what date.
2. **Scope**: why it applies to this organisation and to this part of the system.
3. **Reading**: what we understand it to ask for, and who answers for that understanding.
4. **Choice**: the design decision that meets the reading, with its price.
5. **Proof**: what we show to whoever asks, and what that proof does **not** show.
:::

The definition is this lesson's own. Compare two statements about Cooperativa Araçá, the fictional credit union.

"We follow 4.893, so we isolated Pix." It has a source and a choice. Scope, reading and proof are missing. Whoever is listening cannot tell whether the person opened the text.

"Resolução CMN 4.893, in article 3-A, asks for the Pix environment to be isolated from the other systems. It applies to us because we are an authorised institution and we exchange messages with the Central Bank's network. We read that as a cloud account for Pix alone, with its own administration; the legal team signed that reading. It costs one more account to run. A daily check reads the settings and keeps the result. It cannot see a shared password; for that there is the access review." Read it with a watch in your hand. It fits in a minute, with room to breathe.

The gain is not in sounding like a lawyer. Each part gives the other person a place to disagree **with precision**. They can challenge the reading without challenging the regulation, or the price without challenging the reading. A vague sentence only allows agreement or distrust.

## The text is public, and the norm is what people make of it
Why insist on separating the text from the reading? Legal theory has an old answer, and it bothers people who like specifications.

Hans Kelsen wrote that applying the law combines knowledge and will: studying the text reveals more than one possibility, and the body applying it **chooses** among them. José Maria Arruda de Andrade, of the University of São Paulo Law School, recalls that passage to criticise a habit of the textbooks. They define interpreting as discovering a meaning that was already there and, at the same time, admit that the methods can lead to more than one result [@andrade2008, p. 460-461]. The two do not live well together.

Another useful name is **open texture**. The expression was born in the philosophy of language, with Friedrich Waismann, and Herbert Hart took it into law. There are situations in which the word in the rule clearly applies and others that nobody foresaw, and the rules of interpretation do not remove the uncertainty, because they use general words that themselves need interpreting [@andrade2008, p. 465].

See what this does to "a dedicated and separate instance". Is a dedicated virtual machine, on a server shared with other companies, separate? And a container cluster of its own, in the same account as the portal? The text does not answer. Somebody will, and the architecture question is: **who, with what argument and on what paper**.

Hence the rule of use. The text column only takes what the text says, summarised faithfully. The reading column takes the rest, with a name and a date. If the reading falls one day, you know exactly which boxes in the design fall with it.

## Treating law as a requirement is a research field, and somebody is nearly always missing from the room
The idea of writing law in a form a machine can execute is old. In 1986 Marek Sergot, Robert Kowalski and colleagues published the British nationality act as a logic program [@sergot1986]. We read the record and the one-sentence abstract. What matters here is the date: forty years later, turning regulation into systems is still hard.

Oleksandr Kosenkov and colleagues mapped the research from 2017 to 2023 on requirements and compliance. Of 6,914 papers found, 280 remained. The most cited difficulty is the one you have already met: regulation is too **abstract** to become a requirement directly, in 37.6% of the studies that deal with difficulties. Proving compliance appears in 21.6%. And only **13.6%** of the 280 papers involved software people and legal people together [@kosenkov2024b, p. 1, 15-17].

The last number is a portrait of the research, and not of companies. Even so, it explains why published methods tend to stop where the legal doubt begins. Whoever brings the legal team to the whiteboard is doing something that even the literature does not do often.

## Four verbs ask for four different things from the design
"The regulation requires" treats everything as an obligation. Travis Breaux and Annie Antón read the United States health privacy rule sentence by sentence to turn it into requirements. They separated what is **permitted**, what is **obligatory** and the exceptions that make one rule give way to another [@breaux2008, p. 5-7]. The separation works on other texts. Here it is on four passages of the same Brazilian resolution, in this lesson's reading:

| The text says | Kind | Effect on the design |
|---|---|---|
| Keep the Pix environment isolated, physically and logically, from the other systems [@cmn4893, art. 3-A, I, "b"] | Duty to do | A new part exists because of it |
| Suppliers are forbidden access to the private keys used to sign messages [@cmn4893, art. 3-A, I, "f"] | Duty not to do | A path **must not** exist, not even for an emergency |
| A cooperative credit system may adopt a single security policy [@cmn4893, art. 2, § 2] | Permission, with minutes | One more option, which somebody has to formalise |
| The Central Bank may veto or restrict the contracting of cloud services [@cmn4893, art. 26] | Somebody else's power | A risk the design carries: what if they veto it? |

The second row is the one that surprises most when it comes to proof. An obligation is demonstrated by showing something. A prohibition is demonstrated by showing that something **does not happen**, and that needs another technique: test the forbidden path and keep the refusal. The fourth row almost never appears in an interview. Saying "the regulator can restrict this contract, and here is our plan for that day" raises the level of the conversation.

## The article points to a manual, and the manual has other numbers
Whoever reads article 3-A and stops there loses half of it. The sole paragraph also requires compliance with the technical requirements of the Service Catalogue, the Network Manual and the **Security Manual** of the national financial system [@cmn4893, art. 3-A, sole paragraph, III]. The Pix Regulation goes further: it declares that those documents are **part of it** [@pixreg, art. 2, V to VII].

The volume of the manual devoted to Pix is at version 6.01, of 9 November 2026. Compare what each floor says.

| Subject | Resolução CMN 4.893 | Security Manual, volume II |
|---|---|---|
| Separation | Pix environment apart from the other systems | Testing and production share no servers, virtual machines, containers or networks [@manualseg2026, p. 10] |
| Intrusion test | At least once a year, by independent people [@cmn4893, art. 22-A] | Every six months, together with an incident simulation [@manualseg2026, p. 11] |
| Second factor | For administrative access to Pix and STR | For privileged credentials, with a quarterly review of **all** access [@manualseg2026, p. 10] |
| Records | End-to-end trail, with a period set by the institution [@cmn4893, art. 3, § 7] | 10 years for messages exchanged with the Pix channel; 2 years for queries to the key directory [@manualseg2026, p. 41-42] |
| Time to adapt | 1 March 2026 [@cmn5274, art. 2] | 7 February 2027 for some items and 8 March 2027 for others [@manualseg2026, p. 11] |

STR is the system in which banks move their reserves.

A credit union that decided everything from the resolution would run one test a year, keep records for whatever period it found reasonable and leave testing and production on the same network. None of that contradicts the article, read alone. And the manual's first deadline falls **39 days** after this reading.

```svg alt="Four steps: resolution of the National Monetary Council, Pix Regulation, Security Manual version 6.01 and the credit union's check, with the numbers that change at each one" legenda="Go down the steps. The text becomes more concrete and changes more often at each one. Whoever stops at the first step leaves with the wrong numbers."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><rect x="10" y="12" width="286" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="24" y="37" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">CMN resolution</text><text x="24" y="59" font-size="15" fill="#e6edf3" text-anchor="start">isolate Pix; test every year</text><path d="M24 72V100H28" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M37 100l-9 -6v12z" fill="#c084fc"/><rect x="38" y="88" width="286" height="60" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="52" y="113" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Pix Regulation</text><text x="52" y="135" font-size="15" fill="#e6edf3" text-anchor="start">the manuals are part of it</text><path d="M52 148V176H56" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M65 176l-9 -6v12z" fill="#6aaeff"/><rect x="66" y="164" width="286" height="60" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="80" y="189" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Security Manual 6.01</text><text x="80" y="211" font-size="15" fill="#e6edf3" text-anchor="start">test half-yearly; 10 years</text><path d="M80 224V252H84" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M93 252l-9 -6v12z" fill="#facc15"/><rect x="94" y="240" width="286" height="60" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="108" y="265" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">The credit union's check</text><text x="108" y="287" font-size="15" fill="#e6edf3" text-anchor="start">reads the settings, daily</text><text x="200" y="328" font-size="15" fill="#a9b7c6" text-anchor="middle">Each step is more concrete and changes more often</text></svg>
```

The lower floor also ages faster. The Pix volume had three versions published between June 2025 and November 2026 [@manualseg2026, p. 4-5]. That is why the "source" part of the sentence includes the **date of reading**, and the "proof" part needs an owner who rereads the manual.

## What stays with the neighbours
Reading a regulation calmly is the subject of [aula:norma], and linking requirement, control and owner that of [aula:controleevidencia]. The content of the resolution is in [aula:cmn4893] and [aula:cmn5274], and what the Pix and STR rule demands or leaves open, in [aula:pixstr]. Comparing several regulations with each other, with theorems and a case, is in [aula:mapanormas]. Masking and tokenising, in [aula:protecao]. The right to have an automated decision reviewed, in [aula:fraudelinha]. What to tell someone waiting for a regulated request, in [aula:statusopen]. When the demand arrives after the design is ready, the case belongs to [aula:regranova].

What stays here is the encounter: a person, a whiteboard, a minute and a demand that changes the first box.

# imagine
## What the ramp teaches and what it hides
**Where it is right.** A ramp that enters the first drawing changes the position of the door, the height of the floor and the shape of the pavement. It moulds the building. One that arrives later fits into what is left. Isolating Pix does the same: it changes account, network and access, which are the foundations of the rest.

**Where it misleads.** You can see a ramp. Anyone passing in the street knows whether it exists. You cannot see a separate cloud account, still less a key kept in the wrong place. The regulation needs an artificial eye, and that eye can fail too.

**What it hides.** Three things:

- **Somebody measured the ramp.** There is a maximum slope, and it is in another document. The article says "accessible"; the number lives in the annex.
- **A correct ramp may not serve.** It meets the measurement and ends at a door that opens outwards. The letter was met, and the person is still outside.
- **Was anyone who uses a wheelchair asked?** The text protects someone. If that person does not appear in the design, the team works to please the inspector, and that changes the choices.

All three return in the next parts.

# preveja
## "I would notice if something were missing"
Make the prediction about yourself. Someone hands you a passage of a regulation and a list of a system's requirements. Can you say which requirements already meet the regulation and which do not yet?

Aaron Massey and colleagues put that question to graduate students of software engineering, with a health record system and the United States health regulations, and compared the answers with those of specialists in the subject. The conclusion is harsh: the average person in the group was poorly prepared to write, with any confidence, software that complies with the law, and domain specialists are an absolute necessity [@massey2011]. We read the abstract, which does not give the size of the group.

They are students, and it is a difficult law. Even so, the result corrects the most common guess in an interview, that careful reading settles it. Care helps you **find the question**. The answer still needs another person. Out loud: "this is my engineering reading, and I would take these two words to the legal team". That sounds more senior than certainty.

## Everybody mixes up the letter and the intention, lawyers included
A restaurant bans dogs so as not to disturb its customers. A blind person comes in with a guide dog, quiet. Was the rule broken?

Noel Struchiner, Ivar Hannikainen and Guilherme de Almeida, linked to PUC-Rio and FGV in Rio de Janeiro, put questions like this to hundreds of people. The guide dog split the group down the middle: 48% said yes [@struchiner2020, p. 317]. In another study in the same paper, with 200 people and four rules, they separated the cases in which the **letter** and the **intention** point different ways.

| The case | Estimated chance of saying "the rule was broken" |
|---|---|
| Breaks the letter and the intention | 93% |
| Breaks only the letter | 62% |
| Breaks only the intention | 22% |
| Breaks neither | 4% |

The numbers come from a sample of volunteers recruited through social media, and the pattern held among those with legal training [@struchiner2020, p. 318-319]. The letter weighs more, and the intention counts too. In another experiment, people answering spontaneously gave more weight to the intention; people led to separate the two questions kept closer to the letter [@struchiner2020, p. 324].

Take the table to Araçá. The risk lives in the two middle rows.

- **Breaks only the letter.** A dedicated cluster of machines, with its own network and administration, inside the portal's account. It may protect as well as a new account would. Whoever inspects by the letter will ask where the "separate instance" is.
- **Breaks only the intention.** Two separate accounts, and the **same person** administers both with the same password. The team thinks it has complied, and whoever steals one password takes both. Only 22% of the people in the study saw a breach in cases of this kind. It is the one nobody points out in the meeting.

The question that protects you on both sides fits in one line: **"what accident does this article want to prevent, and does our design prevent it?"**

## "That is for the legal team"
Kathrin Bednar, Sarah Spiekermann and Marc Langheinrich interviewed six senior engineers from large companies and research centres about privacy. Five thought the subject is legal and that technology only comes in once the law is settled. Only two felt responsible for putting protection into the system, and both contradicted themselves during the conversation. Working with lawyers was described as difficult and tiring [@bednar2019]. It is a very small group. The value is in the mechanism: each side waits for the other to finish first.

In Brazil, Edna Dias Canedo and colleagues, of the University of Brasília, surveyed 68 practitioners before the LGPD, the data protection law, came into force. About 31% agreed that they understood the law well enough for their own work, and only 38% said the organisation had informed the team about it [@canedo2020]. The data is from 2020, and the picture may have changed.

The second number is more interesting than the first. Before asking whether engineering understands the regulation, it is worth asking whether anyone **told** them. The section "Break it on purpose" brings the case of a bank where nobody did.

## "Fixing it at the end costs a hundred times more"
This sentence appears in almost every defence of "compliance from the start". Be careful with it. Tim Menzies and colleagues looked for the effect in 171 projects and found no sign that resolving a problem late consistently cost much more [@menzies2016, p. 1]. The study is about defects, in small and medium projects of one disciplined process, as [aula:decisao] discusses. It does not measure legal demands.

So why bring the regulation in early? For a narrower and more defensible reason. Some demands fall on parts that **many others use**: the account, the network, identity, the record format. Changing one of them drags along whatever leaned on it. Others fall on the edge: the text of a screen, the deadline of a report. Those can wait.

In an interview, the distinction is worth more than the stock phrase. "This demand touches the foundation, so it comes in now. That one touches a screen, so it comes in week four." Whoever says that **everything** has to come in on day one has not prioritised anything.

## "The review before launch will catch it"
Evelyn Kempe and Aaron Massey interviewed 15 practitioners from 13 organisations about how they deal with regulatory demands. Release was the ultimate focus of the reviews, and the authors warn that reviewing before launch does not cover the whole life of the system. One finding goes against common sense: most suggested that having a defined process **frees** people rather than weighing them down [@kempe2021]. We read the abstract.

It makes sense. The weight is in finding out the day before. Whoever knows which four questions to ask, and whom to ask, spends an hour in the second week, and not three days in the last one.

# rodar
## The same minute, said three ways
Marlene asks: "How does regulation appear in your design?". Three candidates, on the same Araçá case, with the same technical knowledge.

**The first one names.** "We follow 4.893, 5.274, the LGPD, the Pix regulation and good market practice. Compliance validates it at the end." Five names and no consequence. Marlene has nothing to ask, except: "what would change on this whiteboard if 4.893 did not exist?". The honest answer would be "nothing", and that closes the subject.

**The second one recites.** "Article 3-A, item I, letter b, added on 18 December 2025, orders physical and logical isolation, keeping an instance that is dedicated and separate from the other environments." The memory is admirable. But she repeated the text and stopped before the design. Marlene asks: "does a dedicated container cluster comply?". The candidate repeats the letter.

**The third one translates.** "Three demands touch this first box. Pix is isolated, and we read that as its own account; the legal team signed. The record follows the operation from end to end, so the identifier is born here and crosses the three boxes. And testing does not share a network with production, with a deadline in February. I show the first one with a daily check of the settings. The third is still open."

The third used fewer articles and more design. Notice what she did with what is missing: she said it. One open demand, with a date, gives more confidence than a whole list of "yes".

::: exemplo What Marlene wrote down
**First:** knows the names. No link to the design.

**Second:** read the text. Did not separate text from reading.

**Third:** three demands, three boxes affected, one reading with an owner, one proof with a limit, one open item with a date. Ask: who administers the new account?
:::

Marlene's last question is the one about purpose. The conversation went up a floor because the answer left room for it.

## Another minute: "and if the cloud is outside the country?"
Marlene changes one word of the case. The cloud region chosen is abroad, because a service that Araçá wants exists there. Ícaro has a minute.

He writes five lines before speaking. The resolution deals with the subject in two articles, and the table shows what each piece does to the whiteboard [@cmn4893, art. 15 and 16].

| What the text asks for a relevant service abroad | What changes in the design or the plan |
|---|---|
| An information-sharing agreement between the Central Bank and the country's supervisor | The list of countries comes **before** the list of services |
| Without an agreement, ask for authorisation at least 60 days before contracting | A date in the schedule, on the critical path |
| Define beforehand the countries and regions where the data may be | Automatic replication to another region has to be locked |
| Make sure the law there does not block access to the data by the institution and the Central Bank | Legal opinion; who holds the encryption key becomes a design matter |
| Provide an alternative if the contract ends | A rehearsed exit plan, as in [aula:saida] |
| Report the contract within ten days | One person responsible and one reminder |

What he says: "We can use a region abroad, and what decides first is the country, not the price. If there is an agreement, we report within ten days of contracting. If there is none, it is sixty days in advance, and that changes the delivery date. In the design, I lock the replica to the declared regions and keep the key here. The price is losing the automatic copy to a third region. The proof is a rule that prevents creating anything outside the list, and the refused attempt is kept."

Notice two things. Ícaro did not say "we cannot". Many people answer that bank data does not leave Brazil, and the text deals in **conditions**. And the most expensive row for the project was a deadline, and not a box. Whoever looks for the regulation only in the design misses the one that lives in the calendar.

The table summarises, in this lesson's words, a longer text. Whether the service is relevant is defined by the institution itself, with criteria that article 12 sets out. That goes in the reading column too.

## A demand is a pair of scissors
What does a regulation do to a design, seen as arithmetic? It **cuts**. Before it, many designs are possible. Afterwards, the ones that fit remain.

The program lists every design that can be formed from five choices of two options each. That is $2^5 = 32$. Each option has an invented monthly cost, in thousands. The four demands come in one at a time.

```python rodar
from itertools import product

parts = {
    "account": {"shared": 0, "own": 3},
    "administrator": {"the same": 0, "separate": 1},
    "trail": {"partial": 0, "complete": 2},
    "testing": {"together": 0, "apart": 1},
    "key": {"with supplier": 0, "in house": 1},
}
rules = [
    ("Pix isolated", "account", "own"),
    ("end-to-end trail", "trail", "complete"),
    ("key away from supplier", "key", "in house"),
    ("testing kept apart", "testing", "apart"),
]


def designs():
    for combo in product(*parts.values()):
        d = dict(zip(parts, combo))
        yield d, sum(parts[p][d[p]] for p in parts)


alive = list(designs())
print("possible designs:", len(alive))
for name, part, value in rules:
    alive = [v for v in alive if v[0][part] == value]
    print(f"after '{name}': {len(alive)}")
for d, cost in alive:
    print(cost, "thousand a month, administrator:", d["administrator"])
```

Of 32 designs, 2 remain. They differ in one choice that none of the four demands touched: who administers the new account. The cheaper one keeps the same administrator, and it is exactly the one that meets the letter and loses the intention.

The sum teaches you to talk about cost honestly. "Regulation costs 7 thousand a month" is a wrong sentence. The right comparison is between the cheapest design **with** the demands and the cheapest **without** them, and part of the difference is money the credit union might spend anyway, because a complete record also shortens the investigation of a defect.

```svg alt="Rows of squares: 32 possible designs become 16, 8, 4 and 2 as four demands come in; the two that remain differ in who administers the account" legenda="Each row is a demand. The filled squares are the designs that still fit. Two remain at the end, and the choice between them is yours, not the regulation's."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Designs that still fit</text><text x="12" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">with no demand at all</text><text x="388" y="58" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">32</text><rect x="12.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="118.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="130.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="141.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="153.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="165.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="177.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="189.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="200.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="212.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="224.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="236.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="248.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="259.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="271.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="283.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="295.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="307.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="318.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="330.6" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="342.4" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="354.2" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="366.0" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="377.8" y="66" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="12" y="110" font-size="15" fill="#facc15" text-anchor="start">Pix isolated</text><text x="388" y="110" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">16</text><rect x="12.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="118.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="130.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="141.8" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="153.6" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="165.4" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="177.2" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="189.0" y="118" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="200.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="118" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="162" font-size="15" fill="#facc15" text-anchor="start">end-to-end trail</text><text x="388" y="162" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">8</text><rect x="12.0" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="71.0" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="82.8" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="94.6" y="170" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="106.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="170" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="214" font-size="15" fill="#facc15" text-anchor="start">key away from supplier</text><text x="388" y="214" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">4</text><rect x="12.0" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="47.4" y="222" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="59.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="71.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="82.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="94.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="106.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="222" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="12" y="266" font-size="15" fill="#facc15" text-anchor="start">testing kept apart</text><text x="388" y="266" font-size="17" fill="#e6edf3" text-anchor="end" font-weight="700">2</text><rect x="12.0" y="274" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="23.8" y="274" width="9" height="13" rx="2" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><rect x="35.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="47.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="59.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="71.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="82.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="94.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="106.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="118.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="130.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="141.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="153.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="165.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="177.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="189.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="200.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="212.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="224.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="236.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="248.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="259.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="271.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="283.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="295.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="307.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="318.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="330.6" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="342.4" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="354.2" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="366.0" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><rect x="377.8" y="274" width="9" height="13" rx="2" fill="none" stroke="#3b4856" stroke-width="1.5"/><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">Between the last 2, the choice is yours</text></svg>
```

::: teorema The order of the demands does not change who remains, and changes how much is lost on the way
Let $D$ be a finite set of designs and $R_1, \dots, R_n$ demands, where $R_i \subseteq D$ is the set of designs that meet demand $i$. Then:
1. the set of those that remain, $R_1 \cap \dots \cap R_n$, does not depend on the order;
2. adding a demand never brings back an eliminated design;
3. if the team chooses a design that meets only the first $k$ demands, it survives the others only if it was already in $R_{k+1} \cap \dots \cap R_n$.
:::

::: demonstracao
**1.** Intersection of sets is commutative and associative: belonging to it means belonging to every $R_i$, and "every" has no order.

**2.** $R_1 \cap \dots \cap R_{n+1} \subseteq R_1 \cap \dots \cap R_n$, because whatever is in all $n+1$ is in the first $n$.

**3.** The chosen design is in $R_1 \cap \dots \cap R_k$. It is in the complete intersection if and only if it is also in each of the other $R_i$.
:::

Item 3 is the ramp, written in symbols. Item 2 says how to use the little time an interview gives: start with the demand that **cuts most** and that touches the part the others depend on. If it brings down your favourite design, you found out in minute five.

::: limite What the scissors do not show
The model assumes that each demand answers "yes" or "no" to each design. "Suitable measures" does not answer like that. It also assumes that demands only cut, and regulations have **exceptions**, which give options back when a new fact appears. The section "Line by line" deals with that. And it assumes you listed every design, which nobody does.
:::

## Carry on with your reading or stop to ask?
Ícaro thinks "dedicated instance" means an account of its own. He can carry on, or he can ask the legal team, which costs half a page and a few days. When is it worth it?

Call $p$ the chance that the reading is wrong. If he carries on and was wrong, he pays for the late repair, $T$. If he asks, he pays for the question and the wait, $q$, and, if he was wrong, the early repair, $C$. Asking pays when

$$ q + pC < pT \quad\Longleftrightarrow\quad p\,(T - C) > q . $$

```python rodar
def cost(p, now, later, question, waiting):
    """p: chance that the reading is wrong"""
    carry_on = p * later
    ask = question + waiting + p * now
    return carry_on, ask


print("wrong  later  carry on  ask")
for p in (0.05, 0.2, 0.4):
    for later in (20, 200):
        s, q = cost(p, now=10, later=later, question=2, waiting=4)
        best = "ask" if q < s else "carry on"
        print(f"{p:>4.0%} {later:>7} {s:>7.0f} {q:>8.1f}  {best}")
```

The values are invented, in thousands. Read the rows in pairs. When the late repair costs 20, carrying on wins even with a 40% chance of error. When it costs 200, asking wins already at 5%. **Your confidence weighs less than the size of the damage.** Almost everybody argues about the first ("I am sure that is what it means") and forgets the second.

There is a third way out, which the sum suggests: lower $T$. If the Pix account is created by code, with name and network in a single file, redoing it costs little, and the question can run in parallel. The technique is in [aula:reversivel]. Out loud: "I am carrying on with this reading because going back costs two days; the other one, which would cost two months, I ask about first".

The $T$ in the formula only holds money. The real damage may include a customer without access, a sanction or a leak. For those, set a ceiling, and not an average: there are errors nobody should bet on.

## From the minute to the week's work
The sentence was good, and Ícaro got the job. What happens to it on Monday? If it stays in the memory of the interview, it vanishes. The sheet in the section "Your turn" holds the demand. What is missing is its path to the people who build.

An arrangement that fits a small team, proposed by this lesson:

1. **Entry.** One person, with a name, follows the publications of the Central Bank and of the data protection authority, and the versions of the manuals. Twenty minutes a week.
2. **Sorting.** They answer two questions: does it apply to us? does it touch any box? If both are "no", they record the reason and close it.
3. **Reading in pairs.** Engineering and legal, one hour, with the text and the design open. One sheet per demand comes out.
4. **Work item.** The sheet becomes a task for the team that owns the box, with the **accident it prevents** written on the first line. Whoever writes the code needs to know why it exists, because they will make twenty small decisions that nobody foresaw.
5. **Proof.** The check is born together with the change, in the same delivery, with the planted fault.
6. **Return.** When the regulation changes, the sheet points to the box. When the box changes, it points to the regulation.

Step 4 looks like a detail. In a later section there is a bank where it did not happen. And step 6 works both ways: one day someone will propose joining the two accounts to save money, and the sheet is what stops the saving from undoing the protection by accident.

## How long a hole stays open before anyone sees it
Araçá's check runs every day. The old spreadsheet was yearly. How much is the difference worth?

::: teorema Average exposure
A hole appears at some instant, uniformly distributed, within an interval of length $I$ between two checks. Each check that looks at it finds it with probability $a > 0$, independently. The average time until discovery is
$$ \frac{I}{2} + I\,\frac{1-a}{a} . $$
:::

::: demonstracao
The time until the next check is uniform on $[0, I]$, with mean $I/2$. If that check misses, another $I$ goes by, and so on. The number of misses before the first hit is geometric, with mean $\sum_{k\ge 0} k(1-a)^k a = (1-a)/a$. The mean of the sum is the sum of the means.
:::

```python rodar
import random


def mean_open(interval, finds, times=40000):
    s, total = random.Random(4), 0
    for _ in range(times):
        wait = s.uniform(0, interval)
        while s.random() > finds:
            wait += interval
        total += wait
    return total / times


def formula(interval, finds):
    return interval / 2 + interval * (1 - finds) / finds


print("interval  finds  sum  draws")
for days, finds in ((365, 1), (30, 1), (1, 1), (30, 0.5), (1, 0.5), (1, 0.1)):
    print(f"{days:>6} d {finds:>6.0%} {formula(days, finds):>6.1f} {mean_open(days, finds):>7.0f}")
```

The "draws" column checks the formula with 40 thousand simulations, rounded. A perfect yearly check leaves the hole open for half a year, on average. A daily one that hits half the time, for a day and a half. Frequency beats perfection, comfortably.

Until the case that the formula leaves out turns up.

::: teorema Repeating does not widen what is looked at
If the check only looks at a fraction $c$ of the places where the hole can be, and the hole falls anywhere with equal chance, then, after however many checks, the chance of having found it never exceeds $c$.
:::

::: demonstracao
With probability $1-c$, the hole is outside what is looked at, and no check finds it. With probability $c$ it is inside, and after $n$ checks it has been found with probability $1-(1-a)^n \le 1$. The total is $c\,(1-(1-a)^n) \le c$.
:::

A daily check that looks at 1% of the problem stays blind to 99% of it, for ever, with 365 green reports a year. Keep that number. It comes back in a real case.

# linhas
## A clause of 31 words hides six design questions
Requirement A of the case comes from a short clause. Read it the way you read a function signature: each word is a parameter that somebody has to fill in. The right-hand column is this lesson's reading.

| What is written, translated [@cmn4893, art. 3-A, I, "b"] | The question it opens | Who can answer |
|---|---|---|
| "in the case of electronic data communication on the financial system's network" (the condition of the item) | Does Araçá exchange messages with that network? Directly, through a provider or through the central cooperative? | Whoever looks after the link with the Central Bank |
| **Physical** isolation | What is physical in the cloud: machine, network, zone, account? | Legal, with engineering at the table |
| and **logical** | Who can get in on both sides? | Security |
| of the **Pix environment** | Is anti-fraud inside? And the statement? And the copy for the report? | Architecture |
| from the institution's **other systems** | Does the system that pays the building's electricity bill count as other? It does. | Nobody argues, and many forget |
| **dedicated**, separate **instance**, in the cloud | Account, subscription, cluster, machine? | Legal signs, architecture proposes |

The first row deserves a minute. The item deals with whoever communicates over that network. A single credit union may take part in Pix through another institution, and the answer changes who carries out each control. The resolution treats the communication service with that network as relevant **whatever the form of connection** [@cmn4893, art. 22-B, § 1], which suggests that hiring a provider does not take the subject off the table. It suggests, and does not settle: it is the first question for Araçá's legal team.

The fourth row is the one that changes the whiteboard most. The clause protects an "environment" and does not say where it ends. If anti-fraud reads and decides inside the payment, there is a good argument for it to live there. If the sales report reads a copy the next day, there is a good argument for it to live outside and receive the data through a narrow door. **The boundary of the environment is an architecture decision with a legal consequence.** Draw it with a line and write why each box is on one side or the other.

```svg alt="A dashed line surrounds the Pix environment with payment, anti-fraud and keys; portal and report stay outside and receive data through a single door" legenda="The yellow line is the boundary. Ask each box inside why it needs to be there, and each arrow that crosses the line who authorised it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="12" y="38" width="212" height="250" rx="12" fill="#1a1d14" stroke="#facc15" stroke-width="3" stroke-dasharray="9 6"/><text x="118" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Pix environment</text><rect x="28" y="54" width="128" height="60" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="92" y="90" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">payment</text><rect x="28" y="130" width="128" height="60" rx="9" fill="#43242a" stroke="#fb8b8b" stroke-width="2" /><text x="92" y="166" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">anti-fraud</text><rect x="28" y="206" width="128" height="60" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="92" y="242" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">keys</text><rect x="184" y="120" width="78" height="72" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="223" y="151" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">single</text><text x="223" y="172" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">door</text><text x="330" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">outside</text><rect x="296" y="62" width="94" height="56" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="343" y="96" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">portal</text><rect x="296" y="192" width="94" height="56" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="343" y="226" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">report</text><path d="M262 140C282 134 278 96 288 92" fill="none" stroke="#a9bdd3" stroke-width="2.5"/><path d="M294 90l-11 -2 5 11z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 140C282 134 278 96 288 92"/></circle><path d="M262 172C282 178 278 214 288 218" fill="none" stroke="#a9bdd3" stroke-width="2.5"/><path d="M294 220l-6 -9 -5 10z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 172C282 178 278 214 288 218"/></circle></svg>
```

## The "end-to-end" trail is three demands, and the third is the forgotten one
Requirement B comes from § 7, which has three items [@cmn4893, art. 3, § 7]:

1. trails of the processing from **end to end**, with records that help find failures and unusual behaviour;
2. a retention period **defined** according to the kind of processing;
3. **secure** retention of those trails.

"Turn on the trail in Data" meets a piece of the first. To follow an operation through the three boxes, the same identifier has to cross them. Three complete records, each with its own number, are three stories that nobody can put together at two in the morning.

The second item looks open. In Pix, the manual has already filled in part of it: 10 years for the messages exchanged with the channel, with the signature and the certificate data; 2 years for queries to the key directory; times always in UTC, the world reference time [@manualseg2026, p. 41-42]. The manual adds that the Central Bank may ask for the data decrypted. An encrypted copy whose key was lost is not a trail.

The third is where the design fails quietly. If whoever administers the system can also delete the record, the trail proves whatever that person wants. In an interview, "who can delete this?" is a ten-second question that shows experience. And long retention bumps into another right: records with personal data cannot grow without a reason, as [aula:lgpd] shows with sums.

## An exception can give back what the rule took away
The scissors of the previous section only cut. Law does not work only like that. The general rule holds **until** an exception appears, and the exception may have another inside it.

Breaux and Antón measured the size of this. From the 55 pages of the privacy rule they studied, two people extracted 300 access rules, with 1,894 conditions. There were 58 explicit exceptions. Translated into "this rule gives way to that one", they became more than **12,205** priorities between pairs of rules. The extraction took about 55 hours, half of them on the priorities alone [@breaux2008, p. 12].

Denis Merigoux, Nicolas Chataing and Jonathan Protzenko made that structure the centre of a programming language for laws, Catala. Each definition has a general case and nested exceptions. If two exceptions hold at the same time and nobody said which wins, the program **stops with an error**, instead of choosing in silence [@merigoux2021, p. 10, 12]. The program below imitates the idea in a few lines, with the scope of the resolution.

```python rodar
def decide(facts, rules):
    """rules: (name, condition, answer, exceptions)"""
    valid = []
    for name, condition, answer, exceptions in rules:
        if condition(facts):
            inner = decide(facts, exceptions)
            valid.append(inner or (answer, name))
    if len(valid) > 1:
        raise ValueError(f"conflict: {[v[1] for v in valid]}")
    return valid[0] if valid else None


outside = {"payment institution", "consortium", "foreign exchange broker"}
rules = [
    (
        "art. 1",
        lambda f: f["authorised"],
        "CMN 4.893",
        [
            ("sole paragraph", lambda f: f["kind"] in outside, "another Central Bank rule", []),
        ],
    ),
]
for kind in ("credit union", "consortium"):
    facts = {"authorised": True, "kind": kind}
    print(kind, "->", *decide(facts, rules))

rules.append(("contract", lambda f: f["authorised"], "contract rule", []))
try:
    decide({"authorised": True, "kind": "bank"}, rules)
except ValueError as error:
    print(error)
```

The credit union falls under the general rule. The consortium administrator is also authorised by the Central Bank, and the sole paragraph sends it to other regulation [@cmn4893, art. 1, sole paragraph]. A new fact **removed** a conclusion. In the logic of mathematical proofs that does not happen: what has been demonstrated stays demonstrated. In law it happens every day, and that is why "4.893 applies to financial institutions" is an incomplete sentence.

The last line shows the useful case. A contract also says something about the same subject, and nobody wrote down which prevails. The program refuses. A team, in the same situation, tends to choose the one already implemented and move on. Prefer the refusal: write "conflict: resolution and contract, no order defined" and take the question to someone.

## Translating with someone who knows the law, at the same table
The same paper on Catala describes how the translation is usually done. In French public bodies, the legal team writes a specification in prose, and the systems team programs from it, often without going back to the law. The interviews showed that the division is a fiction: the specification comes out ambiguous, and both sides spend hours on the phone [@merigoux2021, p. 23].

The authors' proposal is to put the two people in front of the same file, with the paragraph of the law next to the passage that executes it. When they did this with French family benefits, they found an error in a simulator with open source code: an income cap was applied to families with one child in the overseas territories, where the law waives it [@merigoux2021, p. 26].

Two cautions hold back the enthusiasm. Whether lawyers can read the code was tested with 18 law students. The authors planted an error, swapping "less than or equal" for "greater than or equal". Of the 7 who declared that the code did exactly what the law said, 2 noticed [@merigoux2021, p. 23-25]. The authors found the result encouraging, after two hours of contact. Read it from the other side too: **five out of seven did not see the inverted rule**. Asking the legal team to "validate" a settings screen in a half-hour meeting carries that risk.

The second caution is about reach. The language was made for laws that are already calculations, such as tax and benefits. "Suitable measure" and "separate instance" are not. How much of a regulation can become an automatic test is the subject of [aula:normacodigo].

## A method finds what a straight read skips
Is it worth having a method, or is careful reading enough? Priscila Engiel compared the two in her thesis at PUC-Rio. Five people with experience in requirements received seven pages of law and a list of existing requirements. Two worked in their own way, and three followed a process of annotating the text before comparing.

The two without a method went straight at it: they read a passage of the law and compared it with the list. They found 4 and 7 of the 10 missing functional requirements, and **none** of the 4 non-functional ones. The three with a method found from 7 to 10 of the former and 3 or 4 of the latter, with a few more minutes [@engiel2018, p. 102-103]. Five people do not prove a difference, and the answer key was the author's own. The detail of the zero is what matters.

A non-functional requirement is the "how": how securely, for how long, with what trace. It is most of what a banking rule asks for. Whoever compares passage by passage looks for **functions** in the law and skips over the adjectives. A two-minute antidote: before looking at your design, underline only the adjectives and adverbs in the text. "Dedicated", "separate", "secure", "timely", "end to end", "at least". Each one becomes a question.

## The regulation has a calendar, and the calendar can be programmed too
"Does it apply to us?" has a sister: "**when** does it apply?". On the same Araçá sheet there are three dates.

```sql rodar
create table demand(item text, source text, since date);
insert into demand values
 ('isolate the Pix environment', 'CMN 4.893', '2026-03-01'),
 ('yearly intrusion test', 'CMN 4.893', '2026-03-01'),
 ('separate test environment', 'Manual 1.1 a', '2027-02-07'),
 ('half-yearly test', 'Manual 1.1 e', '2027-02-07'),
 ('keys in a hardware vault', 'Manual 1.1 c', '2027-03-08'),
 ('watch round the clock', 'Manual 1.1 d', '2027-03-08');
select day, count(*) filter (since <= day) as in_force,
  count(*) filter (since > day) as to_come,
  min(since) filter (since > day) as next_date
from demand, (values (date '2026-12-30'),
  (date '2027-02-10'), (date '2027-03-10')) d(day)
group by day order by day;
```

On the day of this reading, two of the six rows have passed their deadline to adapt and four are still to come. The query serves for planning and for answering with precision. "We have no separate testing environment" changes meaning with the day: in December it is a plan, on 8 February it is a failure.

A date can also hide ambiguity. Raphaël Monat, Aymeric Fromherz and Denis Merigoux show that adding months or years gives different answers depending on the tool. Two years after 29 February 2004 is 28 February 2006 in a common Java library and 1 March in a common Linux utility [@monat2024, p. 2]. Whoever calculates "five years from the date of the test", the resolution's period for keeping the result of the intrusion test [@cmn4893, art. 23, X], runs into this once every four years. The way out is short: add, and delete **after** the later of the two dates.

## A proof has four measurements
"Show me", Marlene asked. What makes a proof good? Four questions come out of the previous sections. The table is this lesson's own.

| Measurement | Question | At Araçá |
|---|---|---|
| Object | Does it look at the system, or at somebody talking about the system? | Settings read, and not a spreadsheet |
| Coverage | What fraction of what the demand asks does it see? | Accounts and trail; it does not see passwords or people |
| Reach in time | When is it from, and how often is it redone? | Every day; result kept with a date |
| Ability to find | If I create the fault on purpose, does it show up? | Not tested yet |

The fourth row is the one almost nobody answers. A check that has never failed anything may be a sign of a house in order or of a broken check, and the two reports are identical. The way to know is to plant a fault in a safe environment, for example a portal resource created on purpose in the Pix testing account, and see whether the alarm rings. A measurement study on online shops, described further on, did this with security seals.

There is one more measurement, which depends on where you stand. Sâmmara Ferrão, in a dissertation at the University of Brasília, turned the LGPD into 129 privacy requirements and tried to verify, from the documentation and the public screens, how many of them three large banks met in the Open Banking journey. In one of them, **40%** of the requirements could not be assessed from what was visible outside [@ferrao2022, p. 82]. Whoever inspects from a distance has the same limit. A good proof is also a proof that another person **can** see.

Prohibitions ask for a different proof. For "no supplier has access to the private key", the settings say who has permission, and the test **tries** to use the key with the supplier's identity and keeps the refusal. The two together are worth more than either alone.

## A proof is an argument, and an argument has a weak link
The check says: "the Pix account only holds Pix resources". From there to "we comply with article 3-A" there is a path of sentences, and each one can be attacked.

1. The check read the **real** settings. (What if it read the testing ones?)
2. The list of what is a "Pix resource" is **right**. (Who maintains it?)
3. A separate account **means** an isolated environment. (That is the reading; who signed it?)
4. An isolated environment is what the article **asks** of this organisation. (That is the scope.)

Writing out the whole chain, with claim, argument and evidence, is a practice from the safety of critical systems and has a name: **assurance case** [@rushby2015]. For an interview, use the short version: say out loud the link you are least sure of. At Araçá, it is the second. A portal resource created in the wrong account **and** put on the Pix list by mistake passes the check every day.

The habit changes the investment. A team that finds its proof weak tends to ask for a more frequent check. The chain shows that the problem was in the list, and frequency does not repair a list.

## A serious doubt has someone to be put to
The legal team is not the end of the line. Brazil's Law of Introduction to the Rules of Brazilian Law says that public authorities must act to increase certainty in the application of rules, including through regulations, administrative precedents and **answers to consultations**, and that these instruments bind the body itself until they are revised [@lindb, art. 30]. It also says that a new interpretation, which imposes a new duty based on an open-ended text, must provide for a transition when that is indispensable [@lindb, art. 23].

What this guarantees a credit union in a concrete case is a legal question, and the lesson does not answer it. For the interview, it serves as a reminder: there is a path between "we decided on our own" and "we stood still". Reading the document that justified the regulation comes before that path, and costs an hour. The one for the 2025 change lists the isolation of Pix and STR among the requirements that strengthen the protection of the financial system's critical infrastructure [@votocmn88, p. 4]. It is the intention, written by whoever proposed the change. It helps to choose between two possible readings of the letter.

# quebre
## The bank that had the requirement and did not tell engineering
A British digital bank grew from 43 thousand customers in 2017 to 3.6 million in 2023. The regulator found its controls against financial crime weak and, on 17 September 2021, imposed a short requirement: **do not open new accounts for high-risk customers** until they improved. What follows is in the decision published in 2024 [@fcastarling2024, p. 2, 6, 8-14].

From the day of the requirement to the decision, the bank opened 54,359 accounts for 49,183 customers of high or higher risk. The fine, which also covers the problem in a later section, was 28.9 million pounds.

Why did such a clear sentence fail? An independent consultancy, hired afterwards, listed the causes. Read them with this lesson's five parts in hand.

| What the decision reports [@fcastarling2024, p. 9-13] | The part that was missing |
|---|---|
| The engineering teams, who would change the systems, **were not told that the requirement existed** | Choice: nobody linked text and design |
| Members of senior management had different understandings of who answered for it | A reading without an owner |
| Internal audit only learnt of it in late 2022 | Proof with nobody to ask for it |
| There was no formal programme to check whether the requirement was being met | Proof that did not exist |
| Reports dealt, at times, with how to reduce or remove the requirement | The energy went to the wrong place |

Notice that the text was not ambiguous in its essentials, and had 20 items defining what counted as higher risk. Clarity does not cross an organisation chart by itself. The automatic daily check was in place on 31 May 2023, twenty months later. The first month without a single irregular account was reported in April 2024.

If Marlene asks "how does your team find out about a new regulation?", this is the story behind the question. The good answer has names: who reads, who translates, in which meeting it becomes a work item and who checks afterwards.

What is not known: the decision is the regulator's version, accepted by the bank. It does not say what the engineering teams would have done had they known.

## Knowing is not the same as managing to keep it up
"It would not happen here, we are large." Kosenkov and colleagues interviewed nine people from three European companies with more than 10 thousand employees each, two of them financial, about how they analyse the impact of a new law, the one on accessibility. All three have groups with legal, architecture and specialists. And they report eight difficulties [@kosenkov2024, p. 5, 10-12].

Three of them fit the interview. The reading made by the central group is **remade** by each team that implements it, and nobody checks whether it came out the same. Little of what was learnt with the previous law was written down. And compliance once achieved gets lost: one person says the company was good at accessibility fifteen or twenty years ago, and that things slip away when there is no structure for continuous work.

The third is the reason for the daily check. Complying on launch day and quietly ceasing to comply are normal phases in the life of a system. The design you defend needs to show the second one.

## The alarm that never rang looked like a house in order
The same bank compared its customers with the official list of people under financial sanctions. The system had existed since 2017, ran every 14 days and did not complain. In January 2023, an internal review noticed that it had not raised **any** alert for individuals in seven months.

A wrong setting, from 20 July 2017, made the system compare customers only with people who had British citizenship or residence. They were **39 of the 3,088** people on the list [@fcastarling2024, p. 16-18]. A little over 1%, for five and a half years.

```svg alt="A panel with 100 squares of which 1 is lit: the system looked at 39 of the 3,088 people on the list, for five and a half years" legenda="Each square is worth about 31 people on the list. The system ran, finished and reported nothing found about the only lit square."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The list held 3,088 people</text><rect x="30.0" y="44" width="13" height="24" rx="3" fill="#facc15" stroke="#facc15" stroke-width="1.5"/><rect x="47.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="44" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="76" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="108" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="140" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="47.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="64.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="81.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="98.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="116.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="133.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="150.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="167.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="184.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="202.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="219.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="236.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="253.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="270.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="288.0" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="305.2" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="322.4" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="339.6" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="356.8" y="172" width="13" height="24" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><rect x="30" y="218" width="13" height="16" rx="3" fill="#facc15"/><text x="52" y="231" font-size="15" fill="#facc15" text-anchor="start">39 compared with customers</text><rect x="30" y="242" width="13" height="16" rx="3" fill="#1c2530" stroke="#3b4856" stroke-width="1.5"/><text x="52" y="255" font-size="15" fill="#a9b7c6" text-anchor="start">3,049 never looked at</text><text x="200" y="284" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5 and a half years with this setting</text></svg>
```

Apply the second theorem of the earlier section: with coverage of 1.3%, running every day instead of every 14 would have changed almost nothing. The report said "none found" and left out "among 39". And there had been a warning. In March 2021 the regulator had already written to the bank that, in practice, the comparison only covered people linked to the United Kingdom, contrary to what the internal policy said [@fcastarling2024, p. 15]. The fault was found again almost two years later. A finding with no owner and no date becomes one more piece of paper.

The decision records that there was no method for testing the system and no record of any test, and that nobody followed the volume of alerts.

After the correction, the review of 3.5 million customers produced about 48 thousand alerts to analyse [@fcastarling2024, p. 17]. An alert is not guilt, and most may be coincidences of name; the decision speaks of at least one sanctioned person with an account.

Two cheap defences come out of this:

- **State the denominator.** "Zero alerts among 3,088 names compared" is a sentence that someone can find odd when the number falls to 39.
- **Plant a case.** A fictional customer with the name of someone on the list, in a safe environment, has to set off the alarm every week. Silence becomes a failure.

## Security seals issued with the hole open
Perhaps a check done from outside would solve it. Sazzadur Rahaman, Gang Wang and Danfeng Yao tested the idea in the world of cards. They built a fake online shop in which they could switch on and off 35 flaws linked to the sector's standard. Then they hired six services that examine shops and issue certificates.

All six certified servers that still had serious flaws. The reports of five of them did not follow their own examination guidelines [@rahaman2019, p. 1-2]. And, in a light scan of 1,203 real shops, 86% had at least one violation that should prevent compliance.

They did to the examiners what the table of four measurements asks: create the fault and see whether it shows up. It is the question to ask about a supplier's seal. "Certified, yes. **Which faults has that examination already proved it can find?**" The paper is from 2019, and the services may have improved.

## Two accounts, one administrator
Go back to the two designs left over from the program. The cheaper one has its own account and the same administrator on both. Araçá's daily check passes, green, because it compares accounts. The letter was met.

Now steal that person's password. The attacker enters the portal, which is visited by the whole internet, and from there the Pix account. The isolation existed in the network diagram and vanished in the diagram of people.

The repair is not to add "separate administrator" to the list and close it. It is to write, next to each demand, **the accident it prevents**, and to walk through the design with it: "someone has taken over the portal; show the path to Pix". If there is a path, there is work. The environment can be isolated for an auditor and open to an intruder. The technique of walking through the attack is in [aula:ameaca], and that of not trusting by position on the network, in [aula:zerotrust].

## The artificial intelligence that read the regulation for you
It is tempting to paste the resolution into an assistant and ask for the list of requirements. What has been measured so far?

Varun Magesh and colleagues, from Stanford and Yale universities, tested paid legal tools, which search legal databases before answering. They invented or misattributed between **17% and 33%** of the time, less than a general model and far more than the advertising promised [@magesh2024, p. 1]. The law tested is that of the United States, and the versions are from 2024.

Aniket Kesari and colleagues went straight to our subject: giving a model the passage of a privacy law and 30 descriptions of app use, and asking which needed to change. Accuracy was 53% with a bare question and 67% when the reasoning was requested first. Of the 12 changes proposed by the model, 8 respected the law, and only 2 were also coherent with the rest of the system [@kesari2025, p. 5-6]. It is a small study, with a 2024 model.

Models change quickly, and these numbers age. The rule of use lasts longer: the tool serves to **find candidate passages**. Each of them is opened at the official source, with a date, before going into the text column. In an interview, citing an article that does not exist costs more than saying "I do not remember the number".

## "Owner" means two things
Michael Dorner and colleagues took an architecture drawing to people who audit taxes. They gathered 2,518 components of a large company, 16,533 dependencies, the team that owns each component and the team's country. The aim was to show when one subsidiary uses another's software, which may be taxable. Four specialists, two auditors and two advisers, assessed it [@dorner2026, p. 1, 5].

All of them thought the drawing gave an objective starting point for the conversation. And almost everything that came next was a misunderstanding over words. For engineering, "owner" is the team that maintains. For law, it is whoever answers for the asset. The group also rejected the counting: more arrows does not mean more value [@dorner2026, p. 12-14].

It is four people, one country and a tax subject. The lesson I take to the interview whiteboard is modest. "Responsible", "environment", "critical" and "relevant" have one meaning in your team and another in the resolution. A **relevant** service, for example, is a category in CMN 4.893 with effects of its own, such as reporting the contract to the Central Bank within ten days [@cmn4893, art. 15]. Telling an auditor "Pix is relevant", without meaning to, is making a legal statement.

## The person the article protects was not in the meeting
Abel, the member from the beginning of the lesson, had his Pix blocked and nobody could tell him why. In almost every design that goes before a panel, he appears as an incoming arrow. The regulations see him differently: isolation, trail and review exist because someone like him loses money or access.

This creates a conflict that the sheet needs to show. The same trail that makes it possible to explain the block to Abel keeps what he bought, when and where. The same separation that protects his money can leave customer service unable to see what happened. The adviser answers "the system blocked it", because the Pix account does not talk to hers.

The design can solve it. The isolated environment publishes a small piece of information outside: the operation, its status, the kind of reason and the time. The adviser reads that, and not the trail. Whoever investigates reads the trail, with a record of who read it. Out loud, it is fifteen seconds: "Pix is isolated, and the explanation for the member goes out through its own door, because security that does not explain itself becomes a complaint to the Central Bank".

Ask about that person for every demand. **Who is better off if we meet this? And who is worse off, if we meet it badly?** The second question tends to find the defect before the audit does.

## When the regulation becomes a shield
There is a bad use of regulation that no check catches: ending the conversation. "The Central Bank does not allow it" is a strong sentence, and often nobody has checked it. It serves to refuse an expensive change, to keep a supplier or to avoid a technology that frightens.

Whoever loses is whoever has no way to verify: the person who has recently arrived, the small department, the customer asking for an exception. The protection is the same five-part sentence. "Which passage? Read when? Who signed that reading?" Asked politely, the question serves the regulation, because it separates what it orders from what somebody would prefer it to order.

The shield has a friendly version, which is complying for the inspector to see. The paper is perfect, the risk stays where it was, and the one who pays is the person the article wanted to protect. A public programme that kept running despite a contrary legal opinion, with harm to thousands of people, is described in [aula:limitesdiscordar].

## The cost falls differently on those who are small
A 24-hour operations centre, a hardware vault for keys, an intrusion test every six months: the manual's list is the same for the largest bank in the country and for a small Pix participant. The manual accepts an **equivalent** solution or service for two of those items [@manualseg2026, p. 10], and the resolution lets a cooperative system have a single policy [@cmn4893, art. 2, § 2]. They are doors for sharing the cost.

A candidate who says "Araçá alone cannot sustain a 24-hour watch; I would propose contracting jointly with the central cooperative, and these are the clauses" has shown that she reads regulation thinking about people and money. The lesson did not measure how much this costs, and did not find in this search a public number for Brazilian credit unions. The document that approved the change does not bring an impact analysis either, as [aula:mapanormas] records.

# agora
## Araçá's sheet, filled in
One sheet per demand, and not per regulation. This is the one for requirement A. The case and the values are invented; the regulations are the ones we read.

| Field | What Araçá wrote |
|---|---|
| Source | CMN 4.893, art. 3-A, I, "b". Read on 30 December 2026 on the Central Bank website |
| Annexes followed | Security Manual, volume II, version 6.01, section 1.1 |
| Scope | We are an authorised institution. Form of connection to the network: **to be confirmed with the central cooperative** |
| Accident it prevents | Someone takes over the portal and reaches Pix |
| Reading | Its own cloud account, its own network, its own administration |
| Who signs the reading | Dr Paula, legal. Valid until the text next changes |
| Choice and price | New account, 3 thousand a month; two more people on the access rota |
| What we refused | Same account with access rules: hard to argue that it is separate |
| Proof | Daily check of the two accounts and the two lists of administrators |
| What the proof does not see | Shared password, physical access, collusion between people |
| Planted fault | Every month, in testing: a portal resource in the Pix account |
| Open item | Testing kept apart from production, by 7 February 2027 |

Three fields make the difference: "accident it prevents", "what the proof does not see" and "to be confirmed". They are the ones a compliance spreadsheet usually lacks.

## Build your minute
Choose **one** demand that touches the first box of your design and complete:

1. "The text [this one], read on [date], asks for [summary in your own words]."
2. "It applies to us because [reason]. What I still need to confirm is [doubt]."
3. "We read that as [reading]. The person who answers for it is [role]."
4. "So this box [changes like this], and the price is [cost]."
5. "I show it with [proof], which cannot see [limit]."

Record it, listen and cut. The first thing to go is the acronym. If you do not remember the number of the article, state the subject and the effect, as the first pass taught. How to share that minute with cost is in [aula:custo60], and where it falls in the plan, in [aula:metodosd].

## Seven questions that come after the minute
Whoever is conducting rarely stops at the first answer. These are likely questions, in this lesson's practical experience, with a direction for each.

**"How do you know this rule applies to us?"** Go back to article 1 and its exclusions, before the article you cited. A wrong scope brings down everything that follows.

**"And if the regulator disagrees with your reading?"** Say what changes: "the account becomes something else, and the contract between the boxes stays the same, because they only talk through messages". A good boundary makes the reading cheap to swap.

**"Isn't this excessive for our size?"** Separate what the text fixes from what it scales by size. The policy must be compatible with size, risk and complexity [@cmn4893, art. 2, § 1]. The isolation of Pix carries no such reservation in the clause.

**"Who is wrong here, the business or the legal team?"** It is an invitation to take sides. Answer with the pending decision: which reading is missing, who gives it and until when the project moves without it.

**"How do I prove this two years from now?"** The result of the check kept with a date, the version of the rule tested and the version of the manual followed. The document with the intrusion test and the correction plan stays available for five years [@cmn4893, art. 23, X].

**"The supplier says it is already certified."** Ask what the certificate covers, when it is from and which fault it has already proved it can find. The institution remains responsible for security and for complying with the regulation in the contracted service [@cmn4893, art. 14].

**"Have you actually done this?"** If you have not, say so. "I have never set up a Pix environment. I have separated two systems that shared credentials, and the hard part was finding out who used each one." The honest bridge between what you have lived and the case is the subject of [aula:transferir].

## Exercises
::: exercicio 1. Find the missing part
Say which of the five parts is missing in each statement. (a) "Legal confirmed that the article asks for a separate account, so we created the account, for 3 thousand a month." (b) "The Manual, version 6.01, asks for testing to be separated from production. It applies to every Pix participant. We will create another network, and a daily test tries to cross from one to the other."
:::
::: solucao
(a) The **source** with its date, the **scope** and the **proof** are missing. The reading does have an owner, but the sentence presents it as if it were the text: the word "account" is not there.

(b) The **reading**, with whoever answers for it, is missing, and so is the price of the choice. The statement also leaves out that the manual forbids sharing servers, virtual machines and containers. Another network alone does not comply. The proof is good and has an unstated limit: it tests the network, and not the credentials.
:::

::: exercicio 2. Letter or intention?
Classify each design: it breaks the letter, the intention, both or neither. (a) The private key stays with Araçá, and the supplier has a button that asks the system to sign any message. (b) The yearly intrusion test is done by a contracted company, in an environment without the known flaws. (c) The trail is complete and sits on the same server as Pix.
:::
::: solucao
The answers are engineering readings, to take to the legal team.

(a) The letter forbids access to the **key**, and the supplier does not access it. The intention seems broken: they can sign whatever they like. It is the typical case of the 22%, which almost nobody points out.

(b) The letter, met in form: yearly and independent. The intention, broken: the test was set up not to find anything.

(c) Item III asks for secure retention. If whoever takes over the server deletes the trail, it is hard to argue that it is secure. It breaks the intention and, for many people, the letter as well.
:::

::: exercicio 3. How many designs remain?
A design has four choices, with 3, 2, 2 and 4 options. One demand eliminates 2 of the first 3 options. Another eliminates 1 of the last 4. A third says: "if the first choice is A, the second has to be X". Only A survived the first demand. How many designs remain? Which demand would you start with?
:::
::: solucao
Total: $3 \cdot 2 \cdot 2 \cdot 4 = 48$. The first leaves $1 \cdot 2 \cdot 2 \cdot 4 = 16$. The second, $1 \cdot 2 \cdot 2 \cdot 3 = 12$. The third fixes the second choice at X: $1 \cdot 1 \cdot 2 \cdot 3 = 6$.

Start with the first. It cuts two thirds and **activates** the third, which only bites when the choice is A. Whoever starts with the third thinks it hardly cuts: of the 48, it removes 8.
:::

::: exercicio 4. The cheap check and the expensive one
Check X runs every day, looks at 60% of the resources and finds 90% of the holes it looks at. Check Y runs every 30 days, looks at everything and finds 95%. For a hole that both can see, compare the average exposure. For a hole drawn at random anywhere, what is the chance that X never finds it? What would you do?
:::
::: solucao
X: $0.5 + 1 \cdot 0.1/0.9 \approx 0.6$ day. Y: $15 + 30 \cdot 0.05/0.95 \approx 16.6$ days.

X never finds what is in the 40% it does not look at. X's average over all holes is infinite, and that is why X's dashboard misleads. Use both: X limits the time where it reaches, and Y limits what X forgets. Then, every month, compare: each hole that Y found and X did not tells you where to extend X.
:::

::: exercicio 5. Prove the limit of asking
In the formula $p(T-C) > q$, suppose the legal team can also be wrong: their answer is right with probability $r$, and, if it is wrong, the team pays $T$ as it would by carrying on with the wrong reading. Suppose also that a wrong answer only occurs when the original reading was wrong and was confirmed. When does asking pay? What happens if $r$ is small?
:::
::: solucao
Carrying on costs $pT$. Asking costs $q$ plus, when the reading was wrong (chance $p$), $C$ if the answer is right and $T$ if it is wrong: $q + p\,[rC + (1-r)T]$.

Asking pays if $q + p\,[rC + (1-r)T] < pT$. Moving to one side, $q < p\,[rT - rC] = p\,r\,(T-C)$.

The gain shrinks in proportion to $r$. With $r$ close to zero, asking only spends time. The practical consequence is to look after $r$: a vague question ("can we use the cloud?") has a low $r$, because the other person answers about a design they imagined. Take the design, the two possible readings and what changes with each. [aula:mapanormas] brings a model of a question that has an answer.
:::

## A qualifying case
::: exercicio 6. Thursday, at Cooperativa Araçá
You joined two weeks ago. Marlene, now your director, asks for a one-page recommendation for Friday. The facts, all fictional:

- Pix and the portal share an account. Legal wrote in March: "separation by access rules meets the article". The person who signed has left the credit union.
- The supplier of the payment system has the private key, "for emergencies". The contract runs until December 2027 and charges a penalty of 400 thousand for leaving.
- The daily check of the settings has never failed anything. It was made by that supplier.
- The trail is complete in two of the three systems, with different identifiers.
- Separating the accounts takes two months. Bringing the key in house takes three, and the person who knows how to do it is the same.
- The central cooperative offers a ready-made environment, already separate, starting in June 2027.
- Today is 30 December 2026.

What do you recommend? What do you do first? What do you need to know?
:::
::: solucao
There is more than one defensible answer. A good one goes through these points.

**The key comes first.** Of the facts on the list, it is the one that most clearly contradicts the letter: the text **forbids** suppliers access to the keys used for signing [@cmn4893, art. 3-A, I, "f"]. And it hurts most if it goes wrong, because whoever has the key signs in the credit union's name. The resolution's deadline to adapt passed on 1 March 2026 [@cmn5274, art. 2]. This is not an open item with a future date. It is an open failure, which the legal team and the board need to know about **on Friday**, and not at the end of the project.

**There is something to do before the three months.** Issuing a new key held in house and deactivating the old one may be quicker than moving the whole custody arrangement. It may not be. It is the first technical question.

**The March reading needs an owner.** It may be right. Whoever signed has left, and the argument did not stay behind. Ask for a rereading with the design in hand, the two interpretations and the accident to prevent. Meanwhile, separating the administrators costs little and already reduces the risk.

**The check proves nothing yet.** It has never failed, and whoever made it is an interested party. With the accounts shared, a check for isolation ought to fail **today**. Plant a fault and see.

**The central cooperative's environment is a real option, with three questions.** Who holds the key there? Does the central count as a supplier for that article? What happens if June becomes October? Accepting the offer does not authorise waiting six months with the key outside the house.

**The penalty does not decide.** It goes into the sum. Read the clause too: a contract that obliges you to keep something the regulation forbids may open another conversation, and the one who knows is the legal team.

**The trail waits, with a date.** A common identifier comes in together with the separation of the accounts, because the same systems will be touched.

**Who else needs to know.** The people who operate Pix, so that they do not discover the change of key through an outage.

**Marking criteria.** Treating the key as an open failure, and not as an improvement (3 points). Separating what the text says from what is a reading (2). Distrusting the check and proposing the planted fault (2). Settling the competition for the same person, with an order and a reason (1). Assessing the central's offer without using it as an excuse (1). Saying what goes to the legal team and the board by Friday (1). Whoever delivers a handsome plan and leaves the key for page two loses points.
:::

## A small piece of research you can do
**Question.** Do two people from the same team, reading the same passage of a regulation, arrive at the same design demands?

**Method.** Choose a one-page article that applies to a system of yours. Four people, separately, write what it obliges them to change, in up to an hour. Two work freely. Two underline verbs and adjectives first. Then combine the lists and ask someone from legal to mark which items they would defend.

**Data.** Per person: items found, items that legal kept and items that only they saw.

**What the result allows.** Showing where the text opens up and which question to take to the legal team. With four people, it does not prove that one way is better.

**Threats to validity.** Whoever already knows the regulation pulls the average up. The legal team is also a reader, and not an answer key: if possible, ask two people. And whoever knows they are being compared reads more carefully than on an ordinary Tuesday.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| The order of the demands does not change the designs that remain | Proof in this lesson, for yes-or-no demands |
| Repeating a check does not widen what it covers | Proof in this lesson, and one documented case |
| The Pix environment needs physical and logical isolation | Regulation, read on 30 December 2026 |
| "Its own account" meets that isolation | This lesson's reading, to be confirmed with the legal team |
| People give weight to the letter and also to the intention | Experiments with volunteers, some of them with legal training |
| Engineering alone reads the law badly | Study with students, read in the abstract |
| Annotating the text first helps find what is missing | Five people: a hint |
| Five parts improve the answer in an interview | Practical experience; we did not find a study that tests it |

The last row deserves to be said. This lesson teaches a format that makes sense and that nobody has measured, as far as we searched.

## The current debate: who interprets?
**Only the legal team.** Massey and colleagues give the best argument: engineers in training got it wrong, and specialists are indispensable [@massey2011]. The position protects against the convenient reading. The cost is the queue, and the legal team answering about a design it never saw.

**Both, in the same file.** That is the proposal of the Catala group [@merigoux2021]. It works where the law is already almost a calculation. It asks for the time of two expensive people, and the inverted-sign test shows that looking together does not guarantee seeing.

**Each team, with clear principles.** That is what large companies end up doing, with the price Kosenkov and colleagues heard about: different readings of the same law, with nobody to notice [@kosenkov2024, p. 11].

**This lesson's reading.** Separate by damage. A demand that touches the foundation or can hurt someone: both together, with a signature. A demand at the edge: the team decides, writes down the reading and the legal team reviews a sample. I would change my mind with a study that compared the three arrangements on the same regulation, with the result judged by whoever inspects.

## Open problems
::: aberto Measuring compliance in a way another person can redo
Two of the three companies interviewed by Kosenkov and colleagues described measuring whether they comply with the accessibility law as difficult [@kosenkov2024, p. 11-12]. **How to investigate:** give the same system and the same demand to several audit teams and measure agreement. **Data:** independent reports. **Threat:** audits that exchange experience agree out of habit, and not out of accuracy.
:::

::: aberto Putting engineering and law in the same study
Only 13.6% of the mapped papers involved both sides, and the authors ask for more research on the roles of each [@kosenkov2024b, p. 1, 22]. **How to investigate:** follow the arrival of a regulation in a few organisations, from publication to the live system. **Data:** minutes, questions sent, versions of the reading. **Threat:** whoever agrees to be observed is usually whoever already does it better.
:::

::: aberto Dates and durations without ambiguity
Monat and colleagues found ambiguous date sums in a program that already followed the law closely [@monat2024, p. 1]. **How to investigate it here:** list the deadlines in a Brazilian resolution and calculate each one with three libraries. **Data:** the cases in which they differ. **Threat:** another law may already say how to count, and whoever only reads the resolution does not see it.
:::

## Questions for Monday
1. Of the demands that apply to my system, which one touches the box that all the others depend on?
2. Who signed its reading, and is that person still here?
3. Does the team that writes the code know the demand exists?
4. Has our check ever failed anything? If not, when did we last plant a fault?
5. What fraction of the problem does it look at, as a number?
6. Which manual or annex does the article cite, and which version are we on?

## When this format does not help
If the system in the case has no rule of its own, do not invent one. Say which general laws touch the subject, such as data protection and consumer law, and spend the minute on something else. If whoever is conducting wants to discuss performance, one sentence about the demand that changes the design does the job. And, if the real problem is a suspected crime or an incident in progress, the sheet waits: the path is the one in [aula:respostaseguranca].

## What would make this lesson change its advice
A new wording of article 3-A or of the manual changes the tables. Guidance from the Central Bank on what counts as a separate instance changes the reading column. A study with working professionals, in place of students, may change the weight given to the legal team. And, if someone shows that people who assess interviews ignore the part about proof, the advice to spend ten seconds on it falls for those who only want to pass. For those who will build the system afterwards, it stands.
