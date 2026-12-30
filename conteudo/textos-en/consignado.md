# ideia
::: limite Read this first
This lesson is about designing a system. It is not legal guidance, nor advice to take out credit. Banco Alameda is invented, and so are its numbers. The Brazilian rules were read on **29 December 2026**, in the sources given, and they changed several times during 2026. Before using any of them, check the rule of the day and speak to a qualified person.

If you came because a deduction you do not recognise has appeared, go to "Break it on purpose": there is a table with the official channels.
:::

## Three parties and a registry in the middle
The first pass treated the loan as a conversation between the person and the bank. In a payroll loan there is a third party, and it changes the whole design.

This text follows the case of someone who receives a retirement or survivor's pension from the INSS, Brazil's national social security institute. There are four roles:

- the **person**, who receives the benefit and decides;
- the **bank**, which lends;
- the **INSS**, which pays the benefit and holds back the instalment. The law limits its responsibility to holding back what was authorised and passing it on [@lei10820, art. 6º, § 2º];
- **Dataprev**, a state-owned technology company, which receives the registrations through an API.

The act that ties it all together has a name of its own.

::: definicao Registering the loan (averbação)
It is the electronic message in which the bank asks Dataprev to include the contract in the INSS system. It only goes in if the requirements of the rule are met and if there is margin [@in138, art. 4º, X]. From then on, the deduction becomes possible.
:::

In the language of architecture: **the most important piece of data on the journey is not yours.** The person's free margin lives in a system the bank does not control, which other banks use too, and which answers yes or no. The whole design in this lesson comes out of that sentence.

```svg alt="Three lanes: the person, the bank and the INSS registry. The request leaves the person, the bank assesses and proposes, the person authorises in the Meu INSS app, the bank registers the loan and only then deposits" legenda="Read from left to right. The person appears three times: asks, authorises and receives. The step in yellow is the only one in which the margin is really reserved, and it happens outside the bank."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="8" y="8" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="29" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">person</text><rect x="8" y="106" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="127" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">bank</text><rect x="8" y="204" width="384" height="88" rx="8" fill="#17202c"/><text x="18" y="225" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">INSS registry</text><rect x="18" y="44" width="76" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="56.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">asks</text><rect x="140" y="44" width="92" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="186.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">authorises</text><rect x="298" y="44" width="84" height="36" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2.5"/><text x="340.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3">receives</text><rect x="74" y="142" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="116.0" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">assesses</text><rect x="270" y="142" width="92" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="316.0" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">deposits</text><rect x="184" y="240" width="96" height="36" rx="7" fill="#3a3414" stroke="#facc15" stroke-width="2.5"/><text x="232.0" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">registers</text><path d="M56 80L89 132" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 140L85 135L94 129Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M56 80L96 142"/></circle><path d="M130 142L162 90" stroke="#94a3b8" stroke-width="2.5"/><path d="M167 82L166 93L157 88Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M130 142L168 80"/></circle><path d="M196 80L216 228" stroke="#94a3b8" stroke-width="2.5"/><path d="M218 238L211 229L221 227Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M196 80L218 240"/></circle><path d="M248 240L292 190" stroke="#94a3b8" stroke-width="2.5"/><path d="M299 183L296 193L288 187Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M248 240L300 181"/></circle><path d="M322 142L337 92" stroke="#94a3b8" stroke-width="2.5"/><path d="M339 82L341 93L332 90Z" fill="#94a3b8"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M322 142L340 80"/></circle></svg>
```

## A pattern is justified by a failure, a harm and a person
The lesson's summary says that each pattern comes in with the name of the failure it handles. More can be asked.

::: definicao Justification of a pattern, in this lesson
It is the list: the **failure** that may happen; the **harm** it causes; **who** suffers it; the **pattern** that avoids or reduces it; the **proof** that it works; the **price** of keeping it. If an item is empty, the pattern does not yet have a reason to come in.
:::

The item usually missing is the third. "Duplicate contract" sounds like the bank's problem. For someone who receives R\$ 2,000, a repeated instalment of R\$ 180 is 9% of the month. The same failure, seen from two places, calls for different urgency.

| Failure | Harm, and to whom | Pattern | Where the full lesson is |
|---|---|---|---|
| The answer is lost and the request repeats | Two contracts; the person pays double | Unique key | [aula:idem] |
| Bureau down | Approving without assessing; the person takes on more debt than they can carry | Breaker and a waiting status | [aula:breaker] |
| Two channels read the same margin | Deduction above the limit | Reservation in one step, at the owner | [aula:transacao] |
| The contract exists and the notice does not | The person does not know what they signed | Outbox | [aula:outbox] |
| The person withdraws after being paid | A deduction that goes on | Compensation | [aula:saga] |
| Codes from the core system leak | A new rule spread over ten screens | Translation layer | [aula:acl] |
| A partner fires off requests in bulk | Offers nobody asked for, harassment | Limit at the entrance | [aula:gateway] |
| The rule changes in the middle of the month | A contract with the wrong limit | Rule as data, with effective dates | This lesson |

The first seven rows have lessons of their own, and I do not repeat them. The work here is what happens **between** them: in what order they come in, what each assumes about the others and what none of them solves.

## Why this credit is cheaper, and who carries the rest of the risk
With an ordinary loan, the person receives their salary and decides to pay. With a payroll loan, the instalment leaves first. Christiano Coelho, João Manoel Pinho de Mello and Bruno Funchal studied the 2003 law as a natural experiment. They compared personal credit with car loans, whose rules did not change, and found a fall in interest rates and a rise in volume [@coelho2012, abstract]. Future income had become collateral.

The difference is still large. With records of more than a million people between 2013 and 2019, a group of researchers found an average rate of 146% a year on personal loans and 28% on payroll loans [@bonomo2025, p. 3]. The study came out in the Central Bank's working paper series, with the caveat that the opinions are the authors'.

::: debate A way in or a trap?
**Those who look at access** see a cheap line for people who would otherwise have only the expensive one. Bonomo and colleagues calculate welfare gains from more competition and note that payroll loans remain out of reach for informal workers [@bonomo2025, p. 3].

**Those who look at protection** see something else. Lúcio Evangelista, at Universidade Católica de Brasília, and Géssica dos Santos, at the Federal University of Paraíba, treat the older person who takes out a payroll loan as doubly vulnerable and link this type of credit to over-indebtedness [@evangelista, abstract; @santosufpb, abstract].

The two readings describe the same mechanism. Deducting before the income arrives takes away the bank's risk of not being paid. And it takes away the person's choice to delay this bill in order to buy medicine.
:::

There is a third, less obvious result. Karolina Andrade, at PUC-Rio, estimated that, between 2013 and 2021, people taking payroll loans tended to be those with **less** risk. She warns that the effect may come from people's choice or from the banks' skill in selecting, and that she only had data per bank, not per contract [@andrade2023, p. 14 and 41]. For the architect, the consequence is direct. The safety of this credit makes **default** look low, and a dashboard that only shows default does not see who was left without money for food. Measure complaints, withdrawals and refinanced contracts as well.

## "Irrevocable" is an engineering word
The law says the person may authorise the deduction in an "irrevocable" way [@lei10820, art. 1º and 6º]. It is that word that brings the interest down. If the authorisation could be taken back at any moment, the collateral would be worth nothing.

It lives alongside three other rules that seem to say the opposite. The person may withdraw within seven days. They may pay off early, and the bank has five working days to hand over the calculation of the balance [@in138, art. 10]. They may take the debt to another bank. There is no contradiction. What cannot be undone is the **authorisation to deduct while there is a debt**. The contract may end in several ways.

For the system, the right reading avoids two opposite faults. One is the "cancel deduction" button, which promises what the law does not give. The other is the screen that says "this contract cannot be cancelled" to someone on the third day. The text of the law decides the verb on each button: **withdraw**, **pay off**, **transfer**, **dispute**. They are four operations, with four effects on the money, and none of them is called "cancel".

## In 2026 the rule changed five times
The margin is the perfect example of a number that cannot live in the code. Look at one year alone.

| Date | What changed |
|---|---|
| 7 Jan | Lei 15.327 is published: benefit blocked by default, unblocking with biometrics and another factor, a new block after each contract, a ban on contracting by telephone or power of attorney [@lei15327, art. 6º] |
| 29 Apr and 8 May | The TCU, the federal audit court, suspends new operations and, nine days later, releases personal loans only [@agenciabrasil2026] |
| 19 May | The new limit in provisional measure MP 1.355 takes effect: 40% in total [@mp1355, art. 23 and 27]. On the same day, the INSS starts requiring authorisation in the app [@in138, art. 5º, IX] |
| 19 Aug | Instrução Normativa 213 adjusts portability, proof of deposit and the route for people without biometrics [@in213] |
| 31 Aug | The provisional measure lapses without having become law [@ato89]. The previous text returns: 45%, of which 35% for loans and 5% for each card [@lei10820, art. 6º, § 5º] |

Notice what happened to the loan, which is this lesson's product. Under the provisional measure, the total fell to 40%, and loans could use **all** of that limit [@mp1355, art. 23]. The ceiling for loans, therefore, went from 35% to 40% and came back to 35%. A news agency story, published in two newspapers we consulted, said that it had stayed at 35% all along. When the news and the rule disagree, the rule counts, and the system needs to keep **which text** supports each number.

```svg alt="Timeline of 2026 with the ceiling for loans: 35% until 18 May, 40% from 19 May to 31 August and 35% afterwards. A step of 38% planned for January 2027 appears crossed out, because the rule that created it lapsed" legenda="The height is the ceiling for loan instalments. MP stands for provisional measure. The dashed stretch is a future rule that was published and then cancelled before taking effect."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M40 210H390" stroke="#94a3b8" stroke-width="2"/><path d="M44 145H150" stroke="#6aaeff" stroke-width="5"/><path d="M150 80H252" stroke="#facc15" stroke-width="5"/><path d="M252 145H386" stroke="#6aaeff" stroke-width="5"/><path d="M150 145V80M252 80V145" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M322 106H386" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="7 5"/><path d="M338 93L370 119M370 93L338 119" stroke="#fb8b8b" stroke-width="3"/><text x="97" y="131" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">35%</text><text x="201" y="66" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">40%</text><text x="290" y="131" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">35%</text><text x="354" y="84" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">38%</text><text x="97" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">law</text><text x="201" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">MP</text><text x="300" y="186" font-size="15" text-anchor="middle" fill="#a9b7c6">law</text><text x="354" y="38" font-size="15" text-anchor="middle" fill="#fb8b8b">cancelled</text><path d="M58 206V214" stroke="#e6edf3" stroke-width="2"/><text x="58" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">Jan</text><path d="M150 206V214" stroke="#e6edf3" stroke-width="2"/><text x="150" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">19 May</text><path d="M252 206V214" stroke="#e6edf3" stroke-width="2"/><text x="252" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">1 Sep</text><path d="M330 206V214" stroke="#e6edf3" stroke-width="2"/><text x="330" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">1/2027</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M44 145H150V80H252V145H386"/></circle></svg>
```

The dashed stretch is the detail that brings systems down. The provisional measure already carried the schedule of cuts: two points less every 1 January, starting in 2027 [@mp1355, art. 23]. A careful team would have entered the future rule in May. If nobody cancelled it in September, it wakes up by itself on 1 January 2027.

## What this lesson does not cover
**Payroll loans for employees with a formal contract** follow another part of the law, with a different operation and a severance fund as possible collateral. **Those for civil servants** have their own management. **Payroll cards** are left out by decision of the case, and out of prudence: new ones were suspended by the TCU in April. A presentation by the court to the Senate, dated 15 December 2026, still lists the suspension of the card versions, together with an appeal that was granted [@tcu2026senado, p. 6]. We could not read the ruling.

# imagine
## What the boat teaches and what it hides
The boat's list works because each item answers a question. It also shows what is missing: a crew takes life jackets **for the people on board**, and not to protect the hull.

Three differences matter.

**On the boat, everyone runs the same risk.** With the loan, they do not. If the system fails for an hour, the bank loses sales. The person may lose the month's money. A design that calls both cases "downtime" has already taken a side without noticing.

**The boat returns to port.** The crossing ends. Here the contract may last 108 instalments, nine years. The system that signs today will have to explain what it signed in 2035, with another team and another law.

**The sea has no intention.** The storm does not study the boat. The scam does. It looks for the question the crew did not ask, and moves when that one is answered. A jacket against falling in does not protect from somebody who persuades the passenger to jump.

The anchor in the story deserves a second reading too. It is not bad. It belongs to another boat. When this module has three teams and millions of contracts, part of what was left out today comes in. What gets written in the refusal is the condition that changes the answer.

# preveja
## Four predictions that tend to fail on this journey
**"If there was an error, it did not happen."** This is the one the first pass tested. A lost answer is different from a lost operation. The program sees silence in both cases, and only one of them created a contract.

**"With biometrics, fraud is over."** Biometrics answers one question: is this the face on record? It does not ask whether the person understood, whether they are under pressure or whether someone beside them is holding the phone. The "Line by line" section does the sum.

**"Seven days from signing."** The Consumer Protection Code counts the period from signing **or** from receiving, when the contract is made away from the premises [@cdc, art. 49]. The INSS rule counts from **receiving the money** [@in138, art. 9º]. A system that starts the clock at signing may deny a right that still exists. When in doubt between two dates, use the one that gives the person more time, and ask the legal team.

**"Older people fall for scams more."** Many answer without blinking. The best evidence we read measures how many older people are affected, and does not compare them with younger ones. A meta-analysis with 12 studies and 41,711 people, in the United States, estimated that **5.4%** of older people living in their own homes suffer financial fraud or a scam each year, with an interval from 3.2% to 7.6%. The authors think the true number is higher [@burnes2017, abstract].

That is one person in 18. It is a lot for a public health problem, which is how they treat it, and little for treating every 70-year-old customer as someone unable to decide. The same study carries a warning about measuring. Studies that asked specific questions about types of scam found twice as many cases as those that asked one general question, 7.1% against 3.6% [@burnes2017, abstract]. If your call centre asks "have you been a victim of fraud?", it will undercount. Ask: "did anyone ask for your password?", "did the money reach your account?", "did you ask for this loan?".

::: exemplo Before you go on, write this down
Imagine that the registration was accepted and the deposit failed. Who is worse off at this minute: the bank or the person? And a month from now? Keep your answer to compare with the "Line by line" section.
:::

# rodar
## The whole path, with who is waiting at each point
The short example had three statuses. Under today's rule the journey has more, and each exists because someone is waiting for someone.

1. **Requested.** The person simulates and asks. The bank reads the margin, with their authorisation to access the data [@in138, art. 4º, VII], and consults the bureau.
2. **Under review.** The bureau did not answer. Nobody has decided anything.
3. **Proposed.** The bank sends the contract and a summary to Dataprev, and the proposal appears in the Meu INSS app. The person has **five days** to authorise, withdraw or dispute. If they do nothing, the proposal is cancelled [@in138, art. 5º, §§ 17 to 19].
4. **Registering.** The bank has asked for registration and does not know the result yet.
5. **Registered.** The margin is reserved. The money has not left yet.
6. **Active.** The money is in the account. The deduction starts in the month after the message was sent, if it arrives by the second working day [@in138, art. 17].

In step 3, the person's silence **cancels**. That choice in the rule is a lesson in design. In many products, someone who does not answer is treated as someone who accepted.

Every map of statuses should face two questions a program can answer. Is there a status with no deadline? Is there a status you cannot leave?

```python rodar
END = {"closed", "refused", "cancelled", "undone"}
draft = {
    "requested": {
        "bureau and policy ok": "proposed",
        "no margin": "refused",
        "bureau is silent": "under review",
    },
    "under review": {"bureau is back": "requested"},
    "proposed": {"person authorises": "registering", "person contests": "cancelled"},
    "registering": {"registry accepts": "registered", "registry refuses": "refused"},
    "registered": {"money in account": "active"},
    "active": {"last instalment": "closed", "person withdraws": "undone"},
}
repairs = {
    "requested": {"deadline: 1 hour": "under review"},
    "under review": {"deadline: 2 days": "cancelled"},
    "proposed": {"deadline: 5 days": "cancelled"},
    "registering": {"deadline: look up number": "registering"},
    "registered": {"deadline: no deposit": "undone"},
    "active": {"fraud confirmed": "undone"},
}


def review(chart):
    no_deadline = [e for e, exits in chart.items() if "deadline" not in " ".join(exits)]
    arrive = set(END)
    while True:
        new = {e for e, exits in chart.items() if arrive & set(exits.values())} - arrive
        if not new:
            break
        arrive |= new
    return no_deadline, sorted(set(chart) - arrive)


complete = {e: draft[e] | repairs[e] for e in draft}
for name, chart in [("draft", draft), ("complete", complete)]:
    no_deadline, stuck = review(chart)
    print(name, "| no deadline:", ", ".join(no_deadline))
    print(name, "| no way out:", ", ".join(stuck) or "none")
```

The draft has no dead end, and that is misleading. There is a path out of "under review": the bureau coming back. If it does not come back, the person waits for ever, with the request alive and the screen saying "please wait". **Having a way out is not the same as having a deadline.** In the complete version, the only status with no deadline of its own is `active`, which ends with the last instalment.

The deadlines of 1 hour and 2 days are invented. The 5 days come from the rule. Write that difference in the code itself: one deadline can be negotiated in the meeting, the other cannot.

## The rule as data, with a start, an end and a cancellation
The table below keeps the ceiling for loans with the date it starts, the date it ends, the source and a column almost everyone forgets: when the rule was **cancelled before taking effect**. The person in the example receives R\$ 2,000 and has no other deductions.

```sql rodar
create table rule (
  cap text, ceiling decimal(4,2), starts date, ends date,
  cancelled_on date, source text);
insert into rule values
  ('total', .45, '2023-06-19', '2026-05-19', null, 'Law'),
  ('loans', .35, '2023-06-19', '2026-05-19', null, 'Law'),
  ('total', .40, '2026-05-19', '2026-09-01', null, 'MP'),
  ('loans', .40, '2026-05-19', '2026-09-01', null, 'MP'),
  ('total', .45, '2026-09-01', null, null, 'Law'),
  ('loans', .35, '2026-09-01', null, null, 'Law'),
  ('loans', .38, '2027-01-01', '2028-01-01',
    '2026-09-01', 'MP');
with requests(day) as (values
  (date '2026-04-10'), (date '2026-07-10'),
  (date '2026-10-10'), (date '2027-01-10'))
select day, source, (2000 * ceiling)::int as max_instalment,
  cancelled_on is not null as cancelled
from requests join rule
  on day >= starts and (ends is null or day < ends)
where cap = 'loans'
order by day, cancelled;
```

The four requests have the same person, the same income and different answers: 700, 800, 700 and 700. The last row is the ghost: without the column `cancelled_on`, January 2027 would have **two** rules, and the system would choose one by chance or fall over.

Four decisions are hidden in that table:

- **The end does not belong to the period.** `ends` is the first day on which the rule no longer applies. That way, no day ever has two rules, or none.
- **The date of the contract counts, and not today's.** The provisional measure itself protected contracts signed before each cut [@mp1355, art. 23]. Anyone who recalculates old contracts with the new ceiling creates a problem that did not exist.
- **The source lives in the row.** When someone asks "why 800?", the answer is a query.
- **Two people enter it.** One types, the other checks against the rule. It is the most expensive piece of data in the module to get wrong: a bank that holds back more than the limit loses the guarantees the law gives it [@lei10820, art. 6º, § 6º].

The percentage does not apply to the full amount either. The compulsory deductions, such as maintenance payments and income tax, come out first [@in138, art. 7º]. If the person in the example pays R\$ 400 in maintenance, the base falls to 1,600, and the ceiling of 700 becomes 560.

## How much it costs to say "the instalment fits"
The rule limits the **instalment**. That pushes the sales conversation towards a single question: does it fit in the month? See what the question hides, for R\$ 10,000. The ceiling on interest for this loan was 1.85% a month, according to a news report in October [@jb2026]. The sum leaves out tax and fees.

```python rodar
def instalment(amount, rate, months):
    return amount * rate / (1 - (1 + rate) ** -months)


for rate, months in [(0.0185, 48), (0.0185, 84), (0.0185, 108), (0.0160, 84)]:
    monthly = instalment(10_000, rate, months)
    total = monthly * months
    print(
        f"{rate:.2%} over {months:3} months:",
        f"instalment {monthly:6.2f},",
        f"total {total:9,.2f}, interest {total - 10_000:9,.2f}",
    )
```

From 84 to 108 months, the instalment falls by R\$ 20.86, and the interest rises by R\$ 3,399.81. Anyone looking at the instalment thinks they have gained. A quarter of a point off the rate, over the same term, saves more than R\$ 1,500.

The Consumer Code requires that the total effective cost, the monthly rate and the number of payments be disclosed before contracting, and forbids hiding the risks or making them hard to understand [@cdc, art. 54-B and 54-C]. For the architect, that is a requirement, and not a footnote. The screen that offers a longer term shows, in letters of the same size, how much more will be paid. And the service that calculates it returns the three numbers together, so that no channel can show one alone.

## The queue the bureau leaves behind
The request under review solves the bad hour. What happens afterwards is still open. Suppose 40 requests an hour and a bureau down for 8 hours. When it returns, 320 are waiting, and new ones keep coming. If the module reprocesses 60 an hour, 20 an hour are left for the backlog, and the queue takes **16 hours** to clear. The general sum is in [aula:outbox].

The 2-day deadline on our map can take that outage. One of two whole days, no: that would be 1,920 requests and four days of queue. The honest choice then is to say so early. "We could not assess your request. It has been cancelled, and nothing was contracted. You can ask again whenever you like." The sentence has what the person needs to know: there is no debt.

Approving everyone to clear the queue is not an option. Whoever offers credit must assess responsibly the circumstances of the person asking [@cdc, art. 54-D]. The waiting status is the way to honour that with a dependency down.

# linhas
## Checking the margin on your side is never enough
In the fix of the first pass, the margin gained an owner inside the bank. That settles the app against the partner. It does not settle Alameda against another bank, which also sells payroll loans to the same person, in the same minute.

::: teorema Only the owner of the margin can guarantee the limit
Let there be several banks that can commit a person's margin $L$. If each decides on the basis of an earlier reading, and the decision does not go through a single operation that compares and reserves, there is an order of events in which the sum exceeds $L$. If every reservation goes through an indivisible operation at the owner, which only accepts $p$ when $S + p \le L$, where $S$ is the sum already accepted, the sum never exceeds $L$.
:::

::: demonstracao
*First part.* Take two banks and instalments $p_1, p_2 \le L$ with $p_1 + p_2 > L$. Order: the first reads margin $L$; the second reads margin $L$; the first accepts, because $p_1 \le L$; the second accepts, because $p_2 \le L$. The sum is $p_1 + p_2 > L$. Neither was wrong with what it knew.

*Second part.* By induction on the number of operations accepted. At the start, $S = 0 \le L$. If $S \le L$ and $p$ arrives, either the operation refuses, and $S$ does not change, or it accepts, and the new value is $S + p \le L$. Since the operations are indivisible, they happen one after another, and the condition always holds.
:::

The consequence organises the screen. The margin the app shows is an **estimate with a time stamp**. The one that counts is whatever the registration finds. Write "margin checked at 14:02" and treat a refusal for lack of margin, at the end, as something normal, with a message that does not blame the person.

The internal reservation is still useful. It stops the bank from competing with itself and saves calls. It is not proof, that is all.

## The registry's silence has a right question
The bank asked for registration and no answer came. The example compares two behaviours. The `Registry` is a small imitation, made for the lesson, and not Dataprev's system.

```python rodar
class Registry:
    """Mimics the registering system. Unique number."""

    def __init__(self, free):
        self.free, self.contracts = free, {}

    def register(self, number, instalment):
        if number in self.contracts:
            return "already there"
        if instalment > self.free:
            return "no margin"
        self.free -= instalment
        self.contracts[number] = instalment
        return "registered"


def ask(registry, number, loses_answer):
    answer = registry.register(number, 180)
    return None if loses_answer else answer


for name, numbers in [("new number", ["A-1", "A-2"]), ("same number", ["A-1", "A-1"])]:
    registry = Registry(free=500)
    first = ask(registry, numbers[0], loses_answer=True)
    second = ask(registry, numbers[1], loses_answer=False)
    print(
        f"{name}: {first}, then {second!r};",
        f"contracts {len(registry.contracts)},",
        f"free margin {registry.free}",
    )
```

With a new number on each attempt, the person ended up with two contracts and twice the margin gone. With the same number, the second attempt discovered that the first had worked.

The rule helps without meaning to. The contract number must be **unique and specific** to each loan, refinancing or transfer [@in138, art. 18, II]. Whoever generates that number before the first attempt and keeps it has gained an idempotency key the other side already recognises. If your system generates the number inside the code that sends, each new attempt is a new contract dressed up as a repeat.

That is why the status `registering` has the deadline "look up the number". It does not go back to "requested" or on to "refused". **Not knowing is a status, with a screen, a deadline and someone responsible.**

## Register or deposit first? Both orders have a gap
Registering the deduction and handing over the money happen in two systems that share no transaction. If the process stops halfway, one thing was done and the other was not.

```python rodar
def who_loses(done):
    deduction = "register" in done
    money = "deposit" in done
    if deduction and not money:
        return "the person: deduction booked, no money"
    if money and not deduction:
        return "both: money in the account, no deduction"
    return "nobody"


for order in [["register", "deposit"], ["deposit", "register"]]:
    print(" -> ".join(order))
    for stop in range(3):
        done = order[:stop]
        print(f"  stopped after {stop}:", who_loses(done))
```

::: teorema No order removes the middle
If two effects happen in systems with no common transaction and the process may stop between them, every order has an instant at which only one of the two exists.
:::

::: demonstracao
In any order there is a first effect and a second. A stop after the first and before the second leaves only the first. For that to be impossible, both would have to become visible in a single step, which is the common transaction the assumption denies.
:::

If the gap is unavoidable, the choice is **whose harm it is, and for how long**. Here a fact of the calendar comes in. The deduction does not leave the next second. It leaves in the following month's payroll. So:

- **Registering before depositing** leaves, for some hours or days, the margin taken and no money. If the failure is settled before the payroll, the person does not lose a penny.
- **Depositing before registering** leaves money in somebody's account. If the registration is refused, the person has a debt on terms they did not agree. If they never even asked, they were pushed a loan, which is one of the known frauds.

The case chooses the first order, with three locks. Deposit within one working day. An alarm on anything registered without a deposit. And automatic removal of the contract before the payroll closes, if the deposit does not go out. The rule tightens this point too: the bank must send the deposit data within seven working days, and missing documents or information interrupt the deductions [@in213, art. 23-A and 34].

```svg alt="Two timelines. In the first, register and then deposit: the interval of risk ends before the month's payroll, and the person loses nothing. In the second, deposit and then register: if the registration is refused, the person is left with a debt they did not agree" legenda="The striped stretch is the time during which only half has happened. On the top line, it has a date to end: the following month's payroll."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M330 34V246" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="330" y="24" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">payroll</text><path d="M14 76H386" stroke="#94a3b8" stroke-width="2"/><rect x="90" y="66" width="170" height="20" fill="#34d399" opacity=".35"/><path d="M98 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M116 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M134 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M152 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M170 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M188 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M206 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M224 86l12 -20" stroke="#34d399" stroke-width="3"/><path d="M242 86l12 -20" stroke="#34d399" stroke-width="3"/><rect x="14" y="58" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="56.0" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">register</text><rect x="222" y="58" width="84" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="264.0" y="82" font-size="15" text-anchor="middle" fill="#e6edf3">deposit</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#34d399">ends before the payroll</text><path d="M14 182H386" stroke="#94a3b8" stroke-width="2"/><rect x="90" y="172" width="290" height="20" fill="#fb8b8b" opacity=".35"/><path d="M98 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M116 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M134 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M152 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M170 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M188 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M206 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M224 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M242 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M260 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M278 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M296 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M314 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M332 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><path d="M350 192l12 -20" stroke="#fb8b8b" stroke-width="3"/><rect x="14" y="164" width="84" height="36" rx="7" fill="#17304d" stroke="#6aaeff" stroke-width="2.5"/><text x="56.0" y="188" font-size="15" text-anchor="middle" fill="#e6edf3">deposit</text><rect x="222" y="164" width="84" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="264.0" y="188" font-size="15" text-anchor="middle" fill="#e6edf3">register</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b">refused: debt, no agreement</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M98 76H222"/></circle></svg>
```

Go back to your answer from the "Predict" section. At the minute of the failure, the bank is worse off, with half a contract. A month from now, if nobody notices, it is the person. **The gravity of a failure has a clock.** Order your alarms by the date someone starts losing money, and not by the date the error appeared.

## The translation keeps differences that cost money
The INSS registry has a vocabulary of its own, and two of its words look the same. **Suspending** a contract interrupts the deductions for a time and **does not release the margin**. **Removing** it interrupts them for good and **does** release it [@in138, art. 4º, XIII and XIV]. If your module has a field `active: no` for both cases, it has lost the difference, and with it the answer to "can I take out another?".

Alameda's translation layer exists for this table.

| The registry says | The module understands | The person reads |
|---|---|---|
| Registration accepted | `registered` | "Contract registered. The money should arrive by tomorrow." |
| No margin | `refused`, reason margin | "Another contract used part of your margin. Nothing was contracted." |
| Benefit blocked | `refused`, reason block | "Your benefit is blocked for loans. That is a protection." |
| Suspended | `paused`, margin taken | "The deductions have stopped for now. The debt continues." |
| Removed | `undone` or `closed` | "The deductions have ended." |
| Unknown code | `registering`, with an alarm | "We are checking with the INSS." |

The third row needs care. A block is not an error. The benefit is born blocked and is blocked again after each contract [@lei15327, art. 6º]. A screen that treats this as an obstacle, with an "unblock now" shortcut, works against the rule.

The last row avoids the most dangerous fault of translations. A new code appears, the program does not know it and falls into the branch "it went wrong, try again". If the new code meant "accepted, with a note", a repeated contract is born. **What the translation does not know becomes doubt, and not error.**

The same layer separates the module from the bank's core system, which has other codes. They are two translations, with a single model in the middle. The common mistake is to use the core system's names as if they were the model.

## What biometrics can prove
The rule requires the person to authorise in Meu INSS, with proof that someone alive is in front of the camera and a comparison with official records [@in138, art. 5º, IX]. It is a strong barrier. How much does it stop?

The program's numbers are invented. Suppose a million requests. The system wrongly refuses 2% of the right people and accepts 1 in every 1,000 impostors. And, in one of every five scams, the criminal persuades the **victim** to look at the camera.

```python rodar
requests = 1_000_000
rejects_owner = 0.02
accepts_impostor = 0.001
victim_guided = 0.20
for fraud in [0.001, 0.01]:
    scams = requests * fraud
    guided = scams * victim_guided
    through = (scams - guided) * accepts_impostor
    blocked = (requests - scams) * rejects_owner
    print(
        f"scams {scams:6,.0f}: impostor through {through:2.0f},",
        f"guided victim through {guided:5,.0f},",
        f"right people blocked {blocked:6,.0f}",
    )
```

Read the three columns. The impostor nearly vanishes. The guided victim goes straight through, because the face is theirs. And almost 20,000 right people are blocked.

The first column explains why biometrics is worth having. The second, why it does not close the matter: **when the scam uses the victim, the missing factor is not identity, it is a free and informed will**. Other things work against that. Time between the proposal and the contract. Text that says in one sentence what is going to happen. The question "is someone asking you to do this right now?". And a channel for undoing.

The third column is the one projects forget. Errors do not fall evenly. The United States standards institute assessed face recognition algorithms in 2019 and found more **false acceptances** among older people and children, with a larger effect in the oldest [@nist2019, p. 2 and 8]. In low-quality photos, false refusals also grew in some groups, more so in older people [@nist2019, p. 3]. The report is old for this technology, and algorithms vary a great deal. It did not measure the Brazilian system. It helps to ask the supplier the right question: what is your error **by age group**, on the device our public uses?

The rule already provides part of the way out. People with no biometrics in government records can authorise with their gov.br account and bank details [@in213, art. 5º, § 21]. Every alternative route is also a door for the scam. Design it with the same care as the main one, and measure how many people go through it.

## Proof has to last longer than the system
A contract of 108 months, with documents kept for five years after it ends [@in138, art. 5º, VI, and art. 34, IV], calls for readable proof for up to **14 years**. Think of what existed 14 years ago where you work. The file format, the library that checks the signature, the person who could read the return code: almost everything has changed.

Keeping "authorised: yes" proves nothing to someone who does not believe the bank. A useful package of proof answers five questions without depending on the program that created it:

1. **What was shown?** The exact text and numbers of the proposal, and not the template that produced them.
2. **Who authorised, and how?** The identifier of the authorisation, the factor used and the time, without the face.
3. **By which route?** The channel, the partner and the agent.
4. **Under which rule?** The version of the ceiling, the rate and the policy.
5. **What happened next?** Registration, deposit with account and amount, notices sent.

Write the package once and never alter it. A correction is a new record, pointing to the old one. A cryptographic digest of the content, kept somewhere else, shows whether anyone has tampered with it. The key that protects all this has to last as well, and replacing it is covered in [aula:cripto].

Rehearse the reading. Once a year, draw ten old contracts by lot and ask someone outside the team to answer the five questions. If they need to call you, the proof still lives in your head.

## When the patterns fight each other
Each lesson teaches a pattern working alone. On this journey they meet, and some meetings end badly. Look for these four in your review.

**Unique key and rule with effective dates.** A request came in on 31 August and the answer was lost. The new attempt arrives on 1 September. The key exists, so the module returns the stored answer, calculated with the old ceiling. Is that right or wrong? It depends on what was stored. If it was a **contract**, it is right: it was born under the previous rule. If it was only a **simulation**, the answer has expired. Decide by type of operation, and keep the version of the rule used with the answer.

**Breaker and the person's deadline.** The breaker protects the bank, and its clock runs in seconds. The proposal's deadline belongs to the person, and runs in days. If the breaker opens at the very moment of registering a proposal authorised on the fifth day, the program cannot let the deadline pass through its own fault. The person's clock stops once they have done their part.

**Outbox and withdrawal.** The notice "your loan has been contracted" is in the queue. The person withdraws. The notice goes out afterwards and reaches someone who has recently withdrawn. It is not wrong as history, and it is alarming as a message. Two ways out: the notice carries the date of the fact in its text, or the sender checks the status at the time. The order between messages about the same contract is the subject of [aula:outbox].

**Limit at the entrance and repetition.** The gateway refuses the partner that went over the limit. The partner tries again, with another key, because its code treats a refusal as a failure. Now there are new requests where there was one. The refusal has to say two things: that nothing was done, and when to try. Without that, the protection manufactures the problem it was meant to contain.

| Meeting | Review question |
|---|---|
| Key and effective dates | Does the stored answer say which rule it was made with? |
| Breaker and deadline | Does the person's clock stop when the waiting is ours? |
| Outbox and withdrawal | Is the notice still true when it arrives? |
| Limit and repetition | Does the refusal say that nothing happened? |

There is one rule behind all four. Each pattern has a **clock** and a **memory**. When two of them meet, check which clock is in charge and which memory is stale.

## Three lists have to tell the same story
The contract lives in the bank, the deduction lives in the INSS and the deposit lives in the payments system. No earlier pattern guarantees that the three agree **today**. Only comparing does, and comparing is the second half of what was missing in April: knowing whether the deduction matches what was agreed.

Every month Dataprev sends the banks a file with the instalments deducted, not deducted and returned [@in138, art. 20]. The program crosses the three lists, with invented data.

```sql rodar
create table contracts (number text, instalment integer);
insert into contracts values
  ('A-1', 180), ('A-2', 300), ('A-3', 150), ('A-4', 220);
create table deposits (number text, amount integer);
insert into deposits values
  ('A-1', 8000), ('A-3', 6000), ('A-4', 9000);
create table deductions (number text, amount integer);
insert into deductions values
  ('A-1', 180), ('A-2', 300), ('A-4', 260), ('Z-9', 90);
select coalesce(c.number, d.number) as number,
  case
    when c.number is null then 'deduction, no contract'
    when d.number is null then 'contract, no deduction'
    when p.number is null then 'deduction, no deposit'
    when d.amount <> c.instalment then 'different deduction'
    else 'right' end as status,
  coalesce(d.amount, 0) as deducted,
  coalesce(c.instalment, 0) as agreed
from contracts c
full join deductions d on d.number = c.number
left join deposits p on p.number = c.number
order by number;
```

Five contracts, four different stories and one that is right. Order them by harm:

- `Z-9` is a deduction with no contract. Someone is paying for something the bank does not recognise. First call of the day.
- `A-2` is being deducted and there is no deposit. It is the gap in the order, seen a month later.
- `A-4` deducts R\$ 260 and 220 was agreed. Forty reais the person may not notice. The system has to notice for them. Someone who is overcharged is entitled to double the excess paid, unless the mistake is justifiable [@cdc, art. 42]. The more months the error lasts, the harder it becomes to call it a mistake.
- `A-3` has a contract and money, with no deduction. The loss is the bank's, and it can wait until the afternoon. Before charging the person, the rule says to clear up with Dataprev why it is missing [@in138, art. 35, IV].

A reconciliation that only shows the **total** difference would say that R\$ 830 was deducted against R\$ 850 agreed, next to nothing. The errors cancel out in the sum and do not cancel out in anybody's life. Compare contract by contract. How to make a daily habit of this is in [aula:reconciliar].

## Inside the module, so that it can leave one day
The decision chose a single module. That does not mean a single block. Four parts, with doors between them:

1. **Rules**: the table with effective dates. It answers "what is the ceiling on this date?". It knows no people.
2. **Journey**: the map of statuses and deadlines. It is the only one that changes a contract's status.
3. **Borders**: bureau, INSS registry, core system and payments. One translation for each.
4. **Proof**: contracts, authorisations, policy versions and reasons. It only adds.

Three rules hold that division, and an automated test can enforce each, as in [aula:fitness]. No channel calculates margin. Only the journey writes the status. No border returns a code from the outside system.

If one day the module has to split, the first candidate is the **borders**. That part changes for other people's reasons, suffers from others' slowness and keeps nobody's truth. The last is the journey, because the reservation and the status live there, and they have to change together. Cutting there would create, inside the house, the same gap that registration already forces on us outside it.

## Withdrawing is a first-class operation
Someone who contracted away from the premises may withdraw within seven days of receiving the money, returning the amount received, adjusted. The contract must say so, or it is void [@in138, art. 9º]. The bank has up to five working days to order the removal of the contract [@in138, art. 34, VI].

In terms of sagas, it is a compensation written by the **law**. The consequences for the design:

- **It has to exist on day one.** A module that can contract and cannot undo is incomplete, however much the target is to sell.
- **The way back has the same number of steps as the way in.** If contracting takes four taps and withdrawing means calling during office hours, the design is saying something about the company.
- **It may arrive in any status.** Including before the deposit, and including twice.
- **The deduction may already have gone out.** Removal races against the payroll calendar. If it loses, there is an instalment to return, and the system should open that refund by itself, without waiting for a complaint.
- **Going back is not erasing.** The undone contract goes on existing, with a date and a reason. It is the proof that the right was honoured.

Fraud is another door, with another rule. An irregularity found requires removal **on the same date** [@in138, art. 34, VI], and the January law obliges the full, updated amount to be returned within 30 days [@lei15327, art. 3º]. Do not put the two behind one button called "cancel". A person who withdraws returns the money. A person who was deceived may never have seen it.

## Changing banks: a journey in which the competitor is a partner
Portability means taking the debt to another bank, at the request of the person who owes it. It is the moment when two competitors have to cooperate, with deadlines set by the regulator.

| Step | Who | Deadline |
|---|---|---|
| The person's formal request to the new bank | Person | Whenever they like |
| Authorisation in Meu INSS, on its own form | Person | The new bank confirms within 20 days [@in213, art. 5º, § 20] |
| The old bank states the balance and asks for the funds | Old bank | 5 working days; 3 if through Open Finance [@cmn5057, art. 8º] |
| Transfer of the money | New bank | On the day it receives the information [@cmn5057, art. 9º] |
| Confirmation and settlement document | Old bank | 2 working days, and 2 more [@cmn5057, art. 10 and 11] |

Three limits in the same resolution become tests. The amount and term at the new bank cannot exceed the balance and the term remaining. If the instalment goes up, formal and specific agreement is needed. And the costs of the switch cannot be passed on to the person [@cmn5057, art. 6º and 15].

The design has a trap. During the switch, there are two contracts and one margin. If the new bank registers before the old one removes, the margin does not hold both. If the old one removes first, there is an interval in which **another** bank can take the free margin. It is the theorem of the middle again. The way out is for the registry to treat the switch as an operation in its own right, and not as a removal followed by an inclusion. Ask the technical documentation about this before designing your side.

Is it worth it for people? Bonomo and colleagues compared towns with more than one bank and towns with at most one, before and after the reform that made switching smoother. Payroll loan rates fell by about 1 percentage point more in the former; personal loan rates, by about 11 [@bonomo2025, p. 7]. Switching works better where there is someone to switch to.

## Which data goes where
The journey touches personal data at every step and **sensitive** data at one of them: biometrics [@lgpd, art. 5º, II]. The safest design is the one that does not receive what it does not need.

| Data | Who needs it | What Alameda keeps |
|---|---|---|
| Face | The government app | Nothing. It keeps the result, the time and the identifier of the authorisation |
| Amount of the benefit and margin | The module, to calculate | The value used in the decision, with a date |
| History at the bureau | The credit policy | The score and the reasons, and not the whole report |
| Contract documents | Proof | For five years after the contract ends [@in138, art. 34, IV] |
| Telephone | To give notice about this contract | Separate from any sales list |

The last row carries its own weight. The rule forbids collecting, passing on and selling beneficiaries' information [@in138, art. 35, VII]. Fernando Caetano, in a dissertation at the Federal University of Uberlândia, links the sharing of pensioners' data with credit companies to exposure to abusive practices and to over-indebtedness [@caetano2023, abstract]. The phone number that leaks from this module is the raw material of the next scam.

And there is the automated decision. Someone whose request was refused by a program alone may ask for a review and must receive clear information about the criteria [@lgpd, art. 20]. This makes it necessary to keep, next to the decision, **the version of the policy and the reasons**. "Refused under policy 14, because committed income exceeds the internal limit" can be explained three months later. "Refused, score 412" cannot. The subject continues in [aula:lgpd].

# quebre
## April 2026: when the country stopped to check the authorisation
On 29 April 2026, the Tribunal de Contas da União, Brazil's federal audit court, ordered new INSS payroll loans to be suspended. The reported list of problems reads like an acceptance test nobody had run: contracts without authorisation, loans in the names of people who had died, flaws in biometric checks, money diverted, documents missing [@agenciabrasil2026]. On 8 May, after an appeal by the government, the rapporteur released personal loans and kept the cards suspended.

The president of the court summed up the failure as two missing capabilities: guaranteeing that the insured person **really did contract** and that the amount deducted **matches what was contracted** [@tcu2026]. Read it again as an architect. The first is proof of will. The second is reconciliation between two systems. Neither is a rare feature.

At that day's meeting, government and Dataprev said that six of the eight measures were ready or nearly so. The two outstanding ones depended on **exchanging data with the banks**: proving that the money reached the right account and that no product outside the contract was charged [@tcu2026]. The weak link was between the organisations. That is where it usually is, because each one tests its own half.

The August rule began to require structured data about the deposit [@in213, art. 34]. Within months, an auditor's question had become a compulsory API field.

::: limite What we do not know about this case
We read the court's news item, the public agency's and a presentation to the Senate, and not the ruling. The case continues, with an inspection being planned [@tcu2026senado, p. 6]. In what we read, there is no estimate of how many contracts were fraudulent. What there is, is the finding that the system could not tell.
:::

That last sentence is worth keeping. **A system that cannot count its own frauds does not have few frauds.** It has an unknown number.

## Two official pages and two answers
This case is ours, found while preparing the lesson. The updated law says 45% [@lei10820, art. 6º, § 5º]. The INSS page that explains the subject to the public, updated on 28 October 2026, said **40%**, with the reduction starting in 2027. That is the text of the provisional measure, which had lapsed two months earlier [@inssorienta; @ato89]. The same page gives the 20-day portability deadline to the **original** bank. The rule gives it to the **new** one [@in213, art. 5º, § 20].

It is no reason to mock anyone. Keeping dozens of pages in step with a rule that changes five times in a year is hard, and your help system will suffer from the same illness. It is a reason for three practices:

1. The table of rules points to the **rule**, and not to the help page.
2. When two official sources disagree, someone with a name decides, in writing, and records both.
3. Until the decision, use the value that protects the person. Offering 35% where 40% would fit loses a sale. The opposite deducts more than the law allows.

## The request that crossed the change of rule
Go back to 28 August 2026. A person with a benefit of R\$ 2,000 receives a proposal with an instalment of R\$ 780. It fits under the ceiling of 800. They have five days to think and authorise on 1 September. The ceiling went back to 700 that day.

Which applies? The rule checks the limit **at the moment of registration** [@in138, art. 5º, V], and the registration is in September. By our reading, the proposal no longer fits. The person did everything right and receives a no.

A system that did not foresee this has two bad endings. It registers above the limit, if the ceiling was calculated at the proposal and never again. Or it shows "error 37", if the refusal comes from outside. The better design has three parts. The proposal keeps the date and the ceiling used. The journey recalculates before registering. And the message explains: "The rule changed while you were deciding. We can redo the proposal with an instalment of up to R\$ 700. Nothing was contracted."

Every rule with a known end date produces this group of requests **in flight**. You can count them the day before. A week before 31 August, one query would say how many proposals would cross over with an instalment above 700, and the team could warn each person before they wasted their time. It is the same care as in [aula:expandir], with a law in place of the database schema.

## The scam that uses a genuine contract
Refinancing is a new contract that pays off the old one. If the old one was false, the new one is born with a legitimate signature, correct documents and a properly reserved margin. Every control passes. The rule saw this: refinancing a forged contract **contaminates** the new one [@in138, art. 34, § 5º].

What this asks of the data model is modest and nearly always missing: each contract keeps **which contract it came from**. With that link, marking one as fraud leads to its children in one query. Without it, the person wins the dispute over the first contract and goes on paying the second.

## Why the cards were left off the boat
Alameda's decision says it does not sell payroll cards. The TCU's suspension would be reason enough. There is another, about design.

The Controladoria-Geral da União, the federal comptroller's office, interviewed people with a payroll card. According to the news item, 36% did not recognise the contract, 36% said they had not received the amount of the withdrawal and 78% did not receive the bills [@agenciabrasil2026]. The item does not say how many people were heard or how they were chosen, so the percentages cannot be carried over to the whole country. The pattern of the answers, however, describes a recognisable fault: the person signed one thing and received another.

A card reserves part of the margin **even without a purchase**, and the debt revolves in a bill. A loan has an amount, an instalment and an end. One fits in a sentence, and the other needs a paragraph. When a product does not fit on the screen that explains it, the difficulty is the product's, and not the reader's. Turning down a product is architecture too, and the refusal goes into the decision record, with the condition that would change it.

## The partner sells, and the bank answers for it
Alameda wants to sell through partners. The National Monetary Council's rule is clear: the agent acts under the bank's guidelines, and the bank takes **full responsibility** for the service [@cmn4935, art. 3º]. The INSS rule says the banks are jointly liable for their agents' acts [@in138, art. 34, § 4º].

The gateway limits quantity. Limiting **behaviour** takes something else. A partner paid per contract closed has a motive to insist, to push a long term and to call a loan a "records update". The commission contract is part of the architecture.

Some controls that fit in the module:

- keep in each proposal the partner **and the person** who served the customer. The rule already asks for the agent's company and personal tax numbers at registration [@in138, art. 18, III];
- look, by partner, at the rate of withdrawals, disputes and contracts without a deposit. A partner with many sales and many withdrawals is an alarm, and not a champion;
- pay the commission after the withdrawal period;
- never accept the call that says "the person authorised" without the authorisation made **by them**, in their own channel.

It is forbidden to harass or pressure anyone into taking credit, and the Code expressly mentions people who are older, cannot read or are ill [@cdc, art. 54-C, IV]. For 180 days after the benefit is granted, active offers are banned as well. The exception the rule opens is for the first bank to pay the benefit [@in138, art. 35, II and § 2º].

## "Pay after the withdrawal period", seen from the counter
The third control in the list above fits on one line. Before reading what it does on the other side, answer in writing.

::: exercicio Who pays for your control?
The bank is going to pay the commission only after the withdrawal period has passed. Pick a small, honest partner. Write down: what changes in their month, what they will start to fear, and one change to the plan that you would accept without losing the protection of the person who signs.
:::
::: solucao
The scene that follows brings one possible answer.

**Marking, from 0 to 5.** It does the sum for the money standing still, with amounts and days (2). It says what the partner loses when someone withdraws, and what that invites them to do (1). It keeps the person's period intact (1). The proposed change has a cost for the bank, and the answer states it (1). Whoever writes "an honest partner has nothing to worry about" has not done the sum.
:::

The scene is composite and fictional, and every amount is invented. Dalva runs a stationery shop and serves as an agent for Alameda. She closes 40 contracts a month, with a commission of R\$ 90. That is R\$ 3,600, and the rent comes out of it.

Yara designs the module and wants the commission paid nine days after the money lands: seven for the person to withdraw, two to check. Nestor, who looks after partners, tells her that Dalva rang. "She asked whether she's being punished for what other people do."

Yara does the sum that was missing. Nine days of commission are R\$ 1,080 standing still. It is not money lost. It is money that arrives later once, in the month the rule changes, and the rent does not change its date. There is a real loss, and it is smaller: two contracts undone a month, R\$ 180.

Each of them is looking at a real risk. Yara thinks of the person who signed without meaning to. Nestor knows that a network of 60 partners like Dalva took two years to form. Dalva pushes credit on nobody, and hears from a system that she might.

### The button that costs R\$ 90 to whoever presses it
The most delicate point was missing, and Dalva was the one who raised it. The plan said the person could withdraw "in the app or at the partner's". "So they come back here, I undo it, and I lose the ninety. I'll do it. Now think of someone whose electricity bill is overdue."

Santosh Anagol, Shawn Cole and Shayak Sarkar ran field experiments with life insurance agents in India. In the great majority of cases, the recommendation was an unsuitable product that paid a high commission. And, when a rule made them disclose the commission on one product, the agents began to recommend **others**, with a high commission and without that duty [@anagol2017]. We read the abstract. It is another country and another product, and part of the poor advice came from the agents themselves knowing little about what they sold. It serves as a warning against two illusions: that the problem is bad people, and that one control closes the subject.

Deferring payment is not a guaranteed cure either. Florian Hoffmann, Roman Inderst and Marcus Opp modelled rules that force banks to defer the pay of those who take risks. Moderate deferral can help, depending on the person's alternatives and on the pace at which information appears. Stringent deferral backfires [@hoffmann2022]. It is theory, read in the abstract, about bank managers, and not about a stationery shop. What it takes off the table is the sentence "the later we pay, the safer".

### What was decided
1. The commission is paid nine days after the deposit, to every partner, with the reason in writing.
2. In the month of the change, each partner may ask for the nine days in advance, deducted in six instalments. For Dalva, R\$ 1,080 in six lots of R\$ 180.
3. **Withdrawing does not go through whoever loses by the withdrawal.** The person undoes it in the app or by telephone, directly with the bank. The partner shows the way and receives R\$ 15 for the service, whatever the result.
4. A partner whose withdrawals exceed twice the average gets a visit before a block.

The bank pays for this. If all 60 partners ask for the advance, that is R\$ 64,800, and anyone who shuts up shop takes their share along. The R\$ 15 can be defrauded too, with invented visits. And Dalva is still R\$ 180 a month worse off, on average, for contracts she had no way of guessing would be undone. Yara told her so, instead of promising that nobody would lose. There may be a rule about the amount and the timing of this commission: the legal team checks before anything is published.

**One step up.** A principal designs the commission together with the screen, because both tell people what to do. Alameda's directors have a sentence of their own to read again. They were the ones who asked Nestor for "40% more contracts this year" and Yara for "half the complaints", in separate meetings. The two targets met at Dalva's counter, and nobody from the board was there to choose between them.

## Good friction and bad friction
Product teams learn to remove steps. On this journey, some steps are the protection.

| Friction | Whom it protects | Decision |
|---|---|---|
| Five days to assess the proposal | The person under pressure | Keep, and explain why |
| Showing the total paid next to the instalment | Whoever compares | Keep, prominently |
| A second camera attempt because the first failed | Nobody, if repeated five times | Limit to two and offer another route |
| Calling in order to withdraw | The sales target | Remove |
| A password that expires halfway through reading | Nobody | Give more time |

The test is one question: **if we remove this step, who loses?** If the answer is "the scammer", the step stays. If it is "the right person, in a hurry or with tired eyes", it goes or it changes.

For people receiving the BPC, a means-tested assistance benefit, the law itself created friction: the proposal and the contract need an interval of five working days between them [@lei10820, art. 6º, § 9º].

## Who is left outside
A safe journey can leave people without access. Congress had approved biometric terminals in the offices, for people who meet a technological barrier. That passage was vetoed, over a cost with no estimate [@lei15327, reasons for the veto of § 11]. The barrier still exists, and the bank can lower it on its side.

- Large letters, short sentences and one button per screen help everyone.
- Whoever prefers paper receives paper. Whoever does not read needs to hear the contract, from someone who does not earn by selling.
- A son or daughter may **help to read**. They may not decide. Unblocking and contracting by power of attorney are forbidden [@lei15327, art. 6º]. The screen can ask "is anyone helping you?" without treating the answer as suspicious.
- Making access to banking harder for someone **because of their age** is a crime [@idosa, art. 96]. An age limit written into the code, "to protect", may be exactly that.

Respect, here, has a technical form. It means treating the older person as the one who decides, and designing so that they really can decide.

## Where to complain and how to block
If your system shows a deduction the person does not recognise, it should show this table with it. Read on 29 December 2026. The services are Brazilian and in Portuguese.

| What to do | Where |
|---|---|
| See all the loans on the benefit | The payroll loan statement (Extrato de Empréstimo Consignado), in Meu INSS |
| Block new loans | Meu INSS, with face recognition [@govbloqueio] |
| Ask by telephone | The 135 helpline, Monday to Saturday, 7:00 to 22:00 [@govbloqueio] |
| Dispute a loan you did not take out | First the bank, through its customer service or ombudsman, and also consumidor.gov.br, where the company has up to 10 days to reply [@govexclusao; @consumidorgov] |
| If that does not solve it | Procon (consumer protection), Defensoria Pública (public legal aid) or the small claims court [@inssorienta] |
| A scam or a threat | A police report [@inssgolpe] |
| Stop the sales calls | Não Me Perturbe, a do-not-call service that includes payroll-loan banks [@naoperturbe] |

The INSS does not offer loans, does not call to sell and does not send couriers. Nobody has to pay to block or unblock [@inssgolpe; @inssorienta]. Keep reference numbers, messages and the evidence that the money arrived or did not. Never hand over your gov.br password or the code that comes by message, even to someone who says they are helping.

The INSS news page says the block can also be requested through 135. The service page mentions only Meu INSS. Call and ask, if the app is an obstacle.

## What this design does not solve
Two months of work and eight patterns later, there are problems left that are not about software.

**Free margin is not slack in the budget.** Thirty-five per cent of one minimum wage and thirty-five per cent of ten are the same sum and different lives. The system calculates what is permitted. What is prudent needs another policy.

**The scam moves.** Each barrier pushes fraud to the next step. The design needs someone who looks at the cases every week, and not a final control.

**One bank does its part.** The person may have three loans at three correct banks and be going under.

We did not find, in this search, a study measuring the effect of the 2026 rules on fraud or debt. It is early. Anyone who states that "biometrics solved it" or that "nothing changed" is guessing.

# agora
## The decision record, filled in
Alameda's architecture fits on one page. The format is the one in [aula:adr]. The numbers are invented, except those that quote a rule.

| Item | Content |
|---|---|
| Context | One team of five people; app and partners; an unstable bureau; margin in an external registry |
| Decision | A `contracting` module, with six statuses along the way, the rule in a table with effective dates and a contract number generated before the first send |
| Order of effects | Authorise, register, deposit, give notice |
| Bad consequence | The person may spend up to one working day with the margin taken and without the money |
| What protects | An alarm for registered without deposit; removal before the payroll |
| Turned down | Six services: it would create five new places where the middle can be left half done |
| Turned down | Depositing before registering: the harm falls on the person and has no date to end |
| Turned down | Approving without the bureau: assessment is a duty |
| Review when | Three teams; more than 2% of requests under review for over a day; any new rule |

The "bad consequence" row is the one that gives the rest credibility. A record that lists only gains was not thought through to the end.

## In what order a team of five builds this
The complete design is daunting. It fits into slices, and each can go live on its own if the order is good. The criterion is the same as the lesson's: first, what avoids harm to the person.

1. **Read only.** The person sees the contracts, the margin with its time stamp and the official channels. Nothing is sold. The team learns to talk to the registry and to handle unknown codes.
2. **Undoing.** Withdrawing, disputing and paying off the contracts the bank already has. It looks out of order. It builds removal, refund and reconciliation before there is volume.
3. **Contracting in the app, for a few.** A low daily limit, a maximum amount and a person who checks each case the next day.
4. **An unstable bureau.** The breaker, the wait and the honest message. Until here, with few requests, the waiting was settled by hand.
5. **Partners.** One at first, with commission paid after the withdrawal period. More, only after a month of good numbers.

The second slice is the one companies usually leave for "the next phase". Doing it early has a technical advantage: whoever already knows how to go back can move forward with less fear. It is the idea of [aula:reversivel] applied to money. It also has a moral advantage, which needs no technical justification. The people with open contracts are already waiting.

## The list of tests that comes from people
Ordinary tests check whether the system does what it should. These check whether it harms anyone.

1. Ask for registration, lose the answer and try again: there is **one** contract.
2. Register and break the deposit: the alarm sounds, and the contract is removed before the payroll.
3. Stay silent for five days: nothing was contracted.
4. Withdraw twice, and withdraw before the money arrives.
5. Contract on 31 August 2026 and on 1 September 2026: different ceilings, each with its source.
6. Mark a contract as fraud: its refinancings appear.
7. Fail biometrics twice: another route appears, and not a dead end.
8. Ask for the explanation of a refusal three months old: the answer fits in one sentence the person understands.
9. Leave the bureau out for a day: nobody was approved without assessment, and everybody was told.

## The sentences on the screen are part of the design
Each status on the map appears to someone. Writing the sentence together with the status reveals faults the diagram hides. If you cannot explain the status in two lines, perhaps it mixes two.

| Status | What the person reads |
|---|---|
| Under review | "We have not decided yet. An external check is missing. We will answer by Thursday, 18:00. You owe us nothing for this request." |
| Proposed | "Read it calmly. You have until 4 March. If you do nothing, nothing will be contracted." |
| Registering | "You have authorised. We are confirming the registration with the INSS. There is no need to ask again." |
| Registered | "Contract registered. The money arrives by tomorrow, in the account where you receive your benefit." |
| Active | "R\$ 8,000 deposited today. First instalment in April. Changed your mind? You can withdraw until 12 March." |
| Undone | "Contract undone on 10 March. If a deduction has already gone out, we will return it by the 14th, without you asking." |

All six follow the same order: what happened, what comes next, by when, and what the person can do. None asks for a password or carries a link. That teaches, with every message, what a true message looks like. When the false one comes, in a hurry and with a link, it will look strange.

The sentence "there is no need to ask again" reduces repeats better than a good deal of code. The unique key stays there, for when the sentence fails.

## Six numbers for the dashboard, and one that misleads
| Number | Alarm | Why it is here |
|---|---|---|
| Registered without deposit for over one working day | Any, three days before the payroll | It becomes a loss on a set date |
| Deductions with no contract in the reconciliation | Any | Someone is paying without owing |
| Requests under review beyond the promised time | Above 2% | It is a broken promise |
| Withdrawals by partner | Twice the average | A sign of pushed sales |
| Biometrics: refusals by age group | A growing difference | It shows who is being left out |
| Time to undo, from request to removal | Close to 5 working days | It is the limit in the rule |

The thresholds are invented, except the last. The number that misleads is **default**. In this product it is low by construction, because the instalment leaves first. A dashboard that puts it at the top gives good marks to a contract the person did not want and cannot get out of.

## Exercises
::: exercicio 1. Who suffers?
For each failure, say who suffers first and how soon: (a) the email notice of the contract does not go out; (b) the daily report for management is late; (c) the removal the person asked for sits in a stopped queue.
:::

::: solucao
(a) The person, on the same day, if the contract is a fraud: the notice is the chance to find out early. Without fraud, hardly anyone. (b) The internal team, within hours, with no harm to anyone outside. (c) The person, on the date of the next payroll. Before that, it looks harmless.

The order of attention is c, a, b. Many support desks would deal with b first, because that is who complains loudest.
:::

::: exercicio 2. The margin with a compulsory deduction
A pensioner receives R\$ 3,200 and has R\$ 200 of tax withheld. She already pays a loan instalment of R\$ 650. What is the largest new loan instalment under the law in force in December 2026?
:::

::: solucao
Base: $3200 - 200 = 3000$. Ceiling for loans: $0.35 \times 3000 = 1050$. Free: $1050 - 650 = 400$.

The answer 470 comes from forgetting the tax: $0.35 \times 3200 = 1120$, minus 650. The answer 700 comes from using 45%, which includes the part reserved for cards. Both look right on a screen.
:::

::: exercicio 3. The order with three effects
Besides registering and depositing, the bank wants to record the contract in the core system. The core record can be redone at any time, at no cost. Where does it go, and why?
:::

::: solucao
What can be repeated and hurts nobody may go last, fed by the outbox. Register first, because it is the step that can be **refused** by the owner of the margin. Deposit next, because it has a deadline that matters to people. The core system afterwards.

Putting the core first is defensible if it generates the contract number. In that case, separate the two things: generate the number first, record the contract at the end. It is the compensable, pivot, repeatable shape from [aula:saga]. Registration is the pivot.
:::

::: exercicio 4. Proof: is a deadline on every wait enough?
A map of statuses has finitely many statuses. Every non-final status has an exit by deadline, and the deadline exits never form a circle. Show that every request ends, even if no other system answers.
:::

::: solucao
Consider only the exits by deadline. Starting from any non-final status, if no other event happens, the deadline passes and the request moves to the next one. Since there is no circle, no status repeats. Since they are finitely many, the sequence ends, and it can only end in a status with no exit by deadline, which by assumption is final. The total time is at most the sum of the deadlines along the longest path.

On our map the assumption fails on purpose at one point. `registering` has a deadline that returns to `registering`: look up again. It is a circle. It ends only if the registry answers one day. The correction is to count the look-ups and, after a certain number, hand the case to a person. There are waits a deadline does not close, because closing without knowing would create the harm.
:::

::: exercicio 5. The right alarm
The dashboard shows: 0.4% of contracts registered without a deposit for over a day; 6% of proposals cancelled by silence; 1.1% withdrawals, with 9% at one partner. Which number do you investigate today, and which is not a problem?
:::

::: solucao
Today, the registered without deposit, if the payroll is near: it has a date to become harm. Right after that, the partner with 9%, eight times the average. Ask for the recording of the service and the agent's details, and suspend the commission while you look into it.

The proposals cancelled by silence may be health. People who thought about it and did not want it. It only becomes a problem if the reason was not finding the button. The difference appears by asking twenty people, and not on the dashboard.
:::

::: exercicio 6. Is changing banks worth it?
A person took R\$ 10,000 at 1.85% a month, in 84 instalments of R\$ 235.50. They have paid 24. There are 60 left, and the balance is R\$ 8,491.62. Another bank offers 1.60% a month. Under the portability rule, what is the longest term allowed? How much do they save? The salesperson suggests "taking the chance to redo it over 84 months, with a smaller instalment". What changes?
:::

::: solucao
The term cannot exceed what was left: 60 months. The new instalment is $8491.62 \times 0.016 / (1 - 1.016^{-60}) \approx 221.21$. That is R\$ 14.28 less a month and about R\$ 857 in all.

Over 84 months, the instalment would fall to R\$ 184.50, and the total to pay would rise to R\$ 15,498, against R\$ 14,130 on the current contract. They would pay **R\$ 1,368 more** with a lower rate. And it is no longer portability: it is a new contract, with other rules. The system should refuse to call the two things by the same name.
:::

## A qualifying case: the proposal to grow fast
Alameda's management wants to double sales in six months. The plan has four measures:

- hiring 40 agents, with commission paid at signing;
- offering 108 months as a pre-ticked option;
- when the bureau is down, approving anyone who has been a customer for over two years;
- messaging recent pensioners, with a list bought from a partner.

Data available: the current withdrawal rate is 1%; half of the requests stopped by the bureau give up before it returns; long-standing customers have half the average default; 38% of contracts use the maximum term. Write your recommendation on one page.

::: solucao
**One measure does not pass, and it is not a matter of taste.** Using a bought list of beneficiaries runs into the ban on trading that information, and active offers to people granted a benefit less than 180 days ago are forbidden [@in138, art. 35, II and VII]. Take it to the legal team with the article in hand, and offer another way to grow.

**The one about long-standing customers is the most interesting.** In favour: two years of your own history is information, and the duty is to assess with what is available. Against: low default on payroll loans says little about slack in the budget, because the deduction comes first. A good answer proposes a middle way: for long-standing customers, use **recent** internal data on income and instalments, with a lower limit on the amount, and reassess when the bureau returns. Anyone who refuses it outright may also be right, if they say what they do about the half who give up.

**The pre-ticked 108 months.** The law allows the term. The pre-ticking decides for the person. Alternative: no option ticked, and the total paid next to each. Measure the change in the 38%.

**Commission at signing** pays for insistence. Propose paying after the withdrawal period, with a loss if there is a dispute. It is the cheapest measure with the largest likely effect. "Likely" is the right word: no study quoted here proves it.

**How to mark it.** Two points for separating what is forbidden from what is a choice. Two for using the data without overstating it, default in particular. Two for offering a way to grow, and not only refusals. Two for proposing a measure of results for people, and not only of sales. One for asking what happens to those who give up waiting. One for writing the refusal without accusing whoever proposed it. Anyone who approves the bought list does not pass.
:::

## To use on Monday: eight questions
1. Which decisive piece of data on this journey is not ours?
2. For each waiting status: what is the deadline, and what does the person read meanwhile?
3. If we stop between these two steps, who loses, and from which day?
4. Which numbers in our code are really a rule with a date?
5. Has any future rule we entered already been cancelled?
6. Does undoing take as many taps as doing?
7. Can we count the frauds, or only the complaints?
8. Where does someone who does not pass biometrics go?

## A small, workable piece of research
**Question.** Does showing the total paid next to the instalment, with equal prominence, change the term people choose?

**Method.** A fictional simulator, with no contracting. Volunteers of varied ages receive one of the two screens by lot and choose a term for the same amount. Then they explain the choice in their own words.

**Data.** Term chosen, time on the screen, and whether the person can say how much they would pay in total. No income, document or benefit.

**Threats.** Choosing in a simulator is not choosing with an overdue electricity bill. People who agree to take part may be more used to screens. Sample size: work it out beforehand, with the smallest difference that would make you change the product.

**Care.** Explain at the start that this is not an offer of credit, and at the end hand over the table of official channels. If the research involves a teaching institution, go through the ethics committee.

# lembrar
## What is firm and what is still debated
**Proved.** Checking the margin away from its owner does not guarantee the limit. No order of two effects in separate systems removes the middle. If every wait has a deadline and the deadlines form no circle, every request ends.

**In the rule, on 29 December 2026.** Loans up to 35% and a total up to 45% of the benefit, after compulsory deductions [@lei10820, art. 6º; @in138, art. 7º]. The person's authorisation in Meu INSS, within five days [@in138, art. 5º]. Withdrawal within seven days of receiving the money [@in138, art. 9º]. These are statements with an expiry date. Check before using them.

**Measured, with limits.** Direct deduction made credit cheaper [@coelho2012, abstract]. Making it smoother to change banks lowered rates where there is competition [@bonomo2025, p. 7]. About 5% of older people suffer a financial scam each year, in the United States [@burnes2017, abstract]. We know of no equivalent number for Brazil.

**Opinion and inference of the lesson.** That registering before depositing is better for the person. That harm should order the alarms. That commission paid after the withdrawal period reduces abuse. These are arguments, and you may disagree with others.

## Three open discussions
::: aberto Does cheap credit protect or hold captive?
Economics measures the gain in access. Consumer law describes who goes under. What is missing is a study that follows the **same people** for years and looks at free income, health and new loans. The records exist, in public databases. The obstacle is joining the data without exposing anyone.
:::

::: aberto How much can proof of will prove?
Biometrics improves every year and goes on answering "who". The scam with a guided victim needs an answer to "why". Waiting time, language and a trusted contact are candidates. Each has a cost for those who are not being deceived, and that cost is hardly ever measured.
:::

::: aberto Whose is the margin?
Today it lives in a central registry, consulted by banks. With Open Finance, part of the information starts to circulate at the person's own request [@cmn5057, art. 5º]. If they could see, block and authorise everything from one place, the design in this lesson would change owner.
:::

## What would make this lesson change its advice
- A rule that made registration and deposit a single act. The theorem of the middle would no longer apply here.
- Data showing that registering first does more harm than depositing first. The calendar argument is good, and it is not a measurement.
- A larger team, with parts that need to change at different speeds. Then the conversation about separating services reopens, with the reasons in [aula:micro].

## If you keep five sentences
1. Every pattern comes in with the name of the failure, of the harm and of who suffers it.
2. The decisive data may not be yours. Treat your copy as an estimate with a time stamp.
3. Not knowing is a status, with a deadline, a screen and someone responsible.
4. A legal rule is data with a start, an end, a source and a cancellation.
5. Withdrawing, disputing and blocking are part of the product, from day one.
