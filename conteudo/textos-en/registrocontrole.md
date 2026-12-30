# ideia
## Three things answer to the same name
Someone says "payment 7 is wrong". The sentence may be about three things. About the **money**, which went to the wrong account. About the **work** of sending the money, which stopped halfway. Or about the **note** on that work, which says "sent" when nothing left. Each is mended in a different way, by different people.

The control record is the third, in the service of the second. The public BIAN guide describes it as the mechanism a domain uses to control or follow **one occurrence** of its work through a whole life cycle. Each domain has a single type of control record, and most of the information others ask for comes from it [@bianguia2020, p. 21].

::: definicao Control record, in this lesson
The set of information by which a domain knows, at any moment, where one occurrence of its work stands, what has already happened to it and what may still happen. It has **identity** (which occurrence), **content** (what is known), **path** (what has already been) and **rule** (what may come). Whoever controls it is whoever decides the next change.
:::

The four parts are this lesson's arrangement. The guide speaks of a broad set: what is needed to conduct the work, what may be consulted and what the work produces [@bianguia2020, p. 32]. The last sentence of the definition is the most important. Many people **see** the record. Many people **copy** the record. Controlling is something else: it is being able to say "now it has changed" and being able to say "that is not allowed".

What a Service Domain is, and how to know whether a piece of work fits in it, is in [aula:sd]. Here the question is what it holds in its hand.

## The name is a sum of two parts
The name of the record joins the type of thing with a noun that stands for the behaviour. The guide calls that noun a generic artefact. It exists to turn a verb into something that can be kept: out of assessing comes an assessment, out of operating comes a session, out of recording facts comes a log of entries [@bianguia2020, p. 29 and 32].

Moving from verb to noun looks like a detail of grammar. It solves a real problem. A verb has no owner, no date and cannot be looked up. Nobody asks "how is the assessing going?". They ask "is the assessment out?".

| If the work is... | ...what stays in your hand is | The question it answers |
|---|---|---|
| assessing | an opinion | what was the conclusion, and on what basis? |
| processing | a case under way | which step is it at? |
| managing | a plan | are we on course? |
| cataloguing | an entry | what is the right value today? |
| operating | a session | is it working now? |
| logging | a history | what happened, and when? |

The table is this lesson's and has six rows because six are already enough to read most of the names. The 2020 guide has 19 patterns.

## The same idea was born at IBM, under another name
In 2003 Anil Nigam and Nathan Caswell described a technique used inside IBM and with its clients. They started from this observation: any business depends on records. They called **business artefact** the piece of information that is concrete, identifiable, describes itself and cannot be divided [@nigam2003].

Four years later, a team with the same two authors told of three engagements carried out with the method in companies [@bhattacharya2007]. Kamal Bhattacharya, Richard Hull and Jianwen Su organised the idea into four pieces: the artefact's information, its life cycle, the services that change it and the rules that say when each service may act [@bhattacharya2008, p. 3-5]. The example that opens their text is from banking: a withdrawal request.

The BIAN guide does not cite this line, and we do not claim that one comes from the other. The two resemble each other and part at one point.

| | Business artefact | BIAN control record |
|---|---|---|
| Where it comes from | observing one company | a list for the whole industry |
| Main operation | recognising what already exists | locating it in a catalogue |
| Life cycle | drawn in detail, state by state | said to exist; the states are left to the bank |
| One per domain? | not a rule | yes |
| Good for | understanding a particular operation | conversation between banks and suppliers |

The second row holds a deep disagreement. Nigam and Caswell say that the central operation is **recognising**, and not classifying: the artefact is a pure instance, and not a case of a type in a tree [@nigam2003]. BIAN does the opposite, and starts with classification. You will need both movements. Recognise first, looking at your own bank. Classify afterwards, to talk to the rest of the world.

## "Control" was born as a second copy
The word keeps a surprise that serves this lesson. The historical dictionary of French records, in 1367, the old form of *contrôle* with this meaning: a register kept in duplicate to check another [@cnrtl]. The sense of checking appears in 1419.

At the origin, then, controlling meant having **two** records of the same thing, on purpose, in different hands. That seems to contradict everything you have read so far, and the contradiction teaches. The medieval second copy decided nothing. Whoever kept it could not change what had been paid. They could compare and point out the difference. Its strength came from being independent and from **not** being in charge.

A bank needs both arrangements, and the mistake is to confuse one with the other. To **decide**, one controller. To **check**, a second copy in another hand. When someone says "we will have a single record, so we can switch the checking off", remember the Middle Ages. When someone says "we have two, so we are safe", ask whether the second copy also changes the state. The routine of checking is in [aula:reconciliar].

## "Controller", in data protection law, is something else
People who work in a Brazilian bank hear "controller" in two meetings on the same day, with two meanings. In Brazil's data protection law, the LGPD, it is the person or company that takes the decisions about the processing of personal data [@lgpd, art. 5]. As a rule, that is the whole bank. In this lesson, a controller is the domain, inside the bank, that decides the next change of a record.

The confusion has a practical effect. When Cecília asks for a piece of data to be corrected, her right is against the bank, and not against Vera's domain [@lgpd, art. 18]. She does not need to know who controls what. The internal division exists so that the bank can do what it owes. With a single controller of the record, correcting is one act and many notices. With two, the correction made on one side may be undone by the other that same night.

The law also looks at the copies. Whoever corrects must inform the others with whom the data was shared, so that they repeat the procedure, except when this is demonstrably impossible or demands disproportionate effort [@lgpd, art. 18]. To give notice, you need to know who made a copy. The line "who only copies", on the sheet you will see later, stops being a whim. The request of the person concerned has its own lesson in [aula:titular].

## One occurrence, the set and the house
The word "record" misleads about size. It may be a line, a folder or a whole archive. In BIAN, it is one occurrence: one payment, one plan, one shift. The domain also keeps information about the set of occurrences and about its own running, and the guide treats that separately [@bianguia2020, p. 41].

The difference avoids a trap. "How many payments were returned yesterday?" is not in any record. It is a sum over many. Whoever stores that number inside a record, for example in a field "customer's total returns" on the payment sheet, has created a value that grows old by itself.

## Five neighbours that get confused
**The table** stores. The control record says what needs to be stored; it may become one table, ten, or a document. **The aggregate** says what changes together in one write, and is in [aula:agregado]. **The source of truth** says whom to believe when two places disagree, including during a migration, and is in [aula:fonteverdade]. **The canonical model** says in what format the systems talk, and is in [aula:canonico]. **The archival document** proves that something happened, to anyone who doubts it years later.

The control record touches all of them. What it alone answers is: who decides the next change of this occurrence?

# imagine
## The ticket is right about the thread and hides the second copy
The picture is right on the main point. The ticket is not the coat. It has a number, gathers what has already happened and says what is left. If the dry cleaner changes machines, it still holds.

It misleads on two points. A ticket ends when the coat leaves. Many bank records do not end like that: a register goes on for decades, and a payment channel opens and closes every day. The next part separates these ways of lasting.

The second point is the most important, and the dry cleaner shows it if you stay one more minute. The ticket has **two copies**. One goes with you, the other is pinned to the garment. Both carry the number 7. While only the counter writes on both, at the same time, all is well: yours is a reminder, and theirs is the one that counts.

Now imagine that the seamstress, at the back, also makes notes. She writes "button missing, hold" on her copy. The counter, on its copy, writes "ready". You arrive at six, show your slip, and the answer depends on who is at the counter. Nobody lied. Nobody got their own work wrong. What was missing was an agreement on which of the two notes decides whether the coat leaves.

That is what the longest part of this lesson is about.

# preveja
## The ending of the name says how time passes there
You learnt to read the name from back to front. You can go beyond "what behaviour is this" and ask: **what should I expect from time?** We grouped the endings found in release 14.0 into three ways of lasting. The grouping is this lesson's; BIAN does not make it.

```svg alt="Three shapes: a line that ends in a square; an arrow with three change marks that carries on; three boxes with dots inside, one for each shift" legenda="In the first, ask for the result. In the second, ask when the last change was. In the third, ask which shift: the dots are the payments that passed through it."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Ends with a result</text><path d="M24 58H250" stroke="#6aaeff" stroke-width="5"/><circle cx="24" cy="58" r="8" fill="#6aaeff"/><rect x="244" y="46" width="24" height="24" rx="4" fill="#6aaeff"/><text x="284" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">opinion, case</text><text x="16" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Goes on and takes changes</text><path d="M24 142H262" stroke="#34d399" stroke-width="5"/><path d="M282 142l-22 -11v22z" fill="#34d399"/><circle cx="24" cy="142" r="8" fill="#34d399"/><path d="M80 132V152" stroke="#e6edf3" stroke-width="3"/><path d="M140 132V152" stroke="#e6edf3" stroke-width="3"/><path d="M215 132V152" stroke="#e6edf3" stroke-width="3"/><text x="294" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">register</text><text x="16" y="196" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Opens and closes in shifts</text><rect x="24" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="38" cy="228" r="3.5" fill="#e6edf3"/><circle cx="51" cy="228" r="3.5" fill="#e6edf3"/><circle cx="64" cy="228" r="3.5" fill="#e6edf3"/><circle cx="77" cy="228" r="3.5" fill="#e6edf3"/><rect x="108" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="122" cy="228" r="3.5" fill="#e6edf3"/><circle cx="135" cy="228" r="3.5" fill="#e6edf3"/><circle cx="148" cy="228" r="3.5" fill="#e6edf3"/><circle cx="161" cy="228" r="3.5" fill="#e6edf3"/><rect x="192" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="206" cy="228" r="3.5" fill="#e6edf3"/><circle cx="219" cy="228" r="3.5" fill="#e6edf3"/><circle cx="232" cy="228" r="3.5" fill="#e6edf3"/><circle cx="245" cy="228" r="3.5" fill="#e6edf3"/><text x="284" y="234" font-size="15" fill="#a9b7c6" text-anchor="start">channel session</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 58H244"/></circle></svg>
```

| Shape | Endings we put here | Files | What to expect |
|---|---|---|---|
| **Ends with a result** | `Procedure`, `Assessment`, `Transaction`, `Analysis`, `Advice`, `Development`, `Measurement` | 81 | there is a last state, and after it you only look things up |
| **Goes on and takes changes** | `Facility`, `Plan`, `Entry`, `Agreement`, `Specification`, `Log`, `Allocation`, `State`, `Strategy`, `Membership` | 133 | do not ask whether it is finished; ask whether it is up to date |
| **Opens and closes in shifts** | `Session` | 25 | many things pass through within a period |

The sum is 81 + 133 + 25 = 239, the files of release 14.0 in which the name of the record could be read [@bianrepo].

The middle row is the largest, and that goes against the intuition of people who work with processes. More than half the records in this sample do not walk towards an end. Whoever draws all of them with "open, in progress, done" is forcing the mould of a request onto things that are more like gardens.

::: limite Three cases in which the table may be wrong
`Agreement` ends when the agreement expires; it went in the middle because, while it is valid, it takes changes. `Development` may be a system that is never finished. And `Analysis` is sometimes redone every month on the same thing. One word gives a good first hypothesis. The description of the domain and a conversation with those who work in it correct it.
:::

## Four questions asked of the wrong record
When the question matches the wrong shape, the answer comes out strange, and the system takes the blame.

| Someone asks | Of what | Why it does not work | The good question |
|---|---|---|---|
| "Has her registration been completed?" | register entry | there is no completion | "When was the address confirmed?" |
| "What is the state of payment 7's session?" | channel session | the session has thousands of payments | "Which session carried payment 7?" |
| "Can you correct yesterday's entry?" | history | a logged fact is not erased | "Can you log the adjustment today?" |
| "Has the opinion changed its mind?" | assessment | the opinion was given on what was known | "Is there a new assessment?" |

## Three guesses that tend to fail
**"If it has a status field, it has a life cycle."** A field accepts any text. A life cycle is the rule that refuses. Ask what happens when someone tries to go from "cancelled" to "sent". If the answer is "it saves", the field is a label.

**"Two systems with the same number have the same record."** Sometimes one has the record and the other has a memory of it. Sometimes they are two records about the same thing, like the fraud opinion and the transaction. The equal number only says that both speak of payment 7.

**"A copy is always a problem."** A copy with a date and no power to decide is often a good solution. The trouble begins when the copy starts to decide, and that almost always happens without an announcement.

# rodar
## Noemi's morning, seen through five records
After Cecília's case, Noemi asked each team to bring the sheet of one occurrence from the day. The examples are invented. All five speak of the same payment, and none is a copy of another.

| Record | Occurrence | Born | Changed | Ended? |
|---|---|---|---|---|
| Payment transaction | payment 7 | 10.00 | 10.03, 10.20 | yes, returned |
| Fraud opinion | assessment of payment 7 | 10.01 | does not change | yes, at 10.01 |
| Channel session | channel opened at 6.00 | 6.00 | 10.12, slowness | no, closes at 23.30 |
| Account entries | Cecília's account | 2019 | 10.03 debit, 10.20 credit | no |
| Register | Cecília | 2019 | not today | no |

Read the time columns. The payment lived for 20 minutes. The opinion was born and ended in the same minute. The session has a life of 17 and a half hours and saw payment 7 go by. The account and the register are from 2019 and go on.

Now Cecília's question becomes clear. "Has my payment gone out?" has an answer in only one of these five. The other four know true things and do not answer.

## The case that changed the design: the slowness at 10.12
At 10.12 the channel became slow. The channel team recorded "degraded" on the session. An old system understood "problem" and marked as "pending" every payment in that session. Among them was number 7, which had already been sent at 10.03.

The mistake was not one of programming. It was one of control. The session has the right to say that it is slow. It has no right to change the state of a payment, because it does not control the payment. What it can do is **give notice**, and the transaction decides what the notice means for each payment. For number 7, nothing. For one about to leave, wait.

Noemi wrote the rule like this: *one record may tell another what happened; only the owner changes its own state*. The line between giving notice and giving orders has a lesson about events, [aula:eventos].

## Six ways of living, with the states written down
The morning showed five records. Noemi wanted a card for the teams that were designing new sheets. For each behaviour she wrote the states that made sense at Alameda and the mistake she had seen most. BIAN does not fix these lists; they are choices of the invented bank.

| Record | States at Alameda | Does it end? | A mistake that has happened |
|---|---|---|---|
| Case (`Procedure`) | open, under review, decided, closed | yes | "under review" with no deadline, for months |
| Opinion (`Assessment`) | requested, issued, replaced by another | yes | correcting the old opinion instead of issuing a new one |
| Plan (`Plan`) | being prepared, in force, suspended, closed | one day | marking "done" when one goal was met |
| Entry (`Entry`) | valid, in doubt, inactive | no | erasing people who left the bank and losing the proof |
| Session (`Session`) | open, degraded, closed | every day | changing the state of what passes through it |
| Log (`Log`) | no state; the list grows | no | replacing the amount of an old entry |

The row on the opinion is the most surprising. An issued opinion does not change, even if a mistake is discovered. It said what was concluded at 10.01 with what was known at 10.01. The repair is to issue another and link the two. If you alter the old one, you lose the answer to the question that will come: "what did you know when you let it through?".

The row on the entry has a state that almost nobody foresees, "in doubt". Without it, the team can only state that the phone number is right or erase the phone number. Both options are lies when the truth is "someone called to say it is no longer theirs".

## The sum of someone who mixes one session with a thousand payments
Ravi wanted a report: "how many things happened in my area today?". He joined everything into a table with one row per event and the payment number beside it. The result was 6,000. Noemi counted 3,606. Both used the same data.

The day, in invented numbers, was this. Three sessions, each with two events: open and close. One thousand two hundred payments, each with three: initiate, send and confirm.

| | Sum | Total |
|---|---|---|
| What happened | 3 × 2 + 1,200 × 3 | 3,606 |
| Ravi's table | 1,200 × (3 + 2) | 6,000 |
| Difference | 1,200 × 2 − 3 × 2 | 2,394 |

Because every row needed a payment number, opening and closing the session were repeated on each payment that passed through it. In Ravi's report, the channel opened 1,200 times.

People who study process data know this effect. Alessandro Berti, Marco Montali and Wil van der Aalst, in a 2023 review, describe three defects of counting everything by a single type of case: events left out, events repeated in several cases and several occurrences of the same action squeezed into one case [@berti2023, p. 7]. Ravi fell into the second.

The way out is the same in any tool: count each event in the record that controls it and link the records by their numbers. Opening the channel belongs to the session. Sending belongs to the transaction. The transaction keeps "I went through session 2".

## Two questions about the past, with different answers
A week later, the auditors asked about payment 7: "at 10.21, what did the bank know?". It looks like the question in the challenge, and it is not. The return **happened** at 10.20. The bank only **learnt** of it at 10.24, when the notice from the other side arrived.

| Time asked about | What was true | What the bank knew |
|---|---|---|
| 10.05 | sent | sent |
| 10.21 | returned | sent |
| 10.30 | returned | returned |

If the sheet keeps only one time, one of the two columns is lost. With the time of the fact, it looks as if Ravi lied to a customer at 10.21. With the time of the note, it looks as if the money came back at 10.24, and the interest sum comes out wrong.

For records that may end up in a complaint or an audit, keep both times on each line of the path: when it happened and when we learnt of it. It is one more field. It separates a mistake from information that had not yet arrived, and that changes how people are treated.

## A sheet you can trust
At the end of the week, the transaction's sheet looked like this. It serves as a model for any record that ends with a result.

| Part | For payment 7 |
|---|---|
| Identity | number 7, created by the transaction, never reused |
| Content | amount, source account, destination account, date |
| Path | 10.00 initiated, by the app; 10.03 sent, through session 2; 10.20 returned, destination account does not exist |
| Rule | from initiated: send or cancel; from sent: confirm or return; from confirmed or returned: nothing |
| Links | fraud opinion 7731; session 2; entries 88 and 91 |
| Who decides | payments domain; Noemi is accountable |
| Who only copies | contact screen, every ten minutes, with the time in sight |

The first pass left out the state "confirmed", to fit in a small drawing. Here it comes in: a sent payment may be confirmed by the other side or come back.

The last two lines almost never appear in system documentation. They are the ones that settle the 10.05 call.

# linhas
## The name read in slow motion: three tests
`PaymentOrderInitiationTransaction` is four words glued together. Reading from back to front gives the first hypothesis. Three tests say whether it stands.

1. **The plural test.** Put the name in the plural and imagine the list. "Yesterday's transactions" is a list with many rows. "Yesterday's registers" sounds odd, and the oddness informs: a register is not a thing of one day.
2. **The ending test.** Complete: "this is over when...". If you have to make something up, the way of lasting is another.
3. **The eight-in-the-evening test.** What question would someone ask urgently about one occurrence? If the natural answer is in another record, you are on the wrong sheet.

Apply them to `FinancialPositionLog`. Plural: "the histories of the accounts". Ending: none, while the account exists. Urgent question: "where did this debit come from?". It fits a history of entries.

## The record divides into parts of the same kind
A whole record is too large for many requests. The guide divides it into pieces called behaviour qualifiers. The rule of division is curious: each piece still has the same kind of behaviour as the whole. A process divides into work steps; a continuing service arrangement, into product features. The guide compares this to a drawing that repeats itself at a smaller scale, and asks that the pieces on one level do not overlap and cover the whole [@bianguia2020, p. 34-35].

We counted how many pieces the files of release 14.0 carry. The median is 3. The largest number is 12, in two types of loan. And 25 of the 239 files carry none [@bianrepo].

The division matters to this lesson for one reason: it is the first honest answer to "two teams work on the same record". If each team looks after one piece, the pieces do not cross and one person answers for the whole, there is a division of labour, and not two controllers. The word that carries the weight is "if". It is enough for one rule to involve two pieces, such as a total limit that adds up what each has granted, for the problem to return.

## The limit of ten thousand and the two parts of six
See how well-divided pieces turn into two owners. Cecília has a total credit limit of R\$ 10,000. The record was split: one team looks after the card, another after the overdraft. Each may grant within the total, and each looks up how much the other has already granted.

On Tuesday, at 14.00, both look. The card sees 0 on the overdraft and approves R\$ 6,000. The overdraft sees 0 on the card and approves R\$ 6,000. Together, R\$ 12,000. Neither went beyond what it could see.

The pieces do not overlap. The rule is what overlaps: "the sum does not pass ten thousand" belongs to both and to neither. There are three repairs, with different prices.

| Repair | How it looks | Price |
|---|---|---|
| Give the rule back to the whole | both ask; whoever looks after the whole record approves | one more lookup for each grant |
| Share out the limit | 5,000 for each, with an agreed exchange | credit idle on one side while the other runs short |
| Accept and correct | the excess is seen at the end of the day | someone has to take back what was already promised |

The third is only good if the promise can be undone without hurting the person. Credit already spent cannot. The choice between the first two depends on how many times a day the sum comes near the ceiling.

## A rule that refuses: the life cycle, written down
To say that a record has a life cycle is to say that a table of permissions exists. In the row, the state now. In the column, the move requested. In the cell, the next state or a refusal.

| State now | send | cancel | confirm | return |
|---|---|---|---|---|
| initiated | sent | cancelled | refuses | refuses |
| sent | refuses | refuses | confirmed | returned |
| cancelled, confirmed or returned | refuses | refuses | refuses | refuses |

Of 20 cells, counting the three final states separately, 4 allow and 16 refuse. A life cycle is, in good part, a list of "no". That is why it is lost when the state becomes a field any screen can edit.

The artefact tradition took this table a long way. A group at IBM created a way of describing cycles through entry conditions, stages and milestones reached, instead of a drawing with all the arrows, and proved that three ways of defining how it works are equivalent [@hull2011]. Montserrat Estañol, in a thesis defended in Barcelona, combined familiar diagrams with a formal language so that the model could be understood by people and checked by a machine [@estanol2016]. Of both, we read the abstracts.

For a bank, a spreadsheet with the table above, signed by the owner of the record, already settles a great deal. The next step is to prevent for real. Gaurav Gupta, Saumya Shankar and Srinivas Pinisetty built a monitor that watches each change to a document and blocks the one that breaks the agreed order. One of the two cases in the article is a loan application [@gupta2024, p. 1].

## What happens when two hands move at the same time
We reach the centre of the lesson. Suppose the record is in two places and each place can change it. Each consults its **own** table of permissions, which is the same, and obeys it. Nobody breaks any rule. The result may be impossible.

::: teorema Two acts of obedience can add up to one of disobedience
Two controllers have the record in the same state. Before talking to each other, one makes move A and the other makes move B, both allowed in that state. There is a single history that contains both and respects the table **if, and only if**, B is allowed after A, or A is allowed after B.
:::

::: demonstracao
A single history puts the two moves in a queue. There are only two queues: A and then B, or B and then A.

If B is allowed after A, the first queue respects the table, because A was allowed in the starting state. If A is allowed after B, the second queue does, for the same reason. That proves one direction.

For the other, suppose there is a history that respects the table and contains both. It is one of the two queues. If it is the first, B was made after A, and so it is allowed there. If it is the second, A is allowed after B. One of the conditions holds.
:::

When neither holds, we will call the pair a **conflict with no way back**. No synchronisation program solves it, however good, because there is no right answer to find. What is left is choosing which of the two facts will be denied.

For payment 7, in "initiated", the two possible moves are send and cancel. After sent, cancelling is refused. After cancelled, sending is refused. It is a conflict with no way back. If the app cancels and the branch sends, in the same minute, each on its own copy, someone will be calling a customer with bad news.

```svg alt="Two paths leave the initiated state at the same time: the branch sends and the app cancels; between sent and cancelled there is no passage, in either direction" legenda="Each side obeyed the rule on its own copy. To join the two histories, one move would have to come after the other, and both paths are closed."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="125" y="12" width="150" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="39.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">initiated</text><path d="M160 56L92 112" stroke="#34d399" stroke-width="2.5"/><path d="M240 56L308 112" stroke="#facc15" stroke-width="2.5"/><path d="M84 119l4 -13l9 10z" fill="#34d399"/><path d="M316 119l-13 -3l9 -10z" fill="#facc15"/><text x="56" y="84" font-size="15" fill="#34d399" text-anchor="middle">branch: sends</text><text x="344" y="84" font-size="15" fill="#facc15" text-anchor="middle">app: cancels</text><rect x="14" y="122" width="150" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="89.0" y="147.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">sent</text><text x="89.0" y="167.0" font-size="15" fill="#b9c5d2" text-anchor="middle">refuses cancel</text><rect x="236" y="122" width="150" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="311.0" y="147.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cancelled</text><text x="311.0" y="167.0" font-size="15" fill="#b9c5d2" text-anchor="middle">refuses send</text><path d="M166 140L232 140" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M166 162L232 162" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M190 142L208 160M208 142L190 160" stroke="#fb8b8b" stroke-width="4"/><text x="200" y="210" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">No order works</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">one of the two facts will be denied</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 56L92 112"/></circle></svg>
```

The theorem becomes a working tool. Take the table, go through each state and examine the pairs of moves. The result falls into three groups.

| Group | What happens | What to do |
|---|---|---|
| **Either order** | both fit, and the ending is the same | two places may act; settle afterwards |
| **One order only** | they fit, if one comes first | settle afterwards, with care: the order that holds may not be the order of the clock |
| **Conflict with no way back** | they do not fit | a single controller, always |

One case deserves a warning of its own: the **same** move made twice. Both sides send payment 7. In the record they look like one, and the reconciliation happily joins the two. In the world, the money left twice. The table does not see it, because the effect lies outside it. A move that touches the world asks for a single controller, even when the table looks harmless. The general conditions under which rules do without prior agreement are in [aula:agregado], and the cost of synchronising both ways, in [aula:bidirecional].

## Having the same value is not having the same record
Two systems keep Cecília's street. Are they two controllers of the same record? The guide deals with a similar case, that of the home address, and the answer is instructive. The register governs the address where the person lives: it checks, updates and says how reliable it is. The area that sends letters keeps a **delivery** address. The values may be identical today. They are different concepts, because the person may ask for letters to go somewhere else during the holidays [@bianguia2020, p. 68-69].

The test we take from there is this: **if one changes, is the other wrong?**

| What changed | Did the other become wrong? | What exists |
|---|---|---|
| The home, in the register; the delivery address stays old by the person's choice | no | two records, two owners, all well |
| The home, in the register; the copy on the contact screen stays old | yes | one record and one late copy |
| The home, in the register; the credit area has another home, which it confirmed itself | both say no | two controllers of the same record |

The third row is the only serious one. Notice how it is born: the credit area asked for proof, checked it and wrote it down. It did a good job. It told nobody.

The guide states that, in the component design, all the company's information can be assigned to a single governing domain, and recognises the price: fetching from one place only may bring waiting and limited access [@bianguia2020, p. 67 and 73]. Choosing an owner is buying certainty with delay.

## Handing over control: a moment when nobody is in charge
Deciding that there will be a single controller is half the way. The other half is passing control from whoever had it to whoever will have it. The danger lives in the middle. If the new one starts before the old one stops, there are two owners for some minutes. If the old one stops before the new one starts, there is none.

The safe way out prefers the second danger to the first. Close the old, check, open the new. In between, requests wait. For an occurrence that moves money, waiting two minutes is a nuisance, and deciding twice is a loss.

Four things need to cross together, and the fourth is the one that gets forgotten.

1. **The identity.** The same number, or a table that links the old to the new.
2. **The path.** The history, and not only the last state. Without it, the new owner cannot answer about yesterday.
3. **The rule.** The table of moves, refusals included.
4. **The open promises.** The cancellation someone requested at 9.58 that has not been decided yet; the reply promised for Friday.

The proof that closing first is safe, with the care it demands, is in [aula:fonteverdade], and the planning of the cutover in [aula:corte]. What belongs to this lesson is the fourth line: a record has more than a past. It has commitments.

## The pattern suggests how the record is born, and only suggests
There is a reasonable expectation that the behaviour determines how a record begins. A register entry is born by inclusion; an assessment is born when someone asks for an opinion. The 2020 guide said that, of the five creation terms, only one applies to each pattern, and warned that this was the starting point, subject to exceptions [@bianguia2020, p. 37-38].

We checked in release 14.0. In 231 files it was possible to read the name of the record and the creation term. In 208, or 90%, the term is the most common one for that ending. In 23, it is another. Seven endings appear with two terms. `Specification`, for example, splits down the middle: five files use one term, five use another [@bianrepo].

The consequence is practical. The ending of the name gives a good bet. To write a real request, open that domain's file. Operations and terms have their own lesson in [aula:bianapi].

## When a domain's pattern changes
In the notes for release 14.0, five domains changed pattern. All of them left "fulfil a service arrangement". Two went to "agree terms"; three, to "advise" [@bian14, p. 12]. In the repository, `ConsumerAdviceFacility` became `ConsumerAdvice`.

It looks like a change of label. Go through the three ways of lasting and see the size of it. A continuing service stays open, takes changes and does not end. A piece of advice is given and ends. Whoever designed the record as an open arrangement has one folder per customer, with the status "active". Whoever reads it as advice needs one sheet **per piece of advice**, with a date, who advised and what was said. When a complaint comes, the second answers, and the first does not.

Before following such a change, ask four questions. How many occurrences will exist where there was one? What happens to the open ones? Who outside keeps the old number? What does our bank really do: maintain a service or give advice? The last comes before the others. The catalogue may have corrected a mistake of its own, and your design may already be right.

# quebre
## Four scenes that look alike, and only one is serious
"Two systems have the same record" describes very different situations. Before opening a project, find out which one you are in.

| Scene | How to recognise it | Seriousness |
|---|---|---|
| **Memory**: one decides, the other copies | the second never changes on its own | low, if it shows the date |
| **Pieces**: each looks after one part | no rule adds up the pieces | low, with someone answering for the whole |
| **Groups**: each looks after a set of occurrences | each occurrence is in one place only | medium; the danger is the occurrence that fits in both |
| **Two owners**: both decide on the same occurrence | both change the same state | high |

The third scene is common in banks that bought other banks. Customers from one side stay in system A; those from the other, in B. It works until the day a person is a customer of both.

To tell the first from the fourth, do not ask the people in charge. Both will say that the other only copies. Look for an occurrence in which the values differ and see, in the history on each side, who changed it by their own decision.

## Five doors through which the second owner comes in
Nobody decides to have two controllers. In the cases we invented for this lesson, and in the accounts we read, the second owner arrives by well-meaning paths.

1. **The emergency screen.** The main system went down, and someone created a way to write somewhere else. The system came back. The screen stayed.
2. **The copy that learnt to correct.** It was read-only. One day the value was wrong, the correction was slow, and the copy gained a button.
3. **The purchase of another bank.** Two good systems, each controlling its own, until the first person who is a customer of both appears.
4. **The supplier.** The package you bought brings its own register and only works if it is the one in charge.
5. **The exception with a name.** "Only Marta can change the database directly." Marta is careful. And she is a second controller.

For each door there is a question of prevention. When will the emergency screen be switched off? Who answers the request for a correction, and how quickly? Who decides about the customer who is in both? Does the contract say who controls? Why does Marta need this every week? The last tends to reveal a move missing from the table of states.

## Brazilian justice has already written the three kinds of confusion
Brazil's Code of Civil Procedure needs to answer an identical question: who decides this case? It says that there is a conflict of jurisdiction in three situations [@cpc2015, art. 66]. The translation to records is ours.

1. **Two or more judges declare that the case is theirs.** Two owners.
2. **Two or more consider that it is not theirs, and each assigns it to the other.** No owner. It is the scene of the four teams that say "not ours".
3. **A dispute arises over joining or separating cases.** The argument is whether this is one record or two.

The list covers a case that architecture tends to forget, the second. A record without a controller produces no divergence and no alarm. It grows old in silence.

More useful still are the rules on what to do. While the conflict is undecided, one of the judges is appointed to settle urgent measures provisionally [@cpc2015, art. 955]. And whoever decides the conflict says which judge has jurisdiction **and also whether the acts of the other are valid** [@cpc2015, art. 957].

Those are the two things missing from most "let us unify" plans. Who deals with what is urgent until then? And what do we do with the changes the wrong side has already written? The second question has three possible answers: they stand, they do not stand, or they stand after being checked one by one. Choose in writing.

## A Brazilian case on a national scale: the sale that is yet to be paid
A bakery sells by card and receives the money in about 30 days. That money to come has value today: the bakery can sell it at a discount or offer it as security for a loan. The obvious risk appears. What if the same future sale secures two loans?

The Brazilian rule first defined what **one occurrence** is. The receivables unit is identified by four things: who will receive, the payment scheme, the company that signed up the shop and the settlement date [@bcb264, art. 2]. Only after saying what "the same" is does it make sense to forbid two.

There is more than one company authorised to register these receivables. The rule requires their systems to talk to each other and make it possible to check that the record is unique [@bcb264, art. 16]. How to comply is in a convention between the registrars, published by the Central Bank. We read the version of 1 July 2025.

```svg alt="The acquirer has an active connection with registrar 1; the request to registrar 2 is refused after it checks the shared base" legenda="The shared base does not hold a third version. It answers one question: who already has it? This lesson's drawing, from the convention and the rule."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><rect x="12" y="16" width="128" height="52" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="76.0" y="39.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Acquirer</text><text x="76.0" y="59.0" font-size="15" fill="#b9c5d2" text-anchor="middle">brings the sales</text><rect x="216" y="8" width="172" height="60" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="302.0" y="35.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Registrar 1</text><text x="302.0" y="55.0" font-size="15" fill="#b9c5d2" text-anchor="middle">controls the record</text><rect x="216" y="118" width="172" height="52" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="302.0" y="141.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Shared base</text><text x="302.0" y="161.0" font-size="15" fill="#b9c5d2" text-anchor="middle">only says who has it</text><rect x="216" y="220" width="172" height="60" rx="9" fill="#232c38" stroke="#94a3b8" stroke-width="2.5"/><text x="302.0" y="247.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Registrar 2</text><text x="302.0" y="267.0" font-size="15" fill="#b9c5d2" text-anchor="middle">checks and refuses</text><path d="M140 40H206" stroke="#34d399" stroke-width="3"/><path d="M216 40l-12 -6v12z" fill="#34d399"/><text x="178" y="30" font-size="15" fill="#34d399" text-anchor="middle">active</text><path d="M76 68V250H206" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M216 250l-12 -6v12z" fill="#fb8b8b"/><text x="140" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">refused</text><path d="M302 68V110M302 220V178" stroke="#c084fc" stroke-width="2.5"/><path d="M302 118l-6 -11h12zM302 170l-6 11h12z" fill="#c084fc"/><text x="150" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">one connection</text><text x="150" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">at a time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 220V178"/></circle></svg>
```

| Piece of the design | What the convention says | The principle behind it |
|---|---|---|
| One connection at a time | the acquirer keeps an active connection with a single registrar, and may separate by business unit [@convencao2025, p. 7] | one owner per group of occurrences |
| Check before accepting | the registrar consults a shared base; if a record already exists in another, it refuses and gives notice [@convencao2025, p. 33] | refusing at the entrance, and not reconciling at the exit |
| A base that only points | the shared base serves to direct the exchange of information between the registrars involved [@convencao2025, p. 3] | an index of who controls, without becoming a third owner |
| Moving house | the acquirer may change registrar, taking records and contracts, and the new connection replaces the old [@convencao2025, p. 8] | control is transferred whole |
| Checking with a deadline | minimum daily, weekly and monthly reconciliations, according to the information [@bcb264, art. 11 and 15] | a good rule is also checked |

Notice what was **not** done. Nobody chose a single company for the country. Nobody let all of them write and settle afterwards. The solution was to share out by groups, with a possible exchange, a shared index and refusal at the door.

There is a detail for designers. Information on connections and on new recipients must enter the shared base within one hour, respecting the timetable [@convencao2025, p. 8]. One hour is a window. The design makes it less dangerous because the contest for the same occurrence has already been avoided, by the rule of the single connection.

Brazilian research on the subject is beginning. Guilherme Anzoategui, in a 2025 master's dissertation at the University of São Paulo, attributes to registration greater legal certainty and the elimination of the risk of duplication [@anzoategui2025]. Julio Martins, in a 2024 dissertation at Fundação Getulio Vargas, recognises the progress and points to gaps in the clarity of the rules, which create uncertainty among lenders [@martins2024]. We read both abstracts.

## What if nobody accepts that the other is the owner?
Inside a bank, someone can decide who controls. Between companies, often nobody can. The receivables case was settled because there is a regulator. Without one, a proposal appears: a record shared among all, in which none is in charge alone and the rules of change run in a common program.

Marleen van Wingerde and Hans Weigand studied this combination. For them, when artefacts and their life cycles are shared between organisations, a single source is preferable, and programmed contracts on a blockchain can keep it without central administration [@wingerde2020]. We read only the abstract, which presents a conceptual analysis and not a measured result.

Notice what the proposal preserves. There is still **one** sequence of changes accepted by all, and a table that refuses. What changes is who applies the table: instead of a named person, an agreement between the participants. The theorem of the pairs with no way back still holds. Someone, or some mechanism, has to put send and cancel in a queue.

And three questions from Alameda come back larger. Who changes the rule when it is wrong? Who undoes a change that the rule accepted and the courts did not? To whom does a person complain? If the answers point to a committee, compare its cost with that of a regulator and a shared base.

## The single owner also charges a toll
The story would have a happy ending if it stopped there. In 2024 the Central Bank published an analysis of how this market works, and the diagnosis deserves to be read by anyone who defends "a single controller".

If each receivable is with a single registrar, that registrar is the only one who can inform others about it. The analysis uses the expression **local monopoly** and names it among the causes of the problem [@air2024, p. 8 and 10]. Whoever wanted to lend had to consult the registrar on the other side and pay for it. The 2024 fees for the same service varied widely: for consulting the schedule of receivables, the highest was 6.54 times the lowest [@air2024, p. 13]. Several lenders reported that the price made it unviable to offer credit to customers of certain acquirers [@air2024, p. 8].

The bank's board concluded, in a vote of May 2025, that the fee model agreed between the companies was unable to bring a real reduction in the lenders' costs [@voto51, p. 2]. The proposal was a ceiling.

Bring the lesson home. When you name Noemi controller of the payment, you give her the power to say yes, no and "in three weeks' time". The internal toll is rarely in money. It is the queue, the form, the meeting. That is why the appointment needs to come with three written obligations: how quickly she answers, what she may not refuse, and to whom people can appeal.

## On the other side of the world, several papers for the same metal
In 2014, investigations at the Chinese port of Qingdao exposed a company that traded in metals. According to the specialist magazine Global Trade Review, it used fake warehouse receipts to obtain several loans with the same cargo of copper and aluminium. The report speaks of estimated international losses above 1 billion dollars and of more than 3 billion in exposure for Chinese banks [@gtr2017]. These are press estimates.

The receipt was the control record. The metal was there, or part of it was, and that helped nobody: whoever held the paper had no way of knowing whether there was another. One of the market's responses was a central electronic register in which, according to the person in charge of the project, the system does not allow two equal receipts [@gtr2017]. It is the claim of someone selling the solution, and it shows the idea well: replacing trust in each paper with the impossibility of issuing the second.

The case teaches a limit. No single record guarantees that the metal exists. It guarantees that there are not two promises on the same sheet. The link between the sheet and the world still depends on someone walking to the warehouse.

## Two of BIAN's own files with the same record
We looked, in release 14.0, for record names used by more than one file. Among the 239 read, there is one case. `TrustServices` and `CorporateTrustServices` tag their operations with the same name, `CorporateTrustServicesFacility`. The same repeats in every release since 10.0 [@bianrepo].

The descriptions are different. One speaks of trust services for wealthy customers. The other, of company debt instruments and escrow accounts. The pieces into which the two divide are not the same either.

It may be a labelling slip that nobody corrected. It may be a leftover from when they were one. We do not know, and it would be unfair to conclude more than that. The finding is useful for two reasons. It shows that a catalogue kept by experienced people carries, through five releases, an ambiguity that a twenty-line program finds. And it suggests running the same program on **your** catalogue before the next meeting.

## When everyone can say no
So far, the danger has been having too many people able to change. The symmetrical danger exists. In 1998 Michael Heller described Moscow's empty shops while the kiosks on the pavement were full. Many bodies could block the use of each shop, and none could authorise it alone. When rights to exclude pile up, the resource stands idle [@heller1998].

In a bank, this happens when the solution to "two owners" is to require both to approve. Payments, risk, legal and customer service all need to agree to change a state. There is no more divergence. There is no more change either: the occurrence sits "under review" for weeks, and someone creates a spreadsheet to get on with life. The spreadsheet becomes the second controller.

One owner and several **consulted** parties with a deadline works better than several owners with a veto. If silence from a consulted party means "go ahead", write that down.

## What has not been shown yet
The artefact line is more than twenty years old, and it is worth knowing what it supports. The accounts of use in companies, such as that of Bhattacharya and colleagues, were written by those who created the method. There is a good deal of formal work on how to verify models. The review by Berti and colleagues says that the adoption of object-based analysis techniques in real cases remains limited [@berti2023, p. 1]. We did not find, in this search, a study comparing banks with and without one controller per record.

Vera Künzle and Manfred Reichert add a reason for the difficulty. Studying processes that workflow systems did not serve well, they saw that two heights had to be handled at once: the behaviour of each object and the interaction between them [@kunzle2011]. A well-controlled record is half the work. The other half is the conversation between records, and it is in [aula:biancenario].

## Who gets stuck in the wrong state
"Refused", "inactive", "under review". For the system, they are values. For someone, they are this month's wages. A life cycle drawn by those who operate it tends to have states for everything the operation needs, and none for what the person lives through: "waiting for you for nine days".

Bowker and Star studied what classifications do to those who do not fit them, and insist that each choice gives advantage to some and suffering to others [@bowker1999]. Three precautions fit any table of states. Every waiting state has a deadline and an accountable person. Every refusal has a reason written in plain language. And there is a move for the case the design did not foresee, with a person on the other side.

::: debate Does a tightly bound life cycle help or stiffen?
**It helps.** Without a list of "no", the cancelled payment goes out anyway. Whoever has had to answer a customer about money sent twice knows the value of an automatic refusal.

**It stiffens.** Real work has exceptions nobody foresaw. If the system only accepts what is in the table, people work outside it and update the sheet at the end of the day, with whatever the sheet accepts. The record ends up perfect and false.

**How this lesson reads it.** Separate the moves into two groups. Those that touch money, someone's rights or evidence receive a hard rule. The others receive a free record, with who did it and why. And count the exceptions each month: when the same one appears five times, it is a move missing from the table.
:::

# agora
## A script for when two domains say "it is mine"
The script is called a hearing because it borrows, freely, the idea from the code of procedure: someone decides, there is a provisional measure, and the acts of the side that lost are given a destination. It fits in an hour and a half, with one real occurrence on the table.

| Step | Time | What comes out |
|---|---|---|
| 1. Choose an occurrence on which the two disagree | 10 min | one number, two values |
| 2. Read its path on both sides, in order of time | 20 min | the first line where they parted |
| 3. Say which of the four scenes we are in | 10 min | memory, pieces, groups or two owners |
| 4. Run the test "if one changes, is the other wrong?" | 10 min | one record or two |
| 5. List the moves and mark the conflicts with no way back | 15 min | the moves that demand a single owner |
| 6. Name who decides and what they owe the others | 10 min | name, response time, whom to appeal to |
| 7. Provisional measure | 5 min | who deals with what is urgent until the change |
| 8. Destination of the changes the other side wrote | 10 min | they stand, do not stand or will be checked |

Step 3 closes many hearings. It turns out that one of the sides only copied, and the work becomes putting the date on the screen.

Step 6 has a rule of courtesy that saves months of resistance: before naming, ask each side what it would lose. Whoever stops controlling usually had a practical reason for having started, such as a request nobody answered. If the reason still has no answer, the second note comes back under another name.

## The minutes, filled in
| Field | Hearing on the customer's home address, Banco Alameda (fictional) |
|---|---|
| Occurrence examined | Cecília's home: street A in the register, street B in credit |
| Where they parted | March; credit checked a proof and wrote it only on its side |
| Scene | two owners |
| Decision | the register controls the home address; credit keeps the proof and requests the change |
| The register must | answer a request with proof within 10 minutes, during service hours |
| May not refuse | a request with a valid proof less than 90 days old |
| Whom to appeal to | data coordination, on the same day |
| Provisional, until 30 April | credit goes on writing and sends a daily list to the register |
| Changes already written | 214 different cases; checked one by one, starting with those with a contract under way |
| What would change the decision | the register missing the 10 minutes for two weeks running |

The last field protects everyone. It says that control is a task with conditions, and not a title.

## One sentence for each person in the room
**For whoever will lose control:** "Your check was good, and it was what showed the mistake. What changes is who writes. What do you need to receive, and how quickly?"

**For whoever will gain it:** "From April, when it is wrong, they will call you. What do you need in order to accept that?"

**For management:** "Today we have 214 customers with two home addresses. The change costs three weeks of one person and one more lookup per contract."

**For those who take the calls:** "Until 30 April, if the two screens disagree, credit's one holds. After that, the register's one holds. This paper stays beside the phone."

## Three weeks later, nobody was reading the proof of address any more
The hearing on the home address went well. The register, which is Vera's, controls the address. Credit requests the change and keeps the proof. Requests are answered in under 10 minutes, as agreed.

In May, Noemi takes 40 changes and looks at the proofs. **Four were no good**: two were more than 90 days old, one belonged to another person and the last was illegible. One in ten. Before the hearing, credit found a problem in 5 out of every 60, and none of those became a recorded address.

She asks Ivo, who had checked the proofs in credit for six years. "It is Vera who is in charge now." She asks Vera. "In ten minutes, I record. Checking is for whoever received the paper."

### Read the minutes before reading the people
The simplest explanation is in the row "Decision": *credit keeps the proof and requests the change*. There are two verbs, keep and request. **Nobody wrote check.** Ivo and Vera are doing what was signed, and each assumes that the other does the rest.

There is a second layer, best treated as a hypothesis. Until March, Ivo decided. He said "this one is not valid" and telephoned the customer. After the hearing, he began sending papers for someone else to decide, and his team's targets lost the line "proofs checked". Checking was the part of the job he was good at.

Björn Bartling, Ernst Fehr and Holger Herz created an experiment to measure how much the right to decide is worth, leaving out the gain it brings. The large majority of people valued deciding **for its own sake**, beyond the result [@bartling2014]. We read the abstract. It is a laboratory, and it does not say why Ivo stopped. It suggests that taking a decision away from someone has a cost, even when all else stays the same, and that cost did not appear in the minutes.

### Where to put the missing verb
| Way out | What it solves | What it creates |
|---|---|---|
| Give the recording back to credit | Ivo goes back to checking | The second owner, whom the hearing has only now removed |
| Vera checks everything | One person answers for it all | 60 a week, at 6 minutes: 6 more hours, and goodbye to the 10 minutes |
| Ivo checks and **signs** | The paper is read by the person who talks to the customer | The request waits when he is away |

Vera fears the third: "If he signs, he is in charge of my record". This lesson's test has the answer. Does Ivo change the state of the address? No. He produces something else: an **opinion** on the proof, with a date, a conclusion and an author. It is a separate record, which ends with a result, and its owner is Ivo. The address still has a single controller, who now refuses a request with no opinion.

There are two records, with two owners. The quarrel was about one of them, and the other had no name.

Noemi takes the proposal to both of them together and starts with Ivo. "At the hearing, we asked what you would lose. You said 'nothing', and I did not press you. I should have."

**The price.** Ivo has his name on every opinion again, and so on every mistake. He has to train a stand-in, because in the week he was away twelve contracts waited. And the three weeks of changes nobody read, 180 in all, have to be reviewed: that is 18 hours.

::: exercicio Which verb is missing?
A set of minutes says: "Purchasing registers the supplier. Legal receives the contract. Finance pays". Find the verb nobody was given, write the missing line and the question you would ask whoever stopped deciding.
:::
::: solucao
What is missing is **check** that the contract matches the supplier and the account to be paid. Line: "Legal issues an opinion on the contract within two days, with name and date. Finance refuses payment without an opinion. In case of absence, the named stand-in answers". Question: "Before, you used to stop some things. What were they, and who stops them now?".

**Marking, from 0 to 5.** Finds the verb, and not a culprit (1). The line has a person, a deadline and a result (1). Someone refuses when the result is missing (1). There is a way out for absence (1). The question treats what was lost as information (1).
:::

**One step up.** A principal rereads each set of handover minutes with five verbs in hand: see, check, request, record, notify. Whatever has no person beside it will vanish in silence. A director looks for the same vanishing in the targets. She celebrated "a single owner" in the quarterly report and, in the same month, deleted the checked proofs from credit's targets. Ivo read both and drew the conclusion they allowed.

## Exercises
::: exercicio 1. What is the shape of time?
For each record, say whether it ends with a result, goes on taking changes or opens and closes in shifts. **a)** The sheet of a card that can be blocked and unblocked. **b)** The request to raise a limit. **c)** The fraud team's duty shift. **d)** The history of a customer's limits. **e)** The answer to "is this document genuine?".
:::

::: solucao
**a)** It goes on taking changes. One day it will be cancelled, and while it exists nobody asks whether it is finished. **b)** It ends with a result: approved or refused. **c)** A shift. Many cases pass through one duty. **d)** It goes on, and in its own way: it only grows. **e)** It ends with a result, the opinion. If the document is examined again, another opinion is born.

If you answered that **a** ends, perhaps you were thinking of the blocking request, which is another occurrence, of another record.
:::

::: exercicio 2. Examine the pairs
A purchase dispute has these permissions. From **open**: add evidence (stays open), review (goes to under review), withdraw (closed). From **under review**: add evidence (stays under review), accept (accepted), deny (denied), withdraw (closed). From **denied**: appeal (under review). From **accepted** and **closed**: nothing.

**a)** For each pair of **different** moves possible in "under review", say the group: either order, one order only or conflict with no way back. **b)** The app lets the person withdraw and add evidence. The team reviews, accepts and denies in another system. Which pairs can happen at the same time, one on each side, and which are dangerous? **c)** Propose a small change.
:::

::: solucao
**a)** There are six pairs.

| Pair | One after the other | Group |
|---|---|---|
| add evidence and accept | evidence, then accept: allowed; the reverse is not | one order only |
| add evidence and deny | same as above | one order only |
| add evidence and withdraw | evidence, then withdraw: allowed; the reverse is not | one order only |
| accept and deny | neither order | conflict with no way back |
| accept and withdraw | neither order | conflict with no way back |
| deny and withdraw | neither order | conflict with no way back |

**b)** On one side are add evidence and withdraw; on the other, accept and deny (review has already happened). The four crossed pairs are: evidence with accept and evidence with deny, which have one order only; withdraw with accept and withdraw with deny, which are conflicts with no way back. The pair "accept and deny" is all on one side, and cannot happen between the two. There is a subtlety in the pair "evidence and deny". It fits the table if the evidence is placed first. But the team denied **without having seen** the evidence. The history accepted by the rule may be unfair to the person.

**c)** The app stops writing the withdrawal and starts **requesting** the withdrawal. The team's system decides, and replies "closed" or "already accepted, the amount comes back tomorrow". Adding evidence may stay in the app, with one precaution: evidence that arrives after the decision reopens the conversation, and that asks for a new move or a notice to whoever denied.
:::

::: exercicio 3. Ravi's count on another day
One day had 2 sessions, each with 4 events (open, degrade, normalise, close), and 500 payments with 3 events each. **a)** How many events were there? **b)** How many rows would the table with one payment per row have? **c)** The report says "the channel was degraded 500 times". Write the right sentence.
:::

::: solucao
**a)** 2 × 4 + 500 × 3 = 8 + 1,500 = 1,508.

**b)** Each payment carries its own 3 and the session's 4: 500 × 7 = 3,500.

**c)** "The channel was degraded twice, and 500 payments went through sessions that had degradation." Take care with the second half: it does not say that the 500 were affected. For that, compare the time of each payment with the degraded period.
:::

::: exercicio 4. One owner or two?
Decide in each case whether there is one record with a copy, two records or two controllers of the same record. **a)** Marketing keeps the customer's preferred nickname; the register keeps the civil name and the social name. **b)** The branch screen shows the card limit with the time of the lookup. **c)** The branch and the head office can both change the limit, each in its own system, and at night the higher one holds. **d)** The Recife branch and the Belém branch use copies of the same system, each with its own customers.
:::

::: solucao
**a)** Two records. The nickname may change without the register being wrong. Do confirm that nobody uses the nickname in a contract, and that marketing respects the social name the register reports.

**b)** One record and one honest copy.

**c)** Two controllers. "The higher one holds" is a tie-break rule, and not a control rule. If head office **lowered** the limit on suspicion of a scam and the branch did nothing, the night rule undoes the protection. The lowering move vanishes, with no refusal and no notice.

**d)** Groups. Each occurrence has one owner. The risk is the person who opens an account in both cities: there the scene changes to two owners. The question to ask is "what happens to someone who moves house?".
:::

::: exercicio 5. Prove, and then set the limit
Show that, if **all** the moves of a table are allowed in **all** the states, there is no conflict with no way back between two moves. Then explain why this does not authorise having two controllers.
:::

::: solucao
Take two moves A and B allowed in the starting state. After A, some state is reached. By hypothesis, every move is allowed in it, and so B is. The first queue, A and then B, respects the table. By the theorem, there is a single history, and the pair is not a conflict with no way back.

This does not authorise two controllers for three reasons. First, the final state may depend on the order: if A is "change to street A" and B is "change to street B", both queues are allowed and end in different streets. Second, the effect may lie outside the table, such as sending money twice. Third, a table that allows everything protects nobody: the absence of conflict was obtained by giving up the rule.
:::

## A qualifying case: two records of collateral
::: exercicio 6. The merger of Alameda and Banco Serra
Banco Alameda and Banco Serra, both fictional, have merged. Each has a system that controls the collateral for loans: property, vehicles and receivables. The board wants "a single record in 90 days". The facts:

- Alameda: 40,000 items of collateral. Serra: 25,000. There are 1,900 customers in both.
- In a sample of 200 of those customers, 34 have the same asset recorded in both systems.
- In 9 of the 34, both systems say that the asset is free for new lending, and it is not.
- The states are different. Alameda: proposed, active, released. Serra: active, in collection, released, written off.
- Serra's team says that "written off" and "released" are the same thing. Two people on the same team disagree.
- The commercial area does not accept a stop on new lending.
- The auditors want to know, for any past date, what each bank believed.

Write the recommendation: which scene they are in, who controls what, what to do this week, how to transfer and what **not** to unify.
:::

::: solucao A defensible answer, with comments
**The scene.** There are two at once. For most customers, groups: each item of collateral is in one place only. For those who are in both, two owners. Treating everything as the hard case would be expensive; treating everything as the mild one is dangerous.

**The size, with caution.** In the sample, 34 of 200 is 17%. Applied to 1,900, that gives about 323 customers with a repeated asset. The 9 serious cases are 4.5% of the sample, which suggests around 86 customers. These are estimates, and the one from 9 cases is very uncertain: a 95% interval runs from about 2.4% to 8.3%, or from 45 to 158 customers. It is unknown whether the sample was drawn at random.

**This week.** A provisional measure, without waiting for the single system. Every new item of collateral from a customer who is in both goes through a lookup on both sides before signing. That is at most 1,900 customers, and the commercial area goes on working with the rest. The 9 cases already found go to one person today, by name.

**Define the occurrence before joining.** What is "the same collateral"? A property has a land registry number; a vehicle, a chassis number; a receivable, the combination the rule defines. Without that definition, the conversion will join different assets and separate equal ones.

**Who controls.** One owner per type of asset or a single owner; both choices will do. What will not do is one owner per bank of origin after the cutover date.

**The states.** Do not accept that "written off" and "released" are equal while two people who work with them disagree. Ask for ten cases of each and see what they allow afterwards. The difference may be "the debt is over" against "the asset was sold". "In collection" does not exist at Alameda, and erasing it would lose information about people in difficulty.

**The transfer.** By type of asset, starting with the smallest volume. Close the old, check, open the new. Take the whole path and the open promises, such as releases requested and not completed.

**What not to unify.** The past. The auditors ask what each bank believed, and the answer is in two histories. Keep both, closed to change, and link them to the new number.

**The deadline.** Ninety days will do for one type of asset and for eliminating the two owners. For everything, the honest answer is that measuring is still to be done.

**Marking criteria.** A good answer (1) separates the scenes; (2) protects those at risk this week; (3) defines the occurrence before speaking of systems; (4) distrusts the equivalence between states; (5) preserves what each side believed; (6) treats the sample as a sample; (7) says what the new owner owes the others. Choosing Alameda's system because it is larger, with no other argument, is a weak answer, even if the choice turns out to be good.
:::

## Monday, one hour
**First 20 minutes.** Choose an important record and write the table of moves with those who work on it. Mark each refusal that exists only in people's heads.

**Another 20 minutes.** List all the places able to change the state. Include the spreadsheet, the emergency screen and somebody's direct access to the database.

**Last 20 minutes.** If the list has more than one place, mark the pairs with no way back and choose one to deal with this month. If it has only one, ask three neighbouring teams how long it takes to answer.

## A small, viable research project
**Question.** In a bank, do records with more than one place able to change the state produce more manual corrections than those with only one?

**Method.** Choose 30 types of record. For each, count the places that change the state, reading permissions and not documentation. Count the manual corrections in six months per thousand occurrences. Compare the two groups and, within each, the volume and the age of the system.

**Data.** Access logs, correction requests and one short interview per record.

**Threats to validity.** Thirty is few. Old records may have more places **and** more corrections for reasons of their own. A single, slow controller may hide the problem in spreadsheets, which do not enter the count. And those who correct by hand do not always leave a trace. So the result, if there is one, is an association inside one bank. To speak of cause, follow one record before and after its change of owner.

# lembrar
## What is firm and what is a choice
| Statement | What kind of support it has |
|---|---|
| Each Service Domain has a single type of control record | definition in the model |
| The ending of the name signals the behaviour and suggests the shape of time | the first part is the model's; the second, this lesson's |
| In about 90% of the files read, the ending gets the most common creation term right | our count, release 14.0, 231 files |
| Two obedient controllers can add up to an impossible history | proved |
| The Brazilian rule on receivables requires checking that the record is unique | read in the rule |
| The single controller became a local monopoly and made the lookup expensive | the Central Bank's diagnosis in 2024 |
| One controller per record reduces cost or errors in banks | we found no study that compares |

## What is still debated
**Who defines the states: the standard or the bank?** BIAN says that the cycle exists and leaves the states open. Two banks that use the same domain may have different lists and both say they follow the standard. For a conversation with a supplier, that weighs. A viable investigation: gather the lists of states of five banks for the same domain and measure how far they coincide. The difficulty is obtaining the lists.

**Can there be two controllers on purpose?** Yes, when no pair of moves has no way back and none touches the world outside. Writing a text with several hands works like this, as [aula:crdt] shows. In a bank, the moves that matter tend to be the ones with no way back. What is missing is someone to count, in real records, what share of the moves is harmless.

**And if an autonomous program can request changes?** An assistant that reads the conversation and triggers the cancellation is one more place able to act. Give it the same treatment: it **asks**, the owner decides and notes who asked. The open question is who answers for the request, and it is more legal than technical.

## What would make this lesson change its advice
- A comparison between banks showing that the delay of the single controller costs more than the divergence between two.
- Evidence that reconciling afterwards, with good rules, settles almost all the pairs we call conflicts with no way back.
- An industry catalogue that came to define states and refusals, and not only names.

## Six questions for the next review
1. What is the occurrence, and how do we know it is the same one?
2. Does this end, go on or open and close?
3. What does this record refuse?
4. How many places can change the state, counting the spreadsheet?
5. What does the controller owe to those who depend on it?
6. Who checks, without being able to change?

If there is time for only one, ask the fourth. The answer almost always surprises whoever replied "one".
