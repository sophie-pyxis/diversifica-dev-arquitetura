# ideia
## The word “owner” carries three ideas, and only one serves here
Say “data owner” in a room with a lawyer, an engineer and a manager. All three nod and understand different things. Much of the confusion between the roles starts there, before any organisation chart.

- **Property.** The owner is the one who can sell, lend, destroy and exclude others. That is the lawyer's idea, and she soon asks: property in what, if the data stays with whoever copied it?
- **Control.** The owner is the one with the key. That is the engineer's idea: whoever gives and removes access in the system.
- **Accountability.** The owner is the one who answers when somebody asks why that use was allowed. That is the manager's idea, and it is the one in this lesson.

```svg alt="Three bands with the senses of owner: property, control and accountability; the third is highlighted" legenda="The three people in the room say the same word. This lesson uses the bottom band."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="372" height="68" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="42" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">property</text><text x="28" y="66" font-size="15" text-anchor="start" fill="#e6edf3">I can sell, lend or destroy it</text><rect x="14" y="96" width="372" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="124" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">control</text><text x="28" y="148" font-size="15" text-anchor="start" fill="#e6edf3">I hold the key to the system</text><rect x="14" y="178" width="372" height="68" rx="10" fill="#173a30" stroke="#34d399" stroke-width="3.5"/><text x="28" y="206" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">accountability</text><text x="28" y="230" font-size="15" text-anchor="start" fill="#e6edf3">I answer for why the use was allowed</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M368 60V204"/></circle><text x="200" y="284" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Here, the owner is the one who answers.</text></svg>
```

::: definicao Data owner, in this lesson
The person who, inside an organisation, **answers for the use** of a set of data: decides who may use it, what for and for how long, and can explain the decision afterwards. She does not hold property in the data, and may not even hold the key to the system.
:::

In April 2026 the British government published a data ownership model for its departments, and the first thing the text does is set aside the idea of possession. It is about formalising the roles of those who answer for data throughout its life [@gds2026, section 2]. The Brazilian federal government's guide to data governance, from June 2026, goes further and gives the fault a name: **pseudo-ownership**, when the person entrusted with care acts like a proprietor and holds back what should circulate [@cartilha2026, p. 16]. The two documents use similar words for the role and agree on the essentials. Care is a charge laid on someone.

## The member also says “my data”, and means something else
One person is missing from the list. When a member of the credit union says “that income is mine”, he is not claiming property or a key. He is saying that it speaks about him.

Patrik Hummel, Matthias Braun and Peter Dabrock read the literature on data ownership and propose a generous reading of such claims: those who claim possession of their data are asking for a share of the gains and for recognition as people. So replying “legally there is no such thing as property in data” gets the law right and the conversation wrong [@hummel2020].

Brazilian law settles the vocabulary in another way. It does not speak of owners. It speaks of the **data subject**, the person the data relates to, and of the **controller**, who holds the decisions about processing. In the credit union, the controller is the credit union, and not Rute. Rute carries out, on the inside, part of the responsibility the law places on the organisation. The first pass has already said so. The consequence it left out: **no internal role moves that responsibility outside the credit union**. If something goes wrong, the member complains to the credit union, and the credit union does not reply “talk to Rute”.

## Why someone needs to be the owner: the explanation that came from economics
In the 1990s, many companies tried to put all their data into a single database, and failed. Marshall Van Alstyne, Erik Brynjolfsson and Stuart Madnick, at MIT, looked for the reason outside the technology. Departments had no incentive to take part, or lost autonomy when they handed over what they maintained. The authors treated data ownership with the tool of **incomplete contracts** [@vanalstyne1995].

The central idea of that theory fits in a paragraph. No agreement foresees everything. When a case appears that nobody wrote down, somebody needs the right to decide. Those who hold that right look after the thing better, because they know they will not be taken by surprise. And those who do not hold it invest less.

Bring it to the credit union. The contract for the income table says who uses it today. Collections turns up with a use the contract did not foresee. “Data owner” is the name given to whoever decides **in the unwritten case**. That is why the role does not vanish when the documentation improves: it exists for what is left over.

The theory also warns that the allocation has a cost on both sides. If Rute decides everything, Davi invests less in the table, because he never knows what will be vetoed. If Davi decides everything, those who supply the information start supplying less, or worse. The first pass's way out, with three questions and separate answers, is a way of giving each person the right over the leftovers that concern them.

## Research found three owners where one was being sought
Martin Fadler and Christine Legner, at the University of Lausanne, returned to the subject when data came to live in large repositories and to serve uses nobody knew in advance. Using case studies in experienced companies, they distinguished three types of ownership: of the **data**, of the **platform** and of the **data product** [@fadler2020; @fadler2021].

The third category explains why Rute and Davi exist. While the table served a single system, whoever looked after the system looked after everything. When the same income feeds collections, credit and a dashboard, a new question appears, about what has been built on top. The data has its owner. What was built with it has another.

| If the question is about | Who answers | At the credit union |
|---|---|---|
| The source data: use, purpose, retention | Data owner | Rute |
| What was built with it: exists, changes, ends | Product manager | Davi |
| What goes into the work now | Product owner | Davi, wearing another hat |
| Where it all runs: technical access, logs, cost | Platform owner | the infrastructure team |

The fourth row belongs to [aula:plataformatime]. It is here because many organisations hand the key to that team and conclude, without saying so, that the decision went with it.

## Product manager and product owner: one role from the market and one from Scrum
The overlap between the two has a known origin. Product owner is an accountability defined in the Scrum guide. Product manager comes from another tradition, that of product management, and the guide does not even mention it. A company that adopts Scrum and already had a product manager ends up with two names for a territory they partly share.

Anastasiia Tkalich, Rasmus Ulfsnes and Nils Brede Moe listened to eleven product managers, in 17 interviews, in four companies that work in an agile way. They note that the two roles live side by side in larger companies and sometimes **compete**, and that research on agile methods has paid little attention to the product manager. What these people did ranged from continuous experimentation to supporting the teams [@tkalich2022]. Anyone who says “one looks after strategy and the other after delivery” is describing one possible arrangement, and not a rule.

That supports the method of the first pass. If the name does not tell you the content, ask about the content. “Do you decide whether this product carries on existing?” separates better than any job title. The broader study of the roles in a team is in [aula:papeis].

## Three ways to allocate the owner's role, and what each one bets on
Organisations that take the subject seriously arrive at different designs. Knowing them saves you from arguing as if there were only one.

**One central owner.** A committee or a data directorate decides the uses for every department. It bets on consistency. It pays in distance: those who decide do not know collections, and the queue grows with the organisation.

**Owners in the departments.** Each domain answers for the data it produces, as in the *data mesh* proposal cited in the first pass, in which the product owners agree the common rules among themselves. It bets on closeness. It pays in inequality: the credit department has people for this, and the events department does not.

**Owners in senior posts, with support.** The British model asks for someone in the leadership, with authority to decide and no need to know the details, supported by stewards who do [@gds2026, section 6]. It bets on authority. It pays with the risk that Aghion and Tirole describe in the next part: whoever decides depends on whoever prepares the decision.

The credit union uses a mixture: Rute is close to the subject and has authority delegated by the board. In a team of five, the three designs blur together. In an organisation of five thousand, the choice changes everyone's life, and it is better to make it on purpose.

## Neighbours that get confused with these three
| Role | What it decides | What it does not decide |
|---|---|---|
| Data owner | Use, purpose, retention | The order of work |
| Data steward | Definitions, day-to-day corrections, within what the owner approved | A new use |
| Custodian | How to store and protect it in the system | Who deserves access |
| Data protection officer (LGPD) | Advises, receives data subjects and the ANPD | In the typical role, does not authorise use |
| Controller | By law, the decisions about processing; it is the organisation | It is not an employee |
| Data subject | Exercises rights over what speaks about them | Does not run the table |

The British model uses the first three clearly: the owner is **accountable**, the steward **carries out**, and the custodian **implements** the access policy the owner specified [@gds2026, section 6]. Naming who answers for each dataset across a whole organisation is the subject of [aula:donos].

# imagine
## The museum gets the division right and hides the person in the portrait
**Where it works.** Whoever lent the painting does not need to understand lighting, and the producer does not need to know the insurance contract. Each decides with the information they have. And the confusion in the story is the real one: a finished room creates haste, and haste authorises in place of the person who should.

**Where it misleads.** There is only one painting. If it travels, it leaves the wall. Data travels and stays. Whoever lent the painting notices when it does not come back; Rute does not notice a copy. That is why authorising data needs a deadline and a record, which are useful in a museum and here are the control itself.

**What it hides.** Imagine the painting is a portrait, and the person portrayed is alive. She lent nothing, does not organise the exhibition and does not set up the room. Even so, it is her face on the wall. In the credit union's museum, every painting is a portrait. The story with three characters left out the fourth.

# preveja
## We predict that access follows the rule, and it follows the deadline
Most people bet that an organisation errs by giving too much access **or** too little. Field research finds both in the same place. Sara Sinclair spent her doctorate, at Dartmouth, listening to 52 people in four companies in finance, software and healthcare. The conclusion of the thesis is harsh: in practice, access control works badly, and that comes from wrong assumptions about how work happens [@sinclair2014].

The most common assumption is that the request arrives complete, the owner has time and the answer comes before the need. In the first pass, Davi almost says yes in the corridor because the work takes an hour. The right prediction for the corridor is “yes, meaning to put it in order later”.

## We predict that the decider is the one on paper
Philippe Aghion and Jean Tirole separated **formal authority**, the right to decide, from **real authority**, effective control over the decision. Those who have the right and no time to inform themselves end up rubber-stamping the proposal of whoever brought the information. Among the causes, they list overload and urgency [@aghion1997, p. 1-3].

Read the challenge in the first pass through that lens. Rute takes 11 days at the median. Two things can happen. Either the requests wait, or she starts saying yes without reading so that the queue moves. In the second case the organisation chart stays the same, and the person deciding is Célio. The number of days improves, and the control is over. **A quick reply may be good news or the end of the role**, and the delay alone does not say which. The general discussion of authority is in [aula:quemdecide].

## We predict that five answers say something, and they say little
Rute's five delays were 12, 9, 15, 2 and 11 days. Four above the agreement look like proof. Suppose the true middle value, across all her requests, were exactly 3 days. Each answer would have an even chance of going past 3. Four or more out of five would happen this often:

$$ \Pr[X \ge 4] = \frac{\binom{5}{4} + \binom{5}{5}}{2^5} = \frac{6}{32} \approx 0.19 $$

Almost once in five, by chance. What the data supports more firmly is the interval between the smallest and the largest answer: the true median lies between 2 and 15 days with about 94% confidence, because it would fall outside only if all five landed on the same side, which has a chance of $2/32$. It is a wide interval.

The first pass was right to say that five cases give a signal. The question to Rute about hours set aside is worth asking for that reason: it costs a conversation and accuses nobody on the strength of five numbers.

## We predict that the record will tell the story, and it tells the tidy version
Go back to the record from the holiday. “Everything seems in order”, says the first pass, and anyone reading months later has to notice that the three names are the same. Many people predict that an audit would catch it at once. It would, if somebody were looking for matching names. Those who check usually look for **empty fields**, and there were none.

Run the test before trusting your record: delete the status column and ask a colleague to say, from the rest alone, which authorisations she would give. Where she cannot decide, the record kept the decision and lost the reason. That is why this lesson's form has a “why yes” field.

## We predict that separating duties means distrusting people
When the credit union says that Davi may not authorise his own request, many people hear “we do not trust Davi”. The next part shows a calculation in which Davi is honest, competent and well-meaning, and still gets it wrong, in a predictable direction. The rule corrects a position, and not a character.

# rodar
## A request is a list of questions, and each question has an address
The morning of the three requests follows a procedure that can be written down. Call $Q$ the set of the lesson's questions: who uses it and what for ($q_1$), until when it exists ($q_2$), what goes in now ($q_3$). Each request $p$ opens a subset $Q(p)$. A table $d$ says who answers each question. The request is ready when every open question has an answer, and $q_3$ comes last.

The order matters. If Davi puts the task into the week before Rute's answer, the finished work becomes an argument: “it is ready, all that is left is to release it”. So $q_1$ comes before $q_3$ whenever it is open.

The test that opens $q_1$ fits in a sentence: **does it change who sees, what they see, what for, or for how long?** If any of the four changes, the question is Rute's. The district column in the first pass went through because all four stayed the same. With one detail to check: district added to income and age may point to one person. “The same departments” covers who sees. “What they see” did change. Davi did well to send the message.

## An honest Davi still gets it wrong, and always on the same side
Here is the promised model. Every request has a **value** $v$ to the credit union and an **expected harm** $h$ to the people on the other side of the data. The right thing would be to approve when $v > h$.

Davi feels the value in full: the delivery is his, and so is the praise. He feels the harm in part, because it falls on members he does not know and shows up months later. Write $\alpha h$, with $\alpha$ between 0 and 1. Rute is in the reverse position. She feels the harm in full, because she is the one who will be called to explain, and the value in part, $\beta v$.

::: teorema Each position has its own error
Davi, deciding alone, errs only by approving what he should refuse, in the cases where $\alpha h < v < h$. Rute, deciding alone, errs only by refusing what she should approve, in the cases where $h < v < h/\beta$.
:::
::: demonstracao
Davi approves when $v > \alpha h$. If the right answer is to approve, $v > h \ge \alpha h$, and he approves: no error. If the right answer is to refuse, $v \le h$, he errs when $v > \alpha h$ all the same. Rute approves when $\beta v > h$, that is, $v > h/\beta$. If the right answer is to refuse, $v \le h \le h/\beta$, and she refuses: no error. If the right answer is to approve, $v > h$, she errs when $v \le h/\beta$.
:::

Nobody lied, nobody was lazy. The position tilts the scales.

The honest consequence bothers both sides. **Separating duties does not remove error. It swaps one type for the other.** With $v$ and $h$ drawn between 0 and 1 and $\alpha = \beta = 0.25$, Davi alone wrongly approves 37.5% of requests, and Rute alone wrongly refuses 37.5%. The symmetry is perfect. Anyone who sells separation as pure gain is hiding the second half.

So why separate? For two reasons that are not symmetrical. The first is who pays: Davi's error falls on members who are not in the room, and Rute's falls on Célio, who is there and can insist. The second is the way back: a wrong refusal is corrected the following week; an exposure is not.

And what reduces Rute's error? Raising $\beta$, that is, letting her **see the value**. With $\beta$ at 0.5, wrong refusals fall to 25%. That is what happens in the conversation of the first pass. “What for?” informs Rute about $v$. “Do you need the exact figure?” lowers $h$, because an income band exposes less. The two questions are worth more than the rule.

```svg alt="Square with harm on the horizontal and value on the vertical; the diagonal is the right line; above it, a blue band where Rute refuses what was good; below it, a red band where Davi approves what harms" legenda="Above the diagonal, the right answer is to approve. Below it, to refuse. The coloured bands are the errors of each position, with weights of 0.25."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="70" y="40" width="210" height="210" fill="#17202c"/><path d="M70 250L280 40L280 197.5z" fill="#fb8b8b" fill-opacity=".75"/><path d="M70 250L280 40L122.5 40z" fill="#6aaeff" fill-opacity=".75"/><path d="M70 250L280 40" stroke="#facc15" stroke-width="3"/><path d="M70 40V250H280" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="175.0" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">harm to people</text><text x="54" y="145.0" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 54 145.0)">value to the co-operative</text><text x="183" y="62" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">Rute refuses</text><text x="183" y="79" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">what was good</text><text x="225" y="162" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">Davi approves</text><text x="225" y="179" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">what harms</text><text x="290" y="58" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">the right</text><text x="290" y="77" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">line</text><text x="290" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">v = h</text><text x="200" y="304" font-size="15" text-anchor="middle" fill="#e6edf3">Each position errs to one side.</text></svg>
```

::: limite What the model leaves out
Value and harm are not numbers anyone can read, and the uniform draws are a choice of convenience. The model proves a direction, and not a percentage for your organisation. It also assumes that Rute answers for the harm. If nobody ever asks her anything, $\alpha$ and $\beta$ change places, and the data owner starts to err like Davi.
:::

## How many people the rule requires
“Whoever asks does not authorise” has a staffing cost that can be worked out before the holidays.

::: teorema The minimum size of the list of authorisers
Let $A$ be the list of people who may authorise, and suppose any of them may also make requests. For every request to have someone to authorise it even with $s$ people from the list absent, it is necessary and sufficient for $A$ to have at least $s + 2$ people. If those on the list never make requests, $s + 1$ are necessary and sufficient.
:::
::: demonstracao
**Sufficiency.** With $s + 2$ people and $s$ absent, at least two are left. The person asking is at most one of them. Someone remains. **Necessity.** With $s + 1$ people, choose one, $x$, and suppose the other $s$ absent. If $x$ asks, nobody can authorise. In the second case, whoever asks is outside the list: with $s+1$ and $s$ absent one is left, and with $s$ people all of them may be missing.
:::

Apply it to Rute's holiday. We want to survive one absence, $s = 1$, and Davi, who is on the list, also makes requests. Three people are needed: Rute, Davi and Lia. With Rute away, Davi asks and Lia authorises. That is what the repair in the first pass set up. If Lia falls ill in the same period, there are two absences, the minimum rises to four, and Davi's request stops. **Stopping is the right behaviour**: the rule prefers a wait to self-approval.

There is a second design, and a cheaper one. If Davi leaves the list, two people, Rute and Lia, are enough to survive one absence. In a team of five, taking Davi off the list is often better than looking for a fourth authoriser.

Ninghui Li, Qihua Wang and Mahesh Tripunitara gave this concern a name: **resiliency policies**, which require that the work can still be done when some people are missing. They noted that research on access control had looked almost only at who should **not** get in, and hardly at all at who needs to be able to get in [@li2009, p. 2]. They also showed that, with many permissions and crossing rules, checking whether an organisation survives the absences is a computationally hard problem [@li2009, p. 3]. The credit union escapes this because it has a single permission. A bank with thousands does not.

```svg alt="Above, a list with Rute on leave and Davi asking: the request stops. Below, a list with Rute, Davi and Lia: Davi asks and Lia approves" legenda="To survive one absence when approvers also ask, the list needs three names: s + 2, with s = 1."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="146" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="26" y="36" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">A list of two people</text><circle cx="80" cy="58" r="12" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M61 102q0-28 19-28t19 28z" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><text x="80" y="122" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">Rute</text><text x="80" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">on leave</text><circle cx="200" cy="58" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><path d="M181 102q0-28 19-28t19 28z" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="122" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Davi</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">asks</text><text x="318" y="78" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">stop</text><text x="318" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">nobody approves</text><rect x="12" y="170" width="376" height="146" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="194" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">A list of three people</text><circle cx="70" cy="216" r="12" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><path d="M51 260q0-28 19-28t19 28z" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="4 4"/><text x="70" y="280" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">Rute</text><text x="70" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">on leave</text><circle cx="200" cy="216" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><path d="M181 260q0-28 19-28t19 28z" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="280" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Davi</text><text x="200" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">asks</text><circle cx="330" cy="216" r="12" fill="#facc15" stroke="#facc15" stroke-width="2.5"/><path d="M311 260q0-28 19-28t19 28z" fill="#facc15" stroke="#facc15" stroke-width="2.5"/><text x="330" y="280" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Lia</text><text x="330" y="300" font-size="15" text-anchor="middle" fill="#a9b7c6">approves</text><path d="M226 232H296" stroke="#94a3b8" stroke-width="2.5"/><path d="M304 232l-11 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M226 232H298"/></circle></svg>
```

## A three-day deadline needs slack, and slack vanishes suddenly
It remains to understand the 11 days. Suppose each of Rute's answers takes an hour on average, and that she sets aside five hours a week. Requests arrive with no appointment. Queueing theory gives the average time to a reply as demand $\lambda$ approaches capacity $\mu$, with arrivals and durations that vary in the plainest way:

$$ T = \frac{1}{\mu - \lambda} $$

| Requests a week | Use of the hours set aside | Average time | Answered within 3 days |
|---|---|---|---|
| 2.5 | 50% | 2 working days | 78% |
| 4 | 80% | 5 working days | 45% |
| 4.5 | 90% | 10 working days | 26% |
| 4.5, with Lia setting aside another 5 hours | 45% each | 1.3 working days | 92% |

```svg alt="Four bars: 2 days with 2.5 requests a week, 5 with 4, 10 with 4.5, and 1.3 with 4.5 requests and two people; a line marks 3 days" legenda="From 4 to 4.5 requests the wait doubles. The second person, in the last bar, brings the wait to less than half of what was agreed. Invented numbers."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">average time to a reply, in working days</text><text x="14" y="53" font-size="15" text-anchor="start" fill="#e6edf3">2.5 requests a week</text><rect x="14" y="59" width="48" height="20" rx="4" fill="#34d399"/><text x="70" y="75" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2</text><text x="14" y="107" font-size="15" text-anchor="start" fill="#e6edf3">4 requests a week</text><rect x="14" y="113" width="120" height="20" rx="4" fill="#facc15"/><text x="142" y="129" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">5</text><text x="14" y="161" font-size="15" text-anchor="start" fill="#e6edf3">4.5 requests a week</text><rect x="14" y="167" width="240" height="20" rx="4" fill="#fb8b8b"/><text x="262" y="183" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">10</text><text x="14" y="215" font-size="15" text-anchor="start" fill="#e6edf3">4.5 requests, with Lia every week</text><rect x="14" y="221" width="31" height="20" rx="4" fill="#34d399"/><text x="53.2" y="237" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1.3</text><path d="M86 55v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 109v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 163v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 217v28" stroke="#e6edf3" stroke-width="2.5"/><path d="M86 256v8" stroke="#e6edf3" stroke-width="2.5"/><text x="92" y="276" font-size="15" text-anchor="start" fill="#e6edf3">agreed: 3 days</text></svg>
```

Rute did not get slower between the first row and the third. She works the same. What changed was the slack. From 4 to 4.5 requests, a rise of 12%, the wait doubles.

The last row is the strongest argument for a permanent stand-in, and not only during holidays. The second person does not halve the wait: she divides it by eight. And when Lia answers every week, she reaches Rute's holiday knowing how to say no with confidence, which was the risk pointed out in the first pass.

The numbers are invented and the model is the plainest there is. It assumes that nobody jumps the queue and that Rute works through it at the same pace every day. The relation between queue, arrivals and time, without those assumptions, is in [aula:littleproc].

## An outside reader with ten cases drawn at random
Who checks Rute? Reading every authorisation takes time the credit union does not have. Drawing a few costs little, and it is possible to know what the draw catches.

Suppose there were 40 authorisations in the quarter, 4 of which have a vague purpose or the same person asking and authorising. A reader draws $n$ without repetition. The chance of finding at least one of the four is:

$$ 1 - \frac{\binom{36}{n}}{\binom{40}{n}} $$

| Authorisations read | Chance of finding at least one, if 4 are faulty | If only 1 is |
|---|---|---|
| 5 | 43% | 13% |
| 10 | 70% | 25% |
| 15 | 86% | 38% |

Ten readings of five minutes catch a bad habit in 70% of quarters, and hardly ever catch an isolated case. That is the right use of a sample: finding **patterns**. The isolated and serious case needs the other defence, the form that prevents it.

The reader cannot be Rute, or Lia, or Davi. Someone from internal audit or from the next branch will do. And the draw has to be a draw: if Rute chooses the ten, the sum does not hold.

::: experimento Try it with your last twenty access requests
For each one, note the date of the request, the date of the reply, who asked, who authorised, the written purpose and whether what was given is smaller than what was asked. Four sums: the median in days; in how many the person who asked and the person who authorised are the same; in how many the purpose fits in a sentence a data subject would understand; and the proportion in which the reply made the request smaller. The last one is the best sign that somebody is reading.
:::

# linhas
## Twelve requests and the question each one opens
The procedure in the previous part becomes concrete with cases. All of them come from the fictional credit union. The middle column is the one that usually gets skipped.

| Request | What changes | Who answers first |
|---|---|---|
| Collections wants income to review instalments | Who sees and what for | Rute |
| Credit, which already uses income, wants to use it to sell insurance | What for | Rute |
| Credit wants to keep its access for another year | For how long | Rute |
| Same use, now with the date of birth | What they see | Rute |
| Correct incomes typed with an extra zero | Nothing in the use; the figure becomes right | The steward; the order is Davi's |
| Refresh the table every hour | Nothing in the use | Davi, as product owner |
| Create a new product with average income by district | What exists, and perhaps the use | Davi, as manager; then Rute |
| Retire version 1 | Until when | Davi, as manager |
| Copy the table to test a system | Who sees and what for | Rute; the first option is fictional data |
| A member asks for her own income to be corrected | It is the data subject's right | The data protection officer receives it; Rute makes sure it is answered |
| Internal audit wants to see everything for a month | Who sees, on the basis of another rule | Rute checks the basis and records it; she does not judge the merits |
| A judge asks for one person's data | Legal duty | The legal team; Rute is informed |

Three rows teach more than the others. The second shows that the same team, with the same access, needs a new answer when the purpose changes. The ninth is the most forgotten: a copy for testing is a use. And the last two show that there are requests Rute has no power to refuse. A role that is well described says that too.

## “What for?” has five fields
In the first pass, Rute's authorisation came out with an income band, a purpose, a deadline and a reason. Written in full, it fits in five fields, and each one prevents a known drift.

| Field | Filled-in example | Drift it prevents |
|---|---|---|
| Who | Collections team, five named people | “The whole department”, which grows by itself |
| What | Income band, in five bands | The exact figure for convenience |
| What for | To offer smaller instalments to people whose income has dropped | “Departmental use”, which covers everything |
| Until when | 90 days, with a notice on day 75 | The access nobody remembers to remove |
| Why yes | The band is enough; the use favours the member | The stamp without reading |

Two fields deserve a note. **What for** has to be narrow enough for someone to be able to say “this is not covered”. Purpose as a principle of the law, with the requirement that it be legitimate, specific and made known to the person, is in [aula:lgpd]. **Why yes** looks like bureaucracy and is the part that trains the stand-in: Lia learns to decide by reading Rute's reasons.

::: exemplo Rute's reply to Célio, in full
“Célio, I have authorised the **income band** of members with open instalments, for the five people on your team who review agreements. It is for offering smaller instalments to people whose income has dropped, and for nothing else: using the band to decide whom to chase first is another question, and I would like to hear it beforehand. It is valid for 90 days. On day 75, tell me how many agreements changed. If the band does not do in some case, ring me; do not ask anyone else for the spreadsheet. The date on which Davi opens the access is up to him.”

The text does three things that an “approved” does not. It says what is **not** covered, with an example close to the temptation. It asks for news of the result, which gives Rute information about value. And it leaves the order of work to Davi.
:::

One field is missing from almost every form: **what was refused or reduced**. “They asked for the exact figure; the band was given.” Without it, the next team asks for the exact figure again, and nobody knows there has already been a conversation.

## Rute's seven questions, in the order in which they help
A good interview about a request starts with the problem and reaches the data last. The order is this lesson's proposal.

1. **Which decision changes with this data?** If none does, the request is not ready yet.
2. **What do you do today without it?** It shows the size of the gain and, sometimes, a copy that already exists.
3. **What is the smallest version that works?** A band, a count, a yes or no, a sample.
4. **Whose data is this, and what would that person expect?** A member who gave her income to apply for credit imagines it will be used for what?
5. **Who exactly will open it?** Names, or a group with an owner, and not “the department”.
6. **What happens on the day this leaks?** Who is told, and who suffers.
7. **When can we switch it off?** A date, or the event that ends the use.

The second question deserves patience. It is common to discover there that the department has been using the data for months, from an old file. Punishing whoever told you guarantees that nobody else will. Rute gains more by putting the use in order and closing the copy.

The fourth is the only one in which the data subject enters the conversation. If the answer is “she would be surprised”, stop. There may be a legal basis and it may still be a bad idea. A credit union lives on the trust of those who own it, in the shareholding sense of the word.

## Four sets of rules that have already made this separation
The rule that whoever decides the use should not be the one who checks the use was not born in data teams. Four texts, from different places, write it in their own words. It is worth reading what each requires, because the differences help you design your own case.

**The Brazilian regulation on the data protection officer.** Resolution 18 of the ANPD, from July 2024, deals with a role different from Rute's, and solves the same problems. During absences, the function is carried out by a **formally designated** substitute, and the absence of the holder may not become an obstacle for people [@anpd18, art. 4]. The organisation must provide the necessary means, including staff [@anpd18, art. 10]. The officer may combine functions if she can manage all of them and there is no conflict of interest [@anpd18, art. 19]. And the conflict may appear precisely when she combines the task with strategic decisions about the processing of the data [@anpd18, art. 19, § 1]. Change the names and there is the picture of the holiday: a substitute, time set aside, combination allowed within limits.

**The European court.** In February 2023, the Court of Justice of the European Union examined the case of a data protection officer who also chaired the company's works council. The answer: there is a conflict when the other function leads him to determine the objectives and methods of the processing, because it would fall to him, independently, to review those choices. Whether there is a conflict in a particular case is decided by looking at how the organisation is structured [@xfab2023, paragraphs 44 to 46]. The court did not forbid combining roles. It forbade combining the decision with its review.

**The guardian in English health services.** Since the 1990s, health organisations in England have named a person who watches over the use of patients' confidential information. The official guidance of 2021 counted more than 22,000. It recommends considering a deputy and, where that is impractical, someone experienced to cover annual leave [@ndg2021, p. 9]. It recommends dedicated time and a written record of the reasons [@ndg2021, p. 13]. And it says that, as a rule, the guardian should not be the same person who answers for information risk, because of the possible conflict [@ndg2021, p. 11]. One trait is missing from corporate models: the seventh principle of the role states that the duty to share, when it helps to care for the person, is as important as the duty to protect [@ndg2021, p. 10]. The guardian can go wrong by saying no.

**The Brazilian banking regulator.** The credit union is an institution authorised by the Central Bank, and the internal control rules apply to it. Resolution 4,968 of the National Monetary Council asks for controls that deal with the segregation of duties, so as to avoid conflicts of interest, and with the independent identification and monitoring of areas where a conflict is possible [@cmn4968, art. 5, III]. Add the duty of secrecy over operations and services, which Complementary Law 105 expressly extends to credit co-operatives [@lc105, art. 1]. Whether the income in the table is covered by that secrecy, and in which internal uses, is a question for the credit union's lawyers. The point for Davi is another: in his institution, separating request and authorisation may be a requirement, and not only a good idea.

| | Officer (Brazil) | Officer (European Union) | Guardian (England) | Internal control (CMN) |
|---|---|---|---|---|
| May combine roles? | Yes, without conflict | Yes, without conflict | Yes, with care | Duties segregated |
| Substitute | Compulsory and formal | Not the subject of the case | Recommended | Not the subject of the article |
| Decides or advises? | Advises | Monitors and advises | Advises; in practice, sometimes decides | Requires a separate person to check |
| What it does not do | Does not answer for compliance in the organisation's place | Does not set the purposes | Does not replace the officer | Does not name the posts |

None of the four uses the expression “data owner”. Rute is a management role, designed by the credit union. The rules serve as a source for the design and as a limit, and not as a definition.

## Who may combine what
The first pass left Davi with two roles and took the third away from him. The general reasoning fits in a table. Read each combination asking whether one function **checks** the other.

| Combining | Problem | Allowed? |
|---|---|---|
| Product manager and product owner | The long term loses to the week | Yes, naming the hat out loud |
| Data owner and steward | Whoever defines also corrects | Yes, in a small team, with a history of changes |
| Data owner and product manager | Authorises the use that makes the product grow | Only if she never authorises her own request or her product's |
| Data owner and whoever turns the key in the system | Decides and executes without leaving a trace | Only with a log that someone else reads |
| Data owner and data protection officer | Advice turns into authorisation | Avoid it; ask for legal analysis of the case |
| Whoever asks and whoever authorises | Nobody asks “what for?” | No |
| Whoever authorises and whoever audits the authorisations | Checks their own work | No |

Notice that the problem in the first row is one of attention, and in the sixth, one of control. They are different faults. The first is solved with a diary. The second is not solved with goodwill.

## Where the rule lives: in the form, in the log and in the calendar
In 1987, David Clark and David Wilson brought **separation of duties** from accounting to computing. The classic example is a purchase: one person asks, another issues the order, another receives the goods and another authorises the payment. To commit fraud, they would have to agree with each other. A technical workshop discussed the proposal that same year, and the report, published by the United States standards institute, has a useful scale [@nist1989]. The weakest form of separation is two people doing the same thing. The strongest gives the parts to people with very different motives and abilities [@nist1989]. The pair of Rute and Davi is strong by that criterion: she answers for the use, he for the delivery. Two people from Davi's team, one asking and the other authorising, would be weak, even if the rule were met on paper.

Three places hold the rule up when the week gets tight:

1. **The form** removes from the list of authorisers the name of whoever filled it in and of whoever benefits. The second part is the one that is missing. Davi asked “on behalf of collections”; if Célio authorised, a naive form would accept it.
2. **The log** keeps the five fields and does not let anyone edit the past. A correction is a new line.
3. **The calendar** ends the access on the agreed day, without relying on anyone's memory. A deadline that needs memory is an intention.

## Data that is born from other data
Davi creates “average income by district”. Who owns it? The quick answers go wrong in both directions. “It is Rute's, because it came from income” gives her power over everything that once touched the table. “It is Davi's, because he built it” launders the data: adding up a column would be enough to escape the question.

The British model proposes a path. When data from different sources is merged or passes through a platform, the source owner agrees the **conditions**: whether accountability is transferred or retained, how access will be managed and which decisions others may take on her behalf [@gds2026, section 7]. At the credit union, this becomes one clause per product:

- Rute accepts the average by district, for planning branches, with at least 30 people in each district.
- Below 30, the row does not come out. In a district with two members, the average reveals each one to the other.
- Within those conditions, Davi decides alone who uses it.
- Outside them, the question goes back to Rute.

The number 30 is an example, and not a safe threshold. The choice needs someone who knows the technique. What the clause teaches is the shape: the owner does not approve each use of the derived data, she approves the **space** in which others decide. That is how the role grows without becoming a queue.

## The size of the brake depends on what is on the track
Asking Rute for the same attention to a list of bank holidays and to members' income spends her time where it is not needed. Separation can have three intensities, agreed once and written next to each table.

| If an error | Example | Who decides a new use | Deadline |
|---|---|---|---|
| Hurts nobody | Bank holidays, branch addresses | The product manager, alone | On the spot |
| Hurts a little and can be undone | Counts by district, within the conditions | The manager, and Rute reads a sample | One day |
| Hurts and cannot be undone | Income, debts, health | Rute or Lia, before the access | Three working days |

The classification has to look at the **combination**. District, age and occupation, apart, stay in the second row. Together, in a small district, they describe one person, and the set moves up to the third.

**The fast track** looks after urgency without leaving the door open. It applies when waiting causes harm to somebody, such as the member who misses the deadline of an agreement. Whoever is on duty releases the minimum, for one day, and writes why. On the next working day, Rute or Lia confirms or switches it off. Every use of the fast track appears in the quarterly report.

Two signs tell you whether the design is healthy. If the fast track is never used, perhaps nobody knows it exists. If it passes one request in ten, the normal deadline is too long for the real work, and the exception has become the rule. The limit of one in ten is this lesson's proposal.

## When Rute says no and Davi disagrees
The owner's role exists only if “no” counts, and is legitimate only if it can be reviewed. A path of four steps, with a deadline at each one:

1. **Reduce.** Fewer columns, a band instead of a figure, fewer people, less time. It settles most cases.
2. **Try it out.** Thirty days, with an account at the end of what the data changed.
3. **Write the disagreement down.** Davi records what the credit union loses with the refusal. Rute records the harm she wants to avoid. One page, both sides.
4. **Go up.** One person above the two decides within five days, with the page in hand. The data protection officer gives an opinion when personal data is involved. The decision and the name go on record.

The fourth step needs a rule that protects Rute: **whoever decides from above becomes the one who answers for the use**. If the board releases what Rute refused, the board signs. Without that, the ladder becomes a way of using her name.

And one that protects Célio: silence is not an answer. After three working days, the request goes to Lia. Approving for lack of a reply would be absurd. Leaving it idle without a word is a decision too, with nobody to sign it.

## A half-day handover, well spent
The first pass recommended Lia, with three old requests. This is the plan for the morning.

| Time | Content | Why |
|---|---|---|
| 40 min | Three settled requests: a yes, a no, a “yes, but smaller” | Teaches the criterion, and not the rule |
| 40 min | Lia decides two old requests without knowing the answer; they compare | Shows where the two diverge |
| 20 min | What Lia does not decide alone, and whom she rings | Removes the fear that leads to refusing everything |
| 20 min | Requests on the way: who is asking, what the pressure is | Avoids the first surprise |
| 10 min | Where the form, the log and the expiring deadlines are | The trivial thing that stops a week |

The second block is the most valuable. If the two diverge in one case out of two, Rute's criterion lives in her head, and the credit union has found that out. When Rute comes back, they read together what Lia decided. What Lia did differently may be a mistake. It may also be better.

## Ninety days to get from a name to a habit
An organisation that has never had a data owner does not need a programme. It needs one dataset and three months. The plan is this lesson's proposal, and starts where it hurts.

**Weeks 1 and 2: one dataset.** Choose the one in which an error would hurt someone most. List who has access today, taken from the system, and not from memory. The list is usually longer than expected, and the surprise does more for the project than any presentation.

**Weeks 3 and 4: a name, with hours.** The board names the owner and the stand-in in writing, with time set aside in the diary and the right to refuse. Without those three things, stop here.

**Weeks 5 to 8: new requests by the new path.** Only the new ones. Five fields, three days, a log open to the departments. The owner talks to every person who asks. Touching the old access at the same time drowns the role in its first week.

**Weeks 9 to 11: the old ones, in batches.** Each department says what it uses its access for. What nobody defends is switched off with ten days' notice, and switched back on the same day if it is missed. Being able to switch it back on removes the fear of answering.

**Week 12: account for it.** One page for the board and the departments: requests, median days, how many were reduced, how many old accesses fell, one case in which the data helped someone and one in which the answer was no. Decide together whether the next dataset comes in.

The most common mistake is to start with a ten-page policy. The second is to start with all the data. Both put off the day when somebody has to say no for the first time, and that is the day the role begins to exist.

## A charter for the three roles
All of this fits on one sheet, read in two minutes and reviewed once a year.

| | Data owner | Product manager | Product owner |
|---|---|---|---|
| Person and stand-in | Rute; Lia | Davi; Elisa | Davi; Tomé |
| Decides | Use, purpose, retention, conditions for derived data | What exists, changes and ends | The order of work |
| Does not decide | The team's priorities | A new use of personal data | A new use; the end of the product |
| Time to reply | 3 working days | 5 working days | At the next planning session |
| Time set aside | 5 hours a week | 4 hours a week | Half the week |
| Always consults | The data protection officer, on new uses of personal data | Those who use the product | The team |
| Accounts to | The board, every quarter | The board, every quarter | The user departments |
| Stops being valid if | More than 5 requests a week | More than 6 products | Two teams |

The last two rows are the ones missing from almost every role charter. The one before last says to whom the owner answers: a role that calls everyone to account and accounts to nobody is another form of pseudo-ownership. The last says when the sheet expires, so that change does not depend on somebody complaining.

# quebre
## Barings: the same person traded and kept the books
The most cited case of combined duties happened in an English bank more than 230 years old, in 1995. At the Singapore subsidiary, the same person headed the desk that traded and the section that recorded and settled the trades. The person traded without authority, hid the losses in an account and falsified records. The bank collapsed [@rba1995].

The detail that serves Rute and Davi lies a year earlier. In 1994, internal audit recommended taking responsibility for the records away from that person. The Chancellor of the Exchequer told Parliament that the bank did not carry out the recommendation [@hansard1995]. The supervisory board concluded that the cause was not the complexity of the products, and summed it up in one lesson: separating duties is fundamental to any system of control [@rba1995].

Three parallels, in moderation. **Somebody gave warning**, and the warning cost money and a quarrel. **The profit looked splendid**, and nobody asks too many questions when the result pleases. **Supervision was ambiguous**: the person reported to different managers, and none of them felt responsible. Replace profit with “fast delivery” and the picture fits any data team.

::: limite Where the parallel ends
At the bank there was deliberate concealment. In the record from Rute's holiday, nobody acted in bad faith. Separation of duties was born against fraud, and in the life of a data team it serves far more against distraction and haste. Treating Davi as a suspect would be learning the wrong lesson.
:::

## Royal Free and DeepMind: the stated purpose was not the purpose under way
In 2015, a public hospital in London began passing identifiable patient data to a technology company, to develop an alert application for kidney injury. The hospital admitted about 1.6 million patients a year, and the history sent went back to 2010, according to the study by Julia Powles and Hal Hodson [@powles2017].

There was a signed agreement. There was a person in charge of information governance, who signed it for the hospital. There was a security assessment. On Rute's form, nearly every field would have been filled in. What failed was the **what for**. The hospital stated that the use was direct care of patients. The National Data Guardian replied that the application was still being tested and was not used to care for anyone; therefore that basis did not serve. She also pointed out that patients had not been told and that the impact assessment should have come at the start [@ndg2016]. In July 2017, the data protection authority closed its investigation, and the guardian restated her position [@ndg2017].

The case separates two things that haste joins together: the **future** purpose of the product and the **present** purpose of the use. The application wanted to care for people. In that month, the data served to test software. Rute's question has to be asked in the present: what will this data be used for **next week**?

It also carries a lesson about quantity. The alert mattered to those at risk of kidney injury. The data was about far more people. “Do you need the exact figure?” has a sister: “do you need everybody?”.

::: limite How to read this source
Powles and Hodson are critics of the agreement, and part of the reporting first appeared in the magazine where Hodson worked. The company contested the article in the same scientific journal, and the two replied. The statements about the legal basis here come from the letter and the note by the National Data Guardian.
:::

## The combination that builds up over time
Combining duties does not require two posts on the same day. Lujo Bauer and colleagues recall a French bank that reported a loss of 7.2 billion dollars in 2008: the person had moved from the area that monitored the trades to the desk that made them, and the old access was not removed [@bauer2009, p. 899]. Nobody authorised the combination. It formed by itself.

In data teams, this is routine. The analyst who looked after member records moves to collections and goes on seeing the member records. The rule “whoever asks does not authorise” looks at the request, and here there was no request. The control that catches this case is another one: **every change of job reopens the person's access**, and the owner of each dataset confirms or removes it. There is no need to wait for an annual review.

The same group interviewed thirteen people who manage access to buildings and files in five organisations. Two findings speak to the credit union. Those who set the policy and those who apply it in the system are usually different people, and the biggest problem for those who apply it is knowing what should change and when [@bauer2009, p. 901-902]. And the four people who commented on the idea of two independent groups in charge of the same resource thought it a bad one: nobody wants to be blamed for a change they did not make [@bauer2009, p. 902]. That is an argument against giving the same power to Rute **and** Lia at once with no rule. The stand-in works when the two share the log and a criterion, and when it is known who answered each request.

::: limite Who was heard
They are thirteen people, in universities and non-profit organisations, and most of them looked after doors and cards. The authors warn that large companies may have other problems [@bauer2009, p. 901].
:::

## The role that says no to protect itself
The model in the earlier part predicted that Rute, alone, errs by refusing. Brazil's federal guide describes that error in the public service: data is unavailable because the person who looks after it acts as a proprietor, is short-sighted about its usefulness outside their own area or gains nothing from sharing [@cartilha2026, p. 16].

The three causes call for different remedies. Those who act as proprietors need to be held to account. Those who do not see the usefulness need to hear from the users. Those who gain nothing from saying yes are responding to an incentive: if a leak costs the job and a refusal costs nothing, refusing is the sensible choice for the person and a bad one for the organisation. Count both things in the quarterly report: permitted uses that gave results, and harms avoided.

One warning sign appears early. When departments start asking for the data “on the side”, the spreadsheet sent by message, the old copy, the person who “has access”, the owner has lost control and still thinks she has it. The first pass drew attention to this when it spoke of the idle request. A refusal with no alternative produces the same effect.

## Naming owners does not create care
Many initiatives begin and end with a list of names. Saumya Munasingha, Heidi Hietala and Nada Elgendy followed a Finnish manufacturer of about 300 people along that path. The starting point was familiar: a considerable amount of time went on finding out who was responsible for a dataset and asking for access, and different departments published different numbers on the same subject [@munasingha2024, p. 3-5]. The project linked each dataset to a person and put the flow of requests into a tool. It is a study of one company, made with it, over five months. It shows that the arrangement is possible, and does not measure whether it lasted.

Nirian Santos compared, in a dissertation at the Catholic University of Brasília, how two Brazilian companies with governance programmes share out decisions about data. The arrangements were quite different from each other, under the same programme name [@santos2016, p. 61]. That is too little to generalise from, and enough to be wary of a ready-made model. Copying another organisation's chart of roles brings the titles and leaves behind the hours, the stand-in and the right to say no.

Three questions separate a role from an ornament: when was the last time this person said no? How many hours of their week are for this? Who answered when they were away?

## Fourteen seconds of silence
“And who owns the special assistance data?”, asks Ravena, principal for data at a fictional airline. It is the record of who needs a wheelchair, a companion, a space for a guide dog. Six people in the room. Fourteen seconds.

“I only use it”, says Gilson, who heads the airports.
“We store it”, says Plínio, from infrastructure.
“Couldn't it be legal?”, somebody asks.
“Put Plínio down for now”, says Teodora, the customer director, looking at the clock.

Nobody there is lazy. The last owner of similar data at the company was a co-ordinator called Everaldo. When a list leaked, it turned out that he had asked, in writing and twice, for access to be cut. Even so, he was the one who gave evidence, alone, at the inquiry. Everyone in the room knows the story, and nobody mentions it.

Refusing, then, is a correct reading of the place. Zhang, Nahrgang, Ashford and DeRue put names to what holds people back before they take on leadership their post does not demand: the risk to **relationships**, the risk to **image** and the **practical** risk of ending up worse off. They followed 454 people in 89 consulting teams on a business degree. When somebody's perception of risk fell over time, their contribution as a leader rose, though not in the same way for the three risks. In teams with more personal conflict, two of them, relationships and image, fell less [@zhang2020]. We read the abstract. They are students in temporary teams, and the owner of data is appointed, and not a volunteer. The study serves here as a list of questions.

Ravena put all three to Gilson, the next day, over a coffee well away from the room.

*“Who will you be fighting with if you accept?”* The managers of six airports, who today send the list by text message to the people who push the chairs. “I'll be the bore who took their list away.”

*“What will people think of you if something goes wrong?”* “That I don't understand data. And I don't.”

*“What do you stand to lose?”* “My job, if it leaks. Look at Everaldo.”

There was a fourth thing, which he said at the door. In May, a passenger spent 50 minutes in a chair, in a corridor, because the list had the wrong date. “That one I remember every week.” Gilson already felt he owned the consequence. What he was refusing was the signature without the means.

**Three proposals reached Teodora.** The first was her own: Plínio, for now. It closes the item today and hands the “what for?” to someone who has never met a passenger. And “for now”, with no date, is one of the names of for ever. The second was to appoint Gilson by decree: he is the right person, and he would accept, with the face of someone being handed a fine. The third came from Gilson himself, on half a page, and Ravena corrected only the order:

- Four hours a week, and he leaves the uniforms committee.
- A named deputy, Anastácia, from the busiest airport.
- The right to cut off an access the same day, without asking leave.
- If he recommends a safeguard and the company decides not to pay for it, **whoever decided signs for the risk**.
- Six months, and then the question returns: does this work, and does it work with him?

The fourth line spent three days on Teodora's desk. She would have to sign, with her own name, for the safeguards she did not fund. She signed. The first signature came quickly: replacing the radios that broadcast names out loud was put off to the following year, and the sheet says by whom. Nobody enjoyed reading it. The project that was waiting for an owner slipped by two weeks, and the uniforms committee chose a fabric Gilson detests.

::: exercicio The conditions of someone who is going to accept
You are asked to be the owner of some data that you use a great deal and control very little. Write: (a) what you fear, one item for each risk (relationships, image, practical); (b) up to five conditions, each tied to a fear; (c) the sentence you would say if only three were accepted. Say which of the five you will not negotiate, and why.
:::
::: solucao
An example: I fear fighting with the branches, so I ask for the director to announce the change, and not me. I fear looking as if I do not understand, so I ask for a technical person two hours a week. I fear answering for what I could not prevent, so I ask for a refused risk to be signed by whoever refused it. The sentence: “with these three, I accept for 90 days and only for new access; for the old, whoever opened it still answers”. The last condition is not up for negotiation, because without it the role serves to choose a culprit before the accident.

**Marking, from 0 to 5.** Names real fears, without belittling themselves or accusing others (1). Ties each condition to a fear (1). Asks for means, such as hours, a deputy and the right to refuse, and not only for support (1). The counter-proposal narrows the scope instead of accepting all or nothing (1). Justifies the non-negotiable condition by its effect on the people in the data, and not only by their own protection (1).
:::

**One step up.** A principal hears the silence as data about the post, and not about the people, and does not fill it with the technology team, who would say yes out of politeness. A director asks a question nobody will ask her: what happened to the last person who accepted? Teodora leaked no list. She read Everaldo's two warnings, replied “we'll see” and let him give evidence alone. The fourteen seconds began there. A public conversation about what the company owed him would do more for the next owners than any new policy.

## In 382 federal bodies, the roles were the start of the conversation
In 2022, Brazil's Federal Court of Accounts assessed how 382 federal public organisations were adapting to the LGPD. The method was self-assessment: a questionnaire with 60 questions, answered by the management itself. The largest share, 58.9%, was at the start of the road [@tcu2022resumo].

The recommendations in the ruling speak this lesson's language. The court asked for contracts with those who process data on an agency's behalf to state roles and responsibilities clearly, and for each party's to be defined when more than one organisation decides. It also asked the ANPD for guidance on the officer's responsibilities, profile and **place in the organisation chart** [@tcu2022, items 9.1.2, 9.1.3 and 9.4.1]. Two years later came Resolution 18, with a substitute, means and conflict of interest.

One request tends to be forgotten. The same ruling recommends **faster** internal procedures and simplified controls for data shared between bodies of the direct administration [@tcu2022, item 9.1.9]. The controllers complained about slowness too. The court saw no contradiction between separating roles and answering quickly, and the credit union can learn from that: the fast track, with rules, is part of the control.

::: limite What self-assessment measures
Those who replied were assessing their own house, in 2022, and the picture may have changed. The number says how the organisations saw themselves. It does not say how many people were reading the requests.
:::

## The cost of separating in a team of five
The most serious criticism of the rule comes from those with few people. One more person in each decision is real time, and the credit union's case shows it: three working days of waiting for a new use.

When the data is not personal, nor secret, nor able to cause harm, put everything in one person's hands and write that down. A table of bank holidays does not need Rute. Keep the separation for where the error falls on someone who is not in the room.

When the data calls for separation and there are no people, there are three honest ways out before giving up: a stand-in from another department, like Lia; checking **afterwards**, with an outsider reading all of the month's authorisations; and an agreement with a similar organisation, in which each checks the other. The English guidance foresees that arrangement, with a guardian shared between small institutions, as long as you ask about time, access to information and conflict [@ndg2021, p. 8-9]. The third way out needs clear care over secrecy, and calls for lawyers.

## Naming the hat out loud helps, and does not undo the interest
The first pass showed Davi announcing: “as product manager, I say this; as product owner, I say that”. It is a good habit. It stops a decision for the week from looking like a decision for the year, and lets someone reply to the right question.

The habit has a limit worth knowing. Announcing the hat informs the listener. It does not change what Davi sees. If the two roles pull the same way, such as delivering fast, changing hats brings no new point of view into the room. The model of the two errors explains it: Davi's $\alpha$ is the same under any hat.

Use the practical rule: **a hat named out loud solves confusion; a different person solves conflict**. Manager and product owner get confused. Whoever asks and whoever authorises are in conflict. Applying one's remedy to the other produces the two known failures: too many people to decide a column, or too few to authorise income.

## Two people can also agree with each other
Separation of duties has had a known limit since it was written down: it stops one person from acting alone, and not two from acting together. In a small team, collusion is rarely bad faith. It is kindness. Rute approves Davi's request because he helped her last week. Davi does not press the point because the two have lunch together.

The report of the workshop on Clark and Wilson's proposal suggests moving people between positions from time to time [@nist1989]. In a credit union, that already happens if Lia answers part of the requests all year round. And an outside reader, once a quarter, with ten authorisations drawn at random, sees what the two have stopped seeing.

## Who loses with this division
**The data subject.** The three roles look after data about her, and none of them represents her. Rute answers for the use to the board. If the question “what would the member say if she read this authorisation?” is not on the form, nobody asks it.

**Rute.** The role hands out the responsibility first and the time later, if at all. When something leaks, there is a name on the sheet. An owner with no hours, no stand-in and no right to refuse is a bumper.

**Those without the right contacts.** Célio knows Davi and asks in the corridor. The clerk at the branch in the countryside knows nobody. The form protects her more than Célio. It is a good argument for taking decisions out of the corridor, including those that would turn out well there.

**Those in a hurry for good reason.** A member in difficulty waits three days for her instalment to be reviewed because collections' access is under analysis. The deadline is short for the credit union and long for her. Plan a fast track, checked the next day, and count how many times it was used.

# agora
## Exercises, from the address of the question to the whole case
::: exercicio 1. Which question is this?
Say which role answers first and why: (a) marketing wants to send a birthday card using the date of birth in the member record; (b) the table is to be refreshed twice a day; (c) the team wants to stop maintaining a report that two people open; (d) the team that already uses income hires a consultancy, which will also use it.
:::
::: solucao
(a) Data owner. The date was given to identify the person; the card is another purpose, however friendly. (b) Product owner: nothing changes in the use. (c) Product manager: it is the end of a product, and the review has a method of its own in [aula:revisaodados]. (d) Data owner. The purpose is the same and **who sees** has changed, to outside the organisation. The contract with the consultancy and the legal team come in too.

Those who get (d) wrong are usually thinking of “the same team”. Count people, and not departments.
:::

::: exercicio 2. The holiday list
A hospital has two people who may authorise new uses of data, and both also make requests. (a) What happens when one goes on holiday and the other needs to ask? (b) How many people does the list need to survive two absences at the same time? (c) Is there a way out without hiring or naming anyone?
:::
::: solucao
(a) The request stops: the only authoriser present is the one asking. (b) By the theorem, $s + 2 = 4$. (c) Yes: decide that those on the list do not make requests, and that somebody else asks on behalf of those departments. With the authorisers out of the asking, it would take three for two absences, and two for one. The cost is finding someone to ask, and that person has to be the one really concerned. If she signs to order, the rule is met on paper and dodged in fact.
:::

::: exercicio 3. Rute's queue
Rute sets aside 5 hours a week, and each answer takes about an hour. 4.5 requests arrive a week. The board proposes three remedies: (a) press Rute for faster replies; (b) double her hours; (c) give Davi the requests for data that is not personal, a third of the total. Use $T = 1/(\mu - \lambda)$ in weeks, with five working days, and make a recommendation.
:::
::: solucao
Today: $1/(5 - 4.5) = 2$ weeks, or 10 working days.

(a) It changes neither $\lambda$ nor $\mu$. What may change is the reading: half-hour answers become stamps. (b) $\mu = 10$: $1/(10 - 4.5) \approx 0.18$ of a week, less than one working day. (c) $\lambda = 3$: $1/(5-3) = 0.5$ of a week, 2.5 working days.

**Recommendation:** (c) first. It meets the three days on average at no new cost, and takes away from Rute questions that did not call for separation. The average hides the slow cases: with $\mu - \lambda = 2$, about 30% of requests would still go past three days, because $e^{-2 \times 0.6} \approx 0.30$. If the deadline is a commitment, add some hours from Lia. Option (a) is the only one that worsens the control while pretending to improve the deadline.
:::

::: exercicio 4. The error of each position
In the lesson's model, with $\alpha = \beta = 0.25$, a request has value 6 and harm 4. (a) What do Davi alone and Rute alone decide? (b) And if the conversation swaps the exact figure for the band, with value 5 and harm 1? (c) What does this say about the best way to reduce wrong refusals?
:::
::: solucao
(a) The right answer is to approve, because $6 > 4$. Davi compares 6 with $0.25 \times 4 = 1$ and approves. Rute compares $0.25 \times 6 = 1.5$ with 4 and refuses: an error. (b) The right answer is still to approve, $5 > 1$. Rute compares $1.25$ with 1 and approves. (c) The smaller request was approved by Rute **without** any change in her criterion. Reducing the harm by design turns a wrong refusal into an agreement. The total value fell from 6 to 5, and the net gain rose from 2 to 4.
:::

::: exercicio 5. Prove or refute
“If every request is authorised by someone other than the person who asked, then nobody can use a dataset without another person having agreed to the purpose.” Is the sentence true?
:::
::: solucao
False. Three counterexamples. **Old access:** the person changed department and kept the permission; there was no request. **New purpose:** the person has access authorised for one thing and uses it for another; the system does not notice. **Authorisation without reading:** there was another person, and she agreed to nothing, she stamped.

The rule guarantees something smaller: no **authorisation** has the person asking and the person authorising under the same name. To come close to the original sentence, three pieces are missing: reopening access when somebody changes job, a deadline that expires by itself, and reading by sample. Even with all three, use for another purpose depends on agreements, training and audit. A rule in the system reaches access, and not intention.
:::

## A qualifying case: the owner who became a bottleneck
::: exercicio 6. The Serra Clara credit union
Serra Clara is a fictional credit union with 90,000 members. Six months ago it named Iracema owner of the registration and income data. She is also the internal controls manager. Facts:

1. In six months, 62 requests for a new use. The median reply takes 9 working days; the agreement is 3.
2. Of the 62, Iracema approved 60. In 41, the “what for” field says “departmental activities”.
3. The product manager, Tarcísio, proposes taking over the owner's role “to speed things up”. His products are late, partly because they are waiting for access.
4. The external auditors asked for the record of authorisations and praised “the existence of the control”.
5. A member complained: she received a loan offer right after updating her income because of a benefit.
6. Iracema's stand-in was named in an email and has never answered a request.

The board wants to decide within a week. Write up to one page: what the numbers say and do not say; what you think of Tarcísio's proposal; who should reply to the member, and what; the new arrangement, with its price and the condition for review.
:::
::: solucao One defensible answer, with comments
**The numbers.** Nine days say that there is a queue. Sixty approvals out of 62 may mean that the requests are good, or that nobody is reading. The “departmental activities” field in 41 of them settles the doubt in favour of the second reading: you cannot agree to a purpose that was not written down. The credit union has the worst of both worlds, the wait **and** the stamp. The auditors' praise shows that the control exists, and not that it works.

**Tarcísio.** His diagnosis is fair, and the remedy is the wrong one. He would be authorising the uses that unblock his own products. The argument against it is not Tarcísio's character, but his position. Use what is right in the proposal: he can decide alone within **conditions** approved by Iracema, for data that does not identify people.

**Iracema.** The combination with internal controls needs a look. If her department checks the authorisations she signs, nobody checks. Either another department reads the quarterly sample, or the owner's role changes hands.

**The member.** The credit union replies, through the data protection officer, with the information Iracema gathers. It is not enough to say that “it was authorised”. You need to know which use read the new income, for what purpose, and whether she had been told of it. If the use was one of the 41, the credit union will not be able to answer, and that is the best proof of the problem. The legal team assesses the basis and the duty of secrecy.

**Arrangement.** The 41 vague requests are rewritten within 30 days; what nobody rewrites loses its access. Data that is not personal leaves the queue. The stand-in starts answering a third of the requests every week, with hours set aside. A form with five fields and no “departmental activities”. Ten authorisations drawn each quarter, read by internal audit. **Price:** a worse month before it improves, and departments that will discover they do not know why they have access. **Review:** in 90 days, with three measures: median days, proportion of replies that made the request smaller, and purposes a member would understand.

**Another answer that stands up:** splitting the role by domain, with one owner for registration and another for income, close to the departments. It settles the queue and improves the reading, and it costs two prepared people and common rules between them. It is preferable if the requests in the two domains really are different, which the 62 cases allow you to check.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Numbers | “It is slow” | Links the queue to the lack of hours | Sees the wait and the stamp together, with the 41 as proof |
| Tarcísio | Accepts or accuses | Refuses because of the conflict | Uses the good part, with conditions |
| Iracema | Does not mention the combination | Notes the combination | Separates checking from authorising |
| Member | “It was authorised” | Replies with care | Admits what the credit union does not know |
| Decision | A list of good practices | An arrangement with deadlines | Price, a measured review and an alternative |

## A research project that fits in one semester
**Question.** Does asking “what for?” in an open, narrow field, in place of a list of options, reduce what is requested?

**Method.** In an organisation with an access form, alternate two versions by a draw at each request: purpose chosen from a list, or written in one sentence, with the question “what is the smallest version that works?”. Register the plan beforehand.

**Data.** Number of columns requested and granted; presence of a reduced version; days until the reply; and the score given by two readers, unaware of the version, for how clear the purpose is. Measure the agreement between the two.

**Threats.** The same person may receive both versions and learn. Draw by department, if there are enough departments, or analyse only each person's first request. Those who know they are taking part write better. And a smaller request is not better in itself: check three months later whether the rest had to be requested.

**Ethics.** The records speak of colleagues. Remove names before the analysis, ask the organisation for permission and agree that the result will not be used to assess anyone.

# lembrar
## What is firm and what is a choice
| Statement | Type |
|---|---|
| The list needs $s + 2$ people if those who authorise also ask | Proved here |
| Davi, alone, errs by approving; Rute, alone, by refusing | Proved inside the model, with its assumptions |
| The wait grows fast when the slack runs out | Classic result on queues; the numbers are invented |
| Combined duties made the Barings losses possible | An official board's conclusion about one case |
| Access control works badly in practice | 52 people in four companies; qualitative |
| The data protection officer needs a formal substitute | Brazilian rule in force, read on 28 December 2026 |
| The data owner should have a stand-in | Good practice, by analogy with the rule |
| Three working days | The credit union's choice |

## Debates that go on
::: debate Is an owner really needed?
**For.** Without a name, the unwritten case goes unanswered, and those who need the data look for a shortcut. The British model and the research by Fadler and Legner start from there.

**Against.** The name attracts pseudo-ownership and creates a bottleneck. Automatic rules, by type of data and purpose, would answer most requests on the spot.

**Where each side is right.** An automatic rule suits the repeated case, and someone has to write it, review it and answer for what it allowed. The person suits the new case. As cases repeat themselves, Rute's work should move from answering requests to writing conditions. If after a year she is answering the same questions, the role has not matured.
:::

::: debate And when the one asking is a program?
An artificial intelligence agent asks for access to income to put together a proposal. Who is “the one asking”? If the answer is the agent, separation of duties loses its meaning: another agent could authorise within milliseconds, and no person would have agreed to anything.

This lesson's position: a program holds none of the three roles. It acts on behalf of somebody, with a name, and the request is that person's. The purpose, the deadline and the limit are hers. If the person cannot say what the agent will do with the income, the “what for?” is missing, and the reply is the same one Rute would give Célio. In this search we did not find a field study comparing arrangements for this case.
:::

## Open questions
::: aberto Does separating the roles improve the use of data, or only the record?
**Why it is open.** The review cited in the first pass asks for more evidence on the effects of governance, and the studies read here describe arrangements in a few companies.
**How to investigate.** Compare departments of the same organisation that adopted the arrangement on different dates. Measure uses with a known result, incidents and parallel copies.
**Threat.** The best-organised departments adopt it first.
**What would change this lesson's conclusion.** If parallel copies grow after the separation, the arrangement is pushing the risk to where nobody sees it.
:::

::: aberto How can you tell whether an authorisation was read?
**Why it is open.** The time to reply does not tell reading from stamping, and nor does the proportion of refusals: the requests may all be good.
**How to investigate.** Insert, with the leadership's knowledge, a few requests with a visible fault, such as a purpose that contradicts the columns. Measure how many come back with a question.
**Threat.** A surprise test breaks trust if it is used to punish. Announce that it exists and give the result to the owner, and not to her manager.
**What would change the conclusion.** If those with many hours also let them through, the problem is the form, and not the workload.
:::

::: aberto What place can the data subject have in the decision?
**Why it is open.** Hummel and colleagues read the claim to possession as a call for participation and recognition [@hummel2020]. The internal roles described in this lesson offer neither.
**How to investigate.** In a credit union, draw members at random to read, each quarter, the purposes authorised, without anyone's data, and say which ones surprise them. Compare with the owners' opinion.
**Threat.** Those who agree to take part tend to be more interested in the subject than the others.
**What would change the conclusion.** If the surprises are many, Rute's question 4 is being answered by guesswork.
:::

## For Monday
Choose your team's most sensitive dataset and answer, in writing, in fifteen minutes:

1. Who decides whether a new use is allowed? Write a name.
2. Who answers when that person is away? Have they ever answered a request?
3. How many hours a week are set aside for this?
4. In the last access granted, are the person who asked and the person who authorised different?
5. Does the purpose of that access fit in a sentence the data subject would understand?
6. Which access expires this month, and who will switch it off?

If the first answer takes more than a minute, start there.

**When not to use the three roles.** If the data does not speak about people, is not secret and cannot hurt anyone, one person answers the three questions and the team carries on. If there is an emergency with people at risk, use it, record it and justify it afterwards. And if the organisation wants the names on the chart without giving hours, a stand-in and the right to refuse, do not accept the role in silence. Write down what is missing. A title without those three is an invitation to take the blame.
