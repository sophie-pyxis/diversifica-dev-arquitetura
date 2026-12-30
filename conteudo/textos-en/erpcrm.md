# ideia
## A document is a statement that somebody signs
The first pass showed six documents and six dates. We can go deeper with one question: what does each of them **state**, and what happens to the company if the statement is false?

::: definicao Business record, in this lesson
A statement kept in a system, with five parts:
1. **who states it**, the person or program that answers for it;
2. **the fact** stated, in a sentence that can be true or false;
3. **the date** on which the fact happened, which may differ from the date it was typed;
4. **the evidence**, what an outsider would consult to check it;
5. **who loses** if it is false.

A **document** is the record another department uses in order to act. The definition belongs to this lesson.
:::

With those five parts, the chain at Casa Jatobá looks like this.

| Document | The sentence it states | Evidence an outsider would accept | Who loses if it is false |
|---|---|---|---|
| Opportunity | "The school may buy" | almost none: the memory of a conversation | whoever planned on it |
| Order | "The school has committed to buy" | accepted quote, message, signature | the factory, which cut the wood |
| Shipment | "60 tables have left" | delivery receipt, stock count | whoever promises what is no longer there |
| Invoice | "The school owes 36 thousand by 20 April" | the bill plus proof of delivery | the cash desk, which counts on the money |
| Payment | "36 thousand came in" | the bank statement | the school, charged twice |

Read the third column from top to bottom. The evidence gets stronger on every row, and it leaves the company: it starts in a salesperson's memory and ends on a bank's paper. That is the axis that separates the two systems. The CRM is good at keeping statements that are **weak and useful**. The ERP keeps statements that are **strong, and that other departments depend on**.

This explains a common quarrel. Someone who asks for "the CRM to be as exact as the ERP" is asking a conversation to carry the proof of a bank statement. What can be required of the CRM is something else: that a weak statement be marked as weak.

## CRM is the name of a program and also of a strategy
The acronym misleads because it names two things. Adrian Payne and Pennie Frow proposed treating customer relationship management as a strategic approach. The abstract of their article identifies three perspectives in circulation and organises five processes that cross departments: developing strategy, creating value, integrating channels, managing information and assessing performance [@payne2005]. The program lives in one of them, the information one.

A Brazilian master's dissertation shows what happens when the other four are missing. Mayumi Kawakami Fores studied a medium-sized company, in analytical instruments, before and after it introduced an analytical CRM, with a statistical technique that follows the same customers over time. According to the abstract, the average value of a purchase, the sale of other products and retention all rose. But introducing the technology on its own was linked to a negative result for the relationship with the customer, and the author puts that down to people and processes missing from the same strategy [@fores2015]. It is a single case, and we read the abstract. It works as a warning: improving after buying the program and improving **because of** it are two statements.

The ERP has the opposite confusion. Its name speaks of resource *planning*, and what most people meet is the *recording* of transactions. Lindomar Oliveira and Kazuo Hatakeyama questioned the people in charge of technology at thirty of the fifty largest manufacturers in Brazil. The difficulty most often marked as great was fitting the system to the business processes, at 57%. Close behind came the lack of a long-term view, at 53% [@oliveira2012, p. 602-603]. The system that promises to plan records very well, and plans less than its name suggests.

## Before both, there was a proposal to keep the fact, and not the account
In 1982, William McCarthy published an accounting model designed for a setting in which accountants and non-accountants use the same data about the same phenomena. It models three sets, resources, events and agents, and the relationships among them. Hence the name REA. The abstract says that the objects of traditional double-entry accounting can be reconciled with this representation [@mccarthy1982].

Applied to Casa Jatobá, the model looks like this. **Resources**: tables and money. **Events**: the delivery and the payment. **Agents**: the school, Ruben, Tomé. The sale is the pair of events: the company gives up one resource because it receives, or will receive, another. Applying it to the case is our own step.

```svg alt="Two rows of boxes: tables, delivery, Ruben and the school; money, payment, Tomé and the school; a yellow link joins delivery and payment" legenda="Read each row from left to right. The yellow link is the sale: one event exists because of the other. No box is called “receivable”, because that value is calculated."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">resource</text><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">event</text><text x="334" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">agents</text><rect x="14" y="62" width="104" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="66" y="89" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Tables</text><rect x="148" y="62" width="104" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="200" y="89" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Delivery</text><rect x="282" y="42" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">Ruben</text><rect x="282" y="90" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="114" font-size="15" fill="#e6edf3" text-anchor="middle">the school</text><path d="M118 84H148" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 78L282 62" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 90L282 106" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="14" y="198" width="104" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="66" y="225" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Money</text><rect x="148" y="198" width="104" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="200" y="225" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Payment</text><rect x="282" y="178" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">Tomé</text><rect x="282" y="226" width="104" height="36" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="334" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">the school</text><path d="M118 220H148" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 214L282 198" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M252 226L282 242" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M200 106V198" fill="none" stroke="#facc15" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M200 106V198"/></circle><rect x="208" y="130" width="150" height="34" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="283" y="152" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">one for the other</text><text x="200" y="292" font-size="15" fill="#e6edf3" text-anchor="middle">Receivable = deliveries less payments</text></svg>
```

Notice what is missing from the drawing: "trade receivables". In the model, that account is not a thing in the world. It is a **calculation**: the deliveries made to the school less its payments. The balance appears when somebody asks, for any date.

That is the most useful idea in this part. If the company keeps dated events, any department can work out its own figure. If it keeps only one department's result, the others have to ask that department, like the forty messages a day that reached Inês. The section "Watch it unfold" turns this into a program and a proof.

## The accounting rule separates four situations that conversation lumps together
At the meeting on 31 March, "the school owes" sounded like a clear sentence. The Brazilian revenue standard, CPC 47, which corresponds to IFRS 15, shows that it can mean four things. The test crosses two facts: has the company delivered? And does the right to charge depend on time alone?

| What has happened | Name in the standard | Example at Casa Jatobá |
|---|---|---|
| Delivered, and only the due date is still to come | **receivable** | the 60 invoiced tables |
| Delivered, and the right to charge still depends on something else | **contract asset** | assembly done, and the contract allows charging only when the whole room is ready |
| Paid, or already able to charge without condition, and not yet delivered | **contract liability** | a deposit paid for the chairs |
| Nothing delivered or paid | in general, no balance | the 20 missing tables |

A receivable is the unconditional right, the one for which only the passage of time is required [@cpc47, item 108]. The contract asset comes from item 107, and the contract liability from item 106 [@cpc47]. Revenue is recorded when the company satisfies the obligation, transferring **control** of the good or service to the customer [@cpc47, item 31]. Issuing the invoice, on its own, does not appear in that sentence.

The consequence for anyone connecting systems is direct. "Invoiced" and "revenue" coincide in the school's case, because the goods left and the bill was born on the same day. They part company with deposits, services over time, consignment and goods invoiced for later delivery. Whoever copies the invoice value into a field called "revenue" is right in the plain case and silently wrong in the others. The company's accountants decide the classification; whoever designs the integration needs to know that four cases exist.

## Two departments, one word, and neither of them wrong
Dalva and Inês laughed at the word "account". Vladik Khononov tells the same story about the word *lead*, the interest of a possible customer. For the marketing team of a telesales company, it is an event: somebody left their contact details. For sales, it is a long process, with calls, pauses and an ending [@khononov2021, p. 34]. He rejects the most tempting way out, a single model to serve every department: such models, he says, end up serving each of them badly [@khononov2021, p. 35].

Casa Jatobá has at least five words of this kind: account, sale, customer, delivery and closed. "Closed" is the most dangerous. For sales, a closed deal is one that was **won**. For finance, a closed month is one that **nobody touches any more**. A message saying "the school is closed" may authorise a visit or forbid a correction.

Khononov's answer is to give each word a boundary inside which it has one meaning. [aula:contexto2] covers how to draw that boundary. One consequence matters here: the link between CRM and ERP is a **translation**, and translation needs someone who knows both languages.

## Every document has a twin on the other side
So far we have looked only at Casa Jatobá. The school has systems too. Our sale is its purchase, our shipment is its arrival, and what Casa Jatobá has to collect is what the school has to pay.

| At Casa Jatobá | At Maré School | Normal difference between the two |
|---|---|---|
| sales order | purchase order | none, once confirmed |
| shipment of 60 tables | receipt of 60 tables | time on the road, and breakages |
| receivable, 36 thousand | payable, 36 thousand | an invoice issued and not yet arrived |
| payment received | payment made | a day or two of banking |
| **opportunity** | **does not exist** | the school does not know it has a 70% chance |

The last row is the one that best separates the two systems. Almost everything the ERP keeps has a twin outside the company, someone to check it with. The pipeline has none. Nobody outside signs a chance.

Auditing standards use the same idea. The United States standard on evidence says that, in general, information from a knowledgeable source independent of the company is more reliable than information obtained only inside it, and that an original document is worth more than a copy [@pcaob1105]. It is the third column of the opening table, in the words of people who check accounts for a living. So when two internal figures disagree and nobody can settle it, the shortest way out is often to ask the customer what **they** have written down.

There is an uncomfortable asymmetry in this. The school knows how much it owes, and does not know what the CRM says about it. "Indecisive buyer, keeps pushing for a discount" is free text about an identifiable person, written by someone who never imagined her reading it. Personal data in a CRM has its own rules in Brazil, which are the subject of [aula:lgpd]. The test for living together is older than the law: write what you would read aloud to that person.

# imagine
## What the two notebooks teach and what they hide
**Where the image is right.** The notebook on the counter can have crossings-out, doubts and nicknames. The one in the kitchen cannot. The difference does not come from how careful the writer is. It comes from what happens next: somebody buys eggs because of the second one.

**Where it misleads.** Both notebooks sit in the same shop, and anyone in doubt shouts across the counter. In a company, people are in different buildings and on different shifts, and the question becomes message number forty-one in Inês's inbox. Distance turns a five-second doubt into an integration project.

**What it hides.** The story does not say who writes in each notebook, or who reads it. If the baker checks only her own, the conversation about coconut is lost. If the owner starts adding up the counter conversations to set targets, the assistant will write down fewer conversations, or better ones than she actually had. A notebook changes when its use changes. The section "Break it on purpose" brings research on this.

There is also a third notebook that nobody mentions: the scrap of paper in the baker's pocket, with the right setting for the old oven. Every company with an ERP has the equivalent, usually a spreadsheet. It comes back later too.

# preveja
## "One system would end the argument"
It is the most common prediction when people see Célia's four answers. It fails for a reason that was already in the case: Ruben and Inês used **the same** system and gave different answers, 60 tables and 36 thousand. There was one database. There were two questions.

The survey by Oliveira and Hatakeyama has a curious number on this. Among the benefits of an ERP, only 17% of respondents marked the single database as of great importance, and 30% marked it as of little. The integration of processes, by contrast, got 70% [@oliveira2012, p. 605]. And the reliability of the data appeared as a great difficulty for 44% [@oliveira2012, p. 602]. The people who answered were in charge of technology, with 2006 data, speaking about their own companies. With that caveat, the reading is: what helped was work passing from one department to another, and not the data being in one place.

## "The bigger number is sales exaggerating"
Dalva's 48 thousand was no exaggeration. It was the right answer to "how much has the school committed to buy?". Anyone who predicts bad faith looks for a culprit. Anyone who predicts different questions looks for a name. The second search usually ends sooner.

There is a quick test. Ask the person: "what would have to happen tomorrow for your number to change?". Dalva will say: "the school cancelling part of it". Ruben will say: "another lorry leaving". Inês: "me issuing another invoice". Tomé: "a payment landing". Four triggers, four numbers. If two people give the same trigger and different numbers, then there is an error to look for.

## "The gap between CRM and ERP is an integration fault"
Sometimes it is. Before raising a ticket, do the sum. Every difference between what was ordered and what reached the bank divides into three pieces, with nothing left over:

$$ P - R = \underbrace{(P - E)}_{\text{to deliver}} + \underbrace{(E - F)}_{\text{to invoice}} + \underbrace{(F - R)}_{\text{to collect}} $$

$P$ is the value ordered, $E$ delivered, $F$ invoiced and $R$ received, all at the same price and on the same date. The equality does not depend on the company: open the brackets, and $E$ and $F$ cancel out. What does depend on the company is each piece having **an owner and a normal time limit**.

| Piece | Maré School, 31 March | Hotel Duna, 10 May | Who answers | When it stops being normal |
|---|---|---|---|---|
| to deliver | 12 thousand | 16 thousand | warehouse and factory | past the agreed date |
| to invoice | 0 | 0 | invoicing | a day after leaving |
| to collect | 36 thousand | 2 thousand | finance | past the due date |
| **ordered less received** | **48 thousand** | **18 thousand** | | |

A fourth piece appears when the comparison starts in the CRM: opportunities marked as won that never became an order, and orders whose opportunity nobody marked. That was the case of O-31. If some difference remains after you have filled in the rows, that remainder is the error. It is usually much smaller than the first fright.

::: limite What the sum assumes
The same price from order to payment, with no returns, discounts, freight, tax or foreign currency. Each of those becomes one more row, with a name of its own. The sum still closes, because it adds up neighbouring differences. What it does not do is say whether the **facts** are true: an invented shipment closes as neatly as a real one.
:::

# rodar
## The four answers come from the same list of facts
McCarthy's proposal fits in a few lines of program. The list `events` holds one fact per line, with a date, a kind and a value in thousands. Nobody keeps any balance. The function `total` adds up what had already happened by a given day, and each column of the output is a subtraction.

```python rodar
events = [
    ("03-02", "chance", 48),
    ("03-10", "chance", -48),
    ("03-10", "order", 48),
    ("03-20", "delivery", 36),
    ("03-20", "invoice", 36),
    ("04-18", "cash", 36),
]


def total(kind, day):
    return sum(v for d, k, v in events if k == kind and d <= day)


print("day    chance deliver invoice collect received")
for day in ("03-05", "03-10", "03-31", "04-18"):
    c, o, d, i, r = (total(k, day) for k in ("chance", "order", "delivery", "invoice", "cash"))
    parts = [o - d, d - i, i - r, r]
    assert sum(parts) == o
    print(day, *(f"{x:7}" for x in [c, *parts]))
```

Find the row for 31 March. The last four columns add up to 48: 12 to deliver, 36 to collect. Dalva, Inês and Tomé read different columns of the same row, and Ruben's figure is Dalva's less the first of them. The `assert` checks the sum on every date. If it ever failed to close, the program would stop.

The chance also has an exit event, with a negative value, on the same day the order is born. It is the "won" mark that was missing in the case of the slide. Delete that pair of events and the school appears twice again.

::: teorema Keeping dated facts lets you answer about any past day
Let $L$ be a list of dated events, which can only be added to, and in which each event carries the date on which it happened. Then every balance that is a sum of events up to day $t$ can be worked out later, for any $t$. If the company keeps only the current balance, this is not possible in general.
:::
::: demonstracao
**First part.** The balance on day $t$ is $S(t) = \sum_{d_i \le t} v_i$, where $d_i$ is the date and $v_i$ the value of event $i$. The terms depend only on events dated up to $t$. As nothing is deleted, all of them are in $L$ at any later moment. So $S(t)$ can be worked out again.

**Second part.** One counterexample is enough. Company A: delivers 36 on 20 March and receives 36 on 18 April. Company B: delivers and receives nothing. On 30 April, both have a receivable balance of zero. On 31 March, it was 36 in A and zero in B. The same current balance corresponds to two different pasts, and no sum performed on it can tell them apart.
:::

The first part has a hidden condition: "nothing is deleted". That is why posting L-955 did not erase L-801. It has a second one, less often remembered: the date something **happened** must be kept alongside the date it was **recorded**. A shipment of 31 March typed on 2 April changes the March that has already been counted. The two dates let you answer "how much was it" and also "how much did we think it was". [aula:eventodominio] and [aula:extrato] continue this subject.

```svg alt="Three bars of the same length, 48 thousand. On 10 March, all to deliver; on 31 March, 12 to deliver and 36 to collect; on 18 April, 12 to deliver and 36 received" legenda="Each bar is worth 48. Move down from one date to the next: the length does not change, only the division does. A bar of another size would be an error to look for."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">The 48 thousand order, divided on three dates</text><text x="14" y="70" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">10 Mar</text><rect x="96" y="44" width="247.0" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="219.5" y="70" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">48</text><text x="372" y="70" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><text x="14" y="126" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">31 Mar</text><rect x="96" y="100" width="59.5" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="125.8" y="126" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12</text><rect x="158.5" y="100" width="184.5" height="40" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="250.8" y="126" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="372" y="126" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><text x="14" y="182" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">18 Apr</text><rect x="96" y="156" width="59.5" height="40" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 4"/><text x="125.8" y="182" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">12</text><rect x="158.5" y="156" width="184.5" height="40" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="250.8" y="182" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">36</text><text x="372" y="182" font-size="16" fill="#a9b7c6" text-anchor="middle">48</text><rect x="14" y="222" width="18" height="18" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/><text x="40" y="236" font-size="15" fill="#e6edf3" text-anchor="start">to deliver</text><rect x="142" y="222" width="18" height="18" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="168" y="236" font-size="15" fill="#e6edf3" text-anchor="start">to collect</text><rect x="270" y="222" width="18" height="18" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="296" y="236" font-size="15" fill="#e6edf3" text-anchor="start">received</text></svg>
```

## The CRM pipeline is a sum of bets
In the other system the arithmetic changes. The 48 thousand opportunity will not become 30 thousand: it will become 48 or zero. The CRM usually shows the **weighted total**, each value times its chance. That total answers one question, "how much would it be on average, if this month happened many times over?". Directors usually hear another: "how much is coming in?".

The program takes five invented opportunities, in thousands, and goes through the 32 possible outcomes. It assumes that one sale does not influence another.

```python rodar
from itertools import product

deals = [(48, 0.7), (20, 0.5), (15, 0.6), (90, 0.2), (12, 0.8)]


def distribution(deals):
    d = {}
    for case in product((0, 1), repeat=len(deals)):
        chance, value = 1.0, 0
        for won, (v, p) in zip(case, deals):
            chance *= p if won else 1 - p
            value += v * won
        d[value] = d.get(value, 0) + chance
    return d


d = distribution(deals)
mean = sum(v * p for v, p in d.items())
print("pipeline total:", sum(v for v, _ in deals))
print("weighted total:", round(mean, 1))
near = sum(p for v, p in d.items() if abs(v - mean) <= 5)
print(f"chance of landing within 5k of it: {near:.0%}")
below = sum(p for v, p in d.items() if v < mean / 2)
print(f"chance of less than half of it: {below:.0%}")
mode = max(d, key=d.get)
print(f"most likely total: {mode}, at {d[mode]:.0%}")
```

Read the first line of the output as the dream, 185, and the second as the average, 80. The third is the surprising one: there is a 12% chance of the month ending within 5 thousand of the average. The most likely total is 75, and even that happens in only 13% of cases. There is an 18% chance of getting less than half.

The culprit is the 90 thousand opportunity, with a 20% chance. It puts 18 thousand into the weighted total, and in no outcome do 18 thousand come in. The standard deviation of the total, the typical distance between the result and the average, is 44 thousand. Without that deal, the average drops to 62 and the deviation to 26.

Three rules of use follow:
1. **Show a range.** "Between 40 and 125, centred on 80" helps the cash desk more than "80.2".
2. **Take out of the total the deal that is too big for it**, and treat it as a separate decision: "with it" and "without it".
3. **Distrust independence.** If the five customers depend on the same public budget, they win or vanish together, and the true range is wider than the calculated one.

## Where does the 70% come from?
The program accepted the chances without asking. Somebody wrote them. In Salesforce's training documentation, each opportunity stage is tied to a forecast category, and the company can adjust that link and the confidence percentage of each category [@trailhead2026]. In other words: in a common setup, the 70% says **which stage** the conversation is in. It was not measured on that customer.

Whether it deserves trust can be measured. Gather last year's finished opportunities, group them by the chance they carried on a fixed date and count how many were won.

::: exemplo Casa Jatobá's pipeline over a year, with invented figures
| Written chance | Opportunities | Won | Share won | Expected |
|---|---|---|---|---|
| 80% | 30 | 18 | 60% | 24 |
| 50% | 40 | 14 | 35% | 20 |
| 20% | 50 | 9 | 18% | 10 |
| **total** | **120** | **41** | **34%** | **54** |

The team expected 54 sales and got 41. The error is not spread evenly: the 20% stage was right, and the 50% and 80% ones promised too much. Changing 80 to 60 and 50 to 35 mends the total without anyone working harder.
:::

```svg alt="Chart with the written chance across and the share won upwards. The points are 20% with 18%, 50% with 35% and 80% with 60%, the last two below the dashed line" legenda="If every point fell on the dashed line, the written chance would be honest. The red stroke shows how much the stage promised beyond what it delivered. Invented figures."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M70 30V220H370" fill="none" stroke="#475569" stroke-width="2"/><path d="M70 220L370 30" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><text x="130.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="62" y="187.0" font-size="15" fill="#a9b7c6" text-anchor="end">20%</text><text x="220.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="62" y="130.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="310.0" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text><text x="62" y="73.0" font-size="15" fill="#a9b7c6" text-anchor="end">80%</text><circle cx="130.0" cy="185.8" r="8" fill="#facc15"/><text x="144.0" y="201.8" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18%</text><path d="M220.0 125.0V153.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="220.0" cy="153.5" r="8" fill="#facc15"/><text x="234.0" y="169.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">35%</text><path d="M310.0 68.0V106.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="310.0" cy="106.0" r="8" fill="#facc15"/><text x="324.0" y="122.0" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">60%</text><text x="220" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">chance written in the CRM</text><text x="80" y="26" font-size="15" fill="#e6edf3" text-anchor="start">share that was won</text><text x="220" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">dashed: promise equals result</text></svg>
```

The example takes three precautions. The chances are the ones that were written on a **fixed date** in the past. If we use the last chance before the end, it is already close to zero or to a hundred, and accuracy looks superb. With 30 cases, the 60% share has a wide margin: something like 42% to 78%, by the usual two standard errors. And the table measures the **stage**, and not the person. The same table per salesperson, with eight cases each, mostly measures luck.

## Is the machine better than the seller? Nearly always, in the published case
Junchi Yan and colleagues, at IBM, tested this with the service opportunities of a large technology company that sells to other companies. They compared a statistical model with the rating given by the sellers, in eight geographical slices and two quarters. The paper describes the starting problem plainly: rating by hand carries personal bias, and teams are hard to compare, because some overestimate and others underestimate [@yan2015, p. 2].

By the quarterly averages in the paper's tables, the model came out ahead in 13 of the 16 comparisons. The count is ours [@yan2015, p. 4]. In three the sellers won, and two of those were in the same region. The authors do not explain why.

::: limite What this result allows us to say
One company, one line of services, two quarters of 2014, authors who built the model. The measure used assesses the **order** of the opportunities, which deserve attention first, and not whether 70% means 70%. The study does not show that the forecast improved sales. And the human rating and the model read the same database: if sellers stop writing in the CRM, the model has nothing to go on either.
:::

## How often does the nightly copy mislead?
The lesson's decision accepted up to a day of delay in the CRM. "Up to a day" is a measure on the clock. What matters to Dalva is another one: in how many look-ups will she read something that has already changed?

The figures in the case and three assumptions give an estimate. There are 120 orders a month, or 5.5 per working day, with 22 days. Each order goes through three changes: it left, it was invoiced, it was paid. That is 16.4 changes a day. Suppose an order stays open for 30 working days, from the yes to the payment. By the law in [aula:little], there are on average $5.5 \times 30 \approx 164$ orders open at once.

In the middle of the working day, half of the day's changes have already happened: 8.2. Last night's copy knows nothing about them. The share of orders with an old status on the screen is $8.2 / 164 = 5\%$. If the 12 people make 60 look-ups a day, about **3 show something out of date**, against the 40 messages Inês used to get.

The sum also says what would change the decision:
- **Concentrated look-ups.** Someone about to visit a customer looks precisely at the order that is moving. If its chance of having changed today is three times the average, that is 9 look-ups, and not 3.
- **Short cycle.** With orders open for 3 days, 16 are open, and half of them change before midday. The nightly copy is no longer good enough.
- **Cost of each mistake.** Three stale readings a day are tolerable when the screen shows the time of the copy. Without the time, each of them may become a promise.

The frequency of the copy, then, is chosen by the ratio between the speed of change and the size of the order book, and not by the hurry of whoever asks.

# linhas
## The moment the table changes hands
Line 5 of the sheet said that the revenue rule belongs to the accountants. The mechanism is worth knowing, because it decides which field the integration should carry.

When the obligation is met at a specific moment, CPC 47 asks us to find the moment at which the customer obtains control. It lists indicators, without giving any of them a fixed weight: the present right to payment, legal title, physical possession, the risks and rewards of ownership, and the customer's acceptance [@cpc47, item 38]. The standard itself warns that physical possession can mislead. In consignment, another company holds the goods and the seller still controls them. In a sale that is invoiced with delivery postponed at the buyer's request, the opposite happens [@cpc47, item 38 and B77 to B79].

Now reread Casa Jatobá's sheet with that list in hand. Each indicator lives in a different place:

| Indicator | Where it usually is | What the integration carries |
|---|---|---|
| right to payment | payment terms, in the order | the terms, and not only the value |
| title and risks | contract: who pays if the lorry overturns | the delivery clause |
| physical possession | receipt signed at the school | the date of **arrival**, and not only of leaving |
| acceptance | conversation, message, signed form | the attachment, often in the CRM |

The last row turns an assumption upside down. The CRM, home of the weak statements, sometimes holds the only proof of acceptance. Whoever deletes the conversation history of a closed account may be deleting the evidence for some revenue. Before you set a disposal period, ask accounting and legal.

And the shipment records **leaving**. If the contract says that the risk passes only at the school's door, a load that leaves on 31 March and arrives on 2 April belongs to April. The program in the previous section treated delivery and leaving as the same day, because in the case they were. A real system needs both dates.

## The two legs of a posting catch one kind of error and let another through
Posting L-801 moved two accounts by the same value. The sheet left out the day's second posting, the one for cost. Suppose each table costs 380 to make.

| Posting | Account that receives | Account that gives | Value |
|---|---|---|---|
| L-801, the sale | trade receivables | sales | 36,000 |
| L-802, the cost | cost of goods sold | stock | 22,800 |
| L-955, the payment | bank | trade receivables | 36,000 |

The margin on those 60 tables, 13,200, appears only because the first two exist. Whoever takes only L-801 to the CRM shows Dalva a sale without a cost, and she negotiates discounts in the dark.

The rule of double entry says that, in each posting, the total of the accounts that receive equals the total of those that give. A guarantee and a limit follow.

::: teorema The trial balance always closes, and so it proves little
If every posting has two equal sides, the sum of the two sides of **all** accounts is equal, for any set of postings. Therefore, a closed trial balance does not distinguish a right set from a set in which a whole posting is missing, in which one posting went in twice, or in which the wrong account was chosen.
:::
::: demonstracao
Add up the difference between the sides, posting by posting. Each term is zero, and a sum of zeros is zero, for any subset, with any repetition. Changing the account on one side changes where the value lands, and not the value. In all three cases of error, the difference is still zero.
:::

What the trial balance catches is a posting with only one side or with different values. Today the ERP will not even let that be saved. The errors that remain are exactly the ones it cannot see, and for those the company has to follow the previous document, as [aula:pontaponta] does, or ask the twin on the other side.

## A lorry at 11 pm on 31 March
The date looks like the most innocent field in the system. Three companies with the same lorry may have different Marches.

A load of 10 tables, 6 thousand, leaves at 11 pm on the 31st. The driver reaches the school at 9 am on the 1st. The checker types in the shipment at 8 am on the 1st, when the shift begins. The invoice is born at 8:05.

| Date rule used in the figure | March | April |
|---|---|---|
| when the lorry left | 6 thousand | 0 |
| when somebody typed it | 0 | 6 thousand |
| when the school received it | 0 | 6 thousand |
| invoice date | 0 | 6 thousand |

Three rules agree here, and for different reasons: if the night shift starts typing at the time, one of them changes sides. Auditors call this the **cut-off**, the border between one period and the next. The question "which date?" has no technical answer. For revenue, the standard and the contract decide. For freight, leaving counts. To measure punctuality with the school, arrival. The system needs to keep all four under different names. A field called only `date` is a quarrel booked for the end of the month.

## The generic package was negotiated too, and the page was full
When consultants say "this is the system's standard", it sounds like a law of nature. Neil Pollock, Robin Williams and Luciana D'Adderio went to see how such a standard is born. They followed two packages for universities, one of them an SAP module. In meetings in Germany, people from more than a dozen universities explained their own rules, and a consultant tried to gather everything on overhead projector slides [@pollock2007, p. 8-9].

The authors gave the work a name: **generification**. A need entered the product only if another university recognised it. The participants learned to look for allies, saying "we do the same" [@pollock2007, p. 11]. Whatever belonged to one alone was left for later, at the expense of whoever had asked. One university needed to keep the former surname of people who married. The request was classed as specific and handed back [@pollock2007, p. 11-12]. At another point, when a participant was about to list more differences, the answer was that the page was full [@pollock2007, p. 12].

The study is an ethnography of two products and does not measure quality. It changes the question we ask about a missing field. Instead of "why are we so odd?", ask "who was in the room when this was designed, and are we like them?". Sometimes the answer is that nobody would miss the local habit. Sometimes it is that the habit exists because of a Brazilian law. Oliveira and Hatakeyama record adapting to the country's economy and legislation as a great difficulty for 37% of the manufacturers [@oliveira2012, p. 602]. Deciding between adjusting the process and adjusting the system is the lesson [aula:implantarerp].

### Being the favourite customer has a price
The other package in the study came from a smaller company, with more than forty universities as customers [@pollock2007, p. 6]. It divided them into three groups: strategic, consultative and transactional. The first two were heard about the future of the product. The last were kept at a distance because, as the director put it, they did not want to spend [@pollock2007, p. 14]. What counted was the date of arrival and the willingness to **change their own way of working** to fit the model. Those who accepted gained a voice in the design [@pollock2007, p. 15].

For Casa Jatobá, this becomes three questions before signing. Which group does the supplier put us in? What does it expect in return for listening to us? And who, in our own house, will pay for that change? The answer to the third is hardly ever the person who signs. If sales starts recording the reason for every loss because the supplier needs that field filled in to sell a new module, Dalva's team is working for the future of someone else's product. It may be worth it. It needs to be said.

The consultants stand somewhere between the two. They know the standard, and Otávio's experience with ten similar companies is truly useful. They are also paid per project delivered, and not per quarrel avoided. Asking them "what usually goes wrong after you leave?" tends to yield more than asking for the list of best practices.

## Where to draw the border when both products offer the same screen
The TOTVS ERP cited in this lesson's sources also records opportunities. Nothing stops a CRM from issuing orders. The acronym in the contract does not decide who keeps what. Four questions do, and their order matters:

1. **Who has to act because of this record?** If the factory cuts wood, the record must live where the factory works, or get there before the cut.
2. **What has to be true at the same time?** Reserving stock and accepting the order should happen together. Split across two systems, somebody sells the last table twice. The technical name of the problem and the ways out are in [aula:duplaescrita].
3. **Who may correct it, and who needs to know that it was corrected?** An order changed after the shipment is another matter, with another approval.
4. **Which system stays standing if the other is replaced?** The CRM contract may end in two years. The accounting history is kept because the law requires it.

The answer may vary by field: the buyer's phone number is born in the CRM, and the credit limit in the ERP. That field-by-field division is the lesson [aula:mestreerp]. And [aula:fonteverdade] shows why "who is in charge" is several powers, which may be in different hands.

## The link between O-31 and P-207 is worth more than the two figures
When the slide was mended, the decisive piece was one line: "O-31, linked to order P-207". It looks like a data entry detail. Without it, three questions have no answer: which opportunities were won and have not become orders, which orders were born without a conversation, and how long passes between the yes and the commitment.

Nor is the link always one to one. The school may close one conversation and place three orders, one per building. A hotel chain's yearly order may gather five conversations. So the link deserves to be kept as a record of its own, with both ends and the date, and not as a field inside one of the sides. A field accepts only one value, and the second link would erase the first.

::: experimento Measure the link in your company, in an hour
Ask for thirty opportunities won last quarter, drawn at random. For each one, look for the order. Note four outcomes: found by number; found by name and value; found more than one; not found. Only the first counts as a link. With 30 cases, a result of 60% means something between 42% and 78%. That is too little for a report and enough to decide whether to investigate.
:::

# quebre
## The order was true, and the date was chosen
The slide in the first pass counted the same sale twice. The next case is harder: no document was false.

In 2021, the United States securities regulator closed a case against the sportswear maker Under Armour, which agreed to pay a penalty without admitting or denying the facts described. According to the order, the company had been announcing yearly revenue growth above 20% for 26 quarters. In 2015, internal forecasts fell below what analysts expected. Management had people look for orders that customers wanted to receive **in the following quarter** and asked those customers to accept delivery earlier [@sec2021, p. 2-3].

Over six quarters, about 408 million dollars of orders changed date. Without that, the company would have fallen short of expectations in every one of them [@sec2021, p. 2]. In some cases the customer got a discount and longer to pay in return. One of them asked for 30% off to take still more goods early, and got 25% [@sec2021, p. 6].

The footnote in the order is the part that matters most to this lesson. The document does **not** find that the revenue was recorded against accounting rules [@sec2021, p. 2]. The order existed, the goods left, the invoice was issued. The problem raised was another: explaining the growth by new products and the strength of the brand, without saying that part of it came from sales taken from the future.

```svg alt="Two quarters side by side. A block leaves the next quarter, which keeps an empty dashed space, and lands on top of the current one" legenda="Follow the arrow. Nothing was made up: the same block changed quarter. Looking at one column alone shows growth. Not to scale."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="110" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">this quarter</text><text x="290" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">the next one</text><path d="M200 14V214" fill="none" stroke="#475569" stroke-width="2" stroke-dasharray="4 5"/><rect x="40" y="110" width="140" height="90" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="110" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">own orders</text><rect x="40" y="62" width="140" height="44" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="110" y="89" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">pulled in</text><rect x="220" y="156" width="140" height="44" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="290" y="183" font-size="15" fill="#e6edf3" text-anchor="middle">own orders</text><rect x="220" y="108" width="140" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="290" y="135" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">no longer there</text><path d="M290 104C290 60 240 50 190 78" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M182 82l9 -5v10z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M290 104C290 60 240 50 190 78"/></circle><text x="200" y="240" font-size="15" fill="#e6edf3" text-anchor="middle">Invoiced goes up now</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">and is missing next quarter</text></svg>
```

What would our four figures have shown? "Invoiced" would rise. "To deliver" would fall with it, because the following quarter's order book was being used up. Anyone who looks at one column sees growth. Anyone who looks at both sees the same work changing places. The question an architect can leave ready on the dashboard is cheap: **how much of this month's invoicing had delivery requested for next month?** It exists only if the system keeps the date the customer asked for, without overwriting it when the date changes.

## Commission pulls the document's date
Why would anyone move a date? Often, because their own money depends on it.

Ian Larkin studied the salespeople of a large enterprise software company whose commission **accelerated**: the more a person sold in the quarter, the higher the percentage. The abstract of the published article says that salespeople shifted closings to take advantage of the rule and accepted much lower prices in the quarters when closing paid them more. The estimated cost to the company was 6% to 8% of revenue [@larkin2014].

A second text of his, about the same company, lets us see the gears. A sale of 250 thousand dollars paid 2% if it was the only one in the quarter, and 24% if it came after another 6 million [@larkin2011, p. 6]. That is 5 thousand or 60 thousand dollars for the same work. The study uses 4,412 sales made from 1998 to 2002 [@larkin2011, p. 11]. And it brings a surprise: close to the cut-off for the yearly club of the top 10% of sellers, several salespeople gave up commission to bring a sale forward. The prize was a trip, an announcement to the whole company and a gold star on their business card. The average value they put on it was estimated at 27 thousand dollars, with a wide margin of error [@larkin2011, p. 1, 39].

Paul Oyer's study looks from further away, at manufacturing: sales are higher at the end of the fiscal year and lower at the start, even after allowing for the calendar cycle [@oyer1998]. It is what we would expect if many people were choosing dates.

::: limite What these studies do not support
They do not say that salespeople are dishonest. They say that a rule that pays by date produces dates. Change the rule, and the behaviour changes. Both of Larkin's works deal with a single company, with huge sales and cycles of one to two years. At Casa Jatobá, which sells tables in ten days, the effect may be much smaller. We read the 2014 article and Oyer's only in the abstract.
:::

For whoever designs the integration, a practical rule remains: **before you choose the event that triggers a figure, ask who gets paid by it**. The most contested field in a CRM is not the value. It is the expected closing date.

## Sales stopped writing, and the reason made sense
Cheri Speier and Viswanath Venkatesh followed 454 salespeople in two companies that introduced sales force automation tools, the close relative of the CRM. Right after training, impressions were good. Six months later, the tool had been widely rejected, and absences and resignations had risen significantly. The people with stronger professional commitment were the ones who came to see their own work more negatively [@speier2002].

The study is from 2002, measured perceptions by questionnaire, and we read the abstract. There is no comparison group without the tool, at least as far as the abstract tells. Even so, it knocks down two lazy explanations. It was not a lack of training, because the good impression came right after it. And it was not a lack of professionalism, because the most committed reacted worst.

One possible reading, ours: people who sell have built a career on knowing people. A compulsory field called "reason for loss", read by someone who has never visited the customer, says that this knowledge now belongs to the company. Sometimes it should: if Dalva leaves, the school cannot lose its history. But it is a transfer of power, and it deserves to be agreed, and not buried in a screen.

## Does seeing everything control or set free? Research has found both
The ERP puts on one screen what used to sit in each department's drawer. Siew Kien Sia and colleagues studied a hospital in Singapore with a questionnaire to 260 people and interviews with 23. The abstract says that the system allowed both directions, giving autonomy and watching. Management deliberately resisted the autonomy, to win back the power it felt it was losing with the implementation, and the surveillance appeared with almost nobody planning it [@sia2002].

Sonia Decoster asked similar questions in a multinational, with 213 answers from eight countries, in a master's dissertation at the University of São Paulo. The result was different. People did not feel more controlled, and visible information was linked to more autonomy [@decoster2008, p. 113].

Who is right? Both, each in their own case, and the author herself helps us to see why. The sample was not drawn at random, so it speaks for those who answered. The survey measures association, and not cause. And managers were the ones who disagreed most that the system controls, which she finds consistent with people who do not feel control coming from above [@decoster2008, p. 113, 115].

The screen is the same. What changes is the rule about who looks and what they do next. "Whoever sees the late shipment rings Ruben" is one use. "The list of late shipments by checker goes to the directors" is another, with the same data. Olga Volkoff, Diane Strong and Michael Elmes, after three years inside an implementation, propose that routines and roles gain a material side when they enter the system: they come to exist on the screen too, and not only in what was agreed and in practice [@volkoff2007]. An agreement changes in a conversation. A screen changes in a project.

## The spreadsheet on the side is information
Rodrigo Angonese studied three Brazilian companies that were replacing their ERP, in a doctoral thesis at the Regional University of Blumenau, with 17 interviews. In the first, the implementation missed its goal, and the strongest factor was **trust**: the supplier's consultants could not give the people taking part enough confidence [@angonese2012, p. 131, 194]. In the second, the system went in. Insecurity lasted through the process until the managers saw that the system worked, and for a while they kept their own controls alongside the new procedures [@angonese2012, p. 195].

He also looked for institutional power as a cause of resistance and did **not** find evidence of it in any of the cases [@angonese2012, p. 193, 203]. Keep that for the next time somebody explains a spreadsheet by saying "it's politics". It may be. In these companies, it was trust, habit, insecurity and lack of knowledge.

The parallel spreadsheet answers a question the system does not answer, or answers in a way the person does not yet believe. Banning it removes the symptom. Ask to see it. The column that exists there and is missing from the ERP is the requirement nobody wrote down.

## Does buying both pay? The answer changed with the acronym
| Study | What it looked at | What it found |
|---|---|---|
| [@hitt2002] | companies that invested in ERP, several years | better performance on many measures; a drop in productivity soon after implementation |
| [@hendricks2006] | announcements of 186 ERP and 80 CRM implementations | some improvement in profitability with ERP, no gain in share price; no sign of improvement with CRM |
| [@krasnikov2009] | commercial banks in the United States | with CRM, cost efficiency fell and profit efficiency rose; adopting later helped more |

We read all three in the abstract. All of them compare companies that **chose** to buy, and those that choose may already be different. Hendricks and colleagues look at share prices and accounts, and Krasnikov and colleagues at a single industry, which helps to explain the disagreement about CRM. What we can take away: none of the three supports "the system pays for itself", and two warn that something gets worse before or while something else gets better. Whoever presents the project should promise the dip along with the gain.

## The people who type hardly appear in the sums
The checker on the night shift creates the shipment. The data everyone else uses is his. He is rarely heard when the system is chosen, and research has the same defect.

Go back to the thirty manufacturers of Oliveira and Hatakeyama. In 80% of them, managers and senior directors took part in the project. Only 37% agreed that key users were committed and truly took part, and 57% **disagreed** that users fully knew the system. In 67% there was resistance to the changes [@oliveira2012, p. 604]. Notice who answered the questionnaire: the people in charge of technology. The sentence "there was resistance" is one side's account.

What would the checker say? Perhaps that the new screen asks for nine fields from someone wearing gloves, and that this is why he writes on paper and types everything at eight. It is the simplest explanation for the 11 pm lorry turning up in April. Twenty minutes beside him are worth more than a rule against typing later.

## The sale that comes back
On 25 April, the school returns 5 tables with cracked tops. That is 3 thousand. Somebody asks whether the invoice can be "corrected".

In an ERP, the way out is to record a new fact: the receipt of the 5 tables, a credit of 3 thousand for the school, and the cost going back to stock, or to scrap. The March documents stay as they were, because in March that was true. Anyone who works out 31 March again will still find 36 thousand to collect.

The return often never reaches the CRM. Opportunity O-31 goes on as "won, 48 thousand". A year later, somebody works out what the school is worth by adding up won opportunities, and the figure comes out larger than the money that came in. The remedy is to decide which of the two answers for "how much has this customer bought": the ERP, with returns included. The CRM may show that figure. It should not calculate it.

## When two systems are too many
A workshop with three people and forty customers does not need this whole lesson. A single system, or a notebook, answers the four questions, because everyone hears the same conversation. The second system pays off when the person who talks to the customer and the person who keeps the promise stop meeting. The sign is not the number of customers. It is the sentence "I didn't know twenty tables were missing".

# agora
## The afternoon "sale" got a definition, and three people lost something
Célia liked the three questions on the board and wanted to go further: a monthly dashboard with **one** line called "sales". She hired consultants to set it up. Otávio, the consultant, arrives with the ERP's standard report open and a sentence ready: "in the system, a sale is what has been invoiced. It is the market standard, and it can be live in two weeks".

Nobody disagrees on the spot. Dalva goes quiet and does a sum on the back of the sheet.

| March, sales team | Value | Commission at 2% |
|---|---|---|
| Orders closed | 400 thousand | 8,000 |
| Invoiced | 290 thousand | 5,800 |

Commission has always been paid on the order. If "sale" becomes "invoiced", the team gets 2,200 less in March for the same work. The difference comes back when the factory delivers, in some month. The one who decides which month is Ruben.

**What Ruben does not say aloud.** His target is the cost of freight, and a half-empty lorry breaks it. So he waits to fill the load. Nobody ever complained, because nobody outside the warehouse paid for the wait. With the new definition, twelve people will pay, and ring him every day.

**What Inês says.** That commission on orders has already made the company pay for tables that never left: in February, a customer cancelled 30 thousand of orders, and the 600 in commission never came back. She is right.

**What Otávio does not mention.** That the orders report and the invoiced one can live side by side, and that this is two more weeks outside the contract. It is not bad faith. It is the scope he sold, at a price the company itself negotiated.

The meeting looks technical, a choice of field. Lynne Markus described three explanations for resistance to a system: the problem is in the people, the problem is in the design, or it is in the **meeting** between the design and the organisation it lands in. In a case she studied, the third served implementers better [@markus1983]. The scene fits the third. Dalva is not averse to change, and Otávio's report works. What does not work is putting that field in the middle of that commission rule and that freight target.

Keiko asks for ten minutes and writes what each choice does with the risk of delay:

- **Pay on the order.** The risk stays with the company. Sales can promise an impossible date and be paid anyway. Inês still cannot recover commission on cancellations.
- **Pay on the invoice.** The risk goes to sales, who do not command the lorry. Dalva will tend to offer what is in stock, and not what the school needs.
- **Half on each, with both figures on the dashboard.** March pays 4,000 plus 2,900, or 6,900. Whoever closes the deal gets part of it soon, and has a reason to follow the delivery. The price: two calculations a month, one more rule to explain, and Ruben's fight with freight still unsolved.

She recommends the third, with a condition that has nothing to do with the system: Célia must review Ruben's target **before** the dashboard goes live. Without that, the new definition only picks who will suffer from the old target.

There is research that points towards a mix. In a microfinance bank, Minkyung Kim and colleagues saw that paying only for new customers led sales staff to bring in poor ones, about whom they knew more than the bank did. An incentive for maintaining the portfolio moderated the effect [@kim2018]. We read the abstract. It is credit, and not furniture, and the study does not test the half-and-half split, which is a choice of this lesson.

::: exercicio Write to someone who was not in the room
Célia left before the end. Write to her, in up to 150 words, saying what is being decided, the recommendation, what is lost and what you need from her, with a date. Do not say that anyone is "resisting". Then compare with the model.
:::
::: solucao
"Célia, the choice for the 'sales' line changes commission, and not only the dashboard. On invoicing, the team gets 2,200 less in March for a delay it does not control. On orders, we go on paying for cancelled sales: it was 600 in February.

I recommend showing both figures, each with its name, and paying half on each. We lose simplicity: two calculations a month, and two more weeks of consultants.

This only works if Ruben's freight target changes. Today he gains by waiting to fill the lorry, and the wait would start to cost sales. I have spoken to him and to Dalva, and both have read this message.

I need two things from you by Thursday the 9th: yes or no to the two figures, and half an hour with Ruben about the target. Without an answer, April keeps the current rule and the dashboard waits."

**Marking, one point each.** Does the first sentence say that commission is at stake? Does it show the interests of sales **and** of finance without accusing? Does it name what is lost with its own recommendation? Does it ask for a decision with a date and say what happens if there is silence? Did the people named know first? Anyone who got 5 in 300 words gets 4: Célia will not read it.
:::

**One step up.** A principal sees that the argument about the field began because three targets were written in separate rooms. A director can go further and recognise their own part. It was Célia who asked for **one** line, to have a quick answer, and who approved the freight target the year before. The system did not create the conflict. It took the conflict out of the warehouse, where nobody saw it, and put it on twelve people's payslips.

## The sheet of figures, to fill in on Monday
The definition of a figure fits in seven rows. This is the model, filled in for Casa Jatobá's "invoiced":

| Field | Answer |
|---|---|
| Name | Invoiced in the month |
| Sentence it states | "We issued a bill for this value, for goods that left" |
| Document and date | invoice, by issue date |
| Left out | cancelled in the same month, freight, tax |
| Not to be used for | forecasting cash; measuring the work of sales |
| Who answers | Inês; if she is away, Tomé |
| Who gets paid by it | half of sales commission, from May |

The last row is the least common, and the most useful. It warns the reader that the figure is under pressure. Fill in the sheet for the four figures that cause most argument. If two people fill in the second row differently, the work has already paid off.

## Exercises
::: exercicio 1. Classify
Say whether each sentence describes chance, commitment, delivery, billing or money: (a) "the hotel chain has signed the quote"; (b) "the buyer said the budget comes out in June"; (c) "the delivery slip came back signed"; (d) "the bill fell due yesterday"; (e) "the statement shows 4 thousand from the customer".
:::
::: solucao
(a) commitment. (b) chance: there is a date, and no obligation. (c) delivery, and with the best evidence for it, because an outsider signed. (d) billing: the due date says that the debt exists and is past its limit, and not that anyone paid. (e) money. What is missing is **for which invoice**: until somebody links the two, the customer still shows as owing.
:::

::: exercicio 2. The deposit changes the sum
A nursery orders 30 chairs at 400 each and pays 30% on signing, on 3 June. On 20 June, 10 chairs leave, invoiced that day, and the whole deposit is set against this first invoice. On 30 June, how much does the nursery owe? What does the company owe the nursery? Use the words in the table of four situations.
:::
::: solucao
The order is worth 12 thousand, and the deposit 3.6 thousand. From 3 to 20 June, the company had been paid and had not delivered: a **contract liability** of 3.6 thousand. The first invoice is worth 4 thousand. With the deposit set against it, 400 are left to pay: a **receivable** of 400, and the liability falls to zero. Twenty chairs are missing, 8 thousand, with no balance on either side.

The sum of differences confirms it: ordered less received is $12 - 3.6 = 8.4$ thousand, that is, 8 thousand to deliver, zero to invoice and 0.4 to collect. If the contract set the deposit off in equal parts, 1.2 thousand per batch of 10 chairs, the nursery would owe 2.8 thousand, and 2.4 thousand of liability would remain. The set-off rule has to be in the order, and the contract is what chooses it.
:::

::: exercicio 3. Find the missing number
A dashboard shows, for the month: new orders, 500 thousand; invoiced, 460 thousand; to deliver at the start, 220 thousand; to deliver at the end, 190 thousand. There were no cancellations, and everything that leaves is invoiced the same day. Do the figures close?
:::
::: solucao
What was waiting to be delivered plus the new orders, less what left, should give what is still to be delivered: $220 + 500 - 460 = 260$. The dashboard shows 190. That leaves 70 thousand unexplained. Three explanations, from the simplest to the most serious: a cancelled order that the question says does not exist and somebody forgot to count; shipments that left without an invoice; orders reduced by a change that was never recorded. The first search is for shipments without an invoice, which is the subject of [aula:pontaponta].
:::

::: exercicio 4. A short proof
Show that, if the same sale appears in the CRM pipeline with chance $p$ and also among the orders, the total "weighted pipeline plus orders" counts $1 + p$ times its value. Which value of $p$ hides the error best?
:::
::: solucao
A sale of value $v$ contributes $pv$ to the pipeline and $v$ to the orders. The total is $(1+p)v$, and the excess is $pv$. The excess is small when $p$ is small: an opportunity forgotten at the first stage, at 10%, inflates the total by a tenth of its value and goes unnoticed. In the slide of the first pass, the total used the full value, which amounts to $p = 1$. That is why the error stood out, with 48 thousand too many. Weighting disguises double counting without correcting it.
:::

::: exercicio 5. Design the question for the quarter
Write, in words, how to work out "how much of this month's invoicing had delivery requested for later". Say which fields are needed, who might not like the answer and one legitimate reason for the figure to be high.
:::
::: solucao
For each invoice of the month, follow it to the shipment and the order. If the delivery date **originally requested** falls after the end of the month, add its value. Fields: original requested date, current requested date, leaving date and the link between the documents. If the system keeps only the current date, the question has no answer, and the first step is to start keeping the original.

People paid on invoicing and people who announced the growth may not like it. Legitimate reasons: the customer asked for it early because of building work; the factory offered it early to free up space. A high figure calls for a conversation, and not an accusation. Comparing it with the same month of the previous year helps.
:::

## A qualification case: the distributor that grew by 18%
Lumina, which is fictional, distributes electrical supplies and wants a loan for a new warehouse. The bank received this table, in thousands, and you have been called in to give a two-page opinion.

| | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Invoiced | 1,000 | 1,050 | 1,110 | 1,180 |
| New orders | 1,020 | 1,000 | 980 | 940 |
| To deliver, at the end | 600 | 550 | 420 | 180 |
| To collect, at the end | 500 | 560 | 680 | 870 |
| CRM weighted pipeline | 700 | 820 | 1,000 | 1,300 |

The sales director says: "we grew by 18% this year, and the pipeline almost doubled". The finance director says: "payments are late because of two large customers". The CRM manager mentions that, in July, the default chances of the stages were revised "to reflect reality better". Before you read the solution, write what you conclude, what you cannot conclude and the three documents you would ask for.

::: solucao
**What the figures show.** Invoicing grows by 18% from the first to the fourth quarter. New orders fall by 8%. The company invoices more than it sells by using up its order book, which went from 600 to 180.

**A sum worth checking.** From the first to the second quarter, $600 + 1{,}000 - 1{,}050 = 550$. It closes. From the second to the third, $550 + 980 - 1{,}110 = 420$. It closes. From the third to the fourth, $420 + 940 - 1{,}180 = 180$. It closes too. The figures are consistent with one another, and that is what gives the conclusion its strength: if nothing changes, the order book runs out in the following quarter, and invoicing will have to fall to somewhere near new orders, about 940.

**Collection.** The amount to collect rises by 370 over the year. From the end of the first quarter to the fourth, $1{,}050 + 1{,}110 + 1{,}180 - 370 = 2{,}970$ came in, for 3,340 invoiced. Two large customers may explain it. Longer terms in exchange for taking goods early would explain it too, and the two may be the same thing.

**The pipeline.** Most of its rise comes after the default chances changed. Without working out the whole year again with one yardstick, the growth says nothing.

**What cannot be concluded.** That there was manipulation. Delivering early is allowed, the fall in orders may belong to the industry, and the new yardstick may be better than the old one. The Under Armour case teaches us to ask, and not to condemn by resemblance.

**Three documents.** Orders invoiced in the fourth quarter, with the original requested delivery date and the leaving date. The list of amounts to collect by age and by customer, with the terms agreed on each sale. The opportunities that ended during the year, with the chance they carried on 30 June and the outcome.

**Marking, out of 10.** Sees that orders fall while invoicing rises (2). Checks the order book sum and says what it predicts (2). Treats both explanations of late payment as possible (1). Suspends judgement on the pipeline for the right reason (2). Does not accuse (1). Asks for documents that decide between hypotheses, and not for "more information" (2). A recommendation to lend with a condition and another to wait a quarter are worth the same, if the condition can be verified.
:::

## A research project that fits in a semester
**Question.** In small Brazilian companies, what share of the gap between the CRM total and the ERP total has a name after an afternoon's work?

**Method.** Six companies that use two systems. In each, one closed month. Two people fill in the table of pieces separately, without talking. Record the initial gap, the part explained in each row, the remainder and the agreement between the two.

**Data.** Values as percentages of the total, and never the originals. Customer names do not leave the company.

**Threats to validity.** Those who agree to take part may already have their figures in order. Six cases do not estimate an average for the country; they show which pieces appear. A month with a year-end close distorts. Price, tax and returns need rows of their own, agreed beforehand.

**What would change this lesson.** If the unnamed remainder stays above a third in several companies, the advice "name the gap before you look for an error" is upside down.

# lembrar
## What is firm, what was measured and what is a choice
**Firm, by arithmetic or by the standard.** The gap between ordered and received divides into three pieces with nothing left over. Dated facts let you work out the balance of any day again, and the balance alone does not. A closed trial balance does not prove that nothing is missing. CPC 47 separates receivable, contract asset and contract liability, and ties revenue to the transfer of control.

**Measured, with limits.** Commission rules based on dates change dates and prices, in one software company in the United States. Sales tools may be rejected months after a well-received training course, in two companies. The effect of an ERP on autonomy and surveillance changes with the organisation. The financial gain from a CRM does not appear in every study.

**Choices of this lesson.** The five parts of a business record, the seven-row sheet, the four questions on the border and the half-and-half commission. They are proposals for discussion, and none was tested in an experiment.

**How far we read.** Of the 25 works in this lesson, 13 were read only in the abstract: McCarthy; Payne and Frow; Fores; Larkin (2014); Oyer; Speier and Venkatesh; Sia and colleagues; Volkoff and colleagues; Markus; Kim and colleagues; Hitt and colleagues; Hendricks and colleagues; Krasnikov and colleagues. That is a little over half the list, and several are central studies. We state about them what the abstract states. The other 12 were read in part or in full, as the list of works shows.

## The underlying debate: integrate everything or translate well
The ERP was born of a promise: a single record, used by every department. The CRM reminds us that an important part of the business does not fit in that record, because it has not happened yet. Both extreme positions have defenders in the market. One wants everything in the same product. The other wants a system per department, linked by messages.

McCarthy and Khononov give each side its best argument. If the facts are the same, why keep them twice? If words change meaning between departments, why pretend there is only one record? This lesson's answer lies in the middle: **share the fact, translate the word**. The delivery of 60 tables is a single fact, with an owner. "Sale" is a word that belongs to each department, with a written definition. It is a position that can be defended, and not a law.

## Open questions
::: aberto How do you keep an object that changes, so that another program understands it?
A group of researchers and companies is trying to standardise data about events linked to several objects, such as order, item and invoice. The core is small and was agreed. Outside it, still under discussion are how an object changes over time, how the links between objects change, and how producers and consumers can read the data in the same way [@fahland2024, p. 14-18]. **How to investigate:** give the same month of documents to two teams, ask for an export in the proposed format and compare the balances each one works out. **Threat:** teams trained by the same authors tend to agree.
:::
::: aberto Does knowing that a figure is under pressure change how it is read?
We propose writing, next to each figure, who gets paid by it. In this search we did not find a study that tests this. **How to investigate:** two groups of managers receive the same dashboard, and only one shows the row "who gets paid by it". Compare the questions they ask and the decisions they take. **Threat:** in a laboratory, nobody has their own commission at stake.
:::
::: aberto What is lost when the model gives the chance instead of the person?
Yan and colleagues compared the ratings, and not what happens afterwards [@yan2015]. If sellers stop giving an opinion, they may also stop writing what they heard, and the model depends on that. **How to investigate:** follow the length and frequency of notes before and after the change, with teams that switch on dates drawn at random. **Threat:** longer text does not mean better text.
:::

## What would make this lesson change its advice
- If a randomised study showed that a dashboard with a single figure leads to better decisions than one with three, the sheet of definitions would become a cost with no return.
- If the revenue rule came to follow the issue of the invoice, half of the section on control would lose its use.
- If products came to keep every original date by default, the question about orders brought forward would no longer need a project.

## Four sentences to take away
1. Ask what each document **states** and who loses if it is false.
2. A gap with three names is a normal month; a remainder without a name is an error.
3. Before you choose the date for a figure, find out who gets paid by it.
4. Share the fact and translate the word.
