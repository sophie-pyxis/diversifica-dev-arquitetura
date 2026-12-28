# ideia
## Capital is worked out from descriptions, and not from loans
The first pass showed two loans that paid the full weight because nobody could find the collateral record. Look closely at what the calculation can see. It does not see the customer, the house or the conversation in the branch. It sees a line of data that says: this is the amount, this is the type of customer, this is the collateral, this is the appraisal. The weight is chosen from that line.

In Brazil, the rule that governs this choice for most banks is Resolução BCB 229, issued by the central bank in 2022. Article 2 says that the credit risk component is the sum of each exposure multiplied by its risk weighting factor, or **FPR** in Portuguese [@bcb229]. FPR is the official name for what this lesson calls the weight. The rules cited here were read on 28 December 2026, as in force on that date.

::: definicao Weighted assets as a function of data
Let $E_i$ be the amount of loan $i$ and $x_i$ the set of true facts about it: who owes, with what collateral, at what value. The rule defines a function $w$ that turns facts into a weight. The correct value is $\sum_i E_i\, w(x_i)$. The bank, however, calculates

$$ \text{RWA} = \sum_{i=1}^{n} E_i \; w(d_i) $$

where $d_i$ is what is **recorded** about the loan. The gap between the two sums is a data error or a rule error. RWA stands for risk-weighted assets.
:::

The definition separates three things that meetings mix up. The **risk** is what may happen to the money. The **fact** is what can be verified about the loan. The **record** is what the system kept. When Gil says "the collateral exists", he is talking about the fact. When Marta answers "I have nothing to show", she is talking about the record. Both are right, and only Marta's sentence enters the calculation.

How much capital the sum requires, and why there is a minimum, belongs to [aula:bancocapital]. Here capital is the end of the line, and the interest lies in the path that leads to it.

## Four different errors produce the same wrong number
Saying "the data is bad" helps nobody to fix it. The official documents we read allow four origins to be told apart.

| Origin | What happened | The question that reveals it |
|---|---|---|
| Absence | The field is empty, or the loan never arrived | What should exist and does not? |
| Falsehood | The field is full and says something untrue | Who gains if this value is high? |
| Interpretation | The data is right and the rule was misread | Who wrote this reading of the rule, and who reviewed it? |
| Linkage | Each record is right and nobody joined them | Which loans should be added together and were not? |

The table is this lesson's own, and each row has a documented case below. The first is that of Banco Alameda, a fictional bank. The second appears in property appraisals. The third took 39% off the share price of a British bank in one day [@metrofca2022, p. 4]. The fourth is the least discussed, and correcting it may **increase** the capital.

The separation matters to whoever designs systems. A single register solves absence and helps with linkage. It does not solve falsehood, because it carefully stores whatever it was given. And it may make interpretation worse, because it applies the wrong reading to every loan at once.

## The idea came from a crisis in which banks could not add up
In 2013 the Basel Committee wrote its principles for aggregating risk data, known as BCBS 239. The stated reason is that the crisis that began in 2007 showed that banks' technology and data architecture could not support the broad management of financial risks [@bcbs2023, p. 2]. The principle by principle reading is in [aula:bcbs].

The follow-up on those principles contains a number worth pinning to the wall of anyone who plans deadlines. Almost ten years after publication, supervisors assessed 31 banks of global systemic importance. **Two** complied with all the principles. No single principle was fully met by every bank [@bcbs2023, p. 1]. Some items got worse between 2019 and 2022, among them the timeliness and the accuracy of reports [@bcbs2023, p. 4].

::: limite What that number measures
It is a score from 1 to 4 given by each country's supervisors, with data from June 2022. The authors themselves warn that part of the change may come from stricter supervision and from weaknesses that had not been seen before [@bcbs2023, p. 4]. The portrait holds for enormous banks. A mid-sized bank has fewer systems, and also fewer people to look after them.
:::

The causes will be familiar to any architect: fragmented technology, old systems, manual processes, no common vocabulary and no complete trace of where the data came from. The report adds a cause that is not technical: boards and senior managers who pay little attention to the subject and do not secure budget or accountability [@bcbs2023, p. 5].

## Risk data serves two masters, and that changes its value
The same record feeds two decisions. The first is **regulatory**: how much capital the bank must hold. The second is **economic**: to whom to lend, how much and at what price. The aim of this lesson, linking risk data to credit decisions, depends on not confusing the two.

The Brazilian rule for banks that use their own models turns that link into a duty. Resolução BCB 303 asks the bank to **prove that it uses** its risk parameters in concrete processes: limits, decisions to take risk, pricing, profitability, origination and monitoring of loans [@bcb303, art. 106]. The regulator is wary, with good reason, of a number calculated only for the regulator.

The logic behind the requirement is old in decision theory. In 1966 Ronald Howard proposed that the value of a piece of information can only be measured by joining uncertainty with the economic consequences of the decision it affects [@howard1966]. Data that changes no decision has no value to the person deciding, however correct it may be. Banco Alameda's collateral record is valuable because it changes the weight, the price and the limit.

```svg alt="Five stacked boxes: fact, record, weight, capital and decision. A dashed arrow returns from decision to record" legenda="Read from top to bottom. The fact only reaches the capital if it becomes a record. The dashed arrow shows that each decision produces data for the next calculation."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><rect x="20" y="14" width="300" height="42" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="34" y="41" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">fact</text><text x="124" y="41" font-size="15" text-anchor="start" fill="#e6edf3">the building is finished</text><path d="M60 56V69" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 76l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="76" width="300" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="34" y="103" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">record</text><text x="124" y="103" font-size="15" text-anchor="start" fill="#e6edf3">document, date, source</text><path d="M60 118V131" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 138l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="138" width="300" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="34" y="165" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">weight</text><text x="124" y="165" font-size="15" text-anchor="start" fill="#e6edf3">75% becomes 30%</text><path d="M60 180V193" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 200l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="200" width="300" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="34" y="227" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">capital</text><text x="124" y="227" font-size="15" text-anchor="start" fill="#e6edf3">less money set aside</text><path d="M60 242V255" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 262l-6 -9h12z" fill="#94a3b8"/><rect x="20" y="262" width="300" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="34" y="289" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">decision</text><text x="124" y="289" font-size="15" text-anchor="start" fill="#e6edf3">price, limit, yes or no</text><path d="M320 283H360V97H330" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M321 97l10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M320 283H360V97H330"/></circle><text x="200" y="342" font-size="15" text-anchor="middle" fill="#e6edf3">the new decision creates a new record</text></svg>
```

## Data also decides who gets credit
There is a long literature on information and credit, and Brazil has contributed some very good natural experiments. One of them, and one international study, show the effect of records outside capital.

José Renato Ornelas, Raquel de Freitas Oliveira and Ricardo Schechtman, of the Central Bank of Brazil, studied the 2019 legal change that allowed the sale of credit scores calculated with positive information, that is, with payments made and not only with arrears. Because the new scores became available for some people before others, a comparison was possible. The average rate on unsecured personal loans fell by **3.7%** for those who already had the new score. Where the score improved a great deal, it fell by 8.7% [@ornelas2025, p. 4]. Read this with care: the fall is relative. On an average rate of 182% a year, it amounts to 6.7 percentage points. The study itself warns that the period falls between two waves of the pandemic, which limits generalisation.

Outside personal credit, Inessa Love, María Soledad Martínez Pería and Sandeep Singh compared firms in seven countries that created **registries of movable collateral**, such as machinery and receivables, with three groups of countries that did not. Access to bank finance rose by almost 8 percentage points, from a base of about 60% of firms [@love2015, p. 4]. One function of the registry is to tell everyone that the asset already secures another debt [@love2015, p. 2].

In neither study did anyone become less risky overnight. What changed was what others were able to know.

# imagine
## What the label shows and what it hides
**Where it works.** The counter charges for what it can verify. Two parcels with the same contents pay different prices because one of them came with a description. That is what happens to loans B and D.

**Where it misleads.** At the counter, the scales are within reach. If the label lies, someone weighs the parcel again in five seconds. At the bank, the "scales" are an appraisal report, made by a hired person, weeks earlier, in a deal that many people want to close. A complete label may be wrong, and the look of order means nobody checks. The part on what goes wrong brings the measurements of this problem.

**What it hides.** The story does not say who pays the dear band. At the counter, it is the person who sent the badly labelled parcel. At the bank, the file may have been lost through the bank's own fault, and the higher price reaches the customer, who handed in every document and will never know.

# preveja
## Four reasonable predictions that the evidence contradicts
The question in the first pass had a small trap: expecting 500 because the collateral exists. Experienced teams fall into four others, all of them more expensive.

**"If the total hardly moved, the data is good."** Errors upwards and downwards cancel out in the sum. Jean du Bouëtiez, of the European Banking Authority, examined how 2,759 institutions classified their largest borrowers at the end of 2023. The amount owed by banks was 104 billion euros below the correct figure. That small number hid 224 billion missing and 120 billion in excess [@bouetiez2026, p. 17].

**"The more problems an audit finds, the worse."** Andreas Beyer and Arndt-Gerrit Kund gathered 267 inspections of internal models that ended with a demand for more capital, in banks supervised by the European Central Bank between 2014 and 2020. The number of findings did not explain the size of the demand. Severity did, and the severe findings were linked above all to rules on the handling of data [@beyer2026, p. 2]. A list of 80 minor items impresses more and costs less than a list with one severe item.

**"If nothing changed from one month to the next, it is right."** Comparing with last month is the most common test, and it only finds what has changed. The UK regulator wrote this when it penalised two different banks: incomplete data and misread rules can last a long time without warning, because they have always been wrong in the same way [@metropra2021, p. 14] [@citi2019, p. 7].

**"Completing the register always reduces capital."** This is the promise that appears in projects. It is false in general, and the next part shows when it holds.

::: exemplo Joining two records raised the bill
A company has two customer records at a fictional bank, each with a debt of R\$ 3 million. Under the rule, retail debt carries a weight of 75%, provided the total per customer does not exceed R\$ 5 million, among other conditions [@bcb229, art. 46]. Kept apart, both loans qualify: 6 million at 75% gives 4.5 million weighted.

The data team discovers that both records belong to the same company. The total is 6 million, and it is no longer retail. If it is a small or medium-sized company, the weight becomes 85% [@bcb229, art. 36], and the weighted sum rises to 5.1 million. The data improved and the capital went up. The old number was wrong in the bank's favour.
:::

## Whoever promises only savings chooses what will be found
The fourth prediction affects the project itself. If approval of the budget depends on "releasing capital", the team looks for loans where the fix lowers the weight. The others are left for later, and nobody says so out loud. The result is a base corrected on one side only, which shows less risk than there is.

An honest forecast has two columns: how much the correction should remove and how much it should add. If the second column is empty, the search was half done. The rule is this lesson's own, and the European case supports it: of the 571 institutions whose capital ratio would need revising after the correction, 340 would end up with a **lower** ratio [@bouetiez2026, p. 24]. The rest would go the opposite way. In that case the error ran in both directions, and only a test in both directions reveals it.

# rodar
## The prudent rule is only prudent if it knows the worst case
In the meeting, Marta applied the full weight when the proof was missing. The rule seems natural and carries a hidden condition. It is worth writing down.

Suppose that, for a loan with incomplete data, the possible facts form a set $C(d)$. Everything recorded is true, and whatever is missing may be anything compatible with the record. Define the prudent weight as the largest possible one:

$$ \bar{w}(d) = \max_{x \in C(d)} w(x) $$

::: teorema Completing with the truth does not raise the prudent weight
If $d'$ is a more complete record than $d$, and everything added is true, then $\bar{w}(d') \le \bar{w}(d)$. In addition, the correct weight never exceeds $\bar{w}(d)$.
:::

::: demonstracao
Each true field that is added removes possibilities and creates none. So $C(d') \subseteq C(d)$. The maximum of a function over a smaller set cannot exceed the maximum over the set that contains it, which gives the first statement. The true facts $x$ belong to $C(d)$, because everything recorded is true. Then $w(x) \le \bar{w}(d)$, which is the second.
:::

The proof is short and shows where the project's promise breaks. There are two premises. The first is that the existing record is true. The second is that the rule for the blank uses the **maximum**, and not a fixed value that somebody thought was high.

In the Brazilian rule, 100% is not the maximum. An exposure tied to a property that does not meet the collateral requirements receives **150%** as a rule [@bcb229, art. 54]. There are exceptions. If repayment does not depend on money generated by the property, and it is not a property development, the bank may use the customer's own weight [@bcb229, art. 54, § 3]. The rule also requires the property weights to be used even when they come out **higher** than they would without the collateral [@bcb229, art. 22, IV]. So anyone who programs "blank becomes 100%" may show too little capital on a commercial property loan. The fallback value has to come from the rule, case by case.

## The same case with real weights
Now with the official table. The rule separates residential from non-residential property and asks whether repayment depends on the money the property generates, such as rent or a sale. For residential property without that dependence, the weight climbs in steps as the debt grows in relation to the appraised value [@bcb229, art. 50].

| Debt ÷ appraisal | Weight |
|---|---|
| up to 50% | 20% |
| above 50% up to 60% | 25% |
| above 60% up to 80% | 30% |
| above 80% up to 90% | 40% |
| above 90% up to 100% | 50% |
| above 100% | 70% |

The program below uses this table on four fictional home loans. For two of them, nobody found the "habite-se", the council document that certifies the building is complete. Without it, the exposure does not count as secured by property [@bcb229, art. 49, § 1, I]. As these are individuals who pay from their salaries, the program uses the retail weight in those cases, 75%. The function `residential` translates the table; amounts are in thousands.

```python rodar
def residential(debt, appraisal):
    ltv = debt / appraisal
    bands = [(0.5, 20), (0.6, 25), (0.8, 30), (0.9, 40), (1, 50)]
    for limit, weight in bands:
        if ltv <= limit:
            return weight
    return 70


# debt, appraisal, completion certificate on file? (thousands)
loans = {
    "Lia": (300, 700, True),
    "Davi": (420, 520, True),
    "Nina": (560, 720, None),
    "Omar": (240, 500, None),
}
RETAIL = 75
policies = {"blank helps": True, "blank counts against": False}

for name, blank_passes in policies.items():
    total = 0
    for debt, appraisal, finished in loans.values():
        blank = finished is None
        complete = finished or (blank and blank_passes)
        weight = RETAIL
        if complete:
            weight = residential(debt, appraisal)
        total += debt * weight / 100
    capital = total * 0.105
    print(f"{name}: weighted {total:.0f}, capital {capital:.1f}")

print("capital gained if the proof arrives:")
for person, (debt, appraisal, finished) in loans.items():
    if finished is None:
        drop = RETAIL - residential(debt, appraisal)
        print(f"  {person}: {debt * drop / 100 * 0.105:.2f}")
```

Read the first two lines. The same portfolio asks for 46.6 thousand or 86.9 thousand of capital, depending on what the system does with the empty field. No customer changed. The last two lines answer another question, where to work first: Nina's document is worth almost twice as much as Omar's, because her debt is larger, although the drop in weight is smaller.

::: limite What the program leaves out
It ignores provisions, limits per customer, currency, insurance and proof of income. It also assumes the appraisals are right. It is there to give a feel for the effect of an empty field, and not to calculate anyone's capital.
:::

## From recording to pricing: the same information in five places
Banco Alameda's loan D returns to the scene. Follow what happens to it on the day the legible appraisal finally arrives.

1. **Capture.** Someone records the document, the value, the date and who appraised it. If the system accepts only the value, the proof is lost on the first day.
2. **Validation.** Another person checks whether the collateral meets the rule. The result is a status, with a date and a responsible person, and not a loose "yes".
3. **Weight.** The calculation engine reads the status and chooses the weight. It keeps the version of the rule it used.
4. **Capital.** The sum falls by 200 million, and the capital required by 21 million.
5. **Decision.** The cost of the loan to the bank changes. The customer's limit and the price of the next loan may change with it.

Most projects stop at step 4. The economic value lies in step 5, and it does not happen by itself: someone has to take the new number to the people who set prices and limits.

## How much the weight weighs on the price
The minimum price of a loan, in annual terms, can be written as the sum of what it costs the bank:

$$ r \;\ge\; f + \text{EL} + c + w\,k\,(r_e - f) $$

Here $f$ is the cost of raising money, $\text{EL}$ is the expected loss, $c$ is the operating cost, $w$ is the weight, $k$ is the capital requirement and $r_e$ is the return that shareholders ask for. The last term is the cost of capital: the fraction $wk$ of the loan is funded by shareholders, who cost more than depositors.

::: exemplo The price of a missing document
Take $k = 10.5\%$, shareholders at 15% and funding at 10%, all invented numbers. With a weight of 50%, the last term is $0.5 \times 10.5\% \times 5\% = 0.26\%$ a year. With a weight of 100%, it is $0.53\%$. The unrecorded collateral makes the loan about 0.26 percentage points a year more expensive. On 400 million, that is a little over 1 million a year.
:::

The model is deliberately bare, and the evidence shows that the mechanism exists. At the end of 2010, the Central Bank of Brazil doubled the weight of certain vehicle loans, from 75% to 150%, depending on the term and on the share financed. Bruno Martins and Ricardo Schechtman compared similar loans, taken by the same person at the same bank, before and after. The **spread**, the difference between the rate charged and the base rate, rose by at least 13% relative to that of the loans not affected. When the measure was withdrawn, the spread fell, and it fell by less than it had risen [@martins2013, p. 3].

The sample held more than 3 million loans from 425 institutions, and the main comparison depends on people who took at least two loans from the same bank, a little over 38 thousand. Someone who finances two cars in a year does not represent everybody. Even so, it is the most direct Brazilian evidence we found that the weight reaches the borrower's pocket.

## When price does not settle it, the bank lends less
Price is one way out. The other is not to lend. Henri Fraisse, Mathias Lé and David Thesmar followed loans from French banks to firms between 2008 and 2011. They compared what two banks lent to the **same firm** when each had a different capital requirement. One percentage point more of requirement cut the amount lent by 1% among those who kept lending. Counting also the banks that ended the relationship or never began it, the fall was 8% [@fraisse2020, p. 4]. The version read is from 2017, before publication in the journal.

The second figure depends on a strong assumption, which the authors declare: a bank only counts as a possible lender if it had already lent to the firm in the period. The design has a beauty that matters to this lesson. It works because banks give **different weights to the same firm**. The way each one described the customer changed the credit the customer received.

# linhas
## The rule is a data specification written by lawyers
Whoever designs the register usually receives a vague request: "store the collateral". The rule is far more exact. Each condition for using a lower weight is, in practice, a field with a validity rule. Read Article 49 of Resolução BCB 229 through that lens [@bcb229, art. 49, §§ 1 to 12].

| What the rule requires | Field the system needs | Where it comes from | How it usually fails |
|---|---|---|---|
| Building complete, certified by a "habite-se" or equivalent | Document, number, date, image | The council; in some cases, an entry in the land registry | The image exists and nobody recorded the type of document |
| Collateral that can be enforced in every relevant court | Legal opinion, date, jurisdiction | Legal department | A general opinion is used for loans it does not cover |
| First-ranking mortgage or valid fiduciary lien | Type of security, rank, registration | Land registry | The rank sits in free text |
| Value appraised on the date of the loan, prudent and independent | Value, date, who appraised, who hired | Appraiser | A new appraisal erases the original value |
| Ability to repay measured by an objective criterion | Income used, source, limit applied | Credit analysis | The approval is kept and the calculation is not |
| Dependence on money generated by the property | Yes or no, with the basis for the answer | Credit analysis | The field starts out filled in with "no" |
| Residential use, with up to 20% of the area for other uses | Total area and non-residential area | Land registry, inspection | The shop on the ground floor does not appear |
| Debts to other banks with equal or higher priority | Balance, creditor, priority, date | Land registry or the other lender, updated at least in June and December | The field does not exist |

Eight conditions, and each has a different owner. The file that solves this is not a collateral table with an "ok" column. It is a set of facts with origin, date and validity.

Three details deserve attention.

**The appraised value is the one at the time of the loan.** The rule uses the appraisal made when the credit was granted, and forbids raising the value of the original property when the collateral is replaced or reinforced [@bcb229, art. 49, § 13]. A system that keeps only the latest appraisal destroys the data the rule asks for. It needs to keep both, with the role of each.

**The end of the list changes when the law changes.** Law 14,711 of 2023 allowed more than one fiduciary lien to be registered on the same property, with priority for the earlier ones [@lei14711, art. 22, §§ 3 and 4 of Law 9,514]. A fiduciary lien is security in which the asset stays in the lender's name until the debt ends. The following year, the capital rule began to ask that the calculation add up the debts with equal or higher priority, including those of other banks [@bcb229, art. 49, § 8]. One sentence in civil law became a new field, coming from outside the company, updated every six months.

**Proof has a retention period.** The information used in the calculation must remain available to the central bank for five years [@bcb229, art. 87]. Keeping the result is not enough. You must be able to show the inputs of that month.

## Other collateral asks for other proof
Property has a chapter of its own. For financial investments, guarantees and protection bought from third parties, the governing text is Circular 3,809 of 2016, still in force and amended several times [@circ3809]. It recognises four instruments: financial collateral, netting agreements, personal guarantees and credit derivatives [@circ3809, art. 2].

Two of its requirements matter to architecture. The protection must not have a value closely tied to that of the borrower [@circ3809, art. 2, § 1, IX]. A company's own shares as collateral for the same company's debt are the classic example: both get worse together. Checking this means crossing the collateral base with the customer base.

The second: most financial assets are only accepted if registered or deposited with an authorised body, separate from any financial institution, that identifies who holds rights and what other claims weigh on the asset [@circ3809, art. 4, §§ 7 and 8]. The regulator does not accept the bank's word about its own vault. It wants a third party with a ledger.

And notice what is **not** on the list of accepted financial assets: machinery, stock, crops. Under the standardised approach, a flawless register of such collateral may help to recover money and not lower the weight at all. This is the second limit of Banco Alameda's decision, and it is worth checking **before** the project.

## Receivables: collateral that changes size every day
Property stands still. A **receivable**, the money a shop is owed for sales already made, is born, gets paid and vanishes within weeks. Rafael Schiozer and Orlando Vilar, of FGV, described in 2017 the three checks that made this collateral expensive in Brazil: where it came from, whether it already secured another debt and how much of it still exists, since goods are returned and terms renegotiated [@schiozer2017, p. 29].

Translate this into architecture. The first check is about **origin**. The second is about **uniqueness**, and no bank can do it alone, because the other debt sits in another bank. The third is about **currency**, and asks for an event every time a sale is cancelled. According to the authors, manual checking meant that almost only large invoices, issued by large companies, served as collateral. The cost of verifying decided who had credit.

Hence the idea of a central registry, which is a piece of shared infrastructure: a ledger outside the banks, consulted by all. It solves uniqueness in a way no internal register can. The article is written for a general audience by researchers, and ends with a suggestion to the regulator, that of asking for less capital when the collateral is registered. Treat that part as opinion.

## The customer's weight also depends on data nobody calls collateral
Collateral dominates the conversation, and the rule uses many other facts. Some examples, in the wording read on 28 December 2026:

- **Large company with low risk, weight of 65%.** Requires audited and published accounts, a minimum size, listed securities and almost no arrears in the central bank's credit information system, the SCR: at most 0.05%, measured with data from the previous six months [@bcb229, art. 35]. Without proof, the same company goes to 100% [@bcb229, art. 41].
- **Card paid on time, weight of 45%.** Requires 360 days in a row without arrears, instalment plans or financing of the bill [@bcb229, art. 47]. This is a query about the history of each card, and not about today's balance.
- **Credit in trouble, weight of 50% to 150%.** The number depends on how much has already been provisioned: less than 20% of the debt, 150%; half or more, 50% [@bcb229, art. 66]. The provision, the subject of [aula:perdaesperada], enters the capital calculation.
- **Retail, weight of 75%.** Requires adding up everything owed by the customer and by connected people. It is an identity problem: knowing that two records are the same person.

The list changes the design. A "collateral register" covers the first part of the problem. What the rule asks for is a **verifiable description of each exposure**, and collateral is one piece of it.

## In internal models, old data is worth as much as new
Authorised banks may calculate the weight with internal models, the so-called IRB approach. The inputs are the probability that the customer stops paying, the share lost when that happens and the amount owed at the time. This course deals with them in [aula:bancocredito].

What matters here is what they ask of the architecture. Resolução BCB 303 demands history: at least five years of data for retail and, for other exposures, at least seven years for the loss and the amount owed, preferably covering a whole economic cycle [@bcb303, art. 102]. It also demands the bank's own data as the main source [@bcb303, art. 58] and a base that represents today's customers [@bcb303, art. 57].

The consequence is harsh. The record of collateral recoveries that the bank did **not** keep in 2021 cannot be bought in 2028. A bank that plans to ask for permission to use models must decide today what to keep, before knowing whether it will use it. It is a decision with option value, the subject of [aula:opcoes].

The cost of handling this data badly has been measured. In Beyer and Kund's study, the extra capital demanded by the inspections added up to a double-digit figure in **billions** of euros. The fines imposed by the same supervisor up to the end of 2020 came to 44.3 **million** [@beyer2026, p. 4-5]. The big bill is not the fine.

::: limite What that study does not prove
The final sample has 50 banks over 24 quarters, with confidential data that nobody outside can rework. The authors removed one bank with extreme values and showed that the result holds under another treatment. The link between severe findings and data rules appears in a chart and in tests of association. It says that the two go together, and not that fixing the data removes the demand.
:::

## Which data error weighs most in an internal model
The effect of each field can be measured, because the formula is public. For residential credit, the requirement per unit lent is [@bcb303, art. 46]

$$ K = \text{LGD}\cdot N\!\left(\frac{N^{-1}(\text{PD})+\sqrt{R}\,N^{-1}(0.999)}{\sqrt{1-R}}\right) - \text{PD}\cdot\text{LGD}, \qquad R = 0.15 $$

$\text{PD}$ is the probability that the customer stops paying within a year. $\text{LGD}$ is the fraction lost when that happens, and this is where collateral comes in. $N$ is the cumulative normal distribution and $N^{-1}$ its inverse. The rule shows the formula as an image; the form above is the Basel one, with the same variables.

Look at the structure before the numbers. $\text{LGD}$ multiplies both terms, so $K$ is proportional to it: a 10% error in the loss is a **10%** error in the capital, always. $\text{PD}$ sits inside the curve, and its effect is dampened.

| Situation (fictional numbers) | $K$ | Change |
|---|---|---|
| PD of 2%, LGD of 25% | 3.91% | reference |
| PD 10% higher: 2.2% | 4.14% | +6% |
| LGD 10% higher: 27.5% | 4.30% | +10% |
| LGD of 35%, collateral with no proof of value | 5.47% | +40% |

The table goes against a habit. Modelling teams spend most of their energy on the probability, which has plenty of data and plenty of techniques. The loss depends on facts kept in worse places: how much the property fetched at auction, how much the court case cost, how long it took. In this example, a unit of care spent on recovery data yields more than the same unit spent on the risk score. The comparison uses errors of the same relative size; if the error in the probability is much larger, the order changes.

The rule seems to know this. For lending to companies, it requires banks to keep each estimate, the **person responsible or the model** that produced it, the values that actually occurred and the recoveries of each loan in default [@bcb303, art. 42]. It would be hard to write a more direct traceability specification.

## Write the reading of the rule as a card
The British bank in the next case found its error when someone turned the rule into questions. This is a model card, filled in for Banco Alameda. The people are fictional; the content of the rule is that of the regulation.

| Field | Worked example |
|---|---|
| Rule | Residential property, with no dependence on money it generates |
| Basis | Resolução BCB 229, Articles 49 and 50, wording read on 28 December 2026 |
| Question 1 | Is the building complete, with a document? If not, go to the card "property without requirement" |
| Question 2 | Is the security registered, and can it be enforced without depending on another lender? |
| Question 3 | Is the appraisal dated when the loan was granted, and made by someone outside the sale of the loan? |
| Question 4 | Does the income analysed pay the debt without rent or the sale of the property? |
| Result | Weight from the table, by the ratio of debt to appraisal |
| Answer "I do not know" | Counts as "no" in all four questions |
| Open doubt | Mixed use: how to measure the 20% of area when the plans are old? |
| Who read and who reviewed | Marta read; Celina, from legal, reviewed |
| Test cases | Six fictional loans with the expected weight, one for each outcome |
| Review when | The rule changes, or in six months |

Three fields do the work. **Answer "I do not know"** closes the door on the blank field. **Open doubt** records what the team has not settled, so that nobody reads the card as certainty. **Test cases** let the system be checked by someone who understands the rule and has never opened the code. If the rule changes, the cases change first.

## A step turns a small error into a jump
The table of weights climbs in steps. The mathematics is short and changes priorities. Far from a step, a 1% error in the appraisal changes nothing. Close to one, it changes everything.

::: exemplo A thousand reais of difference in the report
A debt of R\$ 800 thousand, with a property appraised at R\$ 1 million, sits at exactly 80%. Weight of 30%, weighted amount of 240 thousand, capital of 25.2 thousand at 10.5%. If the report said R\$ 999 thousand, the ratio would be 80.08%, the weight would be 40% and the capital 33.6 thousand. A difference of 0.1% in the appraisal changed the capital by a third.
:::

The example shows where to put people to check. A loan at 45% may have a poor appraisal with no effect on capital, although the effect on a future loss exists. A loan at 79.5% deserves a second reading. And the whole set deserves a question: **why are there so many loans right below the step?**

The question is not rhetorical. Paul Calem, Lauren Lambie-Hanson and Leonard Nakamura showed that more than half of the mortgages in the United States sit exactly on a limit of 80%, 90% or other round values [@calem2017, p. 1]. A chart counting loans in bands of one percentage point takes an afternoon and shows whether your bank has the same shape.

## Checking by sample: what 60 loans let you say
Nobody rereads 700 thousand loans. You can draw some at random and reach a conclusion with a known limit. The British bank in the next case estimated the size of its problem partly in this way [@metropra2021, p. 7].

Suppose you draw $n$ loans and find no error. If the true error rate were $p$, the chance of finding none would be $(1-p)^n$. The largest $p$ still compatible with 95% confidence solves $(1-p)^n = 0.05$:

$$ p = 1 - 0.05^{1/n} \approx \frac{3}{n} $$

The approximation comes from $\ln 0.05 \approx -3$ and from $\ln(1-p) \approx -p$ when $p$ is small. With 60 loans and no error, the limit is 4.9%. With 300, it is 1%.

Two cautions. The draw gives the same chance to a loan of 1 million and to one of 400 million, and capital does not. To speak about **value**, draw with probability proportional to value, or set the large ones aside and check them all. And the sum only holds if the person checking can recognise the error. If the reading of the rule is wrong, the checker errs along with it, and the sample comes back clean. That is what happened in the case below.

## Where to start: the value of information
The queue still needs an order. The decision in the first pass, between examining loan B and loan D, has an answer in terms of probability. Call $p$ the chance that the proof arrives in time. The expected gain from examining a loan is

$$ V = p \cdot E \cdot (w_{\text{today}} - w_{\text{with proof}}) $$

For B, with a complete folder, $p$ is almost 1 and $V = 300 \times 0.5 = 150$. For D, $V = p \times 400 \times 0.5 = 200p$. D only wins if $200p > 150$, that is, if the chance of the report arriving within the quarter is above **75%**. Iolanda does not need to know which will happen. She needs to ask the people who write appraisals whether three in every four arrive within three weeks.

The sum still ignores two things. The first is time: after the quarter closes, D is still worth more. The second is learning, because the first loan examined teaches the routine for the next ones. Both can be written as further terms of $V$, and the conversation about their size is more useful than the sum.

## Releasing capital is worth less than the spreadsheet says
The challenge in the first pass multiplies the capital released by 15% a year. That sum circulates in many budget requests and is too generous. The loan still exists and has to be funded. If 15.75 million no longer comes from shareholders, it comes from debt, which also costs money.

| Calculation | Gain per year | After the annual cost of 0.5 | Time to repay 4 million |
|---|---|---|---|
| Capital at 15%, with no replacement | 2.36 million | 1.86 | 2.1 years |
| Difference between 15% and debt at 10% | 0.79 million | 0.29 | about 14 years |

The same project goes from excellent to poor. Which row applies? It depends on what the bank does with the capital. If it was **turning down good loans** for lack of capital, the gain is the profit on those loans, and may be larger than both rows. If it has room to spare, the second row is the more honest, and it is still optimistic.

It is optimistic for a reason that comes from Franco Modigliani and Merton Miller. With less equity, each unit of shareholders' money carries more risk, and they tend to ask for a higher return. How far this cancels the gain is a live debate, which Fraisse and colleagues summarise well: on one side, those who see little effect of requirements on the cost of money; on the other, those who point to frictions that make capital expensive [@fraisse2020, p. 2].

One measurement helps to calibrate enthusiasm. Roni Kisin and Asaf Manela observed how much 18 US banks paid to use a loophole that reduced the capital required, between 2002 and 2007. Whoever pays little for a loophole shows that the requirement hurts little. The estimated cost of one more percentage point was about 14 million dollars a year for an average bank in the sample, something like 0.4% of profit [@kisin2016]. These are few banks, one specific loophole and a period before the crisis. We read the summary published by the authors, and not the article.

::: definicao A sentence that survives the finance director's question
"The project releases X of capital. If the bank uses that capital for new loans with a return above their cost, it gains Y. If it does not, it gains Z. Is capital our constraint today? Who confirms it?" The capital team answers, and the person's name is written beside the answer.
:::

## The system itself can reduce the capital
So far, architecture has moved the denominator of the ratio, the weighted sum. It also moves the numerator, and hardly anyone tells the technology team.

When the bank develops software and records it as an asset, that value enters equity. In the capital calculation, it leaves. Resolução CMN 4.955 deducts intangible assets from the highest quality capital [@cmn4955, art. 4 and 5, II]. The logic is prudent: in a crisis, capital has to cover losses, and an internal system would hardly be sold for any value.

::: exemplo Forty million in software
A project records 40 million as an intangible asset. Capital falls by 40 million. With a requirement of 10.5%, that is the same capital that would support about 381 million of weighted assets. A project created to release 36.75 million of capital, like Banco Alameda's, would start out in debt. If the spending were recorded as an expense, it would reduce the year's profit, and capital would also fall, by another route. Which of the two applies is an accounting rule, and not the team's choice.
:::

The treatment is disputed. At the end of 2020, the European Union stopped requiring the full deduction of software. The UK regulator replied, days later, that it had found no credible evidence that such assets are worth anything in a crisis, recalled that the exception does not come from the Basel agreement and announced its intention to return to full deduction [@pra2020]. The European argument is the encouragement of digital investment. The British one is a question that serves every architect: **if the bank fails tomorrow, who buys this system?**

## What the system must be able to do
Putting the readings together, the architecture has six duties. None of them is a product.

1. **Keep facts, and not conclusions.** Value, date, origin and who stated it. The conclusion "collateral accepted" is calculated.
2. **Tell "no" from "I do not know".** They are two different states, with different consequences. The deliberate error in the first pass came from mixing them.
3. **Version the rule along with the data.** March's weight with March's rule. Rebuilding an old number is the subject of [aula:bcbsmodelo].
4. **Join what belongs to the same customer and the same asset.** Without it, retail, priority and concentration are all wrong.
5. **Leave the exception visible.** Every manual adjustment has an author, a reason, an amount and a deadline. The European Central Bank's guide asks for manual adjustments to be documented and checked by a second person [@ecb2024, p. 12].
6. **State the size of what it does not know.** The same guide asks for a register of data problems with severity, cause and **impact in numbers** on risk, with a deadline for repair [@ecb2024, p. 11]. It is Banco Alameda's "700 million without proof" column.

The guide applies to large banks in the euro area. For a Brazilian bank, it is a reference for good practice, and not an obligation. And the sixth duty is the one that most changes the conversation: a number with its ignorance declared lets people decide. A number alone only lets them believe.

# quebre
## The blank field that favours whoever is calculating
The wrong instruction in the first pass said "full weight when the field says no collateral". It has a general form, and learning to recognise it prevents a whole family of errors. Look for every rule written as a **bad exception**: "if there is a problem, do X; otherwise, carry on as normal". The "otherwise" collects everything nobody filled in.

The safe form turns the sentence round: "if there is proof, use the discount; otherwise, use the fallback value". A difference of a few words decides which way ignorance falls.

The test is quick. Take the calculation engine, delete one field of a fictional loan and run it again. If the capital **falls**, the rule rewards the blank. Repeat with each field. Wherever capital falls, there is an incentive not to fill it in, even if nobody wished for it.

## A bank misread the rule, and a perfect register would not have helped
Metro Bank opened in 2010 and grew fast in the United Kingdom. The facts below come from three public sources: the prudential regulator's decision, the conduct regulator's decision and the judgment of a tribunal that heard the people involved.

The bank gave a weight of 50% to loans secured on commercial property. The European rule allowed it. The UK regulator, however, had used its right to be stricter: 50% only with historical losses below a certain limit, and 100% otherwise [@metropra2021, p. 3]. The data was there. The reading of the rule was wrong.

```svg alt="Vertical timeline from June 2017 to January 2019 with five points: audit, discovery, warning, publication and correction" legenda="From top to bottom. The gaps between points roughly follow the time elapsed. After the staff realised, the wrong number was still published once more."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M112 34V226" stroke="#64748b" stroke-width="3"/><circle cx="112" cy="34" r="8" fill="#94a3b8"/><text x="94" y="39" font-size="15" text-anchor="end" fill="#a9b7c6">Jun 2017</text><text x="130" y="39" font-size="15" text-anchor="start" fill="#e6edf3">audit calls 50% prudent</text><circle cx="112" cy="124" r="8" fill="#6aaeff"/><text x="94" y="129" font-size="15" text-anchor="end" fill="#a9b7c6">May 2018</text><text x="130" y="129" font-size="15" text-anchor="start" fill="#e6edf3">staff realise it is 100%</text><circle cx="112" cy="158" r="8" fill="#c084fc"/><text x="94" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">Aug 2018</text><text x="130" y="163" font-size="15" text-anchor="start" fill="#e6edf3">senior managers are told</text><circle cx="112" cy="192" r="8" fill="#fb8b8b"/><text x="94" y="197" font-size="15" text-anchor="end" fill="#a9b7c6">Oct 2018</text><text x="130" y="197" font-size="15" text-anchor="start" fill="#e6edf3">the old number is published</text><circle cx="112" cy="226" r="8" fill="#facc15"/><text x="94" y="231" font-size="15" text-anchor="end" fill="#a9b7c6">Jan 2019</text><text x="130" y="231" font-size="15" text-anchor="start" fill="#e6edf3">correction; shares fall 39%</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6s" repeatCount="indefinite" path="M112 34V226"/></circle><text x="130" y="84" font-size="15" text-anchor="start" fill="#a9b7c6">11 months to be certain</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">Knowing took 11 months. Telling took 8 more.</text></svg>
```

The sequence teaches more than the error.

1. **June 2017.** An internal audit examines the capital returns, at the regulator's request. It finds errors in another portfolio. On the loans secured on commercial property, it writes that the bank had been "prudent" in using 50% [@metropra2021, p. 5].
2. **May 2018.** A consultancy hired for another project draws trees of questions to classify loans. Following them, people in finance and risk realise that the right weight is 100%. Senior managers are not told the details [@metropra2021, p. 6].
3. **August 2018.** Someone in the risk team takes the estimate to senior managers: about 900 million pounds more in weighted assets [@metropra2021, p. 7].
4. **October 2018.** The bank publishes the old number, with no caveat [@metrofca2022, p. 9].
5. **January 2019.** The correct number comes out. The shares fall 39% in one day [@metrofca2022, p. 4].

The adjustment had three parts: 563 million from commercial property, 312 million from loans to large landlords that were at 35% and should have been at 100%, and about 25 million of smaller items [@metropra2021, p. 8]. The bank never fell below the minimum required [@metrofca2022, p. 7]. It paid fines of 5.4 and 10 million pounds, and spent more than 15 million on the repair [@metropra2021, p. 1, 9] [@metrofca2022, p. 4].

Four lessons for architecture, in this order of importance.

**Interpretation is data, and needs an owner.** The regulator recorded that readings of the rule were kept inside spreadsheets and working papers, with no review process [@metropra2021, p. 12]. A weighting rule should have an author, a reviewer, a date and the article that supports it, like any critical record.

**Capture did not allow the right answer.** Front-end systems did not hold everything the rule asked about the borrower and the collateral, and the people typing had not been trained for it [@metropra2021, p. 13]. The failure of interpretation and the failure of data lived side by side.

**The error was found by those who asked the questions one by one.** The audit looked at the return. The decision tree forced people to walk through the rule. It is a strong argument for writing the regulation as a sequence of questions that an outsider can follow.

**Three months passed between knowing and telling.** The problem appeared in May and reached senior managers in August. No register shortens that interval. An agreed path for taking doubts to those who decide does.

::: limite Who tells this story, and what was left out
Both regulators write to justify a penalty, and the bank settled with the first. The tribunal examined the case afresh in 2025, at the request of two former senior managers. It confirmed their responsibility for negligence, noted that nobody alleged dishonesty, and **reduced the penalties** by a quarter [@tribunal2025, p. 1]. It also recorded the defence's argument that the January announcement carried other bad news, which prevents the whole fall from being attributed to the weighting error [@tribunal2025, p. 110].
:::

## Errors that cancel out in the sum
The second case shows what the total hides. In 2019, the UK prudential regulator fined Citigroup's British operations 43.9 million pounds. An outside review had found 106 points in the returns on capital, liquidity, leverage and branches. In one of the companies, weighted assets were 15.4 billion dollars below the correct figure, and the main capital ratio fell from 11.8% to 10.3% [@citi2019, p. 5].

The document carries a caveat that many citations of the case forget. More than half of that amount came from doubts of interpretation that had already been reported or were defensible. Without them, the difference was 7.1 billion, and the ratio went to 11.0% [@citi2019, p. 5, note 2]. And liquidity was **better** than reported. The bank was erring against itself and in its own favour at the same time, and the companies never fell below what was required.

The sentence that matters is another: excesses in some parts of the returns offset shortfalls in others [@citi2019, p. 5]. It is possible to write down why this misleads. Let $e_i$ be the error in each loan. What the director sees is the sum of errors with their signs; what the team has to fix is the sum without signs.

$$ \left| \sum_i e_i \right| \;\le\; \sum_i |e_i| $$

They are equal only when every error goes the same way. Otherwise, the distance between the two sides is the size of the problem that nobody sees.

```svg alt="Three bars: 224 billion below the line, 120 above and the result of 104 below" legenda="Bars below the line are amounts missing; above it, amounts in excess. The third is the only one the total shows. Data from the European study; the sum of 344 is this lesson's arithmetic."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M30 130H370" stroke="#94a3b8" stroke-width="2"/><rect x="50" y="130" width="70" height="112" fill="#fb8b8b"/><rect x="150" y="70" width="70" height="60" fill="#6aaeff"/><rect x="270" y="130" width="70" height="52" fill="#facc15"/><text x="85" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">missing</text><text x="85" y="194" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">224</text><text x="185" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">surplus</text><text x="185" y="106" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">120</text><text x="305" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">what shows</text><text x="305" y="163" font-size="19" text-anchor="middle" fill="#14181d" font-weight="700">104</text><path d="M232 130h22" stroke="#facc15" stroke-width="3"/><path d="M264 130l-11 -6v12z" fill="#facc15"/><text x="200" y="272" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">344 of error becomes 104 in the total</text><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">billions of euros, debts owed by banks</text></svg>
```

Brazilian research found the same shape in another subject. In a master's dissertation at the University of Brasília, Auriel Vasconcelos followed loans for twelve months to measure how far errors in the risk score moved the capital. There were 36 monthly bases, with about 4 million loans each. On average, the capital calculated was 0.34% above what it would have been with the score observed later. Adding the errors without letting them cancel, the difference was 0.79%, or a little over 1 billion reais [@vasconcelos2022, p. 30-31]. The provisioning rule studied there was replaced in 2025, so the amounts belong to another time. The shape of the result is still useful: publish both numbers.

In the United States, the same group received a fine of 75 million dollars in 2024 for not making enough progress on an order from 2020. The regulator added a short and pointed failure: there were no processes to monitor the **effect** of data problems on regulatory returns [@occ2024, p. 3]. The bank neither admitted nor denied the facts. The sentence describes almost every organisation that measures the quantity of errors and not their consequence.

## The proof exists, is on file and leans to one side
So far, proof has been the solution. Now examine the proof. An appraisal is made for a deal that the seller, the buyer, the manager and, often, whoever hired the appraiser want to see closed.

Samuel Kruger and Gonzalo Maturana compared appraisals with a statistical price model in US mortgages sold to investors between 2001 and 2007. The appraisals were, on average, almost 5% higher. In the internal data of one lender, the appraisal for a purchase was **exactly equal** to the agreed price in 45% of cases and only fell below it in 2% [@kruger2017, p. 3]. An independent appraiser should err on both sides. The authors simulated innocent explanations and concluded that the lean was intentional.

Calem, Lambie-Hanson and Nakamura found the same shape in two other bases: fewer than 10% of appraisals below the price, against about half that would be expected [@calem2017, p. 2]. Their explanation is less moral and more uncomfortable. A low appraisal kills the deal for everybody, so the number loses information without anyone having to arrange anything.

Go back to the steps. A debt of 84 on a property worth 100 has a ratio of 84%, and the weight is 40%. An appraisal 5% higher says 105, the ratio becomes 80%, and the weight falls to 30%. The capital shrank by a quarter, and every document is in order.

```svg alt="Staircase of weights from 20 to 70 per cent as the debt grows. A point at 84 per cent, weight 40, drops to 80 per cent, weight 30" legenda="The blue line is the table in Article 50. The red point is the loan at its true value. An appraisal 5% higher takes the same loan to the green point, one step down."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M50 36V210H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50.0 166.0V166.0H97V155.0H144V144.0H238V122.0H285V99.99999999999999H332V56.0H379" fill="none" stroke="#6aaeff" stroke-width="4"/><text x="44" y="171.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="44" y="149.0" font-size="15" text-anchor="end" fill="#a9b7c6">30%</text><text x="44" y="127.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><text x="44" y="104.99999999999999" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="44" y="61.0" font-size="15" text-anchor="end" fill="#a9b7c6">70%</text><text x="144" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><text x="238" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="332" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><circle cx="257" cy="122.0" r="7" fill="#fb8b8b"/><circle cx="235" cy="144.0" r="7" fill="#34d399"/><path d="M257 130.0Q259 166.0 244 150.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M257 130.0Q259 166.0 244 150.0"/></circle><text x="150" y="70" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">true value: 84%</text><path d="M205 76L251 116.0" stroke="#fb8b8b" stroke-width="1.5"/><text x="136" y="190" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5% higher: 80%</text><path d="M216 180L228 150.0" stroke="#34d399" stroke-width="1.5"/><text x="210" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">debt divided by appraisal</text><text x="50" y="24" font-size="15" text-anchor="start" fill="#e6edf3">weight</text></svg>
```

The case shows the limit of the verb "to validate". Checking that the report exists, is signed and is in date is a control of **form**. Testing the **content** takes a second source that does not gain from the deal: a statistical model, a reappraised sample, a comparison between appraisers. These are US studies, of a market with its own rules. We did not find, in this search, an equivalent measurement for Brazil. The Brazilian rule asks for the appraisal to be independent of the granting of credit [@bcb229, art. 49, § 1, V], which attacks the cause. Whether it attacks it enough is a question for your bank's data.

## When the bank itself chooses the ruler
The appraisal is a particular case of something larger. Capital costs money, and whoever calculates the risk is the one who pays. Two careful studies measured the consequence.

Markus Behn, Rainer Haselmann and Vikrant Vig used the arrival of internal models in Germany, in 2007. They compared loans **to the same company** calculated with an internal model and with the standard table. In the former, the weight came out lower, and actual default higher. The most telling clue was in the price: banks charged **higher** interest on those same loans. In other words, they knew about the risk that the return did not show [@behn2022]. The reading here is of the 2016 version, with 1,603 banks, of which 45 used models.

Matthew Plosser and João Santos looked at large loans made jointly by several banks in the United States. All assessed the same borrower on the same date. Banks with less capital gave lower risk estimates, and the difference was larger for credits that were big, risky and hard to examine from outside [@plosser2018]. We read the 2014 version from the Federal Reserve Bank of New York.

A study from the Bank for International Settlements tempers the conclusion. With data from 65 large banks between 2009 and 2022, the estimated loss did not track the actual loss well over time. It was good, however, at **ranking** banks from the least to the most risky [@birn2023]. The period is more recent, and supervision became stricter. The three results fit together: the internal model tends to get the queue right and the height wrong.

For whoever designs systems, the lesson is one of governance. The number that lowers a department's cost cannot be produced, checked and corrected by that department alone. And there is a cheap test, taken from the German study: compare the risk that the bank **reports** with the interest it **charges**. If two loans have the same weight and very different prices, someone knows something that the register does not.

## Good collateral makes nobody pay on time
Banco Alameda may leave this lesson believing that recorded collateral means safe credit. Brazilian studies advise caution.

Matheus Paiva and Fernanda Alves da Silva analysed about 1,500 working capital loans to micro and small companies, from 2019, at one institution. Requiring collateral had **no** significant effect on arrears and default. The risk score and the interest rate did [@paiva2026, p. 1-2]. The authors speak of lazy banking, the kind that trusts the collateral and analyses the customer poorly.

Juliano Assunção, Efraim Benmelech and Fernando Silva studied the 2004 law that made it quicker to sell repossessed cars. Before, the bank took more than two years on average between repossessing and selling. With the law, loans became larger, longer and with a lower spread, and reached people with lower incomes and the self-employed. Default **rose** [@assuncao2013, p. 1-2].

It looks like a contradiction and is not. Collateral reduces what the bank **loses when** someone stops paying. It does not, by itself, reduce the **chance** that someone stops paying, and it may raise it, because it allows lending to people who would once have heard no. The first study measures the chance, with data from one institution and without separating cause from choice: the bank may ask for collateral precisely from those who look worse. The second measures a change in the law, with a comparison group, at one large bank.

In the standardised capital calculation, the lower weight comes from the second effect, the loss. In the credit decision, the first counts as much. If the system shows only the collateral, the analyst loses sight of the person.

## Who pays for the file the bank lost
Three effects on people are usually left out of the project.

**The customer pays for an error they cannot see.** Loan B has its papers in order, delivered on time. The bank did not record them. If the renewal price includes the full weight, the company pays for a failure of whoever is selling to it. A decent rule separates the two causes: a pending item that is the customer's may go into the price; one that is the bank's may not. This requires the register to keep **whose** pending item it is.

**Proof costs more for those who have less paperwork.** The "habite-se" exists where the council issued it. For a home without one, offered as collateral by someone who pays from a salary, the weight may go from the 30% of property to the 75% of retail, for the same debt and the same income. The requirement has its reasons: without the document, selling the property is hard. The effect of pushing people away from cheap credit when they live where the paperwork never arrived is also real. This reading is the lesson's own; we found no study measuring its size in Brazil.

**Releasing capital without reducing risk leaves the bank thinner.** When the collateral always existed and only the record was missing, the discount is fair. The sum, however, is the same portfolio resting on less shareholders' money. If the project is measured only by capital released, the team learns to hunt for discounts. The combined result is a bank with the same risk and less room, and on the other side of that room stand the depositors and, in the end, everybody. The mechanism is that of [aula:goodhart].

::: debate Fix at the source or build a central layer?
**For the central layer:** there is one place to check, the rule is applied once, and the timescale is months. Among the banks assessed by the Committee, some improved with central repositories and fewer systems [@bcbs2023, p. 4].

**For the source:** whoever corrects at the end corrects every month. A capture screen that does not ask whether the property generates income will go on not knowing, and the central layer will guess with great care. In the British case, the gap was at the front end [@metropra2021, p. 13].

**Where each is right:** the central layer is for **seeing** and for calculating with one rule. The repair belongs at the source. One sign that the layer has become a crutch: the list of corrections has had the same fields for three quarters. Banco Alameda's decision is only good if the register sends the pending item back to whoever created the loan.
:::

# agora
## Exercises, from reading one field to a committee's decision

::: exercicio 1. Absence, falsehood, interpretation or linkage?
Classify the origin of each error and say who should fix it: (a) the appraisal of a warehouse is dated on a public holiday when the appraiser did not work; (b) the system gives a residential weight to a flat used as a surgery; (c) two partners in the same company have separate limits and nobody added them up; (d) 40 loans lack the field "depends on the property's income".
:::

::: solucao
(a) **Falsehood**, until proven otherwise. The document exists and a fact in it cannot be true. The area that hires appraisers fixes it, and the repair includes reviewing other reports by the same person. (b) It may be **falsehood**, if someone recorded "residential", or **interpretation**, if someone read that the type of building settles it alone. The rule looks at the nature of the property and at compliance with occupancy laws. Ask before accusing. (c) **Linkage**. The customer register fixes it. (d) **Absence**. Credit analysis fixes it, at the source.

Item (b) is the most instructive. The same symptom has two causes, and each asks for a different repair.
:::

::: exercicio 2. The fallback weight
A bank programmed: "if a property document is missing, weight of 100%". Give one case in which this shows too much capital, one in which it shows too little, and rewrite the rule.
:::

::: solucao
**Too much:** an individual who pays from a salary, with a small total debt. Without the document, the customer's weight is that of retail, 75% [@bcb229, art. 46 and 54, § 3]. Using 100% is more prudent than the rule.

**Too little:** a loan for an office building to be repaid from the rents. Without meeting the requirements and with dependence on the property's money, the rule is 150% [@bcb229, art. 54]. Using 100% understates it.

**Rewritten:** "If a document is missing, assume the requirement was not met and apply the weight the regulation gives to that case. If the information on dependence is also missing, assume there is dependence." The rule now uses the worst case compatible with what is known, which is what the theorem demands.
:::

::: exercicio 3. The two totals
Six loans have these errors in the weighted amount, in millions: +12, −15, +8, −6, +3, −4. Work out the error the director sees and the error the team must deal with. What do you write in the report?
:::

::: solucao
With signs: $12 - 15 + 8 - 6 + 3 - 4 = -2$. Without signs: $12 + 15 + 8 + 6 + 3 + 4 = 48$. The total is almost right by luck, and 48 million is wrongly classified.

In the report: "The weighted amount is 2 million below the correct figure. There are 48 million of errors that offset each other: 25 below and 23 above". The two parts let you investigate whether there is a lean. Here they are balanced, which suggests carelessness rather than interest. With six loans, this is a suspicion, and not a conclusion.
:::

::: exercicio 4. The sample that came back clean
The audit drew 100 loans out of 20 thousand, found no error and concluded: "the base is correct". Write the right sentence. Then say why it may not serve for capital.
:::

::: solucao
The 95% limit is $1 - 0.05^{1/100} \approx 2.95\%$. The sentence: "With 95% confidence, fewer than 3% of the loans have an error that this check would be able to recognise". That is up to 590 loans.

It does not serve for capital for three reasons. The draw was by loan, and a few large loans may hold most of the value. The check only finds what the script looks for, and a wrong reading of the rule passes. And the rate says nothing about the size or the sign of the errors. The repair: check every loan above a certain amount, draw the rest with probability proportional to value and ask an outsider to rewrite the rule from the regulation.
:::

::: exercicio 5. A short proof
Show that, if the weight is a step function of the ratio $L = D/A$ (debt over appraisal), and the true appraisal $A$ was inflated by a fraction $\beta > 0$, the weight calculated is never higher than the correct one. Say for which range of true $L$ the weight falls from 40% to 30%.
:::

::: solucao
The ratio calculated is $L' = D/(A(1+\beta)) = L/(1+\beta) < L$. The weight $w$ does not fall when $L$ rises, because the steps go up. So $w(L') \le w(L)$, as required.

The weight is 40% for $0.8 < L \le 0.9$ and 30% for $0.6 < L' \le 0.8$. The drop happens when $L > 0.8$ and $L/(1+\beta) \le 0.8$, that is, $0.8 < L \le 0.8(1+\beta)$. With $\beta = 5\%$, the range is 80% to 84%. The width grows with $\beta$. This is why a small lean, spread over many loans pressed against the step, has a large effect.
:::

## A qualifying case: the three-week committee
::: exercicio 6. Decide with information that contradicts itself
The Ipê credit cooperative, fictional, has a capital ratio of 11.2% and an internal limit of 11.0%. Weighted assets are 10 billion. Three weeks remain before the close. You receive four papers:

1. **Data:** 1.2 billion of home loans carries a weight of 75% for lack of a document. The team believes that 70% of them have the paper in some branch and would go to 30%.
2. **Audit:** in a sample of 80 commercial property loans, 12 had rent as the source of repayment and were marked "no dependence". The portfolio is 900 million, with an average weight of 60%. With dependence, the loans in the sample would go to 90%.
3. **Sales:** asks for approval to lend a further 300 million, with a weight of 100%, "since the document project will release capital".
4. **Appraisal:** a third of last year's home appraisals gave a ratio between 79% and 80%.

The committee wants a one-page recommendation. There is more than one defensible answer.
:::

::: solucao A defensible answer, with comments
**First, the sums.** Capital is 11.2% of 10 billion: 1,120 million.

- Paper 1, if everything goes well: $1{,}200 \times 70\% \times (75\% - 30\%) = 378$ million less in weighted assets.
- Paper 2, extending the sample: $12/80 = 15\%$. On 900 million that is 135 million, rising 30 points: about 40 million more.
- Paper 3: 300 million more.

| Scenario | Weighted | Ratio |
|---|---|---|
| Today, as reported | 10,000 | 11.20% |
| The audit error only | 10,040 | 11.15% |
| The audit error and the new lending | 10,340 | 10.83% |
| Everything, with the documents | 9,962 | 11.24% |

**The decision.** Correct paper 2 now, because it is a known error, and in favour of whoever reports. Do not approve the 300 million now: without the documents, the ratio falls below the internal limit. Approve in instalments, tied to the weighted amount **proven** each week. Start the documents with the largest loans. Draw 60 loans among those that gave a ratio of 79% to 80% and ask for a second appraisal.

**What this answer admits it does not know.** The 70% is a belief, and not a measurement; a sample of 50 folders in the first week swaps belief for a number. The audit's 15% has a wide margin: with 80 loans, anything between 8% and 25% is plausible. And the sample is by loan, not by value.

**Another defensible answer.** Approve a small part now, for example 50 million, if the cooperative would lose good customers by waiting. The ratio would go to 11.1%, still above the limit. Whoever chooses this must say which trigger stops the release.

**Answers that do not pass.** Using the expected gain from the documents to cover the lending. Leaving paper 2 for the next quarter "because it is small". Treating paper 4 as proof of fraud: bunching also arises when the customer chooses the deposit to land on the step, as in most US mortgages.

**Marking criteria (10 points).** Correct sums, with signs (2). Separation of fact, estimate and belief (2). Immediate correction of the error that favours the report (2). A measurable condition for the lending (2). Treating paper 4 as a hypothesis to test, without accusation (1). One sentence saying who is affected if the choice is wrong (1).
:::

## A research project that fits in one semester
**Question.** In one institution, is the error in the collateral register neutral, or does it favour the lower weight?

**Method.** Draw 300 loans with probability proportional to value, in three groups: right below a step, right above it and far from the steps. Two people, without seeing the current weight, fill in the fields from the original documents. Compare the rebuilt weight with the reported one, with signs.

**Data.** Internal documents, with authorised access and names removed. There is no need to know who the customer is.

**A prediction that can fail.** If the error is carelessness, the signs balance in all three groups. If there is interest, the errors in the bank's favour gather right below the step.

**Threats to validity.** Loans without documents cannot be rebuilt, and they may be the worst: count them separately and redo the sum assuming the worst case. The two people may err together; measure how far they agree. One institution does not represent the others. And the result may be used to blame people, so agree beforehand that it is there to change the process.

# lembrar
## What is in dispute today
**Should the weight follow risk closely, or be simple?** A sensitive rule asks for a lot of data, and each piece of data is a chance of error or of choice. Behn, Haselmann and Vig conclude that simpler rules may work better when complexity is hard to supervise [@behn2022]. On the other side, a single weight treats a half-paid home and a fully mortgaged home alike. The Brazilian table sits in the middle: it has many steps, and a bank on the standardised approach does not choose their height.

**Should the regulator charge capital for bad data?** The Basel Committee suggests that supervisors consider stronger measures, among them extra capital, when the data problem does not move [@bcbs2023, p. 10]. The argument against is practical: more capital covers the loss and does not repair the register. The argument in favour is that repair only enters the budget when it has a price.

**Does the solution belong to each bank or to all?** The European study proposes a common list of large borrowers already classified, so that 379 banks do not answer the same question 379 times [@bouetiez2026, p. 8, 29]. One borrower in the study received four different classifications. A common list ends that, and creates a point where one error reaches everybody at once.

## Four open questions and how to investigate each
::: aberto How much of the weighted amount changes, in Brazil, when the data is corrected?
The European study looks at sector classification, in large exposures, and calls itself a lower bound. The author states that he knows of no earlier work on the subject [@bouetiez2026, p. 4]. We did not find, in this search, an equivalent measurement for Brazil.

**How to investigate:** the same borrower appears at several banks in the credit information system. Comparing how each describes the borrower would give the same measure. **Data:** only the central bank holds it by borrower. **Threat:** disagreement shows that someone erred, and not who.
:::

::: aberto Do severe data findings cause higher capital, or do both come from the same weakness?
Beyer and Kund ask for the result to be tested in other countries and under other rules [@beyer2026, p. 20]. The doubt about cause remains: a badly run bank may have bad data **and** a bad model.

**How to investigate:** compare similar banks before and after a data programme with a date imposed from outside. **Threat:** programmes are rarely imposed at random; whoever receives the order was already worse.
:::

::: aberto Does a collateral registry make credit cheaper for the small?
The seven countries of Love, Martínez Pería and Singh suggest a yes for access, with some evidence of a larger effect in smaller firms [@love2015, p. 4]. What is missing is separating the effect of the **registry** from that of the laws that changed with it.

**How to investigate:** use the staggered arrival of types of receivable in a national registry. **Data:** rates by loan. **Threat:** the shops that register first may be the best organised.
:::

::: aberto Does a second valuation by model reduce the lean in the appraisal?
Kruger and Maturana use statistical models to **detect** the lean. We do not know whether telling the appraiser that there will be a comparison changes their behaviour, or whether they learn to match the model.

**How to investigate:** an experiment in which half of the appraisals, drawn at random, are compared with a model and the appraiser knows it. **Threat:** the model errs too, and errs more where there are few sales, usually in the districts with less data.
:::

## Take this to work on Monday
A sheet with eight questions, in the order that usually yields most. Take it to the people who calculate the capital, and listen before proposing a system.

1. If I delete this field, does the capital go up or down?
2. Which article of the rule supports this weight, who read it and who reviewed the reading?
3. What is the fallback weight in each case, and is it really the worst?
4. How much of the weighted amount has no proof, in money?
5. What is the error with signs, and what is the error without them?
6. How many loans sit within one point of a step?
7. Is this pending item the customer's or ours, and who is paying for it?
8. Is capital our constraint today? Who confirms it?

**When not to use this lesson.** If the bank has capital to spare and the portfolio is small, repair the data for the sake of the credit decision, which is where the value lies. If the rule does not accept the collateral, do not promise a lower weight. If only a few loans are missing, a careful person and a spreadsheet with history will do before any project.

**What would change the conclusion.** If a Brazilian measurement showed that most of the gap comes from interpretation, the money should go to reviewing the rules, and not to the register. If it showed that the gap comes from appraisals, it should go to the second source of value. The question "which of the four errors is ours?" comes before the choice of system.

This lesson explains how the calculation works. It does not replace your bank's capital, legal or accounting teams. Before applying a weight, confirm the wording in force and ask for a review by whoever answers for it.
