# ideia
## A role answers one question only: who answers for this?
On the first pass, each role got a sentence. What is missing is why the roles exist. When a wrong message reaches a pupil's phone, several hands have touched it: the management that wanted the reminder, the office that typed, the company that sent, the cloud that stored. The law needs someone to come to the door, explain and, if it comes to that, pay. The roles make the link between a scattered fact and a person who answers for it.

The text below was read in the wording in force on 28 December 2026. It explains concepts and **is not legal advice**: a real case needs someone who practises law and knows the documents.

::: definicao The roles, in the words of the law
**Controller** (*controlador*): the person or organisation *responsible for the decisions* about the processing (art. 5, VI). **Processor** (*operador*): whoever carries out the processing *on behalf of* the controller (art. 5, VII). **Processing agents:** those two, and nobody else (art. 5, IX). **Data protection officer** (*encarregado*): the person appointed as the channel between the controller, the data subjects and the national data protection agency, the ANPD (art. 5, VIII) [@lgpd].
:::

**Processing** is any operation on personal data, and the **data subject** is the person the data is about. What the data may be used for, which fields belong and on which legal basis are questions for [aula:lgpd]. Here the question comes after them: once the use is decided, who answers for it?

Two details in the definition tend to go unnoticed. The officer is not among the processing agents. And the wording of item VIII has changed: it comes from Provisional Measure 1,317 of 2025, converted into Lei 15.352 of February 2026, which turned the authority into an agency [@lgpd]. Anyone quoting the law from memory quotes a body that has changed its name.

## The role belongs to the pair, not to the company
The ANPD's guide says that the agent is defined **for each processing operation**, so that the same organisation can be a controller in one and a processor in another [@guiaagentes, p. 7]. There is a way of writing this that avoids half the arguments. Call $O$ the set of organisations and $T$ the set of processing activities. The role is a function of two inputs:

$$ \text{role}: O \times T \to \{\text{controls}, \text{controls jointly}, \text{processes}, \text{none}\} $$

The sentence "Envia Já is a processor" has one input only. It is as incomplete as "the distance is 40 kilometres": from where to where? The notation is this lesson's; the idea is the guide's. Further on, a calculation shows how many mistakes the incomplete sentence produces in a record.

The guide also closes a frequent way out. Employees, administrators, partners and civil servants who act for the organisation are neither controllers nor processors. The legal definition **is not a rule for sharing out powers internally** [@guiaagentes, p. 9]. The law looks at the house from outside and asks whose door it is. Who, inside, decides about the pupils' table is a matter for [aula:donos] and [aula:papeldado].

## Deciding has a core and a shell
If controlling means deciding, does a supplier that chooses the server become a controller? No. The guide separates **essential** decisions, which stay with the controller, from **non-essential** ones, which may sit with the processor. The purpose always belongs to the first group. So do the nature of the data and the duration of the processing. The choice of software and equipment and the detail of security measures belong to the second [@guiaagentes, p. 11-12].

The European board of authorities, the EDPB, uses the same split and lists two more essential items: **who the people are** whose data goes in and **who may receive it** [@edpb2021, p. 15]. The Brazilian guide notes that other elements may be essential depending on the case [@guiaagentes, p. 12], so the lists do not clash.

| Decision in the lesson reminder | Core or shell? | Who decided at Escola Girassol |
|---|---|---|
| Why send reminders | core | the school |
| Which data: name, phone, class | core | the school |
| Whose: enrolled pupils | core | the school |
| How long to keep it | core | the school, in the contract |
| Who else receives it | core | the school has to authorise |
| Which server to use | shell | Envia Já |
| How to encrypt the sending queue | shell | Envia Já, within the level required |

The shell is not no man's land. Leaving the detail of security to the supplier does not excuse the school from asking for a level and checking it. And there is a grey area the table hides: if the supplier alone chooses to keep everything for five years because "that is how the system works", it has taken a core decision dressed as a technical detail. People who design systems meet this in the default value of a setting.

```svg alt="A blue outer box, the shell, with software, server and cipher. Inside it, a yellow box, the core, with five items: purpose, types of data, people, duration and recipients" legenda="Read from the inside out. Whoever decides the yellow items controls the processing. Deciding only the outer items does not change the role of whoever carries it out."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="8" y="8" width="384" height="300" rx="22" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">shell: may sit with whoever carries it out</text><text x="76" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">software</text><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">server</text><text x="324" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">cipher</text><rect x="44" y="80" width="312" height="212" rx="18" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="200" y="106" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">core: stays with whoever controls</text><rect x="60" y="122" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="141" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">what for</text><text x="328" y="141" font-size="15" fill="#e6edf3" text-anchor="end">purpose</text><rect x="60" y="154" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="173" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">what</text><text x="328" y="173" font-size="15" fill="#e6edf3" text-anchor="end">types of data</text><rect x="60" y="186" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="205" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">whose</text><text x="328" y="205" font-size="15" fill="#e6edf3" text-anchor="end">people</text><rect x="60" y="218" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="237" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">until when</text><text x="328" y="237" font-size="15" fill="#e6edf3" text-anchor="end">duration</text><rect x="60" y="250" width="280" height="27" rx="7" fill="#2a2410" stroke="none" stroke-width="2"/><text x="72" y="269" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">to whom</text><text x="328" y="269" font-size="15" fill="#e6edf3" text-anchor="end">recipients</text></svg>
```

## Brazil's law copied the European design and swapped some parts
The ANPD's guide states its inspiration in the European rule, the GDPR, and turns to it to explain what the LGPD leaves unsaid, such as joint control [@guiaagentes, p. 13]. Anyone who applies the European lesson here without checking goes wrong on specific points.

| Point | LGPD and ANPD rules | GDPR |
|---|---|---|
| Who the controller is | whoever holds *the decisions* about the processing (art. 5, VI) | whoever determines *purposes and means* (art. 4, 7) |
| Contract with the processor | the law does not expressly require one; the guide calls it good practice | mandatory, in writing, with minimum content (art. 28, 3 and 9) |
| Subcontracting | no concept in the law; the guide recommends formal authorisation | prior written authorisation (art. 28, 2) |
| A processor that decides alone | *is treated as equal* to the controller when answering for damage (art. 42, § 1, I) | is *considered a controller* of that processing (art. 28, 10) |
| Who needs an officer | every controller, with exemptions from the ANPD (art. 41) | public bodies and certain kinds of processing (art. 37) |
| Protection of the officer | technical autonomy and access to management (Resolution 18, art. 10) | also takes no instructions and may not be penalised or dismissed for doing the job (art. 38, 3) |

The sources are the law [@lgpd], the guide [@guiaagentes, p. 17, 19-20], the resolution on the officer [@res18] and the European regulation [@gdpr]. The comparison is this lesson's. Two rows deserve attention. On contracts, the lack of an express requirement in Brazil does not make the contract dispensable: without a recorded instruction, how would the school prove that the processor broke it? In the last row, the difference changes a person's life. The Brazilian resolution of 2024 guarantees autonomy and has no rule on dismissing the officer.

## The idea was born before the network, and that explains its creaks
The ancestor of the data protection officer appeared in the German data protection law of 1977. The role spread to other European countries, the directive of 1995 left a patchwork of national rules, and the regulation of 2016 made it general in three situations [@ciclosi2023, p. 4 of the PDF].

The pair of controller and processor has a similar history. René Mahieu, Joris van Hoboken and Hadi Asghari trace its origin to the 1970s and compare the model to a builder that hires subcontractors: one answers for the whole house, even if others put up the wall [@mahieu2019, p. 4-5 of the PDF]. The model assumes three things: a clear order, an instruction that goes down and a result that comes back. Girassol's lesson reminder fits it with room to spare.

Now think of the school's page on a social network. The school did not hire the network to process data. It clicked on ready-made terms, was given statistics about visitors, and the network collected their data for its own purposes. Who ordered what? That is the scene on which courts have had to decide.

## In another language, the "processor" may be the one who decides
Anyone working with a supplier from abroad reads contracts in English, and the word changes sides depending on the country.

- In Europe, the ***controller*** decides and the ***processor*** carries out [@gdpr, art. 4].
- In the English translation of China's law of 2021, published by the Supreme Procuratorate, the one who decides is the ***personal information processor***. The one who carries out is the ***entrusted party***. The law requires the agreement between the two to set the purpose, period, means and types of data, whoever entrusts the task to supervise it, and no subcontracting without consent [@pipl, art. 20-21].
- In India's law of 2023, the one who decides is called the ***Data Fiduciary***, a word for someone who loyally manages what belongs to another. It answers for what the processor does on its behalf, **even if an agreement says otherwise**, and may engage one only under a valid contract [@dpdp, p. 7].

There is more than vocabulary in this. India's law makes the officer of the most significant companies responsible **to the board** of directors [@dpdp, p. 9]. Brazil's asks for access to management, by resolution. China's writes into the statute the supervision that Brazil's art. 39 sums up in the verb "shall verify".

The practical consequence fits in one line of the contract: when signing with a supplier from another country, write the role with its definition beside it, and not only the label.

## Two readings of the controller compete for the same case
The first reading is **functional and narrow**: whoever in fact determines the why and the how controls. The second is **protective and broad**: when in doubt, the definition should secure effective and complete protection for the people whose data is processed.

The Court of Justice of the European Union pushed the second in a series of cases:

- **Page on a social network, 2018.** An education company ran a page on Facebook. The court held it jointly responsible for visitors' data, because it set audience parameters and received statistics. Accepting the platform's conditions, which were not negotiable, did not free it [@wirt2018].
- **"Like" button, 2019.** A clothes retailer put the button on its site. It was jointly responsible for the **collection and transmission** of the data to the network, and not for what the network later did alone [@fashion2019].
- **Health app in Lithuania, 2023.** Joint control needs no formal arrangement: converging decisions are enough. And a controller may be fined for what the processor did on its behalf [@nvsc2023].
- **Advertising association, 2024.** The body that created the technical standard for recording preferences was seen as joint controller of that record and not, in principle, of later uses [@iab2024].
- **Classified ads site, 2025.** The operator of a classifieds page answers as controller for the personal data in its users' ads, and has to identify those that carry sensitive data before publishing them [@russmedia2025].

Notice the brake that comes with the accelerator. In 2019 and 2024 the court widened the circle of those who control and **cut the processing into stages**, so as not to charge anyone with what they do not influence. It is the same idea of the pair, with the processing sliced thin.

Some see a cost in this widening. Jiahong Chen, Lilian Edwards, Lachlan Urquhart and Derek McAuley studied the connected home and concluded that an ever wider notion may prevent evasion of responsibility in specific cases and, at the same time, place a disproportionate burden on those who develop, contribute to and use home safety technology [@chen2020]. Mahieu and colleagues defend the court's direction and point to the hole it left: there is no test for sharing out tasks among those who control jointly [@mahieu2019, p. 16 of the PDF].

None of these decisions binds a Brazilian judge. They matter because the ANPD's guide uses the European guidance to define joint control and asks for three things at once: more than one controller with power to decide, mutual interest based on purposes of their own, and common or converging decisions on purpose and essential elements [@guiaagentes, p. 14-15]. Whether Girassol's page on a social network meets those three is an open question for the lawyers, and not an answer that architecture brings ready-made.

## Many hands: why the law picks someone
Dennis Thompson named the problem in 1980, studying governments. When many people contribute in different ways to a decision, it is hard to ascribe moral responsibility to any one of them. The two usual ways out distort the idea: blame whoever is at the top, or blame the collective, which is almost nobody [@thompson1980].

The LGPD's roles are a third way out, a legal one. Instead of working out each hand's contribution before attending to the pupil, the law marks one door in advance. The settling of accounts between the hands comes later, through the right of recourse (art. 42, § 4) [@lgpd].

Mark Bovens helps to see what that door needs in order to work. He defines accountability as a relationship: an actor has to explain and justify their conduct to a forum, the forum can ask questions and pass judgement, and the actor may face consequences [@bovens2007]. Apply it to the case. The actor is the controller. The forums are the data subject, the ANPD and the courts. The officer is the telephone line between them. A dead line does not remove the duty, and a friendly operator does not fulfil it.

::: limite The model assumes that whoever decides can see
Jennifer Cobbe, Michael Veale and Jatinder Singh use the name **accountability horizon** for the point in the chain beyond which an actor cannot see. It usually knows whom it hired, perhaps whom they hired, and from there on loses sight [@cobbe2023, p. 8 of the PDF]. The authors are writing about artificial intelligence services. The observation serves any chain of suppliers: the law puts responsibility at the start of the thread, and the information tends to be at the end.
:::

## The neighbours the roles are confused with
| Who | What it is | Where the confusion costs dear |
|---|---|---|
| **Data subject** | the person the data is about | is not an "owner" who authorises everything: some processing needs no consent |
| **Data owner** in the company | an internal governance role | can change with an organisation chart; the controller cannot |
| **Sub-processor** | hired by the processor | the law does not define it; for the ANPD, it may answer as a processor [@guiaagentes, p. 19-21] |
| **Third party** | none of these in that processing | the cleaning team that should not see data is not a processor [@edpb2021, p. 29] |
| **Representative** | whoever speaks for the company in ANPD proceedings | may be someone other than the officer [@res18, art. 15] |

# imagine
## The party is right about who decides and misleading about whose list it is
The analogy of the first pass gets the main point right. Whoever chose to throw the party answers for it, the caterer cooks as agreed, and copying the list to sell dinners changes the caterer's role **in that use**. Tonight's dinner still belongs to the host.

It misleads on three points.

- **The guests have vanished from the story.** At the party, the list seems to belong to the host. In the law, the data is about people who keep rights over it, and who can claim them from her. If the caterer sells the list, the ones who are hurt are the guests, and not only the lady of the house.
- **A small caterer and a powerful host are the exception.** A neighbourhood school that hires a worldwide cloud receives a ready-made contract. It is the school that "gives the orders" on paper, and it is the school that accepts the conditions in practice.
- **A party ends.** Copied data does not go home with the guests. The end of the service needs an act: return, delete and prove.

The friend at the door needs a repair too. She carries messages, and the officer does more than that: they advise the people who work in the house and assist the organisation with records, contracts and incidents [@res18, art. 15 and 16]. There is one question the party does not ask: can the friend tell the host, out loud, that there are too many people on the list? And is she still a friend afterwards?

# preveja
## Five common guesses, and what stands against each
Joana thought she was the processor because she processes the forms. Hers is the most likeable mistake in a family. The guesses below turn up in project meetings, and each one has an answer in an official document or in research.

**"Whoever touches the data is the processor."** The word helps people go wrong. The guide separates the two: someone who works under direction acts for the organisation, and the processor is always someone **distinct** from the controller [@guiaagentes, p. 7]. The reverse is more surprising. It is possible to be a controller without ever having had access to the data, because what counts is deciding [@edpb2021, p. 3].

**"The contract already says so."** The contract is a good sign and weak proof. According to the guide, the actual activity may drift from what the formal documents say, and so one has to assess who in fact takes the main decisions [@guiaagentes, p. 8].

**"Every supplier is a processor."** A taxi company that receives the name of someone to collect at the airport decides alone which data it takes and how long it keeps it. The European example treats it as a controller [@edpb2021, p. 27]. Someone who fixes a software bug, with rare and accidental contact with the data, may be neither [@edpb2021, p. 28].

**"The big provider takes care of that."** The European board dealt with the case of the standardised cloud, with a take-it-or-leave-it contract. The customer is still the controller, because the decision to use that provider for its own purposes was the customer's [@edpb2021, p. 13]. Lack of bargaining power does not transfer the role.

**"The officer answers for everything."** The Brazilian regulation says the opposite in so many words: their activities do not make them responsible, before the ANPD, for the compliance of the processing done by the controller [@res18, art. 17].

## The guess about the officer goes wrong inside companies too
If it were a beginner's mistake, it would vanish among professionals. It does not. In 2023, 25 European authorities ran a coordinated action on data protection officers and received 17,490 answers, 15,108 from organisations and 2,382 from officers [@cef2024, p. 9]. In the median country, **17%** of respondents said that the officer takes part in the decision about the processing [@cef2024, p. 24]. It is the mixture that Rui declined.

Francesco Ciclosi and Fabio Massacci found the same mixture in job adverts that hand the officer the upkeep of the record of processing, a duty that belongs to the controller [@ciclosi2023, p. 4 of the PDF]. The authors also show the other side: when the officer gives wrong advice and the company follows it without thinking, it is the company that answers.

Read the European survey with care. Each authority chose whom to ask and handled between 10 and 10,257 answers, and the questionnaire did not ask how large the organisations were [@cef2024, p. 10-11]. The number shows that the problem exists. It does not measure how heavy it is in Brazil.

## A quick test for your guess
Before arguing about the role, change the verb. Instead of "who processes the data?", ask **"who could order this use to stop tomorrow, without asking anyone's permission?"**. At the school, Márcia could cancel the reminders. Envia Já could not: it would have to break the contract. Nor could Joana. In the course that Envia Já sells on its own account, the answer flips.

The question is a shortcut of this lesson's, not a legal test. It fails when nobody alone can stop the use, and that failure is useful: it tends to be a sign of a joint decision, or of a service that the school accepted without being able to influence it.

# rodar
## One processing activity per row: Girassol's record grows
Márcia changed the title of the sheet to "roles in the lesson reminder". The following week, Rui asks her to list the other uses. The table is fictional. The roles are Rui's reading, for the lawyers to confirm.

| Processing | Who set the core | Other party and its role |
|---|---|---|
| 1. Lesson reminder by message | school | Envia Já, processor |
| 2. Selling Envia Já's course | Envia Já | Envia Já, controller |
| 3. Measuring deliveries to improve Envia Já's product | Envia Já | Envia Já, controller |
| 4. Working out the payroll | school | Contábil Ipê, processor |
| 5. Auditing the accounts under the profession's rules | Contábil Ipê | Contábil Ipê, controller |
| 6. Storing pupils' files | school | Nuvem Clara, processor |
| 7. Billing the school and serving its contacts | Nuvem Clara | Nuvem Clara, controller |
| 8. Settling the payment of the monthly fee | bank | bank, in dispute |

Rows 4 and 5 show why the supplier's name is no answer. The same firm works out salaries under detailed instructions and examines accounts under its profession's own rules. The European board treats the payroll administrator as a processor and the firm that audits with autonomy as a controller [@edpb2021, p. 15-16].

Row 8 is the most interesting, because **two official guides point in different directions**. Example 8 in the ANPD's guide, about an online bookshop, treats payment services as processors, including the bank in a transfer [@guiaagentes, p. 18]. The European example on paying salaries sees the bank as a controller, because it alone decides which data it processes to provide the banking service and how long it keeps it [@edpb2021, p. 15].

The cases are not identical, and the Brazilian guide does not discuss the point. Under the guide's own test, that of essential decisions, the European reading seems more coherent: a shop does not order the bank to delete the record of a transfer. That is this lesson's reading. Rui does what should be done with a divergence: he writes "in dispute", notes both sources and takes it to the lawyers.

## Copying the role from the contract costs a number of errors you can work out
The school's three contracts say "processor". Copied into rows 1 to 7, they get 1, 4 and 6 right. They get four out of seven wrong. And what if Márcia used, for each company, its **most frequent** role instead of the contractual one? There is a floor that no record with one line per company can break through.

::: teorema Minimum error of a record per company
Let $n_{e,r}$ be the number of processing activities in which company $e$ has role $r$. Any record that gives each company a single role is wrong in at least

$$ E_{\min} = \sum_{e} \Big( \sum_{r} n_{e,r} - \max_{r} n_{e,r} \Big) $$

rows, and there is a record that is wrong in exactly that many.
:::

::: demonstracao
Fix company $e$. If the record gives it role $r$, it is right in the $n_{e,r}$ rows where that is its role and wrong in the others, which number $\sum_{s} n_{e,s} - n_{e,r}$. That error is smallest when $n_{e,r}$ is as large as possible. So nobody errs less than the term for $e$ in the formula. Errors for different companies are in different rows and add up. Giving each company a role that reaches the maximum produces equality in every term.
:::

In rows 1 to 7, Envia Já has one use as processor and two as controller, and contributes 1. Contábil Ipê and Nuvem Clara contribute 1 each. The floor is 3 in 7. **The error reaches zero only when no company has two roles**, in which case the record per company and the record per processing activity say the same thing. The mathematics is modest. The message is less so: the problem is not carelessness in whoever fills in the form. It is the shape of the table.

The same sum warns that counting rows hides severity. Getting row 7 wrong, on billing contacts, is a small nuisance. Getting row 2 wrong, where someone sells courses using pupils' phone numbers, can lead to damage and to court.

## Five questions, in this order
The route combines the tests in the ANPD's guide and those of the European board. The order is this lesson's: it puts first the questions that close the case soonest.

1. **What is the processing?** Write purpose, data, people, time limit and who receives it. If it does not fit on one line, it is two.
2. **Is the other party a separate organisation?** If the person works under the school's direction, it is the school.
3. **Is contact with the data the service, or an accident of it?** Cleaning the room and an isolated bug fix may fall outside the roles, with care over confidentiality and access.
4. **Who set the core?** One party alone: it controls. Two, in decisions that are common or complete each other: examine joint control.
5. **Is whoever carries it out following instructions from whoever controls?** If so, it processes. If it was hired by the processor, it is what the guide calls a sub-processor. If it left the instruction for a purpose of its own, go back to question 1: another processing activity has been born.

```svg alt="Five questions in sequence with exits on the right: separate organisation, contact with the data, decided the core on its own, decided together, follows my instructions. The exits are: it is your organisation, outside the roles, controls, examine joint control, processes" legenda="Go down one question at a time, always for a single processing activity. The answer on the right ends the search. The order is this lesson's; the criteria come from the guides."
<svg viewBox="0 0 400 472" font-family="system-ui"><rect width="400" height="472" fill="#0f1419"/><rect x="10" y="10" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="34" font-size="15" fill="#e6edf3" text-anchor="middle">Is it an organisation</text><text x="116" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">separate from mine?</text><path d="M222 38L264 38" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 38L255.2 33.2L255.2 42.8z" fill="#94a3b8"/><rect x="264" y="16" width="126" height="44" rx="9" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><text x="327" y="35" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">it is your</text><text x="327" y="53" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">organisation</text><text x="243" y="30" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">no</text><path d="M116 66L116 92" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 92L120.8 83.2L111.2 83.2z" fill="#94a3b8"/><text x="128" y="85" font-size="15" fill="#a9b7c6" text-anchor="start">yes</text><rect x="10" y="92" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="116" font-size="15" fill="#e6edf3" text-anchor="middle">Is contact with the data</text><text x="116" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">part of the service?</text><path d="M222 120L264 120" stroke="#94a3b8" stroke-width="2.5"/><path d="M264 120L255.2 115.2L255.2 124.8z" fill="#94a3b8"/><rect x="264" y="98" width="126" height="44" rx="9" fill="#0f1419" stroke="#94a3b8" stroke-width="2"/><text x="327" y="117" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">outside</text><text x="327" y="135" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">the roles</text><text x="243" y="112" font-size="15" fill="#94a3b8" text-anchor="middle" font-weight="700">no</text><path d="M116 148L116 174" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 174L120.8 165.2L111.2 165.2z" fill="#94a3b8"/><text x="128" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">yes</text><rect x="10" y="174" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">Did it decide the core</text><text x="116" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">on its own?</text><path d="M222 202L264 202" stroke="#facc15" stroke-width="2.5"/><path d="M264 202L255.2 197.2L255.2 206.8z" fill="#facc15"/><rect x="264" y="180" width="126" height="44" rx="9" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="327" y="207" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">controls</text><text x="243" y="194" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">yes</text><path d="M116 230L116 256" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 256L120.8 247.2L111.2 247.2z" fill="#94a3b8"/><text x="128" y="249" font-size="15" fill="#a9b7c6" text-anchor="start">no</text><rect x="10" y="256" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">Did we decide the core</text><text x="116" y="300" font-size="15" fill="#e6edf3" text-anchor="middle">together?</text><path d="M222 284L264 284" stroke="#f472b6" stroke-width="2.5"/><path d="M264 284L255.2 279.2L255.2 288.8z" fill="#f472b6"/><rect x="264" y="262" width="126" height="44" rx="9" fill="#0f1419" stroke="#f472b6" stroke-width="2"/><text x="327" y="281" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">examine</text><text x="327" y="299" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">joint control</text><text x="243" y="276" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">yes</text><path d="M116 312L116 338" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 338L120.8 329.2L111.2 329.2z" fill="#94a3b8"/><text x="128" y="331" font-size="15" fill="#a9b7c6" text-anchor="start">no</text><rect x="10" y="338" width="212" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="362" font-size="15" fill="#e6edf3" text-anchor="middle">Does it follow my</text><text x="116" y="382" font-size="15" fill="#e6edf3" text-anchor="middle">instructions?</text><path d="M222 366L264 366" stroke="#6aaeff" stroke-width="2.5"/><path d="M264 366L255.2 361.2L255.2 370.8z" fill="#6aaeff"/><rect x="264" y="344" width="126" height="44" rx="9" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="327" y="371" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">processes</text><text x="243" y="358" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">yes</text><path d="M116 394L116 420" stroke="#94a3b8" stroke-width="2.5"/><path d="M116 420L120.8 411.2L111.2 411.2z" fill="#94a3b8"/><text x="128" y="413" font-size="15" fill="#a9b7c6" text-anchor="start">no</text><rect x="10" y="420" width="380" height="40" rx="9" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="200" y="446" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">none fitted: read the processing again</text></svg>
```

A sixth question protects the five: **what has changed since last time?** A role is a snapshot of a use, and uses change without notice. The cheapest trigger I know for a technology team is this one: a new field, a new destination or a new purpose in an integration opens that row of the record for rereading.

## When two organisations decide: the bursary with the town hall
The fictional town hall of Serra Azul offers Girassol a bursary programme. The town hall chooses the neighbourhoods and wants to follow attendance. The school wants to fill the afternoon classes and set each pupil's level. The two agree on the application form. Rui opens the meeting with a question.

- **Rui:** "If the town hall pulls out, does the application still make sense?"
- **Márcia:** "No. Without the list of neighbourhoods there is no bursary."
- **Paulo, from the town hall:** "And without your level test there isn't one either."
- **Rui:** "Then the form belongs to both. And the test, after enrolment?"
- **Márcia:** "That is ours. The town hall only receives attendance."

The conversation separated three processing activities that had arrived at the table as one. Rui checks the guide's three items [@guiaagentes, p. 14]:

| Stage | Do two decide? Mutual interest? Common decisions? | Provisional reading |
|---|---|---|
| Bursary application | yes, yes and yes: the form is joint | joint control |
| Test and lessons | no: only the school decides | school controls |
| Attendance report | the town hall sets the use; there is mutual interest; the decision is common only in part | to be examined; it is sharing with a public body |

The last row has its own rules for public bodies, and the lawyers on both sides need to come in. What architecture can already decide is the shape: **three flows, three records, three time limits**, instead of a common database open to everyone. Drawing a single store before the conversation would have created, for technical convenience, a wider joint control than anyone wanted.

The agreement between the two has to answer four questions that the pupil will ask without knowing it: whom do I ask for my data? who tells me about a leak? who deletes it when I leave? who corrects my name? The European regulation requires the essence of that arrangement to be shown to people (art. 26, 2) [@gdpr]. Brazil's law has no equal rule, and the sentence is still a good one: "the application belongs to both; ask the school, and it will sort it out with the town hall".

## The cap in the contract decides how much care the supplier buys
The law lets whoever repaired the damage recover from the others, according to each one's part in it (art. 42, § 4) [@lgpd]. Contracts tend to limit that recovery. Heitor Miranda examined exactly this in his master's at FGV: standard cloud contracts contain clauses that exclude or limit liability, and customers and providers disagree on whether they are valid under the LGPD [@miranda2021]. The legal debate is in [aula:clausulas]. What matters here is the economics.

Suppose, with invented numbers, that keeping the system patched costs Envia Já 6 thousand reais a year. Without it, the chance of a leak in the year is 10%; with it, 2%. The total damage to the people and the school would be 200 thousand. Is it worth patching? The expected reduction is $0.08 \times 200 = 16$ thousand, well above 6 thousand. But Envia Já does not look at the 200. It looks at what it would pay, which is the cap $L$ in the contract:

$$ 0.08 \cdot \min(200, L) \ge 6 \iff L \ge 75 \text{ thousand} $$

With a cap of 40 thousand, patching saves 3.2 thousand and costs 6. The bad decision is the logical decision **for the supplier**. The program tests the caps and adds a second lever: a check carried out with a 20% chance in the year, with a contractual fine of 14 thousand if the patch is not up to date.

```python rodar
def careful(cap, fine=0, audit=0):
    avoided = (0.10 - 0.02) * min(200, cap)
    return avoided + audit * fine >= 6


for cap in (20, 40, 75, 200):
    print(f"cap {cap:>3} thousand: fixes it? {careful(cap)}")
print("cap 40, fine 14, audit 20%:", careful(40, 14, 0.20))
```

The check repairs the sum without touching the cap, because $0.20 \times 14 + 3.2 = 6$. There is also the negotiated way out. Without the patch, the school expects to be left with 16 thousand of loss it does not recover; with it, 3.2 thousand. Paying the missing 2.8 thousand would be good for both.

Three warnings. The model assumes that Envia Já knows the chances and thinks only of money, which is a strong assumption. It assumes that harm to people converts into reais, and not all harm does. And it limits what the school recovers **from the supplier**, not what the pupil can claim from the two.

The theory behind it is old. Bengt Holmstrom showed in 1982 why, in teamwork, sharing the whole result among the members invites each one to ride free on the others' effort [@holmstrom1982]. Lewis Kornhauser and Richard Revesz studied the rules that divide damage among several who caused it and concluded that several rules used in common law courts are not efficient [@kornhauser1989]. The rule for dividing changes the care taken **before** the damage, and not only the bill afterwards.

## The law's clock starts when the school knows, not when the data gets out
The controller has to tell the ANPD and the people affected about an incident that may cause relevant risk or damage. The general limit is **three working days**, counted from the knowledge, **by the controller**, that the incident affected personal data [@res15, art. 6 and 9]. For small agents that meet the conditions, the limit doubles [@res2, art. 14].

Notice who does not appear in that sentence: the processor. If the flaw is in the cloud hired by Envia Já, the news travels a road before the clock moves. Call $d_i$ the working days each link takes to tell the next. The person affected waits

$$ T = \sum_{i} d_i + d_{\text{school}} $$

| Link | Silent contract | Contract with time limits |
|---|---|---|
| The cloud finds out and tells Envia Já | 4 | 1 |
| Envia Já investigates and tells the school | 5 | 1 |
| The school tells the ANPD and the people | 3 | 3 |
| **Wait of the person affected** | **12** | **5** |

In both cases the school met the three days. The times for each link are invented, and the result is general: **a school can be within the rule and people can find out too late to change their password**. The LGPD's article on incidents sets no time limit for the processor to tell the controller. Whoever writes the contract fills that gap. Ask for notice of a suspicion too, without waiting for the full investigation.

```svg alt="Two bars in working days. Silent contract: 4, 5 and 3, total 12. Contract with time limits: 1, 1 and 3, total 5" legenda="Compare the length of the bars. The yellow stretch is the limit set by the rule and is the same in both cases. The difference lies in the stretches that only the contract governs."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="22" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Silent contract</text><rect x="22" y="42" width="97" height="34" rx="5" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="70.5" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">4</text><rect x="122" y="42" width="122" height="34" rx="5" fill="#f472b6" stroke="none" stroke-width="2"/><text x="183.0" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">5</text><rect x="247" y="42" width="72" height="34" rx="5" fill="#facc15" stroke="none" stroke-width="2"/><text x="283.0" y="65" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">3</text><text x="326" y="65" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">12 days</text><text x="22" y="136" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Contract with time limits</text><rect x="22" y="148" width="22" height="34" rx="5" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="33.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="47" y="148" width="22" height="34" rx="5" fill="#f472b6" stroke="none" stroke-width="2"/><text x="58.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="72" y="148" width="72" height="34" rx="5" fill="#facc15" stroke="none" stroke-width="2"/><text x="108.0" y="171" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">3</text><text x="151" y="171" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5 days</text><rect x="26" y="216" width="16" height="16" rx="4" fill="#94a3b8" stroke="none" stroke-width="2"/><text x="50" y="229" font-size="15" fill="#a9b7c6" text-anchor="start">the cloud tells Envia Já</text><rect x="26" y="240" width="16" height="16" rx="4" fill="#f472b6" stroke="none" stroke-width="2"/><text x="50" y="253" font-size="15" fill="#a9b7c6" text-anchor="start">Envia Já tells the school</text><rect x="26" y="264" width="16" height="16" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="50" y="277" font-size="15" fill="#a9b7c6" text-anchor="start">the school tells the ANPD and the people</text></svg>
```

# linhas
## Article 39 has two verbs, and the second is nearly always forgotten
The processor *shall carry out* the processing according to the instructions. The controller *shall verify* whether they and the rules are being followed (art. 39) [@lgpd]. Teams read the first verb and hire. The second asks for work after the signature.

What is an instruction, in practice? The European board asks for it to be **documented**, and accepts an annex to the contract or any written form, such as a message kept with it [@edpb2021, p. 36]. Brazil's law does not detail the form. The ANPD's guide suggests what to agree in a contract: object, duration, nature and purpose, types of data, rights, obligations and responsibilities [@guiaagentes, p. 17].

Compare two instructions for the same service, both invented:

| Vague instruction | Instruction that can be verified |
|---|---|
| "Send messages to pupils as needed" | "Send the approved text to the phones in the day's file, once, up to 2 hours before the lesson" |
| "Keep the data secure" | "Access only through the service account, with a log of who read; monthly report" |
| "Delete when no longer needed" | "Delete each file 30 days after sending and send the proof" |

The one on the left lets the supplier decide use, time limit and recipients. Part of the core has changed hands without anyone noticing. **A vague instruction is a way of handing over decisions and keeping the responsibility.**

```svg alt="Cycle of four boxes: the controller instructs in writing, the processor carries out and shows record and proof, the controller verifies and decides, and the correction returns to the instruction" legenda="Follow the arrows from instruct. Article 39 asks for all four boxes. Whoever hires and never comes back to the verify box has done half the journey."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="20" y="20" width="150" height="64" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="46" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">instruct</text><text x="95" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">in writing</text><rect x="230" y="20" width="150" height="64" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="305" y="46" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">carry out</text><text x="305" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">within that</text><rect x="230" y="152" width="150" height="64" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="305" y="178" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">show</text><text x="305" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">record and proof</text><rect x="20" y="152" width="150" height="64" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="178" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">verify</text><text x="95" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">and decide</text><path d="M170 52L228 52" stroke="#94a3b8" stroke-width="2.5"/><path d="M228 52L219.2 47.2L219.2 56.8z" fill="#94a3b8"/><path d="M305 84L305 150" stroke="#94a3b8" stroke-width="2.5"/><path d="M305 150L309.8 141.2L300.2 141.2z" fill="#94a3b8"/><path d="M230 184L172 184" stroke="#94a3b8" stroke-width="2.5"/><path d="M172 184L180.8 188.8L180.8 179.2z" fill="#94a3b8"/><path d="M95 152L95 86" stroke="#34d399" stroke-width="2.5"/><path d="M95 86L90.2 94.8L99.8 94.8z" fill="#34d399"/><text x="105" y="124" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">correct</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M170 52L305 52L305 184L95 184L95 52L170 52"/></circle><rect x="20" y="232" width="16" height="16" rx="4" fill="none" stroke="#facc15" stroke-width="2"/><text x="44" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">controller</text><rect x="200" y="232" width="16" height="16" rx="4" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="224" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">processor</text></svg>
```

## Verification already has a known price, and both sides pay it
Two recent European cases show the second verb at work. In Italy, a radiology centre used a third party's platform to deliver reports. Anyone who changed the last digits of the address saw another person's scan, and reports from 2020 were still online because the automatic deletion had stopped. The authority fined the centre 16 thousand euros, for poor oversight of the security entrusted to the supplier, and the supplier 12 thousand, for being slow to install an available patch [@italia2026].

In Greece, a franchised shop activated 15 phone lines in the name of a customer who knew nothing about it. She found out when she was summoned to give a statement. The shop, a processor, broke Vodafone's procedure and was fined 40 thousand euros. Vodafone, the controller, received 350 thousand for failings in the measures, in the choice and in the supervision of those working for it, plus 200 thousand for giving prosecutors wrong information after it knew of the problem, and 150 thousand under another law [@grecia2025].

The second case answers an honest objection: "but it was the shop that got it wrong". It did, and it paid. Choosing and supervising the shop were duties of the other. These are GDPR decisions, in another system. The reasoning of art. 39 is a close relative, and the outcome in Brazil would depend on the ANPD and on the courts here.

## Article 42 answers different questions depending on who asks
The section on damage looks like one block. It is several rules, each for a different reader (arts. 42 to 45) [@lgpd]:

| Who asks | What the law says | Where |
|---|---|---|
| The person: "who makes it good?" | the controller or the processor that causes damage in breach of the law | art. 42, *caput* |
| "Can I claim it all from the processor?" | it answers jointly if it broke data protection law or the lawful instructions | art. 42, § 1, I |
| "And if there are two controllers?" | those directly involved in the processing answer jointly | art. 42, § 1, II |
| "And if I cannot prove it?" | the judge may reverse the burden of proof, on certain conditions | art. 42, § 2 |
| Whoever paid: "and the others?" | right of recourse, according to each one's part | art. 42, § 4 |
| The agent: "how do I get out?" | by proving that it did not process, that it did not break the law or that the fault was only the data subject's or a third party's | art. 43 |
| The consumer: "does my code apply?" | the rules of consumer law go on applying | art. 45 |

*Answering jointly*, or joint and several liability, means that the person may claim the whole amount from any one of those liable. Settling up among themselves is their problem. The ANPD's guide sees the processor's joint liability as an exception: as a rule, the responsibility is the controller's [@guiaagentes, p. 18].

The word **lawful** in item I does a lot of work. A processor that carries out an illegal order finds no shelter in it. The European regulation adds a duty that Brazil's law does not write: the processor must tell the controller if it thinks an instruction breaks the rules (art. 28, 3) [@gdpr]. A good clause to copy.

::: debate Does fault have to be proved?
**On one side**, those who read arts. 42 and 43 as fault-based liability: whoever breached a duty in the law answers. **On the other**, those who see strict liability, which needs no fault. Ana Luisa Tarter Nunes defended at the University of Brasília, in 2023, a construction with **two regimes** starting from art. 44: one for processing that breaks the law, another for processing that disappoints the security the person could expect [@nunes2023, p. 152-157]. For her, processing by public bodies carries strict liability by force of the Constitution [@nunes2023, p. 141-144].

**For design**, the divergence matters less than it seems. In both readings, whoever can show the instruction given, the measure adopted and the check carried out is in a better position than whoever has only the contract. The rest is for the lawyers and the courts.
:::

## "It was a third party's fault": a narrower way out than it looks
Article 43 frees the agent that proves fault that is **exclusively** the data subject's or a third party's [@lgpd]. Two questions come up in every conversation after a leak.

**Is the intruder the third party that frees me?** In December 2024, the Third Panel of the STJ, Brazil's Superior Court of Justice, judged the case of an electricity company that had been attacked. It decided, unanimously, that exclusive fault of a third party had not been proved. The processing was held irregular because it did not offer the security the person could expect [@araujo2025, p. 229-230]. I read the headnote transcribed in that article, not the full ruling. The word that weighs is "exclusively": if a security measure was missing, the intruder's fault has company.

**Is the supplier the third party that frees me?** We did not find, in this search, an STJ decision that settles the division between a controller and the processor it hired. Two signs point to caution. Article 39 tells the controller to verify the processor, and whoever had to verify is hardly a stranger to the result. And the European court accepts fining the controller for operations carried out by the processor, to the extent that it can be held responsible for them [@nvsc2023]. This is an argument of this lesson's to take to the lawyers, and not a forecast of a judgment.

For those who design, the consequence does not depend on the outcome. Keep, with dates, what was required, what was checked and what the supplier replied. That file is the difference between "we trust them" and "we asked, we checked in May, and here it is".

## The officer of 2024 is more detailed than the one of 2018
The law gives the officer one short article. In July 2024, Resolution CD/ANPD No. 18 filled in the gaps [@res18]. What changed for those who set up the role:

| Question | The resolution's answer | Article |
|---|---|---|
| How is one appointed? | by formal act: a written, dated and signed document, with the activities | 3 |
| And during holidays? | a formally appointed deputy | 4 |
| Does the processor need one? | no; it is optional and counts as good practice | 6 |
| What is published? | full name and contact, in a prominent place; if it is a company, also the name of the person responsible | 9 |
| What does the organisation owe them? | means, technical autonomy, consultation on strategic decisions and access to those at the top | 10 |
| Do they need a degree or certificate? | no | 14 |
| May they hold other roles? | yes, if they can cope and there is no conflict of interest | 19 |

A mailbox of the "officer at school" kind does not meet the rule by itself: it is a contact, not an identity. The guide itself gives that example [@guiaenc, p. 20]. Nor may a department be appointed. The officer is a natural or legal person [@guiaenc, p. 16].

The **conflict of interest** is the fine point. It may arise when the same person takes strategic decisions about the processing [@res18, art. 19], and the guide names heads of human resources, technology, finance and health as positions that tend to create the problem [@guiaenc, p. 35]. The assessment is case by case. The European court uses a similar test: the conflict exists when the other role leads the person to **determine the objectives and methods** of the processing they should be examining [@xfab2023, § 46]. It is the question "who decides?" applied a second time, now to a person.

The Berlin case shows the full picture. The officer of an e-commerce company ran two service companies in the same group that processed data **on behalf of that company**. He had to oversee what he himself directed. There was a warning in 2021, nothing changed, and in 2022 came a fine of 525 thousand euros, still open to appeal on the date of the notice [@berlim2022].

## Who is exempt, and a contradiction inside the guide
Resolution No. 2, of 2022, exempts **small processing agents** from appointing an officer. They still need to keep a channel of communication with data subjects [@res2, art. 11]. The exemption does not apply to those who carry out high-risk processing, to those above the revenue limit and to those in an economic group that is above it [@res2, art. 3].

High risk has its own definition: a general criterion, such as large scale, **added** to a specific one, such as the use of sensitive data or data about children, adolescents and older people [@res2, art. 4]. A language school with children's classes has to do that sum before declaring itself exempt. And it is the school that proves it: if the ANPD asks, it has fifteen days to show that it qualifies [@res2, art. 5].

Take care with one passage in the guide on the officer. The text on page 9 says that companies with annual revenue above 360 thousand and up to 4.8 million reais remain bound. The figure on page 10 says something else: those bound are the ones **above 4.8 million** [@guiaenc, p. 9-10]. The resolution refers to the upper limit in the small business law [@res2, art. 3], which agrees with the figure, and an example in the same guide treats a company with 2.5 million as small and binds it only because of high risk [@guiaenc, p. 11-12]. It looks like a drafting slip in the text. A guide advises and a rule binds: when in doubt, read the resolution and ask.

A curiosity of the same kind is in the law. Article 23, III, tells public bodies to appoint an officer *under the terms of art. 39*, which deals with instructions to the processor. The article on the officer is 41 [@lgpd]. Even a text in force has a crooked cross-reference. It is one more reason to read the source.

## A lone professional, a parent and a subsidiary: three places where the role slips
**The professional who works alone.** A doctor with her own practice controls the records she keeps on her computer. The same doctor, employed by a hospital, is not a processing agent, even when she signs the cloud contract on its behalf. These are examples 1 and 2 in the guide [@guiaagentes, p. 12]. What changed was on whose behalf she acts.

**The corporate group.** A parent and a subsidiary with separate legal personality are separate organisations for these roles. In the guide's example, the Brazilian subsidiary processes in the campaign that the parent defined, controls its own employees' payroll, and the two jointly control a service they create together [@guiaagentes, p. 16]. Whoever centralises a group's data "because it is all the same company" is, on that reading, passing data between organisations. The "corporate data lake" deserves one line in the record for each company that sends data to it.

**The internal service.** The shared service centre that serves five companies in the group tends to be a processor for all five. The day it decides to match the registers to find customers in common, on its own initiative, it has changed role in that use. It is Envia Já again, now with the same logo on the badge, and so harder to notice.

## In the public sector, two bodies read the controller in different ways
A ministry has no legal personality: the federal Union does. The ANPD's guide draws the consequence on two floors. The controller is the **Union**, and the ministry performs the typical functions of a controller, including that of appointing an officer [@guiaagentes, p. 9-11].

Brazil's Federal Court of Accounts, after auditing 382 federal organisations, recommended in 2022 that the ANPD improve the guide. For the court, bodies of the direct administration form a single structure, with **one controller and several processors** [@tcu1384, item 9.4.2]. The sentence does not fit the guide, for which the processor is always a person distinct from the controller and internal units are not processors [@guiaagentes, p. 18-19].

Anyone designing a system shared between departments feels this difference on the desk: do they need a contract between them, or an internal act? The ANPD's decision of October 2026 on Feira de Santana gives a clue. The agency told the city hall to record the flow between departments, with a **formal act for each sharing**, stating purpose, legal basis, period and the responsibilities of each [@feira2026, p. 1-2]. The case was still listed as in progress when this lesson was read.

## From role to system: where each decision leaves a trace
A role that cannot be seen anywhere in the architecture exists only in the drawer. The translation below is this lesson's.

| What the role asks for | Where it shows in the system | Proof that is kept |
|---|---|---|
| Purpose per processing activity | one integration per use, named after the use | row of the record linked to the integration |
| Documented instruction | versioned configuration: fields, period, destination | who approved and when |
| Processor does not use it for itself | separate account, no copy to its own environments | access log |
| Authorised subcontracting | list of permitted destinations | notice of change and reply |
| End of use | dated deletion task | proof and remaining count |
| Data subject's rights | search by person at each supplier | request, deadline and answer |

Read the second row with Márcia in mind. If Envia Já offers a screen on which any employee can switch on "keep for 5 years", the school's instruction lives on that screen. Whoever can touch it is deciding on the controller's behalf. The design of access is in [aula:politicaacesso].

On the day of an incident, the same list of roles becomes a division of tasks. Decide beforehand, with names:

| Task | Who answers for it | Who helps |
|---|---|---|
| Contain and preserve records | whoever runs the affected system | the school, with access to the facts |
| Say which people were affected | the school | the supplier, with the list |
| Assess whether there is relevant risk or damage | the school | officer and lawyers |
| Tell the ANPD and the people | the school [@res15, art. 6 and 9] | officer, with advice and contact |
| Record the case, reported or not | the school, for at least five years [@res15, art. 10] | whoever investigated |

The fourth row tends to surprise the supplier, who wants to write to the pupils itself to explain. The notice is an act of the controller. The last one surprises the school: the case it decided **not** to report also needs a record, with the reason.

Subcontracting is where the trace disappears first. The ANPD recommends that the processor obtain formal authorisation, general or specific, before hiring another [@guiaagentes, p. 20]. The European board went further in 2024: the controller should have ready, at any time, the name, address and contact of **every** processor in the chain, whatever the risk, and the final decision on each one is still the controller's. It does not have to ask systematically for copies of all the contracts: it assesses case by case [@edpb2024, p. 2]. It is an institutional answer to the horizon we spoke of in "The idea": since nobody can see far, let the list come to you.

# quebre
## Brazil's first fine was about roles that nobody filled
On the first pass, the record repeated "processor" where the fact said something else. The most basic failure comes earlier: nobody wrote down any role at all.

**Telekall, 2023.** The ANPD's first sanction against a private company began with a report that it was offering a list of voters' contacts for campaigning, in Ubatuba, in the elections of 2020. The agency found no legal basis, no proof of an officer and a breach of the duty to respond to the inspection. For the missing officer came a **warning**. The two fines, of 7,200 reais each, were for the other breaches. The amount stayed within the limit of 2% of revenue, as it was a micro-enterprise [@telekall2023; @teletime2023].

The detail that teaches most is in the defence that did not work. Micro-enterprises may be exempt from appointing an officer. Telekall did not prove that it did **not** carry out high-risk processing, a condition for the exemption [@telekall2023]. Whoever uses the exception carries the burden of showing that they fit it.

**Twenty large companies, 2024 and 2025.** The ANPD picked 20 organisations often named in complaints by data subjects, because they had not appointed an officer or had channels that did not work. The list included a social network, an airline, a phone operator and a credit service. In April 2025 it was reported that all of them had taken measures [@sup20]. I read the news in a trade publication, not the case file.

**Feira de Santana, 2026.** In September 2025, the city hall published in the official gazette a list of free travel pass holders with name, card number and information linked to their health condition. The ANPD's decision sets out six findings. Among the corrections: appoint the officer, publish the privacy policy, create the record of processing and add an assessment before publishing in the gazette [@feira2026, p. 1-6].

Notice what the three cases have in common. None began with an inspector reading contracts. They began with **someone who felt exposed or was not attended to**. The empty role appears when a person knocks at the door.

## "Processor in the contract, controller in fact" was found with an empty website
Cristiana Santos and colleagues tested the label of a whole industry. The services that display those cookie notices present themselves as processors working for each site, and the association that standardises the market describes them that way too. The researchers installed one of the most popular on an **empty page** and watched what happened.

The consent notice also loaded an invisible image from a domain of the supplier's own, which stored an identifier for each visitor. The site's owner had no way of separating the two. On that basis, the authors conclude that, in that scenario, the supplier processes data for purposes of its own and should be treated as a controller. They describe four such situations, and their conclusion is about each processing activity, not about the company [@santos2021, p. 8-9, 19].

The study has limits: two suppliers installed, a screen from 2021, and a legal analysis by the authors, which is not a court decision. The method, though, is a gift to anyone who does architecture. **Install it in an empty environment and see where the data goes.** It takes an afternoon and tests the contract in a way that reading does not.

With artificial intelligence, the story repeats itself. Cobbe, Veale and Singh observe that providers use customers' data to improve the service, in which case they are probably controllers, and try to present themselves as processors in the contract [@cobbe2023, p. 8 of the PDF]. It is the question Envia Já put to Márcia. Contracting AI has a lesson of its own: [aula:fornia].

## The perfect contract still proves nothing about practice
Orlando Amaral, Sallam Abualhaija and Lionel Briand checked real processing agreements against the European requirements. In 30 of them there were **582 genuine violations**, an average of 19 per contract. The authors' program found 483 and raised 93 false alarms [@amaral2023, p. 1].

The announced rates can be worked out again: $483/582 \approx 83.0\%$ of violations found, and $483/(483+93) \approx 83.9\%$ of alerts correct. In other words, out of every six violations, one gets through. It serves to prioritise human reading, and not to replace it.

The deeper limit is another. A missing clause is visible on paper. A clause that is present and broken is not. Twenty impeccable contracts live happily alongside twenty suppliers who have never deleted a file. Whoever measures compliance by signed contracts measures the paperwork, and [aula:goodhart] tells what happens next.

## Widening the concept has a bill to pay too
If controlling means influencing a little, almost everyone controls. When responsibility spreads too thin, we are back at the many hands by another road: each one points at the neighbour, now with good grounds.

There are also effects on the market. Garrett Johnson, Scott Shriver and Samuel Goldberg followed the technology vendors of more than 27 thousand large websites as the GDPR arrived. In the following week, the use of vendors fell by 15% for residents of the European Union. Sites tended to keep the largest, and **market concentration rose by 17%**. The aggregate change had dissolved by the end of 2018, and it persisted in advertising, the area under closest watch [@johnson2023]. I read only the abstract.

Read it both ways. The rule made companies ask which vendors they needed, and that is good. The safest answer for each of them was to stay with the giants, and that creates the asymmetry that weakens the "power to instruct". A small school that concentrates everything in one worldwide provider simplifies the record and loses its last chance to negotiate.

## The officer on paper
Resolution 18 orders means, autonomy and access. Between ordering and happening there is a distance that has been measured, at least in Europe and in part here.

**Time.** In the European action of 2023, the median was about 46% of officers working full time, and 34% were shared between several organisations [@cef2024, p. 24]. In Belgium, 61.3% of respondents in the public sector said they had insufficient resources, against 33.3% in the private one [@cef2024, p. 16].

**Place.** In Brazil, Cetic.br's survey of 2025 asked which area the officer came from when chosen within the company. The most common was information technology, with **28%**, and the second was administration, with 19% [@cetic2026, p. 83]. Technology is one of the areas the ANPD's guide gives as an example of a managerial position that may create a conflict [@guiaenc, p. 35]. The figure does not say whether the person was head of the area. It says where to look.

**Presence.** Among companies that keep personal data, 14% said they had appointed an officer in 2025, against 19% in 2023. And the share of those with a website that publish the name and contact there fell from 17% to 7% [@cetic2026, p. 81-84]. Part of this may come from the exemption for small agents, as the report points out. These are answers given by the companies themselves, with 1,775 respondents in the module. In the public sector the movement was the reverse: in state bodies, appointments rose from 46% to 58% [@cetic2026, p. 94].

Renata Queiroz interviewed officers working in Brazil, in companies and public bodies, for her thesis at the University of São Paulo. She concluded that it was indispensable to regulate the role and change the law, which was silent on that person's civil liability [@queiroz2021]. The resolution of 2024 came after the thesis and answered part of it.

Put the pieces together and a familiar figure appears: someone appointed to comply with the rule, with 10% of their time, reporting to the person they need to contradict, with their name on the website. If there is a leak, theirs is the name everyone will find. **Exposing a person without giving them power is a way of outsourcing the embarrassment.**

## Who loses when the role is defined too well
The roles were made so that the data subject would have a door to knock at. They can turn into a maze. The pupil writes to Envia Já, which replies "we are processors, ask the school". The school replies "it is the supplier that has the record". Each answer is correct, and the pupil still does not know how anyone got their phone number.

The European regulation closes one of these revolving doors. Among joint controllers, the person may exercise their rights against **any** of them, whatever the arrangement between them (art. 26, 3) [@gdpr]. In Brazil's law, the request is addressed to the controller (art. 18) [@lgpd]. Nothing prevents the processor from receiving and forwarding it, with notice and a date. Write that into the contract, and test it once every six months by making the request as if you were a pupil.

Those who do not appear on the organisation chart lose out too. The attendants at Envia Já who read pupils' replies, the contractor who cleans up registers, the team in another country that labels messages: the vocabulary of agents says "the organisation" and erases these people. The rule protects the data subject and is right to charge the organisation. It does not prove that the work was given in conditions where it could be done with care.

# agora
## Exercises, from the first row of the record to the exam board
The cases and the numbers are invented. Where there is a legal role, the solution shows the reasoning. The conclusion in a real case belongs to someone who practises law.

::: exercicio 1. Six scenes, one role in each
Give the role of the party in bold, in that processing activity, and the question that settled it.

- **The receptionist** at a clinic books appointments in the system.
- **The print shop** prints membership cards from a file sent by the library, and deletes it.
- **The same print shop** keeps the addresses to send out its own catalogue.
- **The electrician** changes a socket in the records room.
- **A self-employed dietitian** keeps notes on the people she sees at home.
- **Two schools** run a competition, define the form together and share out the entrants.
:::

::: solucao
1. Part of the clinic. She acts under its direction.
2. Processor. The library set the purpose, the data and the end.
3. Controller of the new use, which still needs a legal basis and respect for the instructions.
4. Outside the roles, if the contact is accidental. The library sees to access and confidentiality.
5. Controller. She acts in her own name.
6. Probable joint control in the entry stage. Once the entrants are shared out, each controls what it does with its own.
:::

::: exercicio 2. The error floor
A co-operative recorded 12 processing activities with four suppliers. Sol has 3 uses as processor and 1 as controller. Lua has 2 and 2. Mar has 4 as processor. Rio completes the 12 uses.

(a) How many uses does Rio have? (b) What is the smallest possible error of a record with one role per company, if Rio only controls? (c) The contract calls all four processors. How many rows are wrong?
:::

::: solucao
(a) $12-(4+4+4)=0$. The question does not add up: either Rio has no use at all, or some processing activity was left out. **Distrusting the question was part of the exercise**, because a supplier with a contract and no row in the record is the most common finding of a review.

(b) With no rows for Rio, the sum is $1 + 2 + 0 + 0 = 3$. (c) The wrong rows are those in which someone controls: $1 + 2 = 3$. Here the contract already reaches the floor, by coincidence: in each company, "processor" is the most frequent role or ties for it.
:::

::: exercicio 3. The cap that buys care
A patch costs the supplier 9 thousand a year. It reduces the chance of an incident from 8% to 3%. The total damage would be 400 thousand.

(a) Is patching worthwhile for everyone taken together? (b) What is the lowest liability cap that makes the supplier patch of its own accord? (c) The cap will not go above 100 thousand. What fine, with a 25% chance of a check each year, solves it?
:::

::: solucao
(a) Yes: $0.05 \times 400 = 20$ thousand avoided, against 9 thousand.

(b) $0.05 \cdot L \ge 9$, so $L \ge 180$ thousand.

(c) With a cap of 100, the supplier avoids 5 thousand. It is 4 short. The fine $F$ has to satisfy $0.25F \ge 4$, that is, $F \ge 16$ thousand. Add the question the sum does not ask: does the fine for a late patch fall under the same cap? If it does, a supplier that has already had a large incident in the year loses the incentive.
:::

::: exercicio 4. Prove what the claim is missing
Someone says: "if each supplier gives notice within $k$ working days, the person affected will know within $k+3$". Show when the sentence is true and when it fails.
:::

::: solucao
With a chain of $m$ links before the controller, each taking at most $k$, the wait is at most $mk+3$. The sentence holds when $m \le 1$, and fails in the worst case when $m \ge 2$ and $k > 0$.

To guarantee a total $S$ with $m$ links, one needs $\sum d_i \le S - 3$. The same limit for all gives $k \le (S-3)/m$. Another way out changes the network instead of the limit: **require any link to notify the controller directly**, in parallel with whoever hired it. Then $m=1$ for all of them. That has to be in the contract with the processor and be passed on to the others. The sum still assumes that someone notices the incident on the day it happens, and that earlier wait is not in $S$.
:::

## Qualifying question: the health co-operative and the assistant
::: exercicio 5. Roles with facts in conflict
Cooperativa Vida Boa, fictional, brings together 60 clinics. It hired Fala Clara to transcribe consultations and suggest the text of the medical record. The service uses a model from Grande Modelo, a company abroad. The documents say:

- **Contract:** "Fala Clara is a processor and follows the co-operative's instructions".
- **Technical annex:** audio kept for 180 days, "product standard", with no option to change it on the plan taken out.
- **Email from Fala Clara's sales team:** "we use doctors' corrections to improve the suggestion for all customers".
- **Grande Modelo's terms**, which nobody at the co-operative has read: 30 days' retention "for security".
- **Clinics:** each decides whether to use it. Two say that "we are the ones in charge of the records".
- **The co-operative's officer:** is also the technology director, who chose the product. He gave a favourable opinion within a day.
- **Request:** a patient wants to know who listened to her consultation. The co-operative sent her to Fala Clara, which sent her back.

In up to two pages: draw the processing activities and the probable roles, say what remains to be proved, what you would do **this week** and what you would take to each party. Give no legal conclusion.
:::

::: solucao
**What almost every good answer sees.** There are at least four processing activities: transcribing and suggesting; keeping audio for 180 days; improving the product with the corrections; retaining for security at Grande Modelo. The label in the contract covers the first one well. In the third, the email indicates a purpose of Fala Clara's own, and the probable role is controller, with the legal basis for health data still to be examined.

**Where answers divide, and both may be good.** Who controls the first use: each clinic, the co-operative or both? The clinics decide to use it and answer for the medical record; the co-operative chose the product, the period and the supplier. One answer argues for joint control through decisions that complete each other. Another argues that the co-operative runs a platform on the clinics' behalf. What settles it is fact: who can change the period? who can switch it off? can a clinic take its data out?

**The 180-day period** is the technical trap. Duration is a core decision. If nobody at the co-operative examined it, either it knowingly accepted the period and answers for it, or it let the supplier decide.

**The officer.** A director who chose the product and gave the opinion on it: the conflict has to be declared and examined. The quick opinion does not prove bad faith. A proportionate step: someone else examines this case now, and the double role goes to the board.

**This week.** Answer the patient with a name and a date, without sending her back to the supplier. Ask in writing for the use of the corrections to be suspended. Ask for the list of who receives audio. Do not delete anything in a hurry: a record may be needed for her request.

**What each party takes away.** Fala Clara: four questions with a deadline. The clinics: the drawing of the four processing activities. The lawyers: roles in dispute, legal basis, health data, transfer abroad. The board: the officer's conflict.

| Criterion | Marks |
|---|---|
| Separates the processing activities before giving roles | 25 |
| Uses the facts against the label, including the default period | 20 |
| Presents the dispute between clinics and co-operative with the fact that settles it | 20 |
| Attends to the patient first | 15 |
| Handles the officer's conflict without accusing the person | 10 |
| Marks what is legal and does not decide it | 10 |

**Serious error**, which brings the mark down: concluding that "the contract settles it" or that the patient must wait for the analysis to end.
:::

## To use on Monday: a form and six questions
The form fits on half a page per processing activity. This one is filled in with the school's case.

| Field | Filled in |
|---|---|
| Processing | lesson reminder by message |
| Purpose, in one sentence | cut missed lessons by reminding pupils of the next day's class |
| Data and people | name, phone, class; enrolled pupils |
| Period and end | 30 days after sending; deletion with proof |
| Who decided the core | school, through Márcia, on 3 February |
| Who carries it out and under what instruction | Envia Já; annex 2, version 3 |
| Whom the processor hired | Nuvem Clara, authorised on 10 March |
| Incident notice | 1 working day, including on suspicion |
| Last check | 12 May: two accounts with no owner, closed |
| What would reopen it | new field, destination or purpose |

Do the first one with the processing activity most people use, and not with the riskiest: you need to learn to fill it in before you get the hard one right. Then send these questions to **one** supplier:

1. Which uses of our data do you decide on alone?
2. Who else receives the data, with name, country and function?
3. What happens to it 30 days after the contract ends, and how do you prove it?
4. How soon do you tell us about a **suspected** incident?
5. Which settings for period and destination are in our hands?
6. If a person asks you for their data, what do you reply?

The first is the one that yields most. The answer "none" deserves the empty-environment test.

**When not to use it.** The form is no use for an incident in progress: there the response plan comes first. And do not use it as proof of compliance before the ANPD without a legal review. It is your best list of facts.

## A research plan that fits in a semester
**Question.** In what proportion does the role noted in the record match the role suggested by the facts?

**Design.** Choose an organisation willing to take part and draw 40 processing activities from the record. For each, prepare a sheet of facts without the role. Two people trained in the guide classify separately. Compare the two with each other and then with the record.

**Measure.** Agreement between the assessors, corrected for chance; percentage that diverges from the record; type of divergence, with attention to the supplier's own uses.

**Threats.** The fact sheet may already suggest the role: ask a third person to review it. One organisation does not represent the others. And divergence is not illegality: report it as a doubt to be examined.

**Ethical care.** Agree beforehand what to do if a use with no legal basis turns up. A researcher cannot save that finding for the paper.

# lembrar
## The debate now: are two roles still enough?
The pair of controller and processor was conceived for an order with a beginning, a middle and an end. European decisions have stretched the first term until it covers the page on a social network, the button, the technical standard and the classifieds site. The alternative would be to create more categories, or to abandon categories and assign duties to whoever is able to fulfil them.

::: debate Label or capacity?
**For labels.** They say before the damage who answers. The data subject does not have to understand the chain in order to complain, and a small contract can be written in an afternoon.

**For capacity.** Cobbe, Veale and Singh propose sharing out accountability according to who does what for whom, with attention to those who are central in many chains at once [@cobbe2023, p. 8 of the PDF]. The argument is that current roles do not describe the real power between a worldwide provider and its customer.

**When each side is right.** The label works when the core of the decision sits with one party alone. Capacity matters when the party that "decides" received the decision ready-made. Both fit in the same project: use the role to know who attends to the person, and capacity to write down who does each task.
:::

## Four open questions, and how to begin on each
::: aberto How many Brazilian records have the wrong role?
We found surveys that count appointed officers and channels offered [@cetic2026]. In this search, we did not find one that compares the recorded role with practice. **Method:** a sample of processing activities in organisations that agree to open their record, with two people classifying each without seeing the role noted. **Data:** rate of agreement and types of error. **Threat:** those who agree to open the record tend to be those who look after it.
:::

::: aberto Does verifying the processor reduce incidents?
Article 39 says to verify, and European decisions punish those who do not [@italia2026; @grecia2025]. Punishment does not prove effectiveness. **Method:** draw lots, among similar suppliers, for which ones get a technical check this half-year. **Data:** overdue patches and unused accounts before and after. **Threat:** a supplier that has been warned tidies the house for the visit.
:::

::: aberto Does the officer's autonomy change decisions?
The European survey measures time, budget and position [@cef2024]. What is missing is a link to an outcome. **Method:** follow the officer's opinions and note how many changed the project. **Data:** the version of the project before and after the opinion. **Threat:** projects change for other reasons, and the opinion may arrive after the decision.
:::

::: aberto How should tasks be shared among joint controllers?
Mahieu and colleagues show that the test is missing [@mahieu2019, p. 16 of the PDF], and the European court has been answering by cutting stages [@fashion2019; @iab2024]. **Method:** compare published arrangements by type of service and see who took on enquiries, security and incident notices. **Data:** the text of the arrangements. **Threat:** published does not mean practised.
:::

## What this lesson argued, and what would change its mind
Five ideas to take away.

1. The role belongs to the pair of organisation and processing activity. A record per company is wrong by construction whenever someone has two roles.
2. Whoever decides the core controls: purpose, data, people, time limit, recipients. The technical shell may sit with whoever carries it out.
3. Article 39 has two verbs. Instructing without verifying leaves the responsibility in place and the information somewhere else.
4. The officer advises and acts as a bridge. Giving them the decision spoils the advice, and giving them the name without the means spoils the bridge.
5. The cap in the contract, the check and the time limit for notice are security components, as much as encryption is.

The first idea is a sum within a definition from the guide, and the third comes from the text of the law. The fifth depends on the model you saw: if a study showed that low caps do not change suppliers' care, I would rewrite it. The second may change by decision of the ANPD, which may yet revise the guide of 2022, a document that declares itself non-binding [@guiaagentes, p. 6].

**Reading date:** 28 December 2026, for the law, Resolutions 2, 15 and 18, the two guides and the ANPD's list of decisions. Before you use this, check whether anything has changed. And take the case to someone who works with the law: this lesson helps you ask the right question, and does not replace the answer of whoever is entitled to give it.
