# ideia
## A controlled verb says what kind of request this is
The first pass treated the action terms as a list of verbs. It is worth saying now what each verb **does** inside the model, because the most expensive confusion comes from expecting it to promise what it does not.

BIAN's 2020 guide presents the terms as a general set, meant not to overlap and to cover between them the main kinds of exchange a domain accepts [@bianguia, p. 36]. They are labels of **purpose**. "Initiate" says that the request brings a record into being. "Exchange" says that somebody answers a question raised by work in progress, for instance by accepting or rejecting. Neither says how the message travels, how long it takes or what happens if it arrives twice.

::: definicao Service operation, in this lesson
A trio: the **domain** that answers, the **verb** that states the purpose and the **part of the record** the request is about. When no part appears, the request applies to the whole record. The trio says **whom to ask, for what and about what**. It leaves blank **how, when and with what guarantee**.
:::

The record and its parts belong to [aula:registrocontrole], and the inside of a domain to [aula:sd]. Here we care about the whole trio, seen by someone who has to tie a bank's action to it.

The guide lists 17 verbs in four groups [@bianguia, p. 36-37]. In the files published for release 14.0, we counted how many are in fact used.

| Group | Verbs used in the files | Operations | Share of the total |
|---|---|---|---|
| Bringing a record into being | Create, Initiate, Register, Evaluate, Provide | 687 | 15% |
| Acting on a record that exists | Update, Control, Exchange, Capture, Execute, Request, Grant | 2,664 | 58% |
| Reading or receiving notices | Retrieve, Notify | 1,228 | 27% |
| Controlling the domain as a whole | Activate | 1 | under 0.1% |

The count is this lesson's, made on 30 December 2026 over the 258 REST files of release 14.0 in the public repository [@bianrepo]. There are 4,580 operations. Two verbs from the guide, Configure and Feedback, never appear. Activate appears once. The group that controls the whole domain exists in theory and has almost vanished from the contracts.

That already gives a working rule. **The guide explains the vocabulary; the file says what is on offer.** They are six years apart, and they do not always agree. The guide notes that Notify was not used in the mapping to REST [@bianguia, p. 55]. In 14.0, it has 247 operations.

## Five releases, almost the same verbs
A vocabulary saves conversation only if it stands still for long enough. We counted the verbs in the five releases published in the repository [@bianrepo].

| Release | Operations | Acting: Control | Acting: Exchange | Acting: Execute | Notices: Notify |
|---|---|---|---|---|---|
| 10.0 | 4,057 | 107 | 295 | 316 | 220 |
| 11.0 | 4,359 | 109 | 339 | 359 | 266 |
| 12.0 | 4,484 | 143 | 384 | 374 | 266 |
| 13.0 | 4,336 | 197 | 442 | 392 | 262 |
| 14.0 | 4,580 | 198 | 473 | 387 | 247 |

The **list** of verbs has hardly moved: fourteen appear in every release, and Activate came in with 13.0. The **use** has changed a good deal. Control almost doubled over four releases, and Exchange grew by 60%. In other words, many domains gained requests they did not offer before.

The lesson helps anyone who keeps a mapping table. What you learned about the meaning of the verbs stays true for years. What you noted about **where** each one is available has a use-by date. The next part works that date out.

## Fixing the verbs is an old idea, and so is the objection
Long before bank APIs, a group of researchers proposed designing systems for work from what people **do** when they speak: ask, promise, decline, declare done. Terry Winograd took the proposal to the first conference on computer-supported cooperative work, in 1986 [@winograd1986]. BIAN's list of verbs is related to that family of ideas. The kinship is this lesson's reading; we found no mention of that tradition in the guide.

The same idea was tried between programs. In the 1990s, languages for communication between agents tried to fix a set of acts, such as informing and asking, so that systems from different suppliers could talk. Munindar Singh observed in 1998 that this had not happened: agents from different suppliers, and even from different research projects, could not communicate. He proposed that acts should no longer be defined by the internal state of each agent, and should be defined by social interaction instead [@singh1998]. We read the abstract only.

Translated to our subject, the advice is strong. A verb defined by what the system "intends" cannot be checked by anyone outside. A verb defined by what both sides can **observe** can be. The line-by-line part uses that difference to separate the promises you can test.

The political objection came from Lucy Suchman, in 1993. She criticised the idea of fitting people's speech into explicit categories, because whoever defines the categories gains power over those who are fitted into them [@suchman1993]. The full discussion is in [aula:resumoreuniao]. With BIAN, the question turns practical: who was in the room when it was decided that "disputing a purchase" would be a case and "complaining about the queue" would be something else?

## "Semantic" changes meaning from room to room
Three communities use the word and can agree in a meeting without talking about the same thing.

| Who is speaking | What "semantic" means | How it is checked |
|---|---|---|
| Semantic web research | The meaning is written in a formal language, and a program can reason over it | A program deduces something that was not written down |
| HTTP | What each method promises to whoever asks: only reads, may repeat, replaces | The standard says so; tests check part of it |
| BIAN | The meaning is described in business words, so that people understand it in the same way | Two people read it and point at the same thing |

The first row has a history in Brazil. Otávio Ferreira Filho, in a master's dissertation at the University of São Paulo, joined semantic services to the REST style. The proposal uses OWL-S, an ontology of services, and another language for the syntactic description, on top of the HTTP methods [@ferreirafilho2010]. Notice the extra work: a new piece had to be made to tie formal meaning to HTTP. It does not come free with the name.

BIAN sits in the third row, and the guide is frank about it. The definitions are semantic and high level, and they carry no formal definition of data [@bianguia, p. 43-44]. The guide's example is a good one: a customer reference is something that identifies the customer uniquely, and each bank decides what it looks like inside [@bianguia, p. 44].

::: limite What "semantic API" does not mean here
It does not mean that a program understands the bank. It does not mean that two banks using BIAN can already talk to each other. The guide itself states that the descriptions are shaped like a REST contract to make adoption easier, and that they are some distance from a specification you could build [@bianguia, p. 56].
:::

## Four floors of contract, and the one where BIAN stops
To measure that distance, we need a ruler that belongs neither to BIAN nor to the bank. Antoine Beugnard, Jean-Marc Jézéquel and Noël Plouzeau sorted contracts between components into four levels in 1999, and went back to the idea ten years later [@beugnard2010, p. 1-2].

1. **Syntactic.** The names, the fields and the types fit together.
2. **Behavioural.** Each operation says what it requires before and what it guarantees after.
3. **Synchronisation.** The order and combination of the operations are stated.
4. **Quality of service.** Time, availability and quality of the result are quantified.

The authors add that checking moves. The first two levels can usually be checked before anything runs; the last two call for monitoring while the system is working [@beugnard2010, p. 2].

The table below applies the ruler. The reading is this lesson's.

| Level | What BIAN 14.0 provides | What is missing before it can run |
|---|---|---|
| Syntactic | Path, verb, HTTP method, field names, lists of values | Required fields, lengths, formats |
| Behavioural | The purpose of the verb and one sentence per operation | Conditions before, guarantees after, business errors |
| Synchronisation | Almost nothing: the guide says the operation assumes no protocol [@bianguia, p. 37] | Order, states, deadlines, repetition |
| Quality of service | Nothing in the files | Time, availability, usage limits |

```svg alt="Four stacked floors. Syntax is largely filled in, behaviour almost half, order and quality are empty" legenda="Read from the bottom up. The coloured part is this lesson's estimate, with no exact measure. The two top floors are left to the bank."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="12" y="14" width="376" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="47" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Quality</text><text x="376" y="47" font-size="15" text-anchor="end" fill="#a9b7c6">time, limits</text><rect x="12" y="80" width="376" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="113" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Order</text><text x="376" y="113" font-size="15" text-anchor="end" fill="#a9b7c6">states, deadlines</text><rect x="12" y="146" width="376" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="14" y="148" width="167" height="50" rx="7" fill="#facc15" fill-opacity=".22"/><text x="26" y="179" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Behaviour</text><text x="376" y="179" font-size="15" text-anchor="end" fill="#e6edf3">purpose of the verb</text><rect x="12" y="212" width="376" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="14" y="214" width="216" height="50" rx="7" fill="#34d399" fill-opacity=".22"/><text x="26" y="245" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Syntax</text><text x="376" y="245" font-size="15" text-anchor="end" fill="#e6edf3">names and paths</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">Filled in: what the BIAN file provides.</text></svg>
```

Notice that BIAN does not fill one floor and stop. It is strong on **meaning** in the first and second, and leaves the rest of both open. That is why the sentence "we follow BIAN" does not answer "what level is the contract at?". They are questions on different axes.

## What belongs to the neighbouring lessons
Translating into messages between institutions belongs to [aula:iso20022]. Limiting the reach of a common model is in [aula:canonico]. What holds inside one context and changes next door is in [aula:contexto2]. Who agrees the rules for a group of services appears in [aula:soa]. What BIAN does not decide about system boundaries belongs to [aula:bianlimite], and how to hold a supplier to alignment, to [aula:contratobian]. The screens and deadlines of Open Finance are in [aula:statusopen].

# imagine
## Where the kitchen teaches, and where it stays silent
**Where it is right.** The short verb works because everyone there has already agreed what it asks for. "Hold table 4" needs no explaining to anyone who has worked in the place for a month. That is the job of a vocabulary: to take the repeated part out of the conversation.

**Where it misleads.** In the kitchen, the person shouting and the person listening are in the same room. If the cook misunderstood, the waiter sees it at once. Between two systems, nobody sees the other's face. The request that got lost and the request that was met in silence look the same to whoever is waiting.

**What it hides.** The kitchen has another rule, which nobody writes down: a waiter who repeats "open table 4" does not get two tables. The cook knows it is the same one. That good sense is what a contract made only of verbs lacks, and it comes back later on, in the sum about fees charged twice.

There is also the customer who asks for something off the list. "Could you wrap this to take away?" A good restaurant has an answer for that, with its own name, written on the wall. A bad one shouts "change table 4" and leaves the kitchen to guess.

# preveja
## "If the verb is in the guide, the domain offers it"
That was Igor's stumble, and he had grounds for it. The guide describes a default set of verbs for each type of domain [@bianguia, p. 37]. Anyone who has read that page predicts, with reason, that almost everything will be available almost everywhere.

We counted. Of the 258 REST files in release 14.0, 242 have at least one operation. Control appears in 173 of them. It is missing from 69, or 29% [@bianrepo]. Whoever writes Control from memory is wrong in almost three domains out of ten.

Another 16 files exist and offer **no** operation at all. The release notes confirm it: 242 APIs are published, and 16 domains are listed as having no operations [@bian14, p. 23]. Having the domain on the map does not guarantee that there is anything to ask it. The 16 include the ones for customer surveys and for claim assessment.

## "The file already has the errors"
Every file declares error answers, and that gives the feeling of a complete contract. Look closely: all 4,580 operations declare exactly the same seven codes: 200, 400, 401, 403, 404, 429 and 500 [@bianrepo]. Looking up a balance and carrying out a withdrawal have the same list.

When a list is identical everywhere, it says nothing about anywhere. The seven codes say that something went wrong with the transport, the identity or the server. None says "the time for cancelling has passed" or "the balance has changed since you confirmed". The operation that creates also answers 200, by the way, while the code HTTP keeps for "created" is 201. The guide had already warned us: the definitions cover the happy path, and error handling was generally left out [@bianguia, p. 43].

## "Verb or noun, it makes no difference"
There is research on this. Jan Mendling and Hajo Reijers showed a real complaints process to 29 students and asked for the three most ambiguous labels. The chance of a label being picked was 13% when it had a verb and an object, 24% when the action had become a noun and 45% when there was no action [@mendling2008, p. 123].

Large collections mix the styles. Henrik Leopold and colleagues examined three, of different origins. In SAP's reference model, 81% of the labels had the action as a noun. In a telecommunications company, 81% had a verb and an object [@leopold2012, p. 14].

BIAN has been on both sides. The 2020 guide turned the verbs into nouns to suit the REST style: Execute became Execution, while Grant stayed as it was [@bianguia, p. 55]. The files for 14.0 bring the verb back at the end of the address [@bianrepo]. Anyone with a mapping table built from the guide needs to redo the verb column.

The experiment had 29 students and one process. It supports "prefer verb and object in the names the bank creates". It does not support a number for your team.

## "As it stands, we can publish it"
The last wrong prediction is the costliest. The file opens in any tool, draws a handsome screen and lets you try things against a pretend server. It looks finished. The distance between that and an operation that can run with money is the subject of the next part, measured line by line against a Brazilian API that does run.

# rodar
## Five questions lead from the action to the trio
Samira turned the team's conversation into a routine. The order matters: people who start with the verb tend to choose the domain that goes with it.

1. **What changes in the customer's world if this works?** Write it in one sentence, with no system names. "Friday's payment does not go out."
2. **Who answers for that result?** That is the domain. Look for what it controls, and not for the name that sounds close.
3. **Does the record already exist?** If not, the verb is one that brings it into being. If so, it is one that acts or one that reads.
4. **Whose decision is it?** A system carries it out alone: Execute. Somebody answers a question: Exchange. A person needs to look into it: Request. Somebody asks for permission: Grant. A piece of data changed, and that is all: Update.
5. **Does the file for this release offer it?** Open it and read. If it does not, write "local" and move on.

The fourth question puts into this lesson's words the difference the guide draws between the verbs of action [@bianguia, p. 36]. It settles most doubts between Execute and Request, which is the most common one: the first is for an automatic task, the second involves someone's judgement.

## Fourteen Alameda actions, with the answers filled in
This is the table the team handed over. The bank and the actions are fictional. The domains, verbs and parts were checked one by one against the files of release 14.0 on 30 December 2026 [@bianrepo].

| Action, in the bank's words | Domain | Verb | Part | Status |
|---|---|---|---|---|
| Open a current account | CurrentAccount | Initiate | whole record | offered |
| Block the account on request | CurrentAccount | Control | whole record | offered |
| Charge the monthly fee | CurrentAccount | Execute | Charge | offered |
| Register a new customer | PartyReferenceDataDirectory | Register | whole record | offered |
| Change the address | PartyReferenceDataDirectory | Update | Reference | offered |
| Schedule a payment | PaymentOrderInitiation | Initiate | whole record | offered |
| Confirm the payment | PaymentOrderInitiation | Exchange | OrderInitiation | offered |
| See where it stands | PaymentOrderInitiation | Retrieve | whole record | offered |
| Cancel the scheduled one | PaymentOrderInitiation | none | none | **local** |
| Assess the risk of fraud | FraudEvaluation | Evaluate | whole record | offered |
| Call in an analyst | FraudEvaluation | Request | whole record | offered |
| Give notice that a Pix arrived | PaymentRail | Notify | InboundTransaction | offered |
| Open a dispute | CustomerCase | Initiate | whole record | offered |
| Register a Pix key | no direct match | none | none | **local** |

That is 12 with a match and 2 local: 14% are extensions, below the limit of one in five that the lesson adopted. The two absences differ in nature. Cancelling is an action that any bank in the world has, and this domain's contract does not offer it. A Pix key, the nickname that stands for an account in Brazil's instant payment system, is a Brazilian invention, and it would be odd for a worldwide model to include it.

The distinction guides what to do. An absence of the first kind deserves to be taken to BIAN as a suggestion. One of the second kind is yours for good, and you can name it without waiting for anyone.

## A difficult row, from beginning to end
Twelve rows were done in a morning. The one for the dispute took an afternoon, and the conversation shows how the routine works.

Noemi wrote the action the way customer service says it: "the customer does not recognise a purchase". Igor proposed CardCase, because the name has a card in it and the file talks about a disputed charge. Samira asked what changes in the customer's world. Noemi answered: "she wants someone to find out what happened and, if it applies, give the money back".

Then came the second question, who answers for that. There were three candidates. CardCase handles disputes over card purchases. CustomerCase handles customer cases in general. And there is a domain for resolving fraud cases already detected. All three have Initiate. Had the team started with the verb, any of them would have done.

Igor looked at the parts of the record. CardCase has one part for the chargeback through the card network and another for arbitration. Those are steps of the card network, and a Pix nobody recognises follows another route. So Noemi's action was hiding **two**: disputing a card purchase and disputing a Pix. The customer uses the same sentence for both.

The final table had the general dispute under CustomerCase and a note: "if it is a card, the case opens another in CardCase". It also left a question for customer service: who finds out which of the two it is, the customer on the screen or the system from the transaction? Nobody had decided.

It was the slowest row and the most useful one. It did not find a verb. It found one action that was two, and a decision with no owner. The natural next step, following the whole journey across domains, is the lesson [aula:biancenario].

## Two departments, the same guide, and a page each
The row for disputes was ready in Samira's table. The following week, it became a matter for two directors. Samira received two messages forty minutes apart.

*Renan, from cards:* "I see you've put disputes under CustomerCase. BIAN has CardCase, with chargeback and arbitration. The standard is clear. The front door is ours."

*Glória, from customer service:* "So glad it went under CustomerCase. The standard is clear. A dispute is a customer case, and the front door is ours. Can you confirm in writing?"

Both had read the file, and both quoted it correctly. **Both domains exist, and neither knows who should answer the phone at Banco Alameda.** Renan and Glória are not arguing about a verb. They are arguing about who hires the eight people in the new disputes team.

### What lies under the quotation
Renan answers for a deadline set by the card network. If a chargeback is late, he is the one who explains, and in the last reform a single front door lost 300 cases along the way. Glória listens to the customer who has told her story twice already, and her target is to solve things at the first contact. Noemi, from product, wants the screen ready in June and will sign whatever comes out. Samira likes the standard. She noticed, with some discomfort, that she would also like to be the one who decides.

The invitation is tempting. Each department offers her a role: the judge, guide in hand.

James Backhouse, Carol Hsu and Leiser Silva told the story of how the first information security management standard was born. It began with an informal group of security chiefs in the United Kingdom, became a British standard and then an international one. The case shows **different interests, resources and power** shaping the text, together with outside pressures [@backhouse2006]. We read the abstract, about a security standard and not about BIAN. It helps to take the ring of natural law out of the sentence "the standard says so". A standard is an agreement by one group, on one date. Here, the group wasn't even thinking about Alameda.

### The answer that pleases nobody on the first day
Samira could choose the stronger reading, and she has an opinion. She could answer "it depends" and lose the trust of both. She wrote a single message, to the two of them, copied to Noemi:

"The guide supports both names. It separates the pieces of work, and doesn't say who answers first. On the name, I'll decide by Friday. On the front door and the eight posts, I have no authority, and neither has BIAN. I suggest taking three facts to the director of operations: how many disputes are about cards, how many the customer can't classify, and how many cases were lost in the earlier handover. I'll put the numbers together with one person from each department. I won't bring a recommendation of mine about the team."

The numbers came in nine days. Of every hundred disputes, 71 were about cards. In 38, the customer pointed to the wrong type. The first figure helped Renan. The second helped Glória. The director put the front door in customer service, with two people from cards sitting there and a visible clock for the network's deadline.

**The price.** Nine days of waiting and a screen that came out in July. Renan began to send his questions about the standard to somebody else. And Samira gave up saying what she thought about the team, although she had seen the work from closer than the director had.

That last part is open to argument. Some would say an architect should give her opinion. She may, on two conditions: she says that she is speaking as a colleague there, and not on behalf of the standard, and she says what would change her mind.

::: exercicio Take the standard out of the quarrel
Two departments quote the same rule, the same guide or the same model in support of opposite conclusions. Write a single message to both, in up to seven sentences. Say what the text supports, what it doesn't say, what you decide and what needs somebody else.
:::
::: solucao
An example, with the word "customer" in a data guide. "Sales and Collections are both right about what the guide contains: it accepts the two definitions, in different contexts. It doesn't say which department approves a new record. I'll settle the names of the fields by Wednesday. Who approves the record is for the commercial manager to decide, because it changes your queues. For that, I suggest counting how many records came back with errors in each department last quarter. I'll show you both the figures before sending them."

**Marking, from 0 to 5.** Uses one message only, the same for both sides (1). Recognises what is right in each reading (1). Separates the question of names from the dispute over budget, people or control (1). Says clearly where their own authority ends (1). Proposes a fact that could go against either of the two (1).
:::

**One step up.** A principal saves the standard for the questions it answers, because borrowed authority wears out. A director asks why two competent departments needed a foreign guide to talk about eight posts. At Alameda, the director of operations had announced the new team without saying where it would sit, "to see who stepped forward". Both did. The dispute that reached Samira dressed up as semantics had been born in that announcement.

## The operations of Open Finance, read with BIAN's verbs
Mapping also works in the other direction, to understand an API that already exists. We took the 11 operations of two Brazilian specifications, Payments 4.0.0 and Consents 3.3.1 [@pagamentos; @consentimentos], and looked for the closest verb. The reading is this lesson's, and a colleague of yours may disagree with some rows for good reasons.

| Brazilian operation | Method | Closest verb | Candidate domain |
|---|---|---|---|
| Create a payment consent | POST | Grant | CustomerAccessEntitlement |
| Look up a payment consent | GET | Retrieve | CustomerAccessEntitlement |
| Create a payment initiation | POST | Initiate | PaymentOrderInitiation |
| Look up an initiation | GET | Retrieve | PaymentOrderInitiation |
| Cancel a payment | PATCH | no match in the domain | PaymentOrderInitiation |
| Cancel everything under the consent | PATCH | no match in the domain | PaymentOrderInitiation |
| Create a request to share data | POST | Grant | CustomerAccessEntitlement |
| Look up that request | GET | Retrieve | CustomerAccessEntitlement |
| Withdraw it | DELETE | Control or Update | CustomerAccessEntitlement |
| Look up renewals | GET | Retrieve | CustomerAccessEntitlement |
| Renew it | POST | Update or Grant | CustomerAccessEntitlement |

Three things show up.

**Reading matches without effort.** The four look-ups are Retrieve. It is the least ambiguous verb.

**Consent does not fit well.** For the Brazilian regulator it has its own identity, states, deadline and renewal. In BIAN's candidate it becomes one aspect of a customer's right of access. The domain does not even offer a fitting verb for bringing the whole record into being: the closest choice, Grant, acts on one that already exists. If the bank treats consent as a detail, it will struggle to prove when it began and ended.

**Undoing is where the difference shouts.** Cancelling, withdrawing: three of the eleven operations undo something, with methods that BIAN uses in no file at all. Reference models describe the beginning of things well. The regulator was forced to think about the end.

## Two people, the same list, and what the differences tell you
A table made by one person records only that person's opinion. Samira and Igor separately filled in a list of 40 actions. The numbers are invented.

| Result | Actions |
|---|---|
| Same trio | 28 |
| Different domain | 5 |
| Same domain, different verb | 4 |
| Same domain and verb, different part | 3 |
| Total | 40 |

The raw agreement is 28 out of 40, or 70%. The index that takes chance out is explained in [aula:capacidade]. Here it pays more to look at the nature of each disagreement, because each one has its own remedy.

- **Different domain (5).** This is a discussion about responsibility. Take it to the business areas before any API. Usually both domains hold pieces of the answer, and nobody has chosen who answers for it.
- **Different verb (4).** It is almost always the fourth question: one of the two thought the decision was automatic. Call in whoever does the work today and ask.
- **Different part (3).** It tends to be a matter of detail. If permission is the same for both, either will do. If it differs, it is worth separating them.

::: experimento Do it with your ten most used actions
Choose ten actions of your system. Two people fill in the trio without talking, with the file for the release open. Sort the disagreements into the three types above. Note how long each row took. With ten rows, the result is good for a conversation, and not for publication.
:::

## The table ages, and you can predict by how much
BIAN publishes releases. The practical question is how many rows of the table have to be checked at each one. We compared the files of three releases. We counted an operation as **kept** when the domain, the path and the method are still the same, ignoring the names of the identifiers.

| From | To | Operations in the older one | Kept | Share kept |
|---|---|---|---|---|
| 12.0 | 13.0 | 4,484 | 3,687 | 82.2% |
| 13.0 | 14.0 | 4,336 | 3,664 | 84.5% |
| 12.0 | 14.0 | 4,484 | 3,543 | 79.0% |

The count is this lesson's, on 30 December 2026 [@bianrepo]. From one release to the next, something like one row in six stops matching.

What does that do to the 14-row table? If the changes fell at random, the expected number of broken rows would be:

$$ 14 \times (1 - 0.845) \approx 2.2 $$

And the chance of all 14 coming through intact would be $0.845^{14} \approx 9\%$.

::: limite Why the hopeful sum and the gloomy one are both wrong
The changes do not fall at random. Of the 239 domains present in both releases, 164 changed no operation at all. The swaps were concentrated, and payments was one of the areas hit: five payment domains of 13.0 left and gave way to others [@bianrepo; @bian14, p. 6]. A table about customer records alone may come through intact. A table about payments may have to be redone. Use the average to set time aside, and the file to know where.
:::

An example of what changes. In 13.0, the check on funds was a part called FundingCheck, inside the domain PaymentInitiation. In 14.0, the part is called Confirmation, inside PaymentOrderInitiation [@bianrepo]. The meaning is close, and the whole address has changed. A bank that had published BIAN's file directly to its clients would have to choose between breaking them and staying on the old release. A bank that kept its own contract changes one row of the table.

## What the table costs, and when it pays
The table takes work twice: to create and to reread. Call $L$ the number of rows, $q$ the share that changes per release, $t_m$ the minutes to redo a changed row and $t_c$ the minutes to check one that has not changed. The work per release, in hours, is:

$$ H = \frac{L \, [\, q\, t_m + (1-q)\, t_c \,]}{60} $$

With 60 rows, 15.5% changed, 25 minutes per changed row and 2 per checked row:

$$ H = \frac{60 \times (0.155 \times 25 + 0.845 \times 2)}{60} \approx 5.6 \text{ hours} $$

Add the creation: 60 rows at 20 minutes make 20 hours. Over three releases, that is about 36.7 hours of work.

On the other side, suppose each new integration saves 4 hours of conversation about what each operation means. The table breaks even at $36.7 / 4 \approx 9.2$ integrations over three releases, close to three a year. The times are invented, and the saving per integration is the least known number. If it is 1 hour, breaking even rises to 37 integrations, and a small co-operative never gets there.

The sum suggests a middle way: map the actions that cross the boundary of the company or of a supplier, and leave the rest in peace. A living table of 15 rows is worth more than one of 300 that nobody rereads.

## Three demands on a local operation
The extension is legitimate. The guide foresees that the default set may not suit every case and that additional operations may be needed [@bianguia, p. 37]. The trouble is the hidden extension. Alameda adopted three demands:

1. **The name gives away its origin.** The operation appears in the table as "local to Alameda", and never under a BIAN verb that the domain does not offer.
2. **It says what was missing.** One sentence: "14.0 has no cancelling operation in this domain".
3. **It has a rereading date.** At each release, someone asks whether the gap has been filled. If it has, the team decides whether to move, without hurry.

# linhas
## The first line is an address you can read aloud
What a domain offers is written as paths. Each path follows a fixed order, and knowing how to read it saves a good part of the documentation. The guide describes the format: the domain and its record, the part of the record where there is one, and the action at the end [@bianguia, p. 57].

```svg alt="A path split into five pieces: domain, payment number, part of the record, order number and verb, with the PUT method above" legenda="Read from top to bottom, like a sentence. The coloured boxes are set by BIAN; the grey numbers belong to the bank."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="14" width="70" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="47" y="36" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">PUT</text><text x="94" y="37" font-size="15" text-anchor="start" fill="#a9b7c6">the method speaks too</text><rect x="12" y="62" width="204" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="114" y="86" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">PaymentOrderInitiation</text><text x="388" y="86" font-size="15" text-anchor="end" fill="#e6edf3">who answers</text><rect x="22" y="108" width="204" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="124" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">/ {id}</text><text x="388" y="132" font-size="15" text-anchor="end" fill="#e6edf3">which payment</text><rect x="32" y="154" width="204" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="134" y="178" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">/ OrderInitiation</text><text x="388" y="178" font-size="15" text-anchor="end" fill="#e6edf3">which part</text><rect x="42" y="200" width="204" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="144" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">/ {id}</text><text x="388" y="224" font-size="15" text-anchor="end" fill="#e6edf3">which order</text><rect x="52" y="246" width="204" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="154" y="270" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">/ Exchange</text><text x="388" y="270" font-size="15" text-anchor="end" fill="#e6edf3">what is asked</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M8 62V290"/></circle><text x="200" y="316" font-size="15" text-anchor="middle" fill="#e6edf3">Domain, part and verb form the trio.</text></svg>
```

Read the example in the drawing as a sentence: "in payment initiation number such-and-such, on order number such-and-such, record an answer". Two details deserve attention.

The path carries **two identifiers**. One says which payment; the other, which order inside it. BIAN does not say who creates them or what they look like. If the bank uses the internal number of the old system, that number becomes public on the day the API is published, and changing systems starts to break partners. The lesson [aula:ocultar] deals with that leak.

The action is in the **address**, and HTTP also has its own, in the method. There are two layers of verb on the same line. Almost all the confusion in the next section comes from there.

## The method promises too, and sometimes promises too much
In the 258 files, the match between verb and method is rigid: verbs that bring something into being use POST, verbs that act use PUT, verbs that read use GET. There are 688 operations with POST, 2,664 with PUT and 1,228 with GET. PATCH and DELETE do not appear [@bianrepo].

As it happens, PUT has a meaning of its own in the HTTP standard. It asks for the state of the resource to be created or **replaced** by what travels in the message. And it is **idempotent**: the intended effect of several identical requests is the same as that of one. The standard explains what the distinction is for: if the connection drops before the answer, the client may repeat on its own [@rfc9110, sections 9.2.2 and 9.3.4].

Now put the two together. Of the 2,664 operations with PUT, 387 end in Execute [@bianrepo]. Among them are charging a fee to the current account and carrying out a withdrawal. These are actions which, when repeated, happen again.

::: definicao An unbacked promise
A contract makes an unbacked promise when the form it chose tells the client that something is safe and no part of the text says how the side that answers will make it so. PUT says "you may repeat". The file does not say how two arrivals of the same request are recognised.
:::

This does not mean that BIAN got it wrong. The identifier of the part of the record can do the job: if each fee charge has its own, repeating the request with the same identifier could be harmless. The file does not state that it is, nor that it is not. We searched for the word idempotency in the 508 REST files of releases 13.0 and 14.0 and found no occurrence [@bianrepo]. The guide mentions the subject once, in a section on events presented as a proposed extension: there, exchanges between domains would need to tolerate repetition and a changed order [@bianguia, p. 59].

Whoever writes the bank's contract has to decide. The ways of keeping the promise are in [aula:idempotente].

## The Retrieve line: the promise you can check most readily from outside
Go back to Singh's proposal: define acts by what can be observed. Some of BIAN's verbs carry a promise that both sides can check. Others carry only an intention.

| Verb | What a test can demand | Who can check |
|---|---|---|
| Retrieve | Look twice in a row and nothing changes, neither in the record nor in the notices sent | Whoever asks, in part; whoever answers, in full |
| Initiate, Create, Register | After the answer, the new record can be looked up by the identifier returned | Both sides |
| Update | After the answer, a look-up shows the new value | Both sides |
| Exchange | The answer given is on record, with who gave it and when | Both sides, if the record can be looked up |
| Request | There is a state "waiting for a person" and an agreed deadline | Only if the contract creates the state |
| Notify | The notice arrives within so long after the change | Only if the contract states the time |
| Grant | The permission holds for a scope and a duration | Only if the contract states both |

The table is this lesson's. The middle column has the shape of a test, and that is what turns vocabulary into contract. The last three rows show verbs that carry no promise at all until somebody completes them.

## The Control line: the word exists, the operation does not
The first pass said that the domain does not offer Control. There is a more curious detail in the same file. The contract for PaymentOrderInitiation has lists of values for the state of the payment. One of them has 17 values, and 6 are about cancelling: payment cancelled; cancellation request accepted, rejected, partly accepted, pending; and a payment with no cancellation process [@bianrepo]. The wording of those names is ours.

```svg alt="On the left, payment states, including cancelled. On the right, Initiate, Update and Retrieve, and a dashed box: cancel, with a question mark" legenda="A sample of the file, with the state names put in plain words. The dashed arrow is what the bank has to create, or define through Update."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="100" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Named states</text><text x="306" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Operations</text><rect x="20" y="44" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="68" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">pending</text><rect x="20" y="94" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="118" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">accepted</text><rect x="20" y="144" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="168" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">rejected</text><rect x="20" y="194" width="160" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">cancelled</text><rect x="226" y="44" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Initiate</text><rect x="226" y="94" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="118" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Update</text><rect x="226" y="144" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="168" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Retrieve</text><rect x="226" y="194" width="160" height="38" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="306" y="218" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cancel ?</text><path d="M224 213H193" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M184 213l12 -7v14z" fill="#fb8b8b"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">The name exists. The way to it does not.</text></svg>
```

The file knows how to **describe** a cancelled payment. What it lacks is the operation that gets there. The state has a name, and the way to it does not.

This improves Alameda's decision. Using Update with the state "cancelled" gains an argument the team did not have: the data model itself foresees the value. And it shows what is still missing, which is the rule for when that change is allowed. An Update that accepts any state also allows "uncancelling".

## The events file can say that something changed, and is silent about what
From release 12.0 onwards, the repository also has files in the AsyncAPI format, made for notices between systems. Anyone looking for cancellation may hope to find it there. We counted the channels in the 258 event files of 14.0: there are 2,689. Of these, 1,221 end in "created", 1,221 in "updated" and 247 in Notify [@bianrepo]. None ends in cancelled, rejected or completed.

For the payment initiation domain there are eight channels: created and updated, for the whole record and for each of its three parts. A cancellation would arrive as "updated", identical to a change of date. Whoever is listening has to open the message, look at the state and compare it with the previous one.

It is the same merging as before, now on the listener's side. A bank that publishes events gains by giving a proper name to what the business treats as a fact: "payment cancelled". The content of that notice belongs to [aula:eventos], and its name to [aula:eventodominio].

## Merging two actions into one operation erases a difference that permission needs
The first pass's remark about permission can be proved. Call $A$ the set of business actions, $O$ the set of operations and $m: A \to O$ the mapping table. An access rule **per operation** looks at the person and the operation, and answers yes or no.

::: teorema Permission per operation cannot separate what the table merged
If two actions $a \neq b$ have $m(a) = m(b)$, no rule per operation allows $a$ and forbids $b$ for the same person.
:::

::: demonstracao
A rule per operation is a function $r(p, o)$ of the person $p$ and the operation $o$. For the person $p$, the decision about $a$ is $r(p, m(a))$ and the decision about $b$ is $r(p, m(b))$. Since $m(a) = m(b)$, the two values are equal. So either both actions are allowed or both are forbidden.
:::

The way out is to look inside the request: a rule by **content**, which tells changing the date from changing the state. It works, and it has a price. The rule no longer lives at the entry point and now lives in the domain, where more people touch it. For cancelling a payment, either separate the operation or accept that price in writing.

The same argument holds for other things that are set per operation: call limits, waiting time, alarms, dashboards. Merged actions share the same limit and the same alarm.

## A guarantee is written in three sentences
The second floor of the contract, behaviour, has a well-established form: what the operation **requires before**, what it **guarantees after** and what **never changes**. The authors of the four-level ruler start from that idea, which comes from Bertrand Meyer [@beugnard2010, p. 2]. Applied to Alameda's cancellation, it looks like this.

::: exemplo Cancelling, in before, after and always
**Requires before.** The payment exists. The state is "scheduled" or "under review". The person asking has authority over the account. The deadline has not passed.

**Guarantees after.** The state is "cancelled". Who asked, when and through which channel are on record. No order leaves for the outside channel because of this payment.

**Never changes.** A cancelled payment does not go back to "scheduled". A payment already sent never becomes "cancelled".
:::

Notice what each sentence uncovers. The "before" revealed that there is a deadline, and somebody has to say which. The "after" revealed a race: if sending began in the same second, who wins? The "never" revealed that the verb Update, alone, is far too wide, because it lets the state change in any direction.

The refusals come out of the "before" list, one per condition: payment not found, state that does not allow it, person without authority, deadline passed. They are four different reasons, and the customer deserves to know which one. A single 400 code for all of them saves a programmer ten minutes and costs a phone call from someone trying to understand.

## Two compliant banks may fail to understand each other
The guide records an ambition: the level of detail should allow one provider to be swapped for another, both compliant, without greatly unsettling the business dependencies [@bianguia, p. 56]. It is worth examining what the files support.

Three facts about 14.0, counted for this lesson [@bianrepo]:

1. No data schema has a list of required fields. There are 63,712 properties declared, adding up all the files, and none marked as compulsory.
2. No field has a writing pattern, a maximum length or a minimum value. The format labels are words such as "Text", "Value" and "Class", which an ordinary tool cannot check.
3. The value of an amount is a text, with the format label "Value".

The first fact has a strange consequence. A payment request whose body is an **empty** object respects the schema. No amount, no payee, no date. The body has to exist; what goes in it does not.

::: teorema Respecting the file does not guarantee substitution
There are two services that respect the PaymentOrderInitiation 14.0 file, and a client that respects it too, such that the client works with the first and fails with the second.
:::

::: demonstracao
Let the service $S_1$ accept an amount written with a decimal point, such as "1234.56", and refuse all others with 400. Let $S_2$ accept a decimal comma, such as "1234,56", and refuse all others with 400. Both ways of writing are texts, and the file asks for a text. Code 400 is among those declared. Both services respect the file. The client that sends "1234.56" respects it too. It works with $S_1$ and is refused by $S_2$.
:::

The example chosen fails loudly, with an error. The dangerous case fails in silence: one service reads "1.234" as one thousand two hundred and thirty-four, and another reads it as a little over one. Neither returns an error.

The proof does not belittle BIAN. It shows what is left to agree. Compare it with an equivalent field in the Open Finance payments API: a text of 4 to 19 characters, up to 16 digits, a point, two decimal places, with an example [@pagamentos]. There, the second reading is not possible.

## Cancelling, measured decision by decision
We come to the distance the lesson promised. We chose the action that was missing, cancelling a scheduled payment, and listed the decisions somebody has to make before it can run. On the right is the Payments API of Open Finance Brasil, version 4.0.0, read on 30 December 2026 [@pagamentos]. On the left, the BIAN file [@bianrepo].

| Decision | BIAN, PaymentOrderInitiation 14.0 | Open Finance Brasil, Payments 4.0.0 |
|---|---|---|
| 1. Which operation | There is none | One for a single payment, another for all those under the same consent |
| 2. Who may ask | Does not say | At the request of the payer |
| 3. In which states | Lists states, with no rule | Scheduled, or held for review |
| 4. Until when | Does not say | Scheduled: until 11.59 pm Brasília time on the day before |
| 5. Which state results | Has a name for "cancelled" | A single final state, with a code |
| 6. What goes in the body | Not applicable | The new state and who cancelled, both required |
| 7. How to refuse | Seven general codes | 422, with its own code for "does not allow cancellation" |
| 8. What to do after a refusal | Does not say | Look the payment up to learn its current state |
| 9. With which credential | No security scheme | A system credential, with the payments scope |
| 10. How to prove authorship | Does not say | Request and answer are signed |
| 11. How to trace the conversation | Does not say | A required interaction identifier |
| 12. May it be repeated? | Does not say | Requires a repetition key to create and to cancel in bulk; for cancelling a single one, the header is not on the list |

BIAN helps with two of the twelve, 3 and 5, and in both only with the name of the state. The second column answers eleven and a half. The half is row 12, which leaves a question open even in the API that runs.

Look closely at decision 6. The API requires the document number of **who** cancelled, and the text explains why: in accounts with more than one person authorising, one may ask for the payment and another may cancel it [@pagamentos]. No list of verbs would bring that question up. It comes from someone who thought about the account of a company with two partners.

```svg alt="Two rows of twelve numbered boxes. For BIAN, only 3 and 5 are pale. For Open Finance, eleven are solid and 12 is pale" legenda="The numbers match the table. Empty boxes are decisions that someone in the bank still has to make."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Twelve decisions for cancelling</text><text x="12" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">BIAN 14.0</text><rect x="12" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="25" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="43.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="56.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="75" y="72" width="26" height="34" rx="5" fill="#6aaeff" fill-opacity="0.4" stroke="#6aaeff" stroke-width="2"/><text x="88" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">3</text><rect x="106.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="119.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">4</text><rect x="138" y="72" width="26" height="34" rx="5" fill="#6aaeff" fill-opacity="0.4" stroke="#6aaeff" stroke-width="2"/><text x="151" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="169.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="182.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="201" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="214" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="232.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="245.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><rect x="264" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="277" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">9</text><rect x="295.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="308.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><rect x="327" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="340" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">11</text><rect x="358.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="371.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><text x="12" y="146" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Open Finance 4.0.0</text><rect x="12" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="25" y="178" font-size="15" text-anchor="middle" fill="#0f1419">1</text><rect x="43.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="56.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">2</text><rect x="75" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="88" y="178" font-size="15" text-anchor="middle" fill="#0f1419">3</text><rect x="106.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="119.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">4</text><rect x="138" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="151" y="178" font-size="15" text-anchor="middle" fill="#0f1419">5</text><rect x="169.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="182.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">6</text><rect x="201" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="214" y="178" font-size="15" text-anchor="middle" fill="#0f1419">7</text><rect x="232.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="245.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">8</text><rect x="264" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="277" y="178" font-size="15" text-anchor="middle" fill="#0f1419">9</text><rect x="295.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="308.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">10</text><rect x="327" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="340" y="178" font-size="15" text-anchor="middle" fill="#0f1419">11</text><rect x="358.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="0.4" stroke="#34d399" stroke-width="2"/><text x="371.5" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">Solid: answered. Pale: partly.</text></svg>
```

## The regulator also separates the layers, and gives each one an owner
It would be unfair to conclude that Open Finance is "better". It solves a different problem, with a different authority. It is worth seeing how.

The Central Bank of Brazil's API manual, version 7.0, is compulsory and has been in force since 1 July 2025. On 30 December 2026, the Central Bank's rules service showed it as not revoked [@in615]. The manual presents itself as general guidance that does not exhaust the subject. The remaining definitions are left to the participating institutions, gathered in a governance structure [@in615, section 1].

| Layer | Who writes it | What it fixes |
|---|---|---|
| Principles and obligations | Central Bank | Declared obligation, versions, open standards |
| Style guide and specifications | Governance structure | Addresses, headers, codes, names, types, paging |
| Implementation | Each institution | Code, performance, customer service |

Four rules in the manual speak directly to what was missing in BIAN:

- **Explicit obligation.** Every element of the specification is declared required, optional or conditional [@in615, section 3.8].
- **Automatic checking.** The specification goes through an analysis tool and the result may contain no errors and no warnings [@in615, section 4.1].
- **An example that works.** Example implementations must exist, to settle the doubts of those who build and those who use [@in615, section 4.1].
- **Versions that mean something.** A change that may break things is a major version; a minor one keeps compatibility [@in615, section 4.2].

The manual also leans on a standard of meaning, and it is not BIAN: the answers are based on the elements of ISO 20022 wherever possible, and exceptions are taken to the Central Bank [@in615, section 3.7]. The difference between the two belongs to [aula:iso20022].

## Putting the two APIs on the same scales
We counted the data schemas of both with the same program.

| Measure | BIAN, PaymentOrderInitiation 14.0 | Open Finance, Payments 4.0.0 |
|---|---|---|
| Operations | 7 | 6 |
| Properties declared | 522 | 230 |
| Items in lists of required fields | 0 | 178 |
| Lists of values | 70 | 20 |
| Writing patterns | 0 | 108 |
| Maximum lengths | 0 | 103 |
| Security schemes | 0 | 3 |

The count is this lesson's, on 30 December 2026 [@bianrepo; @pagamentos]. The picture is sharp. BIAN declares more than twice the properties and more than three times the lists of values. Open Finance has more rules about fewer things.

One is a rich dictionary. The other is a narrow agreement that can be checked. Anyone who expects the dictionary to do the agreement's work will be let down, and the reverse is true as well: the payments API does not help you decide who owns the dispute or the fee.

::: limite What the count does not measure
Counting properties does not measure quality. Some of the 522 come from structures shared with other products, such as loans and insurance, which enter the payment file through the back door. And Open Finance covers only the journeys the regulator chose. The table supports one conclusion: these are different kinds of document.
:::

## The line about asking often
"You can ask as many times as you like", Igor noted beside Retrieve. The sentence holds for the effect, and not for the cost. The guide separates reading from acting partly to allow architectures in which reading has its own route [@bianguia, p. 37]. The list of codes itself includes 429, which means "too many requests". Asking is harmless to the data and heavy on the server. The bank's contract says both: "changes nothing" and "up to so many times a minute". The other side of that sum, when to give notice instead of waiting for the question, is in [aula:sincassinc].

# quebre
## The fee charged twice by a polite client
The case of the look-up that acts, in the first pass, has a quieter sibling. It turns up when someone publishes BIAN's form without completing the promise about repetition. The numbers are invented.

On the 5th, Alameda charges the monthly fee to 200,000 accounts. The operation is the one that executes a charge on the current account, with PUT. The calling program follows the HTTP standard: if no answer comes, it repeats.

| Step | Sum | Result |
|---|---|---|
| Charges on the day | | 200,000 |
| No answer (0.4%) | 200,000 × 0.004 | 800 |
| Of these, already charged (60%) | 800 × 0.60 | 480 |
| Fee | | R\$ 12.90 |
| Charged twice | 480 × R\$ 12.90 | R\$ 6,192.00 |

```svg alt="Sequence: the caller asks for a charge, the account charges, the answer is lost, the caller repeats and the account charges again" legenda="Time runs downwards. The mistake is in none of the arrows: what is missing is the rule that recognises the second request as the same one."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="74" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Caller</text><text x="326" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Account</text><path d="M74 36V262M326 36V262" stroke="#64748b" stroke-width="2"/><path d="M74 68H317" stroke="#6aaeff" stroke-width="2.5"/><path d="M326 68l-12 -7v14z" fill="#6aaeff"/><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">charge fee (PUT)</text><rect x="246" y="80" width="148" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="320" y="102" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">charged once</text><path d="M322 136H200" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="188" y="143" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">X</text><text x="92" y="134" font-size="15" text-anchor="start" fill="#fb8b8b">answer</text><text x="92" y="153" font-size="15" text-anchor="start" fill="#fb8b8b">lost</text><path d="M74 192H317" stroke="#6aaeff" stroke-width="2.5"/><path d="M326 192l-12 -7v14z" fill="#6aaeff"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">repeats, as PUT allows</text><rect x="246" y="204" width="148" height="34" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="320" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">charged twice</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.6s" repeatCount="indefinite" path="M74 192H320"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Each side did its part.</text></svg>
```

Six thousand reais will not bring a bank down. The 480 people who look at their statement and see two fees do cause work: each one rings, complains and waits for the refund. And nobody did anything wrong alone. The client obeyed the method. The service obeyed the file. The failure is in the space between the two.

The repair fits in three sentences of the bank's contract: each charge carries an identifier created by whoever asks; the service keeps that identifier; if it arrives again, the answer is the same as the first time, with no new charge.

## The same meaning in five countries, and a translation was needed all the same
There is a recent, public case that tests the idea that similar definitions are enough for a conversation. In May 2026, the Bank for International Settlements published the conclusions of Project Aperta, carried out with four authorities, among them the Central Bank of Brazil. The prototype linked the Open Finance networks of five jurisdictions: Brazil, Hong Kong, India, the United Arab Emirates and the United Kingdom [@aperta, p. 40].

All of them speak of accounts, balances, payments and consent. All have a written standard with an authority behind it. The report lists what differs between them: technical standards, infrastructure, regulation and governance [@aperta, p. 5]. The team compared four designs and chose a central service that translates between the national formats, because it was the quickest to set up and required no change to each country's standards [@aperta, p. 8, 32, 35].

A sum explains part of the choice. With five networks linked two by two, each direction calls for a translation: $5 \times 4 = 20$. With a common point, each network translates into it and out of it: $5 \times 2 = 10$. The reasoning, with its limits, is in [aula:canonico].

What does the case teach us here? The report states that common semantic models were crucial to reducing the complexity of the translation [@aperta, p. 41]. Agreed meaning made the translator **cheaper**. It did not make it unnecessary. That is the right place for BIAN in a project. The report adds a warning that suits any adoption of a standard: technical interoperability alone is not sufficient to operate at scale, and what else is needed is governance, rules and a responsible body [@aperta, p. 42].

::: limite What Aperta does not prove
It was a proof of concept. Twenty-one organisations tested it, with synthetic data and no link to live networks [@aperta, p. 36]. Those telling the story are those who did the work. The report acknowledges that operating for real would call for legal and regulatory changes [@aperta, p. 8]. And the project did not use BIAN: the link to this lesson is ours.
:::

## What the contract leaves unsaid, somebody decides
Economics has a name for the space the file left blank. Oliver Hart reminds us that real contracts are ambiguous and leave out important things, and that the decisive question comes later: when the paper says nothing, who has the right to decide? He calls this residual control [@hart2017, p. 1732]. The theory is in [aula:clausulas].

Apply it to the twelve decisions. BIAN's file does not state the format of the amount, the deadline or what happens on repetition. Somebody will. If the bank buys a "BIAN-aligned" product and does not write those answers down, the supplier decides, in its own code, and the bank finds out in production.

A year later, forty systems depend on the answers the supplier chose. The second company to arrive, also aligned, chose others. The swap that the standard seemed to guarantee means touching all forty. This reading is the lesson's; the article deals with firms and assets, and not with APIs.

| What survives a change of supplier | What has to be redone or renegotiated |
|---|---|
| The names of the domains and verbs | The format of amounts, dates and identifiers |
| The division of responsibilities | Business errors and their codes |
| Most of the field names | The rule on repetition, deadlines and limits |
| The conversations with the business side | Local extensions that became essential |

The left-hand column has value: it is the understanding, which is expensive to build. The right-hand one is what shows up in the budget. The defence fits in one sentence of the tender: "alignment means delivering the file **and** the answers to the twelve decisions, which then belong to the bank". How to enforce that belongs to [aula:contratobian].

## The Procrustean bed: when the standard cuts off what does not fit
Jan Damsgaard and Duane Truex studied standards for business messages and concluded that they need to mean different things at the institutional level and at the local level, and that the two levels can live together. Their recommendation is a basic grammar that each relationship adjusts [@damsgaard2000]. The discussion is in [aula:canonico]; what matters here is the version that shows up with verbs.

It goes like this. One of the bank's actions has no match. Someone, afraid of looking non-standard, forces the nearest one. "Register a Pix key" becomes a change to the customer's reference data. Three effects follow:

1. Whoever reads the table thinks it is settled, and nobody asks who answers for the keys.
2. The verb loses precision. "Update on Reference" now means address, telephone **and** payment key, with very different risks.
3. The next year, another team uses the precedent to force one more.

The warning sign is a part of the record that has collected actions from areas that never speak to each other. The antidote is the word "local", written without shame.

## The number that looks like science
In April 2026, an article that has not been peer reviewed used category theory to argue that public banking APIs share 14 independent dimensions, such as account, payment, consent and credit limit. The author analysed 4,590 operations, including those of BIAN's release 12 and standards from Australia and the United Kingdom [@doyle2026, p. 1, 5]. The claim pleases people who work in the field: there would be a common structure under the differences.

The text is careful at important points, and it is worth reading with the usual questions.

- **How was it measured?** A program looks for words in the text of the operations, with patterns the author wrote and refined while looking at the data. He states that the result is a property of that instrument, and not of the domain [@doyle2026, p. 4, 7].
- **How much was left out?** With the extended set of patterns, 48% of BIAN's operations triggered no dimension at all. With the frozen set, 62% [@doyle2026, p. 7].
- **Who checked?** There is one author, the text is a preliminary version, and he himself offers a way to refute it [@doyle2026, p. 1, 7].

By a different route, our count agrees with his base. The 2,155 cases he gives as 48% imply about 4,490 BIAN operations; we counted 4,484 in release 12.0. That confirms the size of the base. It does not confirm the conclusion.

The practical reading: almost half of BIAN describes banking work that moves no money, such as managing branches, campaigns and people. Anyone who judges it by payments alone is looking at less than half of it.

## What research does not yet know about BIAN
We looked for independent studies that measured the effect of adopting BIAN's APIs: integration time, errors, the cost of changing supplier. We searched Crossref, OpenAlex, arXiv and the Brazilian library of theses, in Portuguese and English. We found accounts by suppliers, by consultancies and by the association itself, and little research. One of the academic works we found, by Sabah Al-Fedaghi and Mousa Alsulaimi, discusses how to represent the behaviour of BIAN's services and proposes another modelling language beside UML [@alfedaghi2018]. We read the abstract only, and it gives no measure of results.

Not having found one does not prove that none exists. It proves that "BIAN cuts integration time by so many per cent" has to come with who measured it, where and against what. Without that, treat it as advertising.

The closest evidence comes from APIs in general. Justus Bogner and colleagues asked 105 people to interpret snippets of an API. Breaking the design rule made understanding worse for 11 of the 12 rules, with effects from small to huge [@bogner2023]. One of the rules is precisely not to use GET or POST to disguise another action. The study measured isolated snippets, read for a short time, and not years of living with an API.

## Who pays when the vocabulary is in charge
**The small team.** Learning dozens of domains and fifteen verbs costs weeks. A large bank spreads the cost; a co-operative with six technology people cannot. If the contract demands "full alignment", size becomes a barrier.

**The people who speak the language of the counter.** The table is written in English, in the terms of a model. If the manager who really knows disputes does not understand the row, she cannot say that it is wrong. Keep the first column in her words, always.

**Whoever comes next.** A mapping with no written reason becomes a law with no author. The person who arrives in 2028 does not know whether "Update" was a choice or an oversight.

## When not to use it
- **The bank has a single system and no partners.** The vocabulary solves conversation between parties. With no parties, it is a cost.
- **The regulator has already defined the API.** In Open Finance, follow the compulsory specification. BIAN can name what happens on the inside.
- **The question is about performance.** No verb tells you how many calls fit in a second.
- **The team is looking for permission.** "BIAN says so" is a sentence to be wary of. BIAN gives no orders; somebody in the bank decided to use it.

# agora
## The sheet that goes with each of the bank's operations
The table ties an action to a verb. The sheet completes what the verb does not say. This is Alameda's template, filled in for the operation that was missing. The case is fictional; the bank's deadlines are inspired by the public Open Finance rule, and each institution decides its own where the rule does not bind it.

| Field | Cancel a scheduled payment |
|---|---|
| Result for the customer | The payment does not go out, and she knows it at once |
| Domain that answers | PaymentOrderInitiation |
| BIAN verb | Not offered in 14.0. Operation **local to Alameda** |
| Who may ask | Anyone with authority over the account; in a joint account, any holder |
| Requires before | Payment scheduled or held for review |
| Guarantees after | State "cancelled", with date, time and who cancelled |
| Deadline | Until 11.59 pm on the day before |
| Its own refusals | "Already sent", "deadline passed", "no authority" |
| If repeated | Same answer, no new effect |
| Agreed time | 95 answers in every 100 within 1 second |
| What it does not do | Does not return money that has already left; that is a dispute |
| Owner and rereading | Noemi; check at the next BIAN release |

The row **What it does not do** is the one that prevents most phone calls. It separates two actions that the customer calls by the same name.

## Three checks that fit in an afternoon
1. **Does the look-up only look?** Choose a look-up. Note the record and the notices sent, look ten times, compare. Any difference is a defect.
2. **Does the empty request get through?** Send the test environment an empty body for each operation that creates something. If any accepts it, the list of required fields is missing.
3. **Does repeating repeat?** Send the same request to execute something twice, with the same identifier. Count the effects.

Do this in a test environment, with invented data and with notice to the team that looks after it.

## Exercises
::: exercicio 1. Find the trio
Alameda wants an analyst to examine a suspicious transaction. There is a fraud evaluation domain that offers Evaluate, Exchange, Execute, Grant, Request and Retrieve for the whole record. The automatic evaluation has already been done. Which verb? And which verb records the analyst's decision?
:::

::: solucao
Calling in the analyst is **Request**: it asks for work that involves judgement, on an evaluation that exists. Evaluate would be wrong, because it would create another evaluation. Her decision is **Exchange**: it answers a question raised by work in progress, by accepting or rejecting. The two verbs together tell the story: one asks, the other gives back. What the contract lacks is what lies between them, the state "waiting for the analyst" and the deadline.
:::

::: exercicio 2. Redo the sum for the table
A table has 60 rows. Using the share kept between 13.0 and 14.0, 84.5%, how many rows do you expect to find changed? If each takes 25 minutes, how much time should you set aside? What would make this prediction wrong?
:::

::: solucao
$60 \times (1 - 0.845) = 9.3$ rows. At 25 minutes, that is 232 and a half minutes, close to 3 hours and 55 minutes. Add the check on those that have not changed, which is quick and is not zero.

The prediction goes wrong because the changes are concentrated. If the 60 rows are about payments, the number may be much higher; if they are about customer records, lower. An honest plan sets half a day aside and redoes the estimate after comparing the files, which a program does in minutes.
:::

::: exercicio 3. The permission that cannot separate
On a company's account, the assistant may change the date of a payment and may not cancel it. Both actions were mapped to Update. Explain why a rule per operation fails, and propose two ways out, with the cost of each.
:::

::: solucao
The two actions have the same image in the table. By the theorem in the line-by-line part, a rule that looks only at person and operation gives both the same answer.

**Way out A: a local operation for cancelling.** The rule becomes straightforward again. It costs work for whoever connects to the bank, and one more row to maintain.

**Way out B: a rule by content.** The domain examines what changed: if the state becomes "cancelled", it requires a different authority. It keeps the vocabulary and spreads the rule into the service. It calls for a test for each combination of role and field.

If the difference in authority exists today and will continue, way out A ages better. If it is a rare case, B may be enough.
:::

::: exercicio 4. Find the unbacked promise
A supplier states: "our API follows BIAN 14.0; charging a fee is PUT, so it is safe to repeat". Write the question you would ask and the test that would prove the answer.
:::

::: solucao
**Question:** "how do you recognise that two arrivals are the same request, and for how long do you keep that information?" The method declares the intention. The service is what guarantees it.

**Test:** send the charge with an identifier; cut the connection before the answer; repeat with the same identifier; check the statement. Then repeat after the period the supplier stated. And send the same identifier with a **different amount**: the right answer is a refusal, and neither a second charge nor a silent "all fine".
:::

::: exercicio 5. Prove it with forty actions
Suppose the table $m: A \to O$ has 40 actions and that 31 different operations appear. Prove that at least one operation receives more than one action, and say what is the smallest possible number of actions involved in some merging.
:::

::: solucao
If each operation received at most one action, there would be at most 31 actions. There are 40. So some operation receives two or more.

For the smallest number: call $s$ the operations with a single action and $c$ those with two or more. Then $s + c = 31$, and the actions involved in mergings are $40 - s = 40 - (31 - c) = 9 + c$. Since $c \ge 1$, the minimum is 10, when a single operation receives ten actions. At the other extreme, nine operations receive two each, and 18 actions are involved. The two cases call for different conversations: one domain that became a dumping ground, or nine small ambiguities.
:::

## A qualifying case
::: exercicio 6. The partner demands BIAN's form
Cooperativa Ipê and Banco Alameda are going to exchange payment requests. Ipê's technology partner demands to receive **exactly** the BIAN 14.0 file, "so as not to depend on a proprietary format". Alameda already has its own API, with 40 consumers. The facts are invented:

- Its own API has 9 operations; 7 have a match in BIAN, 2 are local.
- Offering the second door takes two people 6 weeks, plus 3 days a month to maintain.
- The commercial director wants to sign in 8 weeks.
- Ipê has 6 technology people and has never used BIAN.
- One new BIAN release comes out a year. From 13.0 to 14.0, the payment initiation domain changed its name.

Write a recommendation of up to one page. Say what you decide, what you ask for in return, what would get worse and what would make you change your mind.
:::

::: solucao
There is no single answer. A defensible recommendation:

**Decision.** Accept a second door in the form of BIAN 14.0 for the 7 operations with a match, frozen at that release, and with a **completeness annex** signed by both sides. The file alone is not accepted as a contract.

**The annex says** what the file does not: required fields, the format of the amount, business errors, repetition key, deadlines, credential, answer time. The two local operations go in under their own names.

**In return,** the partner accepts that the version changes by agreement, and not by BIAN's calendar, with 12 months of overlap.

**What gets worse.** Two contracts to maintain. That is about 36 days of work a year, counting 3 a month. If Ipê leaves, the door goes unused and costs the same.

**Alternative turned down.** Obliging Ipê to use the bank's own API. It is cheaper for Alameda and passes the cost to those who have 6 people. If Ipê's partner accepted a translation on its side, that would be the best option, and it is worth asking before signing.

**What would change my mind.** If a second partner asks for the same form, the second door stops being an exception. If after a year only Ipê uses it, I plan its retirement. If Ipê says it never asked for this, and that the demand is its supplier's, the conversation moves to another table.

**Marking criteria.** Worth most: separating meaning from a complete contract (3 points); writing down what is left to agree, with at least five items (3); dealing with the change of release (2); looking at the cost for the smaller party (1); saying what would change the decision (1). An answer loses a point if it states that BIAN's file guarantees integration, or that it is good for nothing.
:::

## A small piece of research you can carry out
**Question.** Do people who map the same actions to BIAN agree more on the domain or on the verb?

**Method.** Thirty bank actions written in ordinary language. Eight to twelve people, half from the business side and half from technology, each with the file for the release and a sheet with the five questions. Nobody talks. Record the trio and the time per row.

**Measure.** Separate agreement for domain, verb and part, with an index for several raters and a confidence interval.

**Threats to validity.** Whoever chose the 30 actions knows the answers; ask someone else to write them. Eight people from one bank do not represent the sector. The five-question sheet is this lesson's and may itself create the agreement: give the sheet to only half the group.

**Care.** Voluntary participation, with no appraisal of anyone's performance, and no customer data in the actions.

# lembrar
## What is firm and what is a bet
| Statement | Degree | Why |
|---|---|---|
| The 14.0 file declares no required field and no security scheme | Firm | A count that anyone can repeat |
| From one release to the next, close to one operation in six changes | Firm for 12.0 to 14.0 | Three releases counted; the future may differ |
| Verb and object make a name less ambiguous | Good evidence | A small experiment and large collections |
| Permission per operation cannot separate merged actions | Proved | Follows from the definition |
| A common vocabulary makes translation between parties cheaper | Plausible | Aperta's account, told by those who did it |
| Adopting BIAN's APIs cuts time or cost | A bet | We found no independent measure |

## Publish the form, or only the meaning?
**In favour of publishing the file.** Whoever connects to the bank finds something already seen elsewhere. Suppliers have products ready in that form. Nobody argues about names.

**Against.** The promise about versions now belongs to another organisation. The contract goes out incomplete while looking complete. And the address carries internal names of the model that the customer never asked for.

**Where each side is right.** Between systems from different suppliers inside the bank, the common form saves conversation, as long as it comes with the annex that completes it. For partners and outside applications, the bank's own contract almost always wins. Souhaila Serbout and Cesare Pautasso followed 3,075 interfaces: among those that broke compatibility, only some gave proper notice through the version number [@serbout2024]. Whoever publishes needs to control that notice. Serbout's thesis records, among the patterns that allow change without breaking, the separation between the internal shape and the published one [@serbout2025, p. 160 of the PDF].

## Will AI agents choose the verb for us?
The release notes for 14.0 say that the new connection diagrams came, in part, from an effort to show that BIAN can be made ready for generating AI agents [@bian14, p. 6]. It is the subject of the moment, and it deserves two questions before the enthusiasm.

**What gets better?** A closed vocabulary, with one sentence per operation, is good material for a language model to propose mappings. The proposal can come out in minutes, and human review is still needed.

**What gets worse?** An agent that carries out actions reads the method and the description, and decides alone whether to repeat. The unbacked promise about the fee stops being a case of the 5th of the month and becomes routine. The more independent the client, the more the contract has to say what a person would guess.

Singh's answer to an earlier generation of agents is still good: define the act by what both sides can check [@singh1998].

## Open problems
::: aberto How much does the vocabulary save?
**Question.** Do integrations made with a common vocabulary finish sooner, with less rework?
**Method.** Compare pairs of integrations in the same bank, with and without the table, of similar size, over two years.
**Data.** Dates, defects of meaning, hours of meetings.
**Threat.** The teams that adopt the table tend to be the best organised ones. Without a draw, the effect mixes with the team's.
:::

::: aberto Can the completeness of a contract be measured?
**Question.** Does our list of twelve decisions predict which integrations fail?
**Method.** Score contracts before they go live and count integration incidents over the following six months.
**Threat.** Complete contracts may belong to more critical systems, which are also watched more closely and have more incidents on record.
:::

::: aberto How do you keep the mapping alive?
**Question.** Does a program that compares releases and points at the affected rows keep the table right with less work?
**Data.** The public releases, which have been in the repository since 10.0.
**Threat.** The address may stay the same while the meaning changes in the description. Comparing paths does not catch that.
:::

These are the lesson's questions. In our search we found no published work that answers them for BIAN, and that does not prove there is none.

## For Monday
1. Choose the five actions that cause most integration in your system and write the trio for each one, with the release beside it.
2. For each one, ask: "if this request arrives twice, what happens?". Write the answer in the contract, and not in your memory.
3. Find two actions that landed on the same operation and check whether their permission really is the same.
4. Mark as "local" everything that has no match. Add an owner and a date.
5. In the next supplier proposal that says "BIAN-aligned", ask for the release and for the twelve decisions of one operation that touches money.

## What would make this lesson change its mind
If a future BIAN release brings required fields, business errors and a rule on repetition, the table of twelve decisions has to be redone, and publishing the form becomes more defensible. If an independent study comparing timescales appears, the "bet" row changes degree. And if your operation talks only to itself, the conclusion is already different: use clear names, and leave BIAN for when there is someone to talk to.
