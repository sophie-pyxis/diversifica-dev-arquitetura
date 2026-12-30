# ideia
## A field goes through four questions, and one "yes" does not answer the others
On the first pass you met two questions: what the data is for, and whether it is really needed. Brazilian law asks at least four, and teams tend to blend them. The costliest confusion is to think that the answer to one settles the rest.

::: definicao The four questions for a field
**Purpose:** for which legitimate, specific, explicit aim, stated to the person? **Adequacy:** does the use fit that aim and the context in which the data was given? **Necessity:** is it the relevant, proportionate and non-excessive minimum for that aim? **Legal basis:** which of the conditions in the law authorises the processing? The first three are principles in art. 6, items I to III. The fourth is in arts. 7 and 11 [@lgpd].
:::

**Processing** is the law's word for any operation on personal data: collecting, keeping, consulting, sending, erasing (art. 5, X) [@lgpd]. Keeping data without looking at it is already processing. That has a consequence for anyone who designs systems: the forgotten column in the database still owes an answer to all four questions, every day.

The rule can be written compactly. Call a processing operation the combination of a set of fields $D$, a purpose $p$, the people and systems that receive it $R$, a time limit $T$ and a basis $b$. The design passes when all the conditions hold at once:

$$ \text{passes}(D,p,R,T,b) = \text{purpose}(p) \wedge \text{adequacy}(D,p) \wedge \text{necessity}(D,R,T,p) \wedge \text{basis}(b,p) $$

The symbol $\wedge$ means "and". A single "no" fails the whole. The notation belongs to this lesson, to keep the reasoning tidy; the law offers no formula, and each term depends on legal judgement.

Notice that the purpose $p$ appears in every term. Anyone who cannot state the purpose cannot even begin to assess the rest. That is why the first pass began by writing the uses at the top of the page.

| Question | Where it is | Example of failure at the Compasso school |
|---|---|---|
| Purpose | art. 6, I | Asking for income "because it might be useful one day" |
| Adequacy | art. 6, II | Using the enrolment phone number to sell instruments for a partner shop |
| Necessity | art. 6, III | Demanding a full address in order to announce a timetable change |
| Legal basis | arts. 7 and 11 | Keeping religion with none of the conditions in art. 11 |

```svg alt="A field enters on the left and goes through four doors in sequence: purpose, adequacy, necessity and legal basis. Each door has a way down leading to a box with the word out. Only what passes all four reaches the form" legenda="Follow the yellow dot from left to right. Every door has a way down. A no at any one of them removes the field, even if the other three say yes."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="12" y="24" width="84" height="104" rx="9" stroke="#6aaeff"/><rect x="110" y="24" width="84" height="104" rx="9" stroke="#facc15"/><rect x="208" y="24" width="84" height="104" rx="9" stroke="#34d399"/><rect x="306" y="24" width="84" height="104" rx="9" stroke="#c084fc"/></g><g fill="#e6edf3" font-size="15" font-weight="700" text-anchor="middle"><text x="54" y="60">purpose</text><text x="152" y="60">adequacy</text><text x="250" y="60">necessity</text><text x="348" y="52">legal</text><text x="348" y="70">basis</text></g><g fill="#a9b7c6" font-size="15" text-anchor="middle"><text x="54" y="112">what for?</text><text x="152" y="112">does it fit?</text><text x="250" y="112">the least?</text><text x="348" y="112">allowed?</text></g><path d="M12 88H390" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 5"/><g stroke="#fb8b8b" stroke-width="2.5" fill="none"><path d="M54 130V176M152 130V176M250 130V176M348 130V176"/></g><g fill="#fb8b8b"><path d="M48 174h12l-6 10zM146 174h12l-6 10zM244 174h12l-6 10zM342 174h12l-6 10z"/></g><g fill="#fb8b8b" font-size="15"><text x="62" y="158">no</text><text x="160" y="158">no</text><text x="258" y="158">no</text><text x="356" y="158">no</text></g><rect x="12" y="188" width="378" height="42" rx="9" fill="#2a1719" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="201" y="215" fill="#e6edf3" font-size="17" font-weight="700" text-anchor="middle">off the form</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 88H390"/></circle></svg>
```

## Purpose carries four adjectives and one prohibition
Item I of art. 6 asks for purposes that are legitimate, specific, explicit and stated, and forbids later processing that is incompatible with them [@lgpd]. The Brazilian authority, the ANPD, spells out each adjective in its guide for public bodies. A legitimate purpose is lawful and supported by a legal basis. A specific one makes it possible to mark out the scope of the processing and its safeguards. An explicit one is expressed clearly. A stated one reaches the person in language they can follow [@anpdpp, pp. 22-23].

The adjective that works hardest is **specific**. It behaves like an engineering test: a purpose is specific when two people on the team, reading the sentence, arrive at the same list of fields. "Serving pupils well" fails. "Sending a message when the class changes time" passes, and it already shows that a single contact channel will do, whether phone or email. The test is a suggestion from this lesson, not a criterion in the law.

| Sentence on the form | What it lets you conclude |
|---|---|
| "For the school's purposes" | Nothing. Any field would fit |
| "To improve your experience" | Almost nothing. It names neither the experience nor the data |
| "To issue the receipt for the monthly fee" | Name and CPF of whoever pays, for as long as the document lasts |
| "To announce a timetable change" | One contact, while the enrolment lasts |

The second row is no classroom exaggeration. Finck and Biega, a legal scholar and a computer scientist, recall that European authorities regard phrases such as improving user experience or commercial purposes as not specific enough. The same authors examined the notices of large platforms and found descriptions of that family [@finck2021]. Their conclusion is harsh: on the platforms they studied, stating a purpose has become a rite that hardly limits what is done with the data. The real limit comes from combining purpose with necessity.

## Necessity measures three things, and quantity is one of them
Many people translate necessity as "ask for few fields". The text of the law is richer: the necessary minimum, with data that is relevant, proportionate and not excessive (art. 6, III) [@lgpd].

- **Relevant** means that the data is related to the purpose. Religion has nothing to do with a receipt.
- **Proportionate** compares what is gained with the burden on the person. A fingerprint to enter the rehearsal room solves the problem of the door, at a cost out of all proportion.
- **Not excessive** looks at the whole. Each field may seem reasonable and the sum may still go too far.

The ANPD adds a prior question: can the purpose be met without processing personal data, or by less burdensome means? If so, the principle advises against the processing itself. And it goes on applying after collection, to storage and to each new operation [@anpdpp, p. 25].

There is a surprising counterpoint. European law speaks of data that is *adequate, relevant and limited to what is necessary* [@gdpr, art. 5(1)(c)]. Biega and colleagues note that "adequate" may, in some cases, call for **more** data rather than less, because a set that is too poor does not serve the purpose well [@biega2020]. The LGPD also handles that concern by another route: data quality, with accuracy, clarity and currency, is a principle of its own (art. 6, V) [@lgpd]. Minimising until the data becomes wrong breaks the law too.

## The legal basis authorises the road and does not choose the fields
Article 7 lists ten conditions under which processing may take place. Consent is the first on the list, and it is one among ten. There are also legal obligation, performance of a contract, legitimate interest and others. For sensitive data the list is the one in art. 11, which is tighter [@lgpd].

The point that matters here is in para. 6 of art. 7: even when consent is waived, all the principles and rights continue to apply [@lgpd]. In other words, legal basis and necessity add up. The school may have a perfect contract with Iara's family and still ask for too many fields.

::: debate Is consent the most protective basis?
One side of the public debate treats consent as the "noble" basis and the others as shortcuts. Felipe Gabriades de Souza, in a 2024 master's dissertation at FGV, calls that idea a myth. He argues that the plurality of bases is the LGPD's main innovation, and that consent can be an empty mechanism, unable to deliver the control it promises. The choice should follow the context of the processing [@souza2024].

On the other side, Veridiana Alimonti, in a 2021 doctoral thesis at USP, acknowledges the scepticism towards the idea that each person controls their own data, and still maintains that control and informational self-determination remain relevant, provided they are coordinated with other elements of fair processing [@alimonti2021].

The two positions meet on a practical point: a signature does not replace the design. They differ in how much weight they give to the person's will once the design is already right.
:::

Choosing the basis for each purpose is the subject of the lesson "Purpose and legal basis", the next one on the map. Here the basis comes in only as the fourth door.

## The list of principles is much older than the law
The LGPD dates from 2018, but the idea of limiting collection and use to the purpose had been around long before. In 2002, four IBM researchers proposed **Hippocratic databases**, inspired by the medical oath of confidentiality. They started from fair information practices that had already given rise to the OECD guidelines, with principles such as collection limitation, purpose specification and use limitation, and arrived at ten principles for a database. Among them are collecting the minimum for the purpose, running only queries consistent with it, and retaining data only as long as necessary [@agrawal2002, pp. 3-4].

It is worth pausing on that fact. Sixteen years before the LGPD, the database community had already described tables that link each purpose and each attribute to who may receive it, how long to keep it and who may use it [@agrawal2002, p. 4]. In essence, that is Compasso's field map. What has changed since then is the obligation.

In Brazil, two milestones gave the subject a different weight. In April 2020 the Federal Supreme Court struck down Provisional Measure 954, which obliged telephone companies to hand over user data to IBGE, the national statistics institute. The opinion of the rapporteur, Justice Rosa Weber, pointed out that the measure defined neither the object, nor the specific purpose, nor the need for the data. The account is in the ANPD guide [@anpdpp, pp. 47-48]. In February 2022, Constitutional Amendment 115 placed the protection of personal data among fundamental rights, in art. 5, LXXIX [@ec115].

Note the order of events. The ruling on IBGE dates from April 2020, before the main part of the LGPD came into force. The court was already demanding purpose and necessity as a condition for the State to ask for data.

## Each theory of privacy designs a different system
Why limit by purpose, and not by secrecy, or by will? The answer depends on what you take privacy to be. Three families of answers appear in the literature, and each pulls the design in its own direction.

| Theory | What it protects | What it asks of the system | Where it fails on its own |
|---|---|---|---|
| Control | The person's decision about their data | Consent, a panel of choices, access, withdrawal | Nobody can weigh hundreds of choices |
| Confidentiality | Secrecy from those who should not see | Encryption, restricted access, pseudonyms | It protects well a piece of data that should not even exist |
| Contextual integrity | The flow that suits the context | Rules on who passes what, to whom and on what condition | It requires knowing the norms of the context |

The LGPD shelters all three. **Informational self-determination** is among the foundations in art. 2; security is a principle in art. 6; and adequacy tells us to look at the context of the processing [@lgpd]. Veale, Binns and Ausloos observed that technical teams tend to keep confidentiality and forget control, and that this preference has consequences [@veale2018]. We shall come back to them.

The most fertile theory for design is Helen Nissenbaum's **contextual integrity**. Its central claim: privacy is violated when information flows against the norms of the context in which it was given. There are two kinds of norm. Norms of appropriateness say which information belongs in that context. Norms of distribution say how it may be passed on [@nissenbaum2004, p. 138]. Telling a doctor about an illness is expected. The doctor telling a neighbour breaks the norm, although the information is the same and still true.

Barth, Datta, Mitchell and Nissenbaum herself gave the idea a logical form in 2006. A transmission has a sender, a recipient, a person it is about, a type of information and a **transmission principle**, the condition under which it may happen. Consent is one transmission principle among many, important and not unique [@barth2006, p. 3]. A flow is right when at least one positive norm authorises it and no negative norm is broken [@barth2006, p. 5]:

$$ \text{right}(f) = \Big( \bigvee_{n \in N^{+}} n(f) \Big) \wedge \Big( \bigwedge_{n \in N^{-}} n(f) \Big) $$

Read the symbol $\bigvee$ as "at least one" and $\bigwedge$ as "all". Compare it with the rule of the four doors. The legal basis resembles the positive norm: one has to authorise. The principles resemble the negative norms: none may fail. The parallel is this lesson's reading, and it helps you remember why having a basis does not end the conversation.

```svg alt="In the centre, an arrow carries the CPF of Lia, Iara's mother, from the school office to the receipts desk. Five labels name the parts of the flow: who sends, who receives, who it is about, which data and on what condition. Below, the same CPF going to an instrument shop is crossed out" legenda="Read the five parts of the flow at the top. In the flow below only the recipient changes, and that already breaks the norm. The data is the same."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="12" y="62" width="112" height="54" rx="9" stroke="#6aaeff"/><rect x="276" y="62" width="112" height="54" rx="9" stroke="#34d399"/><rect x="12" y="210" width="112" height="54" rx="9" stroke="#6aaeff"/><rect x="276" y="210" width="112" height="54" rx="9" stroke="#fb8b8b" stroke-dasharray="6 4"/></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="68" y="95">office</text><text x="332" y="95">receipts</text><text x="68" y="243">office</text><text x="332" y="243">shop</text></g><g stroke="#a9b7c6" stroke-width="2.5" fill="none"><path d="M126 89H266"/><path d="M126 237H266" stroke="#fb8b8b" stroke-dasharray="6 4"/></g><path d="M264 83l12 6-12 6z" fill="#a9b7c6"/><path d="M264 231l12 6-12 6z" fill="#fb8b8b"/><g font-size="15" text-anchor="middle"><text x="68" y="48" fill="#6aaeff">who sends</text><text x="332" y="48" fill="#34d399">who receives</text><text x="200" y="78" fill="#facc15">Lia's CPF</text><text x="200" y="28" fill="#facc15">which data, about whom</text><path d="M200 34V60" stroke="#facc15" stroke-width="1.5"/><text x="200" y="148" fill="#c084fc">condition: receipt only</text><path d="M200 134V96" stroke="#c084fc" stroke-width="1.5"/><text x="200" y="215" fill="#facc15">Lia's CPF</text></g><path d="M188 228l24 20M212 228l-24 20" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><text x="200" y="182" fill="#a9b7c6" font-size="15" text-anchor="middle">same data, another destination:</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M126 89H266"/></circle></svg>
```

The theory has been tested on a hard Brazilian case. Amaury Rodrigues, in a 2014 master's dissertation at IDP, used contextual integrity to examine the publication of civil servants' salaries with each person's name. He concluded that the practice violates privacy at first sight, and that this assessment is overridden because the Access to Information Act better serves the public interest [@rodrigues2014]. The method served to make the trade visible, and the final answer rested on a value outside it.

::: limite The theory of context favours what already exists
Nissenbaum herself acknowledges that her proposal creates a presumption in favour of the status quo: established practices are taken as an expression of the norms, and change has to justify itself [@nissenbaum2004, p. 145]. That protects against intrusive novelties. It may also protect a bad custom. If every school form has always asked for religion, the context looks normal. The demand for a specific purpose, in the law, corrects that blind spot.
:::

## Brazil, Europe, India and China write similar sentences, and the difference lies in the factory setting
The principles have travelled. The table compares four laws on what matters for this lesson, read on 26 December 2026.

| Topic | Brazil, LGPD | European Union, GDPR | India, 2023 act | China, PIPL |
|---|---|---|---|---|
| Purpose | Legitimate, specific, explicit, stated (art. 6, I) | Specified, explicit and legitimate (art. 5(1)(b)) | Lawful purpose, with notice of it (sections 4 and 5) | Explicit, reasonable and directly related (art. 6) |
| Minimum | Relevant, proportionate, non-excessive minimum (art. 6, III) | Adequate, relevant and limited (art. 5(1)(c)) | Consent limited to what is necessary (section 6) | Smallest scope the purpose requires (art. 6) |
| Time limit | End of processing and erasure (arts. 15 and 16) | Storage limitation (art. 5(1)(e)) | Erase when the purpose ends (section 8) | Shortest time necessary (art. 19) |
| Design | Systems structured for the principles; security from design (arts. 49 and 46, para. 2) | By design **and by default** (art. 25) | No article of its own in the passages I read | No article of its own in the passages I read |

Sources for the table: [@lgpd; @gdpr; @dpdp; @pipl]. The Indian act gives an example that fits this lesson: a telemedicine app asks for access to the phone's contact list, and the person agrees. Since the list is not needed for the consultation, the consent holds only for what is necessary [@dpdp, section 6]. A signature does not stretch necessity.

The European Union has examined the Brazilian law closely. In the 2026 decision recognising Brazil as a country with adequate protection, the European Commission states that the purpose principle is worded almost identically to the European one, and that necessity and quality are similar to those in the GDPR [@adequacao2026, recitals 59 and 62].

The difference that most affects a project is in the last row. Article 25 of the GDPR requires that, **by default**, only the data necessary for each purpose be processed, and it says where that applies: to the amount collected, the extent of the processing, the period of storage and accessibility [@gdpr, art. 25(2)]. The LGPD does not have that expression. The general duty of "by default" entered Brazil by another door and for a defined audience: Lei 15.211/2025, the ECA Digital, asks that digital products aimed at children and adolescents, or likely to be accessed by them, ship with the most protective setting (art. 7) [@ecadigital]. The law came into force on 17 March 2026 [@ecadigital, art. 41-A].
# imagine
## The library gets the cost of keeping right and misleads about who is looking
The library analogy shows one thing well: each extra field creates work in keeping, explaining and throwing away. That cost appears even when nothing goes wrong.

It misleads in three ways. The first is reach. The library's notebook has one place, and whoever wants to read it has to go there. A digital field copies itself to the screen, to the error log, to the report, to the backup and to the partner, and nobody feels the weight of the paper.

The second is combination. In the notebook, your name and the title of the book sit on one line and say little. In a system, the same pair joins other sources. The book about an illness, the chemist on the corner and the time of the bus, read together, tell a story that none of them told alone.

The third is where each side stands. The person who lends the book and the person who takes it see each other across the counter, and a strange question prompts another. In front of a screen, people fill it in or give up. That is why the law does not leave the defence to those who fill in the form: it puts the duty on whoever asks.

The analogy also hides a real case. The list of borrowed books is itself delicate, because it reveals interests, beliefs and fears. A careful library thinks about the time limit of that list too. The book came back, so the reason has ended.

# preveja
## Intuition presumes the field innocent and asks for evidence against it
Anyone who predicted that "no fields go" followed a common line of thought: if it is already on the form, it must be good for something. The law reverses the burden. Processing needs a justification, and it is the organisation that demonstrates the measures it has taken (art. 6, X) [@lgpd]. The ANPD applies that reversal to a very familiar situation: it recommends that public bodies check whether copies of documents and the data on standard forms are really necessary, and it does not accept indiscriminate collection [@anpdpp, p. 25].

The guide gives a small and telling example. A town council signs a school meals contract, and the form asks whoever signs for name, occupation, CPF, identity card, marital status and home address. The contract then goes on the internet. Marital status and address probably identify nobody any better, and ideally they would not be collected [@anpdpp, pp. 25-26]. Almost every inherited form has a "marital status" of that kind.

## Five predictions that fail, and the evidence against each
| Common prediction | What the evidence or the law shows |
|---|---|
| "They agreed, so I may" | A generic authorisation is void, and agreement depends heavily on the design of the screen |
| "I already have the data, so I may use it" | Incompatible later use is forbidden, even for data obtained correctly |
| "It is not sensitive, so there is no risk" | Harm depends on use; Brazilian courts still differ on how to prove it |
| "I removed the name, so it is anonymous" | A few ordinary attributes already single out almost everyone |
| "More data always improves the result" | The gain shrinks, and sometimes vanishes, much earlier than people imagine |

The first prediction has been measured in the field. Utz and colleagues tested cookie notices with more than 80,000 visitors to a German site. Small design decisions changed the answers a great deal. When the screen required an action to allow tracking, fewer than 0.1% of visitors accepted all purposes [@utz2019]. Nouwens and colleagues found a result in the same direction by another method: removing the refusal button from the first screen raised consent by 22 to 23 percentage points [@nouwens2020]. If the colour and position of a button change the "will", the click proves little about the will.

Mind the size of each piece of evidence. The first study used a single German-language shopping site, and the authors themselves warn that its visitors may not represent the public at large [@utz2019, p. 13]. The experiment in the second had 40 participants [@nouwens2020]. The two agree on direction; the exact numbers should not be carried over to another screen.

The last prediction has been measured too. In film recommendation systems, Biega and colleagues managed to withhold up to 90% of users' data with a small loss in average error [@biega2020]. The important detail comes next: the average hid people whose recommendations got much worse. Keep that caveat in mind, because it returns in the part where the design breaks.

## Those who write the system have different doubts from those who write the law
There are few studies of the people who write code, and they tell similar stories. Canedo and colleagues reviewed the literature and surveyed technology professionals in Brasília, noting that the sample is local and small [@canedo2020]. Franke and colleagues surveyed 56 open-source developers and measured change requests in public repositories; 73% said that the European law affects the development process, and the challenges they named include vague requirements and the handling of users' data [@franke2024]. Sukhi Gulati-Gilbert, in a 2023 master's thesis at MIT, interviewed ten privacy experts and found two main obstacles: misaligned incentives inside the company and difficulty in interpreting the rule [@gulati2023].

None of these three works allows anyone to say "most programmers think this". They are samples of volunteers, small or local. What recurs among them is useful as a hypothesis: the difficulty lies less in deleting a column and more in deciding, with someone who will answer for it, that it may be deleted.
# rodar
## Compasso's map, line by line
Before measuring, look at the whole object. The school's team ended the conversation with a table. The bases are the **team's hypotheses**, which the data protection officer and legal need to confirm, and the periods are invented.

| Purpose | Fields | Basis under review | Who sees it | When it goes |
|---|---|---|---|---|
| Enrol and form classes | name, date of birth | Performance of a contract (art. 7, V), with art. 14 for children | Office and class teacher | End of enrolment |
| Announce a timetable change | name, phone of the responsible adult | Performance of a contract (art. 7, V) | Office | 90 days after leaving |
| Issue a receipt | name and CPF of whoever pays | Legal obligation (art. 7, II) | Finance | The period legal indicates |
| Invite to the recital | name, phone | Legitimate interest (art. 7, IX), after the test | Office | End of enrolment, or sooner if refused |

Three things show up once the table is done. The phone number is on two lines, with different bases and different ends. If the family says it wants no invitations, the number leaves the fourth line and stays on the second. A system that stores "accepts contact: yes or no" cannot represent that.

The CPF belongs to **whoever pays**, not to Iara. The old form asked for "CPF" without saying whose, and many families wrote the child's. One word in a field's label changes how many children have their document in circulation.

And "enrolling" split into two purposes. On the first pass, name, date of birth and phone served a single use. When the team wrote down the time limit, it noticed that the phone number had to last a little longer than the date of birth. A different time limit is a reliable sign that two purposes are hiding inside one.

The LGPD requires controllers and processors to keep a record of processing operations, especially when the basis is legitimate interest (art. 37) [@lgpd]. A small school may be entitled to a simplified version: the ANPD regulation for small-scale organisations allows it, with exceptions for high-risk processing, in which the use of children's data is one of the criteria considered [@anpdres2, arts. 4 and 9]. The field map gives a good part of that record a head start.

## The field map is a relation, and what is left over can be counted
Compasso's team settled the case by talking. With six fields, that works. With six hundred, across forty screens, the conversation needs a support that does not forget. The field map provides it, because it has a precise structure: it is a set of *purpose and field* pairs.

Call $N(p)$ the set of fields necessary for purpose $p$. In the short version of the map, with the two uses of the first pass, $N(\text{enrol})$ has name, date of birth and phone, and $N(\text{receipt})$ has name and CPF. The lean form is the union of them all:

$$ U = \bigcup_{p \in P} N(p) $$

Now look at a read, that is, some person or program fetching a set $D$ of fields on behalf of $p$. The **excess** of that read is what came and was not needed: $E = D \setminus N(p)$. The backslash means "taking away". On the receipts screen of the first pass, $D$ had four fields and the excess was two.

The sum fits on a sheet of paper. On one side, write the fields the purpose needs. On the other, the fields the screen read. Cross out those that appear on both sides. What is left on the screen side is the excess. At the school, both screens read the same four fields: name, date of birth, phone and CPF.

| Screen | Purpose | Fields read | Fields used | Excess | What is left over |
|---|---|---|---|---|---|
| enrolment | enrol | 4 | 3 (name, date of birth, phone) | $4-3=1$ | CPF |
| receipt | issue receipt | 4 | 2 (name, CPF) | $4-2=2$ | date of birth, phone |

Notice that the enrolment screen has something left over as well: it reads the CPF, which only serves the receipt. Nobody had noticed, because the CPF is legitimately on the form. That is the point of the next result.

## Cutting the form does not settle access, and this can be proved
The team that removed religion and income did the right thing and relaxed too early. The argument below shows that relaxing is justified only in one rare case.

::: teorema A minimal form with full access
Suppose the system keeps exactly the lean form $U$ and every read returns the whole of $U$, whatever the purpose. Then no read has any excess if, and only if, all the purposes need the same fields.
:::

::: demonstracao
A read on behalf of $p$ returns $U$, and its excess is $U \setminus N(p)$.

*If all of them need the same fields*, then $N(p) = N$ for every $p$. The union of equal sets is the set itself, so $U = N$ and the excess $N \setminus N$ is empty.

*If no read has any excess*, then $U \setminus N(p)$ is empty for every $p$, that is, $U$ is contained in $N(p)$. Since $U$ is the union, $N(p)$ is also contained in $U$. Therefore $N(p) = U$ for every $p$, and all the purposes need the same fields.
:::

The proof is elementary and the consequence is practical. The moment the school has two different purposes, a function that returns "the record" always hands something extra to at least one of them. Minimising on entry and minimising on access are two jobs. The second does not come free with the first.

The model assumes two things that real life contradicts: that the list $N(p)$ is right and that there is only one such list. The first depends on human judgement. The second is the subject of the next section.

## The "minimum" may not be unique, and choosing between minima is a design decision
Many purposes accept more than one field. To announce a timetable change, a phone number **or** an email will do. To confirm who is collecting the child, a photo **or** a phone number to ring. To send the receipt, an email **or** an address. What is the smallest form that serves them all?

Start with a single field and see what it serves. The purpose left unserved decides whether another is needed.

| Field | Announce the timetable | Confirm who collects | Send the receipt |
|---|---|---|---|
| phone | serves | serves | missing |
| email | serves | missing | serves |
| photo | missing | serves | missing |
| address | missing | missing | serves |

No row has three "serves". Now form the six possible pairs from the four fields.

| Pair | What is missing | Does it serve them all? |
|---|---|---|
| phone and email | nothing | yes |
| phone and address | nothing | yes |
| email and photo | nothing | yes |
| phone and photo | sending the receipt | no |
| email and address | confirming who collects | no |
| photo and address | announcing the timetable | no |

The two tables go through every combination, from the smallest to the largest, and stop when one serves. One field alone does not serve. With two, three different forms appear, all the same size. They do not weigh the same: one asks for a photo of whoever collects the child, another asks for the home address, and the third asks only for phone and email. The law speaks of the minimum, and here there are three minima. The tie-break comes from *relevant* and *proportionate*: keep the form that exposes least.

There is a second lesson. If each department chose alone, one would ask for the phone, another for the photo, another for the address, and the form would have three fields. Each separate choice would be minimal, and the whole would not. Someone has to look at everything together.

With three purposes the sum fits on a sheet of paper. It grows quickly.

::: teorema Finding the smallest form is a hard problem
Given a list of purposes, each satisfied by any field from a set of alternatives, deciding whether there is a form with at most $k$ fields that serves them all is an NP-complete problem.
:::

::: demonstracao
A problem is in NP when a proposed answer can be checked quickly. Here it can: given a form with at most $k$ fields, you check each purpose in one pass.

It remains to show that it is as hard as a problem already known to be complete. Karp proved in 1972 that **vertex cover** is complete: given a graph, is there a set of at most $\ell$ vertices that touches every edge? [@karp1972, p. 94].

Take any graph. Create one field for each vertex. For each edge between vertices $u$ and $v$, create a purpose satisfied by field $u$ or by field $v$. The transformation is immediate. A form with at most $k$ fields serves all the purposes exactly when the corresponding vertices touch every edge. So anyone who solved the form problem quickly would solve vertex cover quickly. The form problem is therefore NP-complete.
:::

The reduction belongs to this lesson; the result on vertex cover is Karp's. Do not read the theorem as an excuse. Real forms have a few dozen fields with alternatives, and a computer goes through them without strain. The theorem warns of something else: there is no known cheap automatic procedure that guarantees the minimum in every case, and a tool that promises a "guaranteed minimal form" for a whole corporate register deserves a question about what it assumed.

It also ignores the main point. Counting fields treats a photo and an email as equals. Giving each field a weight improves the model, and the weight is a judgement no proof can supply.

## The time limit can be worked out too: the stock is the inflow times the stay
Necessity has a time dimension. Imagine that, on average, $\lambda$ people leave the school each year, and that each person's phone number is kept for $W$ years after they leave. Once things settle, $\lambda$ a year join the list of "phone numbers of people who have left", and $\lambda$ a year drop off it. On any given day it holds everyone who left in the last $W$ years, and nobody else. The stock is:

$$ L = \lambda W $$

With 120 leavers a year, an invented number, and a limit of 90 days, that is $120 \times 90/365 \approx 30$ phone numbers kept with no current use. With no limit, after ten years there are 1,200, and the list only grows. A leak in the tenth year reaches forty times more people, and none of them has anything to do with the school any more.

The sum is the same as for the queues in a supermarket, and it explains why the time limit is an architectural decision. You can spend a great deal protecting 1,200 records, or you can decide to have 30. The Court of Justice of the European Union said something similar in legal language: the longer the period, the greater the impact on the person and the stricter the justification [@schrems2024, para. 53].

## Breadth and depth: when to stop collecting can be worked out as well
So far, minimising has meant cutting **fields**, the breadth of the register. There is another direction: **depth**, how many people or how many records are kept. It matters when the purpose is statistical, such as estimating how many pupils miss Mondays or training a forecast. Shanmugam and colleagues work with that distinction and propose to stop collecting when the gain from more data becomes small [@shanmugam2022, p. 3].

A simplified model shows the idea. In many problems the error falls with the number of records $n$ in a way that resembles a power, until it meets a floor $c$:

$$ e(n) = a\,n^{-b} + c $$

The gain brought by one more record is, approximately, the slope of the curve with its sign reversed: $a\,b\,n^{-(b+1)}$. If the team decides that a gain smaller than $\tau$ does not justify one more person in the database, the stopping point comes from setting the two equal:

$$ n^{*} = \left(\frac{a\,b}{\tau}\right)^{\frac{1}{b+1}} $$

With $a=1$, $b=0.5$ and $\tau=0.00001$, invented values, $n^{*}$ is close to 1,357 records. Multiplying the database by ten after that would bring the part of the error that depends on data down from 0.027 to 0.009. That is a real gain. The question of necessity is whether it justifies another 12,000 people in the database for that purpose.

The model helps the conversation and decides nothing on its own. Whoever chooses $\tau$ is making the judgement of proportionality under another name. And the curve can be wrong: the same authors show that a fit with a single power, or with other usual families, fails to predict the gain in the final stages, and that many alternatives overestimate the return on more data [@shanmugam2022]. A team that is optimistic about the curve collects too much in good faith.

## Counting fields measures risk badly
Until now the number of fields has served as a ruler. It is handy and misleading. For this lesson, a random draw made on a computer, once only, created 600 fictional people with six attributes. It measured how many are **unique**, with nobody like them, for each combination of fields. Anyone who is unique can be found again by someone who knows those attributes.

Each attribute has a number of possible answers: instrument, 12; district, 40; birth month, 12; birth year, 60; time slot, 3; likes jazz, 2. The table shows, for each number of fields, the choice that exposes least and the one that exposes most. Where there is a tie, one of them is shown.

| Fields | Choice that exposes least | Unique people | Choice that exposes most | Unique people |
|---|---|---|---|---|
| 1 | any one | 0.0% | any one | 0.0% |
| 2 | district, likes jazz | 0.0% | district, year | 81.0% |
| 3 | instrument, time slot, likes jazz | 0.0% | district, month, year | 98.3% |
| 4 | instrument, month, time slot, likes jazz | 48.8% | instrument, district, month, year | 99.7% |
| 5 | all but district | 98.0% | all but likes jazz | 100.0% |
| 6 | all | 100.0% | all | 100.0% |

Read the line for 2 fields and then the one for 4. The worst pair singles out 81% of people. The best set of four singles out 48.8%. A form with four well-chosen fields exposes less than one with two badly chosen fields. Anyone who uses the count as a target can cut "time slot" and "likes jazz", celebrate the reduction and leave district and year of birth untouched, when those two do almost all the identifying.

You can check the order of magnitude on paper or in a spreadsheet. Multiply the possible answers: district and year form $40\times60=2400$ combinations, and the best set of four forms $12\times12\times3\times2=864$. A person is unique when none of the other 599 falls into the same combination. With a uniform draw, the chance is $(1-1/2400)^{599}\approx78\%$ in the first case and $(1-1/864)^{599}\approx50\%$ in the second. The draw gave 81.0% and 48.8%, close to what was expected. In this draw, what matters is the number of combinations, not the number of fields.

```svg alt="Six vertical bars, one for each number of fields from 1 to 6. Each bar runs from the lowest to the highest percentage of unique people: with 1 field, zero; with 2, from 0 to 81; with 3, from 0 to 98; with 4, from 49 to 99.7; with 5, from 98 to 100; with 6, 100" legenda="Each bar shows the distance between the best and the worst choice with the same number of fields. The tall bars at 2 and 3 carry the message: there, which field matters more than how many."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M56 40H388M56 130H388M56 220H388"/></g><g fill="#a9b7c6" font-size="15" text-anchor="end"><text x="48" y="45">100%</text><text x="48" y="135">50%</text><text x="48" y="225">0%</text></g><g fill="#6aaeff"><rect x="70" y="217" width="34" height="4"/><rect x="124" y="74" width="34" height="146" rx="4"/><rect x="178" y="43" width="34" height="177" rx="4"/><rect x="232" y="41" width="34" height="91" rx="4"/><rect x="286" y="40" width="34" height="5"/><rect x="340" y="38" width="34" height="4"/></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="87" y="244">1</text><text x="141" y="244">2</text><text x="195" y="244">3</text><text x="249" y="244">4</text><text x="303" y="244">5</text><text x="357" y="244">6</text></g><text x="222" y="268" fill="#a9b7c6" font-size="15" text-anchor="middle">number of fields on the form</text><text x="56" y="22" fill="#a9b7c6" font-size="15">unique people, best to worst choice</text><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M118 74H164M226 132H272"/></g><g fill="#facc15" font-size="15" font-weight="700"><text x="141" y="66" text-anchor="middle">81</text><text x="249" y="152" text-anchor="middle">49</text></g></svg>
```

The experiment has clear limits. The attributes were drawn uniformly and independently, whereas real populations cluster and correlate. So the numbers hold for no actual school. The qualitative pattern does appear in studies with real data. Rocher and colleagues estimated that 15 demographic attributes would be enough to re-identify correctly 99.98% of the population of the United States in any dataset [@rocher2019]. The lesson "Anonymising is not changing the name", three further on in the map, treats that attack with care.

Ganesh and colleagues went straight to the point that matters for minimisation. They shrank datasets to the smallest size that still supported a model and then tried to re-identify people. In one of the sets, the risk stayed close to the maximum even at about 20% of the original size [@ganesh2025, p. 7]. The authors conclude that minimising without measuring privacy does not guarantee the gain in privacy that regulations expect.
# linhas
## Each word of art. 6 becomes a design decision
Reading a rule well means asking, at every word, what would change in the system if it were not there. The lesson "Reading a rule as an architect" introduced the method. Here it is applied to the first three items of art. 6 [@lgpd].

| Word in the text | What it adds | Decision it asks for |
|---|---|---|
| "purposes" (plural) | There may be more than one, each with its own account | One line in the map per purpose, with no mixing |
| "stated to the data subject" | The purpose has to exist before collection | The text on the screen and the map come from the same source |
| "later processing" | The rule follows the data after collection | Every reuse goes through the same door as creation |
| "according to the context" | The same data changes meaning with the situation | Record where the data came from, as well as what it is |
| "limitation of processing" | The limit is on processing, and not on collection alone | Limit reading, copying, retention and sending too |
| "of its purposes" | The minimum is relative to a purpose | There is no "necessary field" in the abstract |

The last but one deserves a second look. The law says *limitation of processing to the minimum*. Since processing includes access, transmission and storage, necessity bites in at least four places: how much is collected, how far it is processed, how long it is kept and who can reach it. The GDPR spells that list out in art. 25(2) [@gdpr]. In the LGPD you infer it from the definition of processing. The practical result is the same.

```svg alt="A timeline of the data with four pairs of scissors. The first cuts the amount at collection, the second cuts the extent of use, the third cuts accessibility when sharing and the fourth cuts the time limit in storage" legenda="The same principle cuts at four moments. A team that only cuts at collection has used one pair of scissors and left three in the drawer."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M20 132H372" stroke="#a9b7c6" stroke-width="3"/><path d="M370 125l14 7-14 7z" fill="#a9b7c6"/><g fill="#0f1419" stroke-width="3"><circle cx="62" cy="132" r="17" stroke="#6aaeff"/><circle cx="154" cy="132" r="17" stroke="#facc15"/><circle cx="246" cy="132" r="17" stroke="#34d399"/><circle cx="338" cy="132" r="17" stroke="#f472b6"/></g><g fill="#e6edf3" font-size="17" font-weight="700" text-anchor="middle"><text x="62" y="138">1</text><text x="154" y="138">2</text><text x="246" y="138">3</text><text x="338" y="138">4</text></g><g fill="#e6edf3" font-size="16" font-weight="700" text-anchor="middle"><text x="62" y="98">collect</text><text x="154" y="98">use</text><text x="246" y="98">show</text><text x="338" y="98">keep</text></g><g font-size="15" text-anchor="middle"><text x="62" y="180" fill="#6aaeff">how much</text><text x="62" y="199" fill="#6aaeff">is asked</text><text x="154" y="180" fill="#facc15">how far it</text><text x="154" y="199" fill="#facc15">is processed</text><text x="246" y="180" fill="#34d399">who can</text><text x="246" y="199" fill="#34d399">reach it</text><text x="338" y="180" fill="#f472b6">for how</text><text x="338" y="199" fill="#f472b6">long</text></g><g stroke="#e6edf3" stroke-width="2.5" fill="none" stroke-linecap="round"><path d="M52 44l20 22M72 44l-20 22M144 44l20 22M164 44l-20 22M236 44l20 22M256 44l-20 22M328 44l20 22M348 44l-20 22"/><circle cx="50" cy="70" r="5"/><circle cx="74" cy="70" r="5"/><circle cx="142" cy="70" r="5"/><circle cx="166" cy="70" r="5"/><circle cx="234" cy="70" r="5"/><circle cx="258" cy="70" r="5"/><circle cx="326" cy="70" r="5"/><circle cx="350" cy="70" r="5"/></g><text x="200" y="240" fill="#a9b7c6" font-size="15" text-anchor="middle">one principle, four cuts</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 132H372"/></circle></svg>
```

## The duty to design well is spread over three articles
Article 46, para. 2, is often quoted as "the privacy by design article". Read it again: it requires that, from conception to operation of the product, *the measures in the opening paragraph* be observed. And the opening paragraph speaks of security measures, against unauthorised access, loss and improper or unlawful processing [@lgpd]. Taken alone, it covers the lock better than it covers the decision to have a door at all.

The text that reaches purpose and necessity is art. 49. Systems used to process personal data *must be structured so as to meet* security requirements, good practice and **the general principles** of the law. The general principles include items I to III of art. 6. Article 50 rounds this off with the governance programme, described as something the controller may put in place [@lgpd].

Read together, the articles support a duty of design that goes beyond security. That is this lesson's reading. It agrees with the direction of Brazilian scholarship: Diego Machado, in a 2022 doctoral thesis at UERJ, defends legal protection by design for profiling technologies, based on the legal system as a whole and on the collective dimension of data protection [@machado2022].

Europe wrote an article for this alone, and even so the doubt remains. Lee Bygrave examined art. 25 and pointed to a lack of clarity about parameters and methods, poor communication with those who do the engineering, and insufficient incentives to build protection in [@bygrave2017]. The European committee of authorities tried to answer with guidelines. Two of them help in a budget discussion: the cost of implementation is a factor in choosing **how** to protect, and not a reason to stop protecting; and a measure counts only if it produces the intended effect in that processing [@edpb2020, pp. 7 and 9].

Think of what that does to an ordinary meeting. "Filtering fields by use is too expensive" is a reason to look for a cheaper way of filtering. It does not close the matter. The LGPD has a neighbouring idea in art. 44, III: to tell whether processing was irregular, one looks at the techniques available when it was done [@lgpd]. What was acceptable for lack of means ceases to be so once the means become common.

## The law demands the demonstration, and the fine is one part of the bill
The last principle in art. 6 is the one that gives the others their force: the organisation has to demonstrate that it has adopted effective measures capable of proving compliance (item X) [@lgpd]. Complying in silence is not enough.

ANPD sanctions range from a warning to a fine of up to 2% of turnover in Brazil, capped at 50 million reais per infringement. They pass through measures that, for a system, weigh more than money: blocking and **erasure** of the data linked to the infringement, suspension of the database for up to six months, and a ban on the processing activity (art. 52) [@lgpd]. Outside the administrative sphere, whoever causes harm answers for it, and the judge may reverse the burden of proof in the person's favour (art. 42, para. 2) [@lgpd].

Bring that into the design. Imagine the authority orders the erasure of data collected without a purpose. A school that mixed everything in one wide table, with no record of the purpose of each field, cannot separate what goes from what stays. Whoever has the map carries out the order in an afternoon. The ability to obey a partial order is a property of the architecture, and it hardly ever appears in the list of requirements.

## Using data again means proving that the purposes are related
Sooner or later somebody asks: now that we have this data, may we use it for something else? The law does not forbid all reuse. It forbids the *incompatible* kind (art. 6, I). For publicly accessible data and data the person has manifestly made public, art. 7, para. 7, allows new purposes, as long as they are legitimate and specific and rights are preserved. And, when the basis is consent, changing the purpose to something not compatible obliges the controller to give notice beforehand, and the person may withdraw (art. 9, para. 2) [@lgpd].

Who decides what is compatible? Article 6(4) of the GDPR offers a list: the link between the purposes, the context of collection, the nature of the data, the consequences for the person and the safeguards [@gdpr]. The LGPD has no equivalent list. The ANPD, in the guide for public bodies, recommends very similar factors: context, a factual or legal connection between the purposes, the nature of the data, legitimate expectations and impacts, and the public interest involved [@anpdpp, pp. 23-24].

A 2022 European judgment shows the method at work, on a problem every technology team knows. A Hungarian internet provider, Digi, had a server failure. To run tests and correct errors, it copied the data of around a third of its private customers into a test database. The database stayed there for more than a year. In September 2019, an ethical hacker gave notice that he had reached the data of around 322,000 people, and the evidence he sent was a line from that very database [@digi2022, paras. 8 and 9]. The court separated two questions. Copying in order to test and correct **could** be compatible with the contract, because there was a concrete link between repairing the register and providing the service, and it did not stray from what customers would expect. Keeping the copy for longer than the tests required **breached** the storage limit [@digi2022, paras. 44 and 62].

The lesson for design: compatibility and time limit are assessed separately. A "may copy" does not bring a "may stay" along with it. Synthetic data, taught at level 8, avoids the whole question when the test does not need real people.

Eleonora Dozza studied reuse in Brazil in a 2023 master's dissertation at UFRGS. She ties secondary use directly to the purpose principle and, because of the risks of reuse based on legitimate interest, proposes changing art. 38 of the LGPD, which today leaves the impact assessment to be requested by the authority [@dozza2023].

## Research and statistics have a door of their own, with a lock
Compasso receives a request from a university: to use its records to study why teenagers give up music. The purpose is new, and the families were not told. Is reuse possible?

The law treats research with special care. Article 7, IV, allows processing for studies by a **research body**, with anonymisation whenever possible, and art. 16, II, allows data to be kept for that end [@lgpd]. A research body is defined in the law itself: a public entity, or a private non-profit one, based in the country and with research in its mission (art. 5, XVIII) [@lgpd]. A market analysis firm hired by the school does not become a research body by carrying out a study.

The ANPD guide on academic purposes reads those articles as a balance between freedom of research and protection, in which the law steps aside only in part. And it recalls that, whenever data has to be kept for the study, keeping it is legitimate [@anpdacad, pp. 9-13].

"Whenever possible" is the part that turns into design. Does the university need the names? To study dropping out, probably not. Does it need the date of birth? Age in years should do. Does it need the district? Only if distance is one of the study's hypotheses. The school can hand over a table with age, instrument, months of attendance and the reason for leaving, and refuse the rest with the same question it used on the form. Necessity goes on applying inside the research door.

The GDPR goes a step further and states that later processing for scientific research or statistics is not considered incompatible with the initial purpose, given the proper safeguards [@gdpr, art. 5(1)(b)]. The LGPD has no such presumption in writing. Finck and Biega point out that, even in Europe, the reach of that exception in data-driven systems is uncertain [@finck2021]. Calling a marketing dashboard "statistics" does not open the door.

## Legitimate interest is a sum with three terms, and the middle one is necessity
When the school wants to send families an invitation to the end-of-year recital, the contract does not provide for it, and asking for consent for each invitation tires everybody. Legitimate interest (art. 7, IX) is the basis usually examined in such cases. It has a built-in limit: only strictly necessary data may be processed (art. 10, para. 1) [@lgpd].

The ANPD proposes a three-stage test, with a template that it describes as not binding [@anpdli, pp. 32-33 and 45]:

1. **Purpose.** What concrete benefit is there, for whom, and in what real situation? A vague or speculative interest will not do. If sensitive data is involved the test stops here, because this basis does not apply to it.
2. **Necessity.** Can you get there with less data or in a less intrusive way?
3. **Balancing and safeguards.** Does the person expect this, given the context? Do their rights prevail? What protection reduces the impact?

Notice where the second stage sits. A team may find the interest excellent and the balance favourable and still fail in the middle, for asking more than the invitation requires. The guide also recalls that the law does not ask for zero impact; it asks that the impact be reduced and weighed [@anpdli, p. 33].

## With children, best interests come before convenience
Iara is eleven. Article 14 requires that the data of children and adolescents be processed in their best interests and, in para. 1, speaks of specific and highlighted consent from a parent or guardian for processing children's data [@lgpd]. For some time people argued over whether that was the only door. In 2023 the ANPD published a statement: processing may rest on the conditions in arts. 7 and 11, provided the best interests are observed and prevail, assessed case by case [@enunciado2023].

Paragraph 4 of the same article is a necessity rule made for products: a child's participation in games, apps or other activities may not be made conditional on providing information beyond what is strictly necessary [@lgpd]. If Compasso launches a music practice app, "tell us which school you go to in order to unlock the next piece" runs straight into it.

The ECA Digital raises the demand for products children are likely to use. Besides the protective factory setting, it bans the use of profiling to target advertising at them (arts. 7 and 22) [@ecadigital]. The ANPD guide of October 2026 explains when a product falls within the scope, and the location of the company does not matter [@anpdforn, pp. 7-8].

## From principle to mechanism there is a translation in four columns
A principle runs on no server. To become a system, it goes through a design strategy, then a mechanism, and ends in evidence that someone outside can examine.

Jaap-Henk Hoepman organised the middle column into eight strategies drawn from legislation: minimise, hide, separate, aggregate, inform, control, enforce and demonstrate [@hoepman2013]. NIST, the standards institute of the United States, preferred three engineering objectives: **predictability**, so that nobody is surprised by what is done with the data; **manageability**, to alter, delete and disclose selectively; and **disassociability**, to process without linking the information to the person beyond what the operation requires [@nist8062, p. 28]. The first objective is almost an operational definition of a stated purpose.

| Principle | Strategy | Mechanism at Compasso | Evidence |
|---|---|---|---|
| Purpose | Inform, demonstrate | A field map that also generates the text of the form | A dated map, with who approved it |
| Necessity at collection | Minimise | A field with no use stays out | List of refused fields and the reason |
| Necessity of access | Hide, separate | A view per purpose | Log of reads with the declared purpose |
| Necessity over time | Minimise | Scheduled erasure per field | Report of what was erased and what failed |
| Adequacy | Enforce | Reuse goes through the same approval | Reuse requests, accepted and refused |

The last column is usually missing. Pedro Barbosa built his 2018 doctoral thesis at UFCG around it. He argues that the principles of privacy by design are too vague to guide a project and proposes **privacy by evidence**: since total privacy is hard to provide, mitigations are documented as evidence that increases confidence. The method was used in four applications, with seven, five, five and four pieces of evidence [@barbosa2018]. Four cases run with the author himself show that the method is workable. They do not show that it beats another one. The lesson "Record, report and incident" puts together the evidence the law asks for.

## There are four places to enforce purpose, and each has its price
The map says what each use may see. Some part of the system has to make it hold. The architectural decision is **where**.

| Where | How it works | What it gains | What it costs |
|---|---|---|---|
| On the screen | The screen hides what does not belong to the use | Ready in a day | The data has already travelled. It protects nothing |
| In the service | Whoever asks declares the use; the service filters | One rule in one place, close to the business | Anyone reading the database directly goes around it |
| In the database | Views or rules per purpose | Holds for every program | The purpose has to reach the database |
| In the message | The broker delivers only to those with that use | Reaches integrations and events | Processing on every message |

The first row is the mistake in this lesson. The other three are legitimate choices, and real systems often combine two. The design of Hippocratic databases, in 2002, already sat in the third: metadata tables link purpose, attribute, recipients, retention and authorised users, and queries are checked against them [@agrawal2002, pp. 4-5].

The price has been measured in prototypes. Shastri and colleagues adapted three well-known databases to the demands of the GDPR, with access logs, encryption and expiry. On ordinary workloads the slowdown was between 2 and 5 times, driven above all by monitoring and logging. Each personal item came to carry up to seven pieces of metadata, among them purpose and time limit [@shastri2020, p. 1065]. Wolf, Pallas and Tai put purpose into the message broker. Throughput fell by 13% to 44%, depending on where the filter sat and on the structure used to store the rules [@wolf2021, p. 9].

Read the numbers with three precautions. The first authors warn that they did not try to tune the systems. The second call their test preliminary, with up to 250 clients. And neither measures the gain: what did not leak does not show up on a performance chart.

```svg alt="Four stacked layers: screen, service, database and message. The request comes down from the screen labelled issue receipt. On the screen, all four fields have already arrived and two are only hidden. In the service, the database and the message, a filter lets two fields through" legenda="Count the dots on the right of each layer. Solid is a field that arrived; hollow is a field that was stopped. On the screen all four arrived, and two were merely covered."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="14" y="16" width="372" height="56" rx="9" stroke="#fb8b8b" stroke-dasharray="6 4"/><rect x="14" y="84" width="372" height="56" rx="9" stroke="#34d399"/><rect x="14" y="152" width="372" height="56" rx="9" stroke="#34d399"/><rect x="14" y="220" width="372" height="56" rx="9" stroke="#34d399"/></g><g fill="#e6edf3" font-size="17" font-weight="700"><text x="30" y="40">on the screen</text><text x="30" y="108">in the service</text><text x="30" y="176">in the database</text><text x="30" y="244">in the message</text></g><g fill="#a9b7c6" font-size="15"><text x="30" y="62">hides after it has arrived</text><text x="30" y="130">filters by the declared use</text><text x="30" y="198">one view per purpose</text><text x="30" y="266">delivers only where due</text></g><g fill="#facc15"><circle cx="262" cy="44" r="10"/><circle cx="292" cy="44" r="10"/><circle cx="262" cy="112" r="10"/><circle cx="292" cy="112" r="10"/><circle cx="262" cy="180" r="10"/><circle cx="292" cy="180" r="10"/><circle cx="262" cy="248" r="10"/><circle cx="292" cy="248" r="10"/></g><g fill="#fb8b8b"><circle cx="322" cy="44" r="10"/><circle cx="352" cy="44" r="10"/></g><g stroke="#0f1419" stroke-width="3"><path d="M314 36l16 16M344 36l16 16"/></g><g fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 3"><circle cx="322" cy="112" r="10"/><circle cx="352" cy="112" r="10"/><circle cx="322" cy="180" r="10"/><circle cx="352" cy="180" r="10"/><circle cx="322" cy="248" r="10"/><circle cx="352" cy="248" r="10"/></g></svg>
```

For Compasso, with one part-time developer, the service is the sensible choice: a function that receives the purpose and returns the fields in the map. The database comes in when a second program appears that reads the same data without going through it. That is the trigger to write into the decision record.

The weak link is common to all three: the purpose is **declared** by whoever asks. A program can say "issue receipt" and do something else. The declaration leaves a trail and assigns responsibility. Checking whether it was true is another task, the one in the next section.

## Purpose is an intention, and intention does not show in the log
Suppose the log of reads is perfect: who, when, which fields, with which declared purpose. Does it prove that the purpose was respected?

Tschantz, Datta and Wing tackled that question with mathematics. For them, an action is *for* a purpose when it is part of a plan that a rational person would follow to achieve it. The auditor models the environment, works out the optimal plans for that purpose and compares them with what was logged. If no optimal plan contains the action, the violation is demonstrated [@tschantz2011, p. 5].

The reverse path does not close. A sequence compatible with medical treatment may also be compatible with curiosity. The authors consider proof of compliance practically impossible in non-trivial situations, and add a consolation: at worst, the person did the right thing for the wrong reason [@tschantz2011, p. 12].

Translate that to the school. The log shows that someone in the office opened Iara's receipt with the purpose "issue receipt". If the receipt was issued, the action fits the purpose. If no receipt went out that week, there is something to ask. The log **refutes** better than it confirms. A dashboard announcing "100% of access in line with purpose" shows only that every access had a purpose written next to it.
# quebre
## The receipts screen has relatives in real proceedings
The mistake of the first pass, handing the whole record to someone who needed two fields, is small and silent. The cases in this part show the same defect on a larger scale, with what the authority or the court said. For each one, try to work out which of the four doors failed before you read the analysis.

## Case 1: the CPF at the chemist's counter and the purpose nobody read
In May 2023 the ANPD opened an inspection of pharmacy chains and loyalty programmes in Brazil. The technical note that concluded that stage dates from 2025 and examines the collection of CPF, purchase history and biometrics [@anpdfarmacia].

Three findings matter for design. First, **purpose**. The inspection team found signs that purchase history was used to build profiles and target advertising paid for by other companies, and did not find that purpose described unequivocally in the privacy policy [@anpdfarmacia, pp. 17-18]. Second, **necessity**. The chain used fingerprints to confirm identity in a benefits programme. The note recalls that card purchases are settled with a PIN and that there are less risky alternatives to collecting sensitive data [@anpdfarmacia, p. 13]. Third, the **time limit**. The policy promised to say how long data was kept and said only that it was for as long as necessary. The company claimed secrecy. The technical team answered that a retention period is not a trade secret [@anpdfarmacia, pp. 14-15].

The consequences, published in February 2025: a preventive measure to offer an alternative to biometrics and to make information on time limits easier to reach, and the opening of sanctioning proceedings over the profiles built with sensitive data. The authority itself explained that a preventive measure is not a sanction [@anpdnoticia2025]. Read the case with that caution. The note records signs and the inspectors' view; as of 26 December 2026 I found no final decision in the sanctioning proceedings, and this lesson does not claim that anyone was found liable.

There is a valuable technical detail. The group's advertising company said it processed no personal data, because it worked with an internal code and aggregate numbers. The note answers that, even if the result is anonymous, the whole chain before it has to be examined: the data came from whoever collected it, and that transfer needs a compatible purpose and a valid basis [@anpdfarmacia, p. 19]. Anonymising at the end does not repair a collection that had no purpose at the start.

## Case 2: "Mr" or "Ms" to buy a train ticket
This is the case closest to Compasso's form, because it concerns **one** field. The French company SNCF Connect required anyone buying a ticket online to choose "Monsieur" or "Madame". The association Mousse complained to the French authority, and the question reached the Court of Justice of the European Union, which ruled on 9 January 2025 [@mousse2025].

The company had a reasonable argument: a form of address personalises communication with the customer and respects a custom. The court took it apart in three steps.

1. **Useful is not indispensable.** To rest on the contract, the data has to be objectively indispensable to its main subject matter. Being mentioned in the contract, or being of help, does not suffice [@mousse2025, paras. 33 and 34].
2. **A less intrusive alternative exists.** The company could use generic, inclusive greetings. The court noted that a wrong title did not affect the journey, a sign that the data was not necessary [@mousse2025, para. 40].
3. **An exception does not authorise the rule.** The company also mentioned the carriages reserved on night trains and assistance for passengers with disabilities. The court answered that this would justify asking **those** who use such services, and not every customer [@mousse2025, para. 42].

The third step is the most useful in a meeting. When somebody says "but in one case we do need it", the design answer is to ask for the data in that case. At Compasso, a piece of health information may matter for a choir trip. You ask the families of those who will travel, at the time of the trip, with a short time limit. It does not go into everybody's enrolment.

On custom, the court was direct: the legitimate interest rule does not provide for common practices and social conventions to be taken into account when assessing what is necessary [@mousse2025, para. 56]. "Every form has it" is no argument. The case is European and binds neither the ANPD nor the Brazilian courts. The reasoning applies to a text very similar to the Brazilian one.

## Case 3: the social network that joined everything, for ever
In October 2024 the same court examined a social network's use of personal data for targeted advertising. The data came from inside and outside the platform. The answer: the minimisation principle precludes all the data obtained from being aggregated and analysed for advertising **without restriction as to time** and **without distinction as to type** [@schrems2024, para. 65].

The two highlighted expressions give a criterion for any analytical repository. A dataset that keeps everything since the beginning and mixes every type of data in one wide table has exactly those two features. That does not mean every such repository is unlawful. It means that "it is more practical not to separate" is a weak explanation, and that time limit and type have to exist as attributes of the data, and not as an intention of the team.

## Case 4: old posts used to train artificial intelligence
On 2 July 2024 the ANPD suspended, by preventive measure, a change in Meta's privacy policy in Brazil. The new policy allowed what people post on the company's networks to be used to train generative artificial intelligence systems. The authority set a daily fine of R\$ 50,000 for failure to comply [@anpdmeta1].

The reasoning goes through the doors of this lesson. The company relied on legitimate interest, which does not serve for sensitive data and requires a look at expectation, purpose and necessity. People post in order to talk to friends and community. On a preliminary analysis, they would not expect all of it, including what was written years before, to train systems that did not even exist. There were also excessive obstacles to objecting, and children's data without proper safeguards [@anpdmeta1].

The story did not end in a ban. On 30 August 2024 the authority lifted the measure and approved a compliance plan: notice by email and in the app, a wait of 30 days after the notices began, a simplified objection form, open even to people who do not use the networks, and a commitment not to use accounts of under-18s until the final decision [@anpdmeta2]. I have not confirmed the current state of the proceedings as of 26 December 2026.

Compare before and after. The purpose was the same at both moments. What changed was the information, the right to leave and the reach of the data. The case shows that the compatibility of a new use is built partly by design, and it also shows that it was built **after** the order, when it costs more. For your team, the useful question is which of the plan's four measures would already be in place if the project were presented today.

## In Brazil, courts agree on the principle and differ on the harm
What happens when the purpose is disregarded and the person goes to court? The Superior Court of Justice (STJ) gives different answers depending on the panel and the situation. The official news items allow three of them to be followed.

| Ruling | Situation | Is moral harm presumed? |
|---|---|---|
| Second Panel, AREsp 2.130.619, 2023 | Leak of an electricity customer's ordinary data | No. Harm has to be proved |
| Third Panel, REsp 2.201.694, 2025 | A credit bureau made registration data available to third parties | Yes, by majority |
| Fourth Panel, REsp 2.221.650, 2026 | Ordinary data in the positive credit register | No. Significant distress has to be proved |

Sources: [@stj2023; @stj2025; @stj2026]. The difference between the first and second rows can be explained by the facts: in one there was a leak, in the other the company itself made the data available, against the law on the positive credit register. The second and third are closer to each other and reach opposite answers. Panels of the same court may diverge until a broader judgment unifies the position. I did not find that unification on the official pages consulted on 26 December 2026.

For the designer, the message does not depend on who will prevail. In all three rulings, knowing **which** data went out, **to whom** and **with what authorisation** was at the heart of the discussion. A school that keeps no log of reads cannot answer any of the three questions, whether to defend itself or to admit the mistake.

## Consent fails in predictable ways, and in Brazil this has been measured
The European experiments in the "Predict" part have a Brazilian counterpart. Júlia Azevedo, in a 2026 master's dissertation at FGV, analysed the ANPD's rules and guidance and then classified the cookie notices of the 500 most visited sites in Brazil. She found a significant asymmetry between what regulation asks and what the market does [@azevedo2026].

Bruno Gonçalves arrived at something similar on other ground. In a 2021 master's dissertation at UniCEUB, he installed 157 apps, compared the permissions requested with each app's function and read the privacy policies. He concluded that, as a rule, apps ask for excessive permissions and say little about where the data goes [@goncalves2021, pp. 257-258]. The reading was done by a single researcher, soon after the law came into force, and the criterion of excess depended on his judgement. The picture may have changed.

One element of the study deserves to become a design rule: a permission is judged against the app's **function**. That is necessity again, under another name.

## Minimising can hurt another principle
It would be comfortable if less data were always better. The literature documents three conflicts.

**With equality.** Jennifer King and colleagues studied the United States government, which for almost fifty years has limited the collection and sharing of data between agencies. When agencies were required to assess whether public programmes treated some racial groups worse, the data was missing. Until 2022, they report, the department of agriculture went as far as recording race by visual observation when the information had not been collected [@king2023]. Without the data, discrimination exists and does not show. Finck and Biega point to the same tension between minimisation and fairness in European law [@finck2021]. The LGPD has both sides in its art. 6: necessity in item III and non-discrimination in item IX [@lgpd].

The way out is not to go back to collecting everything. It is to recognise that "checking whether we treat groups unequally" may be a purpose of its own, with a basis, restricted access, a time limit and, whenever possible, voluntary answers kept separately. It competes with the other purposes in the open, instead of slipping in as "it might be useful".

**With people outside the average.** In the film study, withholding most of the data hardly changed the average error, and made results much worse for some people. The authors could not explain that variation by the usual features of users [@biega2020]. A minimisation target defined by the average can shift the cost to those who are already a minority in the dataset.

**With the person's own rights.** Veale, Binns and Ausloos describe how removing identifiers may prevent a person from exercising access and erasure. In the example they analyse, recordings from Apple's voice assistant lost their identifier after six months and went on being stored. The result was data that a capable adversary could still link to someone, and that the company said it could not locate to serve the very person concerned [@veale2018, p. 8]. The authors write about what the company stated in 2017; the practice may have changed.

::: debate Is minimising the foundation or one among several?
Gürses, Troncoso and Diaz, in 2011, argue that minimisation is the necessary starting point of privacy by design. The argument is about security: digital information copies itself without effort, and no promise of good behaviour undoes that risk [@gurses2011, p. 6].

Veale, Binns and Ausloos answer, seven years later, that the emphasis on hiding and reducing may serve those who control the data and weaken those who ought to control it [@veale2018].

Both groups are right under different conditions. When the data may **not exist**, the 2011 position wins: nobody needs a right of access to something that was never collected. When the data **will exist** anyway, the 2018 one weighs more: removing the identifier without removing the data reduces the protection the person has and does little for the risk. That reconciliation is this lesson's.
:::

## A pseudonym is not a way out, and the concept is in dispute
Replacing the name with a code is a good security measure. The LGPD defines pseudonymisation in art. 13, para. 4, and the data stays under the law, because the additional information that leads back to the person exists and is kept by the controller. Data leaves the reach of the law only when it is anonymised, and comes back if the process can be reversed with reasonable efforts (art. 12) [@lgpd].

And for **another** company, which receives the codes without the table? In September 2025 the Court of Justice of the European Union answered that it depends. Pseudonymised data is not, in all cases and for every person, personal data: if the recipient has no reasonable means of identifying, the person may not be identifiable to them. If it has, for instance by cross-checking with other sources, it is personal data [@srb2025, paras. 82 to 86].

The European Commission proposed taking a version of that idea into the text of the GDPR. The European board and supervisor for data protection opposed it strongly, in an opinion of February 2026: the change would narrow the concept of personal data and go well beyond the court's ruling [@omnibus2026, p. 4]. I could not confirm from an official source, on 26 December 2026, what stage the proposal has reached. If you work with data about people in Europe, check.

For Compasso, the consequence is modest and clear. Sending a partner a spreadsheet with codes does not remove the need for a contract, a purpose or a basis. Article 12 looks at cost, time and available technology, and none of the three depends on the optimism of the sender.

## A trained model does not forget because someone deleted the row
Article 16 requires data to be erased when processing ends, *within the scope and technical limits of the activities* [@lgpd]. If the school used the forms to train a model that predicts dropping out, what does erasing mean?

Cooper and more than thirty co-authors answered in a 2025 paper. Deleting something from a model is not like deleting it from a database: there is no way to locate and remove one example precisely from the parameters. You can train again without it, which is expensive. Suppressing the unwanted answer is something else, and removes nothing [@cooper2025, pp. 2 and 5]. The text was written with generative models in mind; the general principle about parameters is broader, and how hard it is to retrain varies a great deal with the size of the model.

So the design decision comes earlier. Training with personal data creates a diffuse copy, with a time limit of its own. It deserves a line in the map before training, with the date on which the model will be discarded or rebuilt. The lesson on personal data in a vector database, at level 12, discusses a neighbouring case.

## Measuring compliance in Brazil: numbers that seem to say more than they do
The broadest official survey is run by Cetic.br. The 2025 edition, published in August 2026, heard 1,775 companies in its privacy module [@cetic2026].

```svg alt="Horizontal bar chart with percentages of Brazilian companies in 2025: keep customer data, 69; held meetings on the subject, 40; keep biometrics, 31; have a privacy policy, 28; appointed a data protection officer, 14" legenda="Compare the first bar with the others. The distance between keeping data and having a structure to look after it is the finding. The bars come from different questions, and one company may be in several."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="15" fill="#e6edf3"><text x="14" y="28">keep customer data</text><text x="14" y="78">held meetings on the subject</text><text x="14" y="128">keep biometrics</text><text x="14" y="178">created a privacy policy</text><text x="14" y="228">appointed a data protection officer</text></g><g><rect x="14" y="36" width="224" height="18" rx="4" fill="#6aaeff"/><rect x="14" y="86" width="130" height="18" rx="4" fill="#34d399"/><rect x="14" y="136" width="101" height="18" rx="4" fill="#6aaeff"/><rect x="14" y="186" width="91" height="18" rx="4" fill="#34d399"/><rect x="14" y="236" width="46" height="18" rx="4" fill="#34d399"/></g><g font-size="17" font-weight="700" fill="#facc15"><text x="248" y="51">69%</text><text x="154" y="101">40%</text><text x="125" y="151">31%</text><text x="115" y="201">28%</text><text x="70" y="251">14%</text></g><g font-size="15" fill="#a9b7c6"><text x="306" y="51">what it has</text><text x="306" y="101">what it does</text><text x="306" y="151">what it has</text><text x="306" y="201">what it does</text><text x="306" y="251">what it does</text></g></svg>
```

The answers came, preferably, from the person responsible for technology, by telephone [@cetic2026]. That is a statement about the company, and not an audit. A policy that was created may be out of date; biometrics that are kept may have a perfect legal basis. The survey measures the presence of structure. It does not measure whether the fields are necessary.

Vilela, Peixoto and Santos asked people who work on compliance. The national survey had 152 answers, plus nine interviews. Almost all, 93.4%, say that complying with the LGPD should be a priority; the abstract reports that only three organisations, or 8.8%, were fully compliant, and names cultural resistance, lack of knowledge and money as barriers [@vilela2026].

Stop at that number. Three out of 152 would be 2%. Three correspond to 8.8% when the base is 34. So the percentage was calculated on a smaller group, which the abstract does not identify; I had no access to the full article to confirm which. The difference between "8.8% of Brazilian organisations" and "3 of some 34 that answered that question" is the difference between a statistic and a clue. Whenever a percentage comes with its count, do the division.

::: limite What these studies do not allow us to conclude
None of them measures **necessity**. They all measure documents, posts, screens or opinions. An organisation may have an officer, a policy and training and ask for thirty fields with no use. Another may have none of that and ask for four right ones. I know of no Brazilian survey that counts fields without a purpose in real systems, and the search for this lesson found none. That does not prove there is none.
:::

## The economic effect of the European law: a famous number and the criticism of it
A frequent argument against data protection laws is that they kill innovation. In 2022 a study linked the GDPR to the disappearance of about a third of the apps in Google's store. Konrad Kollnig and Reuben Binns, of Oxford, answered in May of the same year with four objections: there was no comparison group; Apple's store saw no similar fall; most app revenue comes from outside Europe; and Google had been removing low-quality apps since late 2017, a fact the study did not consider [@kollnig2022].

The critics do not claim that the cost of the law is zero. They claim that this data cannot separate the law from the clean-up carried out by the store. Their text is a short response, not peer reviewed, and gives one side's criticism; anyone who wants to form a view needs to read the original study, which they cite. The lesson in method is general: when two things change in the same month, the date does not tell you which of them caused the effect.

## "Send everything, we'll see later": necessity between two areas
Compasso's map settled the form of one school. Two years on, in this lesson's story, it belongs to a network with four others. Régis, who has arrived to do the network's planning, wants to answer a question approved by the management: **why do pupils leave in the second half of the year?** The schools' registers, together with the attendance records, have 90 fields. He asks for all 90.

Dalva, from Compasso's office, answers that she sends nothing without knowing what for. The two go a week without speaking. The numbers are invented.

### What each of them is protecting
Régis once waited two months for a field he had not asked for, in another job. "Ask for everything" is his way of not depending on anybody's diary. Dalva meets the families at the desk, and she will be the one explaining if something leaks. She is also protecting a place: today, whoever wants to know about a pupil asks her. A central copy takes that away, and she says "privacy" when she means both things. The part about privacy is still right.

In 1983, M. Lynne Markus compared three explanations for resistance to an information system: the person's own ways, the system's defects, and the meeting between the system and the organisation it lands in. A case study favoured the third [@markus1983]. We read the abstract. It is one case, and the author says the comparison is only beginning. Even so, the question it suggests is better than "why is Dalva difficult?". It is this: **what changes hands when the data changes place?**

### Three ways to move it
| Path | Gains | Loses |
|---|---|---|
| Everything, with restricted access | Régis explores as he likes | 90 fields to describe, protect and delete; hardly any with a reader |
| Everything except the sensitive | It looks prudent | The field created tomorrow gets in by itself, and only the risks already imagined stay out |
| The fields the question uses, by name | Each field has a reason and an owner | Régis has to ask again when the question changes |

The third is the author's practice, and it has an old relative in security. In 1975, Jerome Saltzer and Michael Schroeder recommended basing access on permission, and not on exclusion. The argument is about error. When a mechanism that gives permission fails, somebody is left without access and soon complains. When one that excludes fails, improper access goes through, and perhaps nobody notices [@saltzer1975]. They were writing about protection in computers. Carrying it over to "which fields to copy" is this lesson's step, and the list by name has a scene of its own in [aula:menorpriv].

Régis and Dalva draw up the list together. School, class, term of entry, term of leaving, absences per month, age band and five more: **11 fields** out of 90. Name and telephone stay out. In return, Régis takes away two written guarantees. A request for a new field gets an answer within three working days, yes or no, with a reason. And a second batch already has a date, in March, for whatever the first analysis shows to be missing.

### What one more field does not solve
One of the requested fields stayed out for another reason. "Amount paid" exists in finance and in the office, with different numbers, because one deducts the bursary and the other does not. Nobody had decided which one holds. Copying both would carry the dispute into the analysis, dressed as data. **A missing definition is not repaired by a load.** Régis took the question to the management, who are the ones able to answer it.

One more difference confuses good teams. Months later, finance asks for a dashboard of cost per class, and somebody suggests using the pupil code from the analysis, "since it is there". No. To learn why a person leaves, you have to follow the same person over time. To learn what the class costs, a sum answers. The same network may have two rules, each tied to its own purpose.

The chosen path charges its price. An analysis finds only what fits in the fields somebody imagined, and a cause that nobody suspected will stay invisible. So Régis's first conclusion must say: "we looked at 11 fields". And if three requests in a row are refused, the management checks whether the rule is protecting the families or the desk.

::: exercicio The request that came from above
The network's management orders: "integrate every register by the end of the month". Write the reply of the person who looks after architecture, in up to seven sentences, and the three questions you would ask Dalva before sending it.
:::
::: solucao
One version: "We can deliver on time the part that answers the question about leavers, with 11 fields. Integrating all 90 would take longer and would leave the network responsible for data that nobody will read. I recommend starting with the 11 and opening the second batch in March. Which other decisions does the management want to take with the registers? For each one, we will bring the list within a week. The data protection officer confirms the legal basis before the load". To Dalva: which field do people fill in wrongly or grudgingly? Who asks you today, and what would that person lose? What would you need to see in order to trust the copy?

**Marking, from 0 to 5.** Delivers something on time, instead of only refusing (1). Ties each field to a decision (1). Asks whoever gave the order for the purpose (1). Brings in the data protection officer (1). Listens to the person losing influence before replying (1).
:::

**One step up.** A principal notices that the map of fields is also a map of power: it shows who answers other people's questions today. A director decides what Dalva gains from the change, and not only what she hands over. If the office becomes the owner of the definition of "active pupil" for the five schools, the central copy stops being a loss. If she only loses, she will delay every load with correct reasons.

## Automating the check finds what has a name, and misses what changed its name
Can the field map's rule be placed in the release pipeline? Denisson Freitas tried, in a 2026 master's dissertation at UFS. He derived 17 requirements from the LGPD with the help of language models and human review, implemented 11 code analysis rules and tested them on an application built to contain violations. The tool found them all [@freitas2026].

One hundred per cent sounds final. The author himself explains why it is not: the analysis looks at names and text patterns. If the field is called `x1` instead of `cpf`, no alert comes. The violations were planted by the person who wrote the rules, in a single programming language, and the 11 rules cover three of the 17 requirements [@freitas2026, pp. 115-116]. The result shows that the glaring cases can be caught early, which is already worth having. It does not measure how many real violations would slip through.

Sâmmara Ferrão faced the problem from the side of requirements. Her 2022 master's dissertation at UnB proposes 129 privacy requirements derived from the LGPD and ISO/IEC 29100 and applies them to the consent flow and terms of three banks in Open Banking [@ferrao2022]. Three institutions from a heavily regulated sector make a trial of use, and she acknowledges the small population as a threat to validity [@ferrao2022, p. 96].

A list of 129 items is a help and a risk. Gürses, Troncoso and Diaz gave an early warning: reduced to a checklist, privacy by design becomes elastic enough to stamp any system [@gurses2011, pp. 21-22]. A list checks whether somebody answered "yes" to the question "is the collection necessary?". It does not check whether the answer is true. That is why Compasso's map asks for the name of whoever answered and the sentence that says why. The border between what a machine can check and what calls for judgement is the subject of the lesson "How much of the rule becomes code".
# agora
## Exercises, from the school counter to the examination board
The cases are fictional and the numbers invented. Work on paper before you open the solution. Where the answer depends on legal interpretation, the solution gives the reasoning and says who confirms it.

::: exercicio Which door failed?
For each situation at Compasso, say which of the four questions fails first: purpose, adequacy, necessity or legal basis.

1. The form asks for the parents' occupations, and nobody can say why.
2. The office uses the enrolment phone numbers to promote the shop of a friend of the management.
3. To announce public holidays, the school demands phone, email, address and a neighbour's contact.
4. The singing teacher notes a pupil's health problem in a spreadsheet, to plan the exercises, without the family knowing.
:::

::: solucao
1. **Purpose.** There is no aim. The other questions are not even reached.
2. **Adequacy.** There is a purpose, selling, but it fits neither what was stated nor the context of enrolment. It is an incompatible later use.
3. **Necessity.** The purpose is clear and legitimate. One contact channel will do; the rest is excess.
4. **Legal basis**, and right after it, transparency. The purpose is concrete and the data may be relevant. But this is health data, sensitive, which requires a condition in art. 11 [@lgpd], and it concerns someone who may be a child. The family was not told. The data protection officer and legal are the ones who confirm the condition.

Item 4 usually divides the class, and it is good that it does. The teacher's good intention is real and does not replace the basis.
:::

::: exercicio Write the purpose until it limits something
Rewrite "to improve the management of the school" so that two people, reading the sentence, arrive at the same list of fields.
:::

::: solucao
First, find out which decision is hidden there. Suppose the management wants to know which classes have spare places, in order to open or close time slots. A version that limits: "to count, once a term, how many active enrolments there are per class and time slot, in order to decide on opening new classes".

A list follows: class, time slot and enrolment status. Not even the name appears. The exercise ends with a frequent surprise: when the purpose becomes specific, it is met with aggregate numbers, and personal data disappears from the request. This is the ANPD's prior question, whether there is a way without processing personal data [@anpdpp, p. 25].

If the management had three decisions in mind, there are three purposes and three lines in the map.
:::

::: exercicio Work out the excess of each read
The purposes need these fields: *enrol* uses name, date of birth and phone; *issue receipt* uses name and CPF; *register* uses name. The database keeps name, date of birth, phone and CPF. One function always returns all four. In a week there were 40 reads for enrolling, 200 for receipts and 500 for the register. How many values were handed over in excess? Which purpose do you fix first?
:::

::: solucao
The excess per read is what came minus what was necessary: enrol, $4-3=1$; receipt, $4-2=2$; register, $4-1=3$.

Multiplying by the reads: $40\times1 + 200\times2 + 500\times3 = 40+400+1500 = 1940$ extra values in one week.

The register accounts for $1500/1940 \approx 77\%$. It is the humblest purpose in the school and the largest source of exposure, because it is the most frequent. Fixing it first pays off most. If the CPF weighs more than the other fields in your judgement, repeat the sum with weights: excess CPF occurs in enrolling and in the register, and the register stays ahead.
:::

::: exercicio How much does the time limit reduce the stock?
A network of schools records 500 leavers a year. Today it keeps the phone number for five years after someone leaves. The proposal is to keep it for 90 days. What is the steady stock in each case, and by how many times does it shrink? What does the sum leave out?
:::

::: solucao
With $L=\lambda W$: today, $500\times5=2500$. Under the proposal, $500\times90/365\approx123$. The stock falls about 20 times, which is the ratio between the periods, $1825/90\approx20.3$. The number of leavers does not affect the ratio.

Left out are the backups, which have a time limit of their own; the copies in spreadsheets, which nobody mapped; the variation over the year, since leavers cluster in July and December; and the reason, because the right period comes from the purpose, and not from the wish to shrink the stock.
:::

::: exercicio Can the recital video become an advertisement?
Compasso filmed the end-of-year recital to give the video to the families, and said so. Months later, marketing wants to use clips in a paid advertisement. Apply the compatibility factors and write your recommendation in five lines.
:::

::: solucao
**Link between the purposes:** weak. Handing over a keepsake and attracting customers are different things, even though they start from the same video. **Context:** an event for families, with an expectation of a limited audience. **Nature:** images and voices of children. **Consequences:** wide exposure, hard to undo once the advertisement circulates. **Safeguards:** blurring faces helps, and may remove the point of the advertisement.

The factors point to incompatible. Recommendation: do not reuse. If the advertisement matters, produce other material with that purpose from the start, with the basis defined, specific and highlighted authorisation from the families involved and the best interests of the child assessed, as art. 14 requires [@lgpd]. A video of adult teachers playing may meet the same aim with no child at all, and that is the question of necessity.

The opposite answer is defensible in another scenario: using the same video to assess the acoustics of the hall and improve the next recital. Compare the five factors and see which ones change.
:::

::: exercicio Separate minima, an excessive sum
Three departments ask for one field each, and each accepts alternatives: the office accepts phone or email; finance accepts email or CPF; the choir accepts email or address. (a) If each department chooses alone, what is the worst total number of fields? (b) What is the smallest possible total? (c) Build a family of cases in which the distance between the two grows without limit. (d) Is the smallest total always the best choice for privacy?
:::

::: solucao
(a) Three: phone, CPF and address. Each choice is minimal for its department.

(b) One: email serves all three.

(c) Take $n$ departments, and let department $i$ accept the common field $c$ or a field of its own, $a_i$. Choosing separately, they may end up with $a_1,\dots,a_n$, which is $n$ fields. Together, they end up with $c$, one field. The ratio is $n$, and it grows as much as you like.

(d) No. A single field used by every department becomes a key that links everything. Anyone holding the office's list and the finance list can match them by email. With different fields, matching is harder. Minimise and separate are distinct strategies in Hoepman's list [@hoepman2013], and here they compete. A frequent way out is to keep the email once, in one place, and give each department a code of its own that is useless to the others.
:::

::: exercicio The repository that joins everything
Compasso has grown and wants an analytical repository. The proposal is to copy every table, every night, and keep it for ever, "because storage is cheap". Rewrite the proposal in up to six decisions, using the criteria from the social network case.
:::

::: solucao
One possible answer:

1. **Start from the questions.** List the real analyses: class occupancy, dropping out, late payment. Each one is a purpose.
2. **Copy by purpose, and not by table.** None of the three needs name, phone or CPF.
3. **Give the data a type.** Each column carries whether it is ordinary, sensitive or about a child, and the access rule reads that mark.
4. **Give the data a time limit.** Each column carries when it goes. The nightly copy respects the limit at the source, because a copy with no limit undoes the erasure done in the register.
5. **Aggregate early.** Keep counts per class and month, and discard the detail once the count has been checked.
6. **Leave a door for the unexpected.** A new question goes through the same approval, with a quick answer, so that nobody builds a shortcut.

Decision 4 deserves special attention, and the Digi case shows the result: the copy made to help outlived its reason [@digi2022]. "Storage is cheap" describes the disk. The cost of keeping personal data lies in protecting it, explaining it, answering requests and being accountable for it.
:::

::: exercicio Is the flow right or wrong?
Use the five parts of contextual integrity to analyse: Iara's teacher tells her mother that the girl seems downhearted; the teacher says the same, with the name, in the families' messaging group; the teacher mentions the case, without a name, to the coordinator to ask for advice.
:::

::: solucao
The data is the same in all three: an observation about a child's mood. Who sends it and who it is about do not change either.

In the first flow, the recipient is the responsible adult, and the condition is care for her daughter. The norm of the school context authorises it and even expects it. In the second, the recipients are dozens of families, and the condition that justified the conversation disappears. The norm is broken, even though nobody meant any harm. In the third, the recipient has a role linked to care, and leaving the name out reduces exposure. In a small school, though, the coordinator may know who it is about, and the missing name protects less than it seems.

Notice that the word "sensitive" settled none of the three. What decided was who receives and on what condition.
:::

::: exercicio Qualifying question: what can be proved about the minimal form
Let $\mathcal{P}$ be a set of purposes. Each purpose is satisfied by at least one field from its set of alternatives. Let $m(\mathcal{P})$ be the smallest number of fields in a form that satisfies them all. (a) Prove that $m$ is monotone: if $\mathcal{P}\subseteq\mathcal{Q}$, then $m(\mathcal{P})\le m(\mathcal{Q})$. (b) Prove that $m$ is subadditive: $m(\mathcal{P}\cup\mathcal{Q})\le m(\mathcal{P})+m(\mathcal{Q})$. (c) Use (a) and (b) to assess two policies: "each department minimises its own form" and "when a purpose ends, review the whole form". (d) Name an assumption of the model that, if false, makes the conclusion misleading from a legal point of view.
:::

::: solucao
(a) Take an optimal form for $\mathcal{Q}$, with $m(\mathcal{Q})$ fields. It satisfies every purpose in $\mathcal{Q}$, and therefore every purpose in $\mathcal{P}$, which is contained in $\mathcal{Q}$. So there is a form with $m(\mathcal{Q})$ fields that satisfies $\mathcal{P}$, and the minimum $m(\mathcal{P})$ cannot be larger.

(b) Take an optimal form $F$ for $\mathcal{P}$ and an optimal $G$ for $\mathcal{Q}$. The union $F\cup G$ satisfies both families, and has at most $|F|+|G| = m(\mathcal{P})+m(\mathcal{Q})$ fields. The minimum for $\mathcal{P}\cup\mathcal{Q}$ does not exceed that.

(c) Subadditivity says that minimising by department gives a ceiling, and the exercise on separate minima shows that this ceiling may sit far above the joint minimum. The first policy is safe against loss of control and insufficient as a guarantee of the minimum. Monotonicity says that removing a purpose never raises the minimum and may lower it. The reduction may reach a field that another purpose was using *for convenience*, since there was an alternative. That is why the review has to cover the whole form, and not only the fields marked with the purpose that ended.

(d) There are several good answers. One: the model assumes that every field has the same value, and the law asks for proportionality; a form with two sensitive fields may be worse than one with four ordinary ones. Another: the model takes the purposes as given and legitimate; an unlawful purpose with a minimal form is still unlawful. Another: the model deals only with collection, and necessity reaches access and time limits.
:::

::: exercicio Read the percentage with suspicion
A report says: "8.8% of organisations are fully compliant (3 organisations)". The survey had 152 answers. What do you ask before quoting the number?
:::

::: solucao
$3/152\approx2.0\%$ and $3/34\approx8.8\%$. The percentage uses a base of 34, not 152. Ask: who are the 34? Why were 118 left out? Did several people from the same organisation answer? Was "full compliance" declared or checked? Are those who volunteered to answer more or less interested in the subject than the average?

With three cases, the uncertainty is enormous: had there been two or four, the percentage would run from 5.9% to 11.8%. The number serves to say "few", and not to say "8.8% of Brazil". The original survey is cited in the "Break it" part [@vilela2026].
:::

## A research plan that fits in one semester: how many fields without a purpose are there in public forms?
The "Break it" part showed a gap: surveys measure structure, and not necessity. This plan tackles a piece of it, without collecting personal data from anyone.

1. **Question.** In enrolment or registration forms published by schools and short courses, what proportion of the mandatory fields has no purpose stated on the form itself or in the privacy notice linked to it?
2. **Material.** Blank forms, open to the public. Do not fill in, do not submit, do not create an account. Record the date, the address and a copy of the screen.
3. **Sample.** Define beforehand the list to draw from, for instance every music school in an open municipal register, and draw with a fixed seed. Thirty forms give an idea of the order of magnitude; the margin of error for a proportion near 50% is around 18 points either way.
4. **Measure.** Two people classify each field, separately, as *purpose stated*, *purpose evident from the context* or *no purpose*. Write the rules beforehand and measure how far the two agree. High disagreement is a result: it shows that the purpose is unclear.
5. **Analysis.** Show the distribution per form, and not only the average. Separate the sensitive data.
6. **Threats.** A published form may differ from the one used at the counter. The purpose may be stated by other means. The people classifying know the law and see problems the family does not see, or the other way round.
7. **What would change the conclusion.** If almost every field without a written purpose turns out to be evident from the context, the problem is one of transparency. If not, it is one of necessity. The repairs are different.

Before publishing, remove the names of the schools. The aim is to measure a practice, and not to expose those with the least support to correct it. If the research involves hearing people, go to your institution's ethics committee.
# lembrar
## The current debate: does purpose still limit anything when the system learns?
The principles in this lesson were born for registers. In a register, each field has a role that can be explained in one sentence. A model that learns from data reverses the order: it gathers a great deal and finds out later what was useful. Hence the question that divides specialists: are purpose and necessity museum pieces, or the missing brake?

Finck and Biega, in 2021, reject the idea that the principles have become obsolete. For them, data-driven systems could use much less than they do. The real difficulties would be others: measuring the law, handling conflicts between principles, removing data from trained models and, above all, enforcement [@finck2021]. On the side of public policy, the European proposal to streamline digital laws, under discussion since 2025, touches on points such as the use of legitimate interest in developing artificial intelligence, and the European committee of authorities answered point by point [@omnibus2026].

The disagreement has one component that evidence can settle and another that it cannot. How much data a system needs in order to work is an empirical question. Who should bear the doubt while nobody has measured is a political choice. When you listen to the debate, keep the two apart.

## Five open problems and how to begin investigating each
::: aberto How do we measure whether data is necessary?
Finck and Biega list the measurement of legal concepts among the open computational questions [@finck2021]. **Attempts:** tie the minimum to performance and stop collecting when the gain becomes small, as Shanmugam and colleagues propose, who also show that several usual curves overestimate the return on more data [@shanmugam2022]; or frame minimisation as an optimisation problem and measure privacy alongside it, as Ganesh and colleagues do [@ganesh2025]. **Missing data:** cases with a real purpose, decided by an authority, to compare the measurement with the decision. **Threat to validity:** system performance measures the interest of whoever collects; taking it as the definition of necessity decides the dispute before the judgement. **What would change the conclusion:** a set of decisions in which the technical ruler predicts the verdict outside the sector where it was tuned.
:::

::: aberto What is the purpose of a model once it is finished?
Cooper and colleagues show a mismatch between what is expected of removing data from generative models and what is feasible [@cooper2025]. **Question for the LGPD:** when the purpose of training ends, does art. 16 reach the model? **Method:** combine legal analysis with experiment, training with and without a group of people and measuring whether their presence can be detected. **Data:** public or synthetic sets. **Threat:** failing to detect the presence with one attack does not prove that no attack would detect it. **What would change the conclusion:** a position from the ANPD on when a model is, itself, personal data. I found none in the guides I read.
:::

::: aberto How can necessity and non-discrimination be reconciled?
King and colleagues document the price of not having the data [@king2023]. **Brazilian question:** which arrangement lets a school, a bank or a town council measure inequality by race or disability with the least exposure? **Method:** compare voluntary collection kept separately, a sample, a trusted third party and statistics with noise, measuring error and risk. **Threat:** those who answer a voluntary question differ from those who do not. **What would change the conclusion:** an arrangement in which the error in measuring inequality becomes acceptable without linking the answer to the individual record.
:::

::: aberto Can the passage from law to requirement be automated?
Cinara Carneiro and Renato Bulcão Neto, from UFG, tested in 2026 the use of language models to generate user stories and test scenarios from the LGPD, and report high performance in the evaluation they carried out [@carneiro2026]. The systematic review by Daniel Reis, a 2023 master's dissertation at UFRGS, points to a more basic need: integrating privacy into every phase of development and maturing teams' awareness [@reis2023]. **Question:** do machine-generated requirements change what is delivered, or only what is documented? **Method:** an experiment with teams, with and without support, judging the fields of the final system blind. **Threat:** students in place of professionals, short tasks. **What would change the conclusion:** a difference in the system, and not in the text.
:::

::: aberto Has the LGPD reduced the data in circulation?
The Cetic.br survey has tracked structures since 2021, and Vilela, Peixoto and Santos record barriers and perceptions [@cetic2026; @vilela2026]. Neither answers whether less is collected today. **Possible method:** historical archives of forms and apps, comparing before and after August 2020, with a comparison group of countries that had no new law in the period. **Threat:** the pandemic began in the same year and moved entire services online. It is the Kollnig and Binns problem all over again [@kollnig2022]. **What would change the conclusion:** a fall that appears in Brazil, does not appear in the comparison and survives other cut-off dates.
:::

## What this lesson argued, and what would change its mind
Three statements held the path together. They have different degrees of certainty, and it is worth storing those along with them.

| Statement | Type of support | What would bring it down |
|---|---|---|
| Cutting the form does not guarantee minimal access | Proof | An error in the proof, or purposes with identical fields |
| Counting fields measures risk badly | Simulated experiment and published studies | Real data in which the count ranks the risk well |
| The duty to design for purpose follows from arts. 49 and 6, and not only from art. 46, para. 2 | This lesson's legal reading | A contrary interpretation by the ANPD or the courts |

The third row is the most fragile, which is why it was marked as a reading. In a real case, the person who confirms it is a qualified professional, looking at the facts.

One question remains to take to the next meeting where somebody proposes a new field. It fits on one line and sums up the four doors: *if we erased this data tomorrow, which promise made to this person would we fail to keep?* When nobody can finish the sentence, the field has already answered.
