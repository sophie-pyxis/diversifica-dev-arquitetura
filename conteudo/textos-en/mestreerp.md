# ideia
## Four decisions hidden inside the word "integrate"

"Integrate the customer register" looks like one task. It is four decisions, with different mistakes and different owners.

| Decision | Question | Getting it wrong means |
|---|---|---|
| **Match** | Are these two records about the same company? | joining two companies, or leaving one as two |
| **Link** | How do we remember this tomorrow? | discovering everything again on each load |
| **Merge** | If the values differ, which one appears? | showing a value nobody wrote |
| **Be in charge** | Who may change each field? | correcting it in one place and seeing the error return |

Research divides it almost the same way. Olivier Binette and Rebecca Steorts describe an assembly line with four stations: align the fields of the two sources, split the records into groups so as not to compare everything with everything, decide which records belong to the same entity and, at the end, produce one record to represent the group [@binette2022, p. 8]. Their last station is our "merge". The fourth item in our table doesn't appear there, and its absence teaches something: *being in charge* isn't a calculation problem. It is an agreement between people.

::: definicao Match, link, merge and be in charge, in this lesson
A **record** is what a system keeps about someone. An **entity** is the company or person out there. **Matching** is deciding whether two records point to the same entity. **Linking** is storing that decision, with the proof and the date. **Merging** is choosing the value that represents the group in each field. **Being in charge** is having permission to write the field, and answering for it.
:::

The first pass did all of this in thirteen lines of program: the `clean` function helped to match, the `if` matched, the `owner` dictionary merged. Linking and being in charge were left to the architecture decision. The separation is worth keeping in mind, because most tools sell all four under a single name.

## "The same" depends on the question

Before matching, you have to say what counts as one customer. The answer changes with whoever is asking.

- For **delivery**, a customer is an address with a door and opening hours.
- For the **invoice**, it is an establishment with a 14-position CNPJ.
- For **credit**, it is whoever pays. Often, the whole company.
- For **sales**, it is the person who decides on the purchase, or the chain that decides for twenty shops.

The CNPJ itself holds two of these answers. The first 8 positions are the **root**, the same for the head office and every branch. The next 4 are the **order**, which tells one establishment from another. The last 2 check the typing [@receitacnpj, questions 21 to 23]. Comparing all 14 positions answers "is it the same establishment?". Comparing the first 8 answers "is it the same company?". These are two questions, and a program that uses one in place of the other goes wrong with conviction.

Two old habits have stopped being safe. The first registration with letters, generated on 31 July 2026, was for a **branch**: 00.000.000/E08G-12. The root has only digits, and the order has letters [@receitanoticia]. Anyone who used to deduce "it's the second branch" from the order number can no longer deduce anything. And the tax authority warns that the suffix 0001 indicates the head office at the moment of registration, but the association isn't permanent: a branch may become the head office [@receitacnpj, question 25]. The fact "is head office" needs a field of its own, with a date.

::: exemplo Four customers or one?
Sun Bakery has three shops with the same root and a fourth, a franchise, with another. All of them use the same brand and buy through the same messaging account. They are **four** places to deliver to, **four** establishments for the invoice, **two** companies for credit and **one** negotiation for sales. None of the counts is wrong. What is wrong is keeping only one of them and asking it to answer all four questions.
:::

```svg alt="Sun Bakery's four shops seen by four departments: delivery counts four, invoicing counts four, credit counts two and sales counts one" legenda="Each row shows the same four shops. An outline around them is what that department calls one customer. Compare the credit row with the sales row."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="10" y="46" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">delivery</text><text x="384" y="47" font-size="20" fill="#6aaeff" text-anchor="end" font-weight="700">4</text><rect x="112" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="170" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="228" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="300" y="14" width="52" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><path d="M118 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="41" width="9" height="17" fill="#0f1419"/><path d="M176 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="41" width="9" height="17" fill="#0f1419"/><path d="M234 33l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="41" width="9" height="17" fill="#0f1419"/><path d="M306 33l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="34" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="41" width="9" height="17" fill="#0f1419"/><text x="10" y="112" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">invoice</text><text x="384" y="113" font-size="20" fill="#34d399" text-anchor="end" font-weight="700">4</text><rect x="112" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="170" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="228" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="300" y="80" width="52" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M118 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="107" width="9" height="17" fill="#0f1419"/><path d="M176 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="107" width="9" height="17" fill="#0f1419"/><path d="M234 99l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="107" width="9" height="17" fill="#0f1419"/><path d="M306 99l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="100" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="107" width="9" height="17" fill="#0f1419"/><text x="10" y="178" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">credit</text><text x="384" y="179" font-size="20" fill="#facc15" text-anchor="end" font-weight="700">2</text><rect x="112" y="146" width="168" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="300" y="146" width="52" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><path d="M118 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="173" width="9" height="17" fill="#0f1419"/><path d="M176 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="173" width="9" height="17" fill="#0f1419"/><path d="M234 165l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="173" width="9" height="17" fill="#0f1419"/><path d="M306 165l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="166" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="173" width="9" height="17" fill="#0f1419"/><text x="10" y="244" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">sales</text><text x="384" y="245" font-size="20" fill="#f472b6" text-anchor="end" font-weight="700">1</text><rect x="112" y="212" width="240" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><path d="M118 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="121" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="134" y="239" width="9" height="17" fill="#0f1419"/><path d="M176 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="179" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="192" y="239" width="9" height="17" fill="#0f1419"/><path d="M234 231l5-12h30l5 12z" fill="#fb8b8b"/><rect x="237" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="250" y="239" width="9" height="17" fill="#0f1419"/><path d="M306 231l5-12h30l5 12z" fill="#c084fc"/><rect x="309" y="232" width="34" height="24" fill="#cbd5e1"/><rect x="322" y="239" width="9" height="17" fill="#0f1419"/><text x="200" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">purple: the franchise, another root</text></svg>
```

Products made different choices about this. In SAP's S/4HANA there is a business partner record that can hold several roles at once, such as customer and supplier, several addresses and relationships with other partners. In the earlier SAP ERP, the customer and supplier records of the same company had no link between them, and each accepted only one address [@saplearning2026]. A public TOTVS contract for exchanging messages takes another path and describes customer and supplier in a single format [@totvscliente]. When you connect two systems, find out first what each one calls *one* customer.

## From the "book of life" to a sum of probabilities

The idea is more than eighty years old. In 1946, Halbert Dunn imagined that each person has a book of life, with birth on the first page and death on the last, scattered over different offices. He gave a name to the work of gathering the pages: *record linkage*. For Dunn, the problem was one of organisation. A single number per person and a central index would be enough [@binette2022, p. 11].

The single number hardly ever exists everywhere. In 1959, Howard Newcombe and colleagues linked 34,138 birth records to 114,471 marriage records in Canada, with no identifier, by adding up small pieces of evidence: a similar surname, initials, province, age. The evaluation at the time indicated 98.3% of the true pairs found and 0.7% of links wrong [@binette2022, p. 12].

Ten years later, Ivan Fellegi and Alan Sunter gave this a theory. For each pair of records there are three possible answers: link, don't link, or say that the evidence is insufficient. They defined in what sense a rule is the best one [@fellegi1969]. The third answer is often read as a weakness of the method. It is its most useful contribution for anyone who works in a company: **"I don't know" is a planned outcome, with a queue and an owner**. At Serra Clara, the owner's name is Neide.

## What the neighbouring lessons have already settled

Much of the "who is in charge" question lives in other lessons, and here we only use it.

- What being in charge of a piece of data means, and why two equal numbers may be only one: [aula:fonteverdade].
- What gets lost when both sides write: [aula:bidirecional].
- Checking totals every day between two systems: [aula:reconciliar].
- Which document lives in which system: [aula:erpcrm].
- Linking the devices and accounts of a **person**, with consent: [aula:identidade] and [aula:lgpd].
- How a CNPJ with letters is worked out and validated: [aula:nfe].

This lesson keeps the meeting of the two lists: deciding whether it is the same customer, storing the decision and dividing the fields without anyone losing what is theirs.

# imagine
## The two lists get the division right and the size wrong

The wedding is right about the main thing: nobody asks which list is the true one. They ask who answers for food and who answers for tables.

It misleads in four places.

**The party has 120 guests; the register has 40 thousand.** Someone notices that Beth is Elizabeth because they know Beth. In a register, nobody knows everyone. What used to be memory has to become a rule.

**A repeated guest costs a meal; a repeated customer costs a credit limit.** And the opposite mistake, taking two Elizabeths for one, costs more: one of them is left without a seat. Both mistakes exist at the party and in the register, and they never weigh the same.

**The party lists are thrown away on Sunday.** The register goes on living. Elizabeth changes her phone, the bakery changes hands, one shop becomes two. The decision "they are the same" has a shelf life.

**Beth loses nothing when they discover she is only one person.** In a register, someone may lose. If two salespeople look after the two records, merging them takes the customer away from one of them. The analogy hides that whole fight, and "Break it on purpose" comes back to it.

# preveja
## "Name and date of birth is enough to trust"

The most common bet is to add two weak fields together and call the result strong. There is a measured case, at the scale of a country.

Sharad Goel and colleagues examined the voting records of the 2012 United States presidential election. About three million **pairs** of votes had the same first name, the same last name and the same date of birth. How many were the same person voting twice? By the authors' estimate, in 97% of cases they were two different people [@goel2020, p. 456 and 457]. The other 3% may still be, in good part, clerical error.

How can that be? Because the number of pairs grows with the square of the number of records. An extremely rare coincidence, multiplied by trillions of pairs, happens millions of times.

The same study contains the reverse. When the authors looked at pairs of **registrations**, rather than votes, with the same three fields, 70% to 75% belonged to the same person [@goel2020, p. 466]. These were people who had moved state and left the old registration behind. The fields are identical in both cases, and the chance goes from almost nothing to almost three quarters. The difference lies in the question: having two registrations is common, voting twice is rare.

Keep this, which holds for any register: **the strength of a coincidence depends on how common duplicates are in that place**. Two "Sun Bakery" records in the same street, after a badly made import, are probably the same. Two "Sun Bakery" records in different states, in a clean register, are probably two.

## "Common names are the exception"

In Rio de Janeiro, in 1998, Cláudia Coeli and Kenneth de Camargo studied the city's database of deaths, with 59,065 records. Silva was the last name of 11.94% of people. The three most common last names added up to about 22%. In a Canadian database they quote for comparison, the top three added up to 1.4% [@coeli2002, p. 191 and 194]. A rule calibrated in one country goes wrong in another.

The program uses the ten most frequent rows of the article's tables, for men, and works out how many pairs of records would share first and last names purely by chance.

```python rodar
first = {
    "José": 8.73,
    "Antônio": 4.43,
    "João": 3.24,
    "Jorge": 2.50,
    "Luiz": 2.36,
    "Manoel": 2.27,
    "Carlos": 2.10,
    "Paulo": 2.01,
    "Francisco": 1.78,
    "Sebastião": 1.46,
}
last = {
    "Silva": 11.94,
    "Santos": 5.99,
    "Oliveira": 3.86,
    "Souza": 3.62,
    "Costa": 1.94,
    "Pereira": 1.62,
    "Ferreira": 1.59,
    "Lima": 1.56,
    "Nascimento": 1.30,
    "Carvalho": 1.16,
}


def coincidence(table):
    return sum((p / 100) ** 2 for p in table.values())


p = coincidence(first) * coincidence(last)
print(f"same first name: {coincidence(first):.4f}")
print(f"same last name:  {coincidence(last):.4f}")
for n in (1_000, 10_000, 100_000):
    pairs = n * (n - 1) // 2
    print(f"{n:7} records: {pairs * p:9.0f} pairs by chance")
```

The sum assumes that first and last names are independent and ignores every name outside the ten rows. Within those assumptions, a thousand records already lead you to expect some 150 pairs equal by chance. With a hundred thousand, a million and a half. Multiplying the records by ten multiplies the coincidences by a hundred.

The data is about people. Moving to companies is this lesson's inference, and an uncomfortable one: "Mercado São José", "Central Auto Parts" and "Sun Bakery" are the John Smith of commerce.

## "If the CNPJ is the same, that settles it"

Almost. The CNPJ is the best field there is for a company in Brazil, and it still fails in ways that have nothing to do with calculation:

- someone used the head office's CNPJ to register the branch, because it was the one at hand;
- someone used any old CNPJ because the field was compulsory;
- the company was sold, and the same brand goes on at the same address with another number;
- the record is about a person, a foreign company or a contact who hasn't bought yet.

The first pass said that the CNPJ identifies and the name describes. Complete it like this: it identifies **what was typed**. A compulsory field, on a screen used in a hurry, collects numbers that are valid and wrong.

## "A duplicate is only untidiness"

The fourth prediction is the one that delays every project: a repeated record is ugly, and the system works anyway. Follow the money of a single one.

Sun Bakery has a limit of 5 thousand. The second record was born with 4 thousand. The ERP checks the limit **per record**, not per company. The owner can owe 9 thousand without any warning going off, and Edmilson believes the most at risk is 5. If the 38 duplicates have, on average, 4 thousand on the extra record, the company has accepted 152 thousand of risk that nobody approved. The figures are invented; the multiplication holds for yours.

The same effect shows up elsewhere. The volume discount never arrives, because the purchases are split. Collections phones someone who has already paid on the other record. The report on "customers who have stopped buying" points to a shop that buys every week under the other code. None of these symptoms carries the word "duplicate". They arrive as complaints about risk, price, collections and reports, to four different people.

::: exemplo Before you go on, place a bet
Serra Clara's ERP has 8 thousand customers. The CRM has 11 thousand. Neide found 38 CNPJs that appear on more than one ERP record. Place your bet: how many of those 38 duplicates came from a typing mistake? How many from someone who **knew** the record existed? Write both numbers down. The answer for this case is in "Break it on purpose".
:::

# rodar
## When there is no CNPJ, the evidence adds up

Of the CRM's 11 thousand records, many still have no CNPJ. The contact phoned, asked for a price and didn't buy. For these, the question "is it the same customer?" has no yes or no answer. It has degrees.

Fellegi and Sunter's method uses two questions per field. If the records **are** about the same company, how likely is this field to agree? Call it $m$. If they are about **different** companies, how likely is it to agree anyway? Call it $u$. The field's weight is the ratio between the two [@binette2022, p. 14]. A common name has a high $u$ and weighs little. A phone number hardly ever coincides between different companies, and weighs a lot.

Then you multiply, and you correct by the starting chance: before looking at any field, how many pairs in that group are duplicates? That is what was missing from the sum about votes.

```python rodar
from math import log2

# m: chance of agreeing if it is the same company
# u: chance of agreeing if they are different companies
fields = {"name": (0.80, 0.02), "street": (0.70, 0.01), "phone": (0.60, 0.0005)}
BEFORE = 1 / 500


def chance(agrees):
    ratio = BEFORE / (1 - BEFORE)
    for field, (m, u) in fields.items():
        ratio *= m / u if agrees[field] else (1 - m) / (1 - u)
    return ratio / (1 + ratio)


for field, (m, u) in fields.items():
    print(f"{field:8} agrees {log2(m / u):+5.1f} | disagrees {log2((1 - m) / (1 - u)):+5.1f}")
WRONG_MERGE, LEFT_DOUBLE, REVIEW = 2000, 200, 5
for marks in ("100", "110", "101", "111", "000"):
    agrees = dict(zip(fields, (c == "1" for c in marks)))
    p = chance(agrees)
    costs = {"merge": (1 - p) * WRONG_MERGE, "separate": p * LEFT_DOUBLE, "review": REVIEW}
    print(marks, f"{p:7.2%}", min(costs, key=costs.get))
```

The values of $m$, $u$, the costs and the starting chance are invented. Each row with three marks is a pattern: `110` means that name and street agree and the phone doesn't. The weight appears in base 2: each extra point doubles the ratio in favour.

Compare `100` with `110`. An equal name on its own gives a chance of under 1%. Equal name and street give 69%. Neither field decides alone, and together they still don't decide. That is where Neide comes in.

::: limite What the sum assumes
It multiplies the fields as if they were independent, given that the records are or aren't about the same company. A shop's address and phone change **together** when it moves, and the sum treats the two mismatches as two proofs. Binette and Steorts's review lists this assumption among those that usually don't hold in practice [@binette2022, p. 17]. Treat the result as a mark for ordering the queue, and not as a probability to put in a report.
:::

## Why there are three answers, and where the boundaries lie

Where did the program's "review" come from? From a cost calculation, with three values that only the business knows.

::: teorema The two boundaries
Let $p$ be the chance that the records belong to the same company. Merging wrongly costs $E$. Leaving a duplicate costs $D$. Asking someone to review costs $R$ and always gets it right. The choice with the lowest average cost is:

- separate, if $p \le R/D$;
- merge, if $p \ge 1 - R/E$;
- review, between the two,

provided that $R/D + R/E < 1$. If the sum is 1 or more, reviewing is never the best choice.
:::

::: demonstracao
Merging only costs something when the companies are different, so its average cost is $(1-p)\,E$. Separating only costs something when they are the same: $p\,D$. Reviewing always costs $R$. Reviewing beats separating when $R < p\,D$, or $p > R/D$. It beats merging when $R < (1-p)\,E$, or $p < 1 - R/E$. Both can only happen at once if $R/D < 1 - R/E$, which is the condition in the statement. Below the first boundary, separating costs at most $R$, and merging costs more than $R$, because there $p$ is also below the second one. Above the second, the argument is the same with the roles swapped. If the condition fails, for every $p$ one of the other two costs at most $R$.
:::

In the program, $E = 2000$, $D = 200$ and $R = 5$. The boundaries are 2.5% and 99.75%. The review band is wide, and it isn't symmetrical: far more certainty is required to merge than to separate, because a wrong merge costs ten times as much.

The theorem is a version, with this lesson's own proof, of an idea by Benjamin Tepping, from 1968, which Binette and Steorts's review describes: choosing the action with the lowest expected cost leads to limits on the same ratio of evidence [@binette2022, p. 15 and 16].

It changes the meeting. Instead of discussing "what percentage of similarity is good", the departments discuss three questions they can answer: what does an order on the wrong bakery's account cost? What does a doubled limit cost? What does an hour of Neide's time cost?

```svg alt="A ruler from 0 to 100 per cent chance of being the same company, with three bands: separate up to 2.5, review up to 99.75 and merge at the end" legenda="Move from left to right. The middle band is Neide's queue. The last one is narrow because a wrong merge costs ten times as much. The widths at the ends were enlarged to fit the drawing."
<svg viewBox="0 0 400 204" font-family="system-ui"><rect width="400" height="204" fill="#0f1419"/><rect x="20" y="70" width="70" height="54" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="92" y="70" width="226" height="54" rx="4" fill="#3a3213" stroke="#facc15" stroke-width="2"/><rect x="320" y="70" width="60" height="54" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="55" y="103" font-size="15" fill="#e6edf3" text-anchor="middle">separate</text><text x="205" y="95" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">review</text><text x="205" y="115" font-size="15" fill="#a9b7c6" text-anchor="middle">Neide's queue</text><text x="350" y="103" font-size="15" fill="#e6edf3" text-anchor="middle">merge</text><text x="91" y="54" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">2.5%</text><text x="319" y="54" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">99.75%</text><path d="M91 60V132M319 60V132" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><text x="380" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">chance of being the same company</text><text x="20" y="188" font-size="15" fill="#6aaeff" text-anchor="start">left double: 200</text><text x="380" y="188" font-size="15" fill="#34d399" text-anchor="end">wrong merge: 2,000</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 138H380"/></circle></svg>
```

## The queue has a cost too, and it grows

The theorem's $R$ isn't a number that stands still. Neide reviews 40 cases a day. If the rule sends her 60 a day, the queue grows by 20 a day, and in a month 400 cases are waiting. While it waits, each one goes on being duplicated and charging a slice of $D$.

When the queue doesn't fit, there are three ways out. **Widening the ends** accepts more error. **Bringing in a better field**, such as asking for the CNPJ at the first quotation, narrows the middle band without accepting error. **Ordering by value** deals first with cases that have an open order. The second is the cheapest, and almost always the last to be proposed, because it depends on sales.

There is a way of making better use of her answers. Diego de Araújo, in a dissertation at the Federal University of Campina Grande, combined several matching algorithms and asked a person to judge only pairs chosen from those on which they disagreed. The manual work fell a great deal, and the result came close to that of the best known approach, without beating it [@araujo2019, p. 64]. For Serra Clara, the idea works without the algorithm: where two simple rules agree, go on; where they disagree, ask.

## Cleaning up without turning off the tap

The first pass forecast 30 working days to review the 1,200 cases at the start. The sum holds for a stock that stands still. The stock doesn't: while Neide cleans, the screen goes on letting people create.

Call $c$ the number of duplicates born each day and $f$ the number she resolves. The stock of 1,200 falls by $f - c$ a day. If 10 are born a day and she resolves 40, it takes 40 working days, and not 30. If 30 are born, it takes 120. If 40 are born, she works for ever and the queue doesn't move.

And once the stock is gone? If nobody has touched the screen, 10 a day go on being born, and the "clean-up project" becomes a job. That is why order matters: **turn off the tap before emptying the tank**. A week spent on preventing creation with a repeated CNPJ yields more than a month of review, and it is hardly ever the part that gets a budget, because it produces no number to celebrate.

## Comparing everything with everything doesn't fit in the day

One sum about size is missing. There are 8 thousand records in the ERP and 11 thousand in the CRM: 88 million pairs. The remedy is an old one and is called **blocking**: only compare records that have something in common, such as the same town or the same beginning of a name.

The risk is that the right record falls into the wrong group and is never compared. Coeli and Camargo measured this with 531 hospital stays that had a known pair among 59,065 deaths. Without blocks, there would be 31 million pairs. The strictest key, with the sound of the first name, the sound of the last name and sex, formed 12,753 pairs and **lost 10.9%** of the true ones. Five passes in sequence, each with another key over what was left, formed 72,840 pairs and lost none [@coeli2002, p. 192 and 193].

The lesson is good and cheap. Don't look for the perfect key. Use several imperfect keys that fail for different reasons: CNPJ root, phone, postcode with house number. What slips past one gets caught by another. The evaluation used a small database from one hospital, and the authors warn that the best sequence depends on each place's data [@coeli2002, p. 195].

Newer programs have replaced blocks with indexed search. One of them was born at Fiocruz's data centre in Bahia. In the published test, with Brazilian birth and death records, it found 99.87% of the true pairs, and 99.93% of the links it made were right. In the same article's case study, under harder conditions, sensitivity was 92.5% [@barbosa2020, p. 1]. When a supplier shows you the first number, ask for the second.

# linhas
## Line 1: "who is in charge" is four verbs, and the table has one

The `owner` dictionary says which system supplies the value. When two people argue about a field, they are almost always talking about different verbs: who **creates**, who **changes**, who **sees** and who **decides** when there is doubt. Fill in all four.

| Field | Creates | Changes | Sees | Decides when in doubt |
|---|---|---|---|---|
| CNPJ | whoever opens the record | Neide, with a document | everyone | Neide |
| Registered name | comes from the official register | Neide | everyone | Neide |
| Credit limit | Edmilson | Edmilson | Rita, without editing | Edmilson |
| Phone and contact | Rita | Rita | Edmilson | Rita |
| Delivery address | Rita | Rita | dispatch | dispatch |
| Status (active, blocked) | Edmilson | Edmilson | everyone | Edmilson, with sales consulted |

Look at the fifth row. The person who changes the address is Rita, and the one who decides when in doubt is dispatch, because it is the lorry that comes back. If the table had a single column, this difference would become one fight a month.

The last row has another trick in it. "Blocked" looks like one field. It is two: blocked because it owes money, and blocked because it has closed. The first belongs to finance, changes every week and can be reversed. The second is a fact about the company. **Two owners fighting over a field is a sign that two fields live there.** Before choosing the winner, try to separate them.

Suppliers don't agree on the starting point. Microsoft's documentation for connecting its sales and finance products promises the flexibility of mastering the customer in any of the applications, with integration behind the scenes [@msclientes]. The lesson argues the opposite, with one owner per field. Both positions can be right in different places. A ready-made synchronisation, from a single supplier, solves the transport. It doesn't settle who answers when the limit turns up altered, and that page doesn't deal with it. If you buy the first, write the table all the same.

## Does the field fit on both sides?

TOTVS's public contract for customers and suppliers gives, for each field, the table and the size in each product line. The entity's name has 40 positions in one and 60 in another; the short name, 20 and 12 [@totvscliente]. The contract is giving a silent warning: a name of 55 positions travels from one product to the other and arrives cut.

If it then travels back, the cut version replaces the original. It is the translation that loses a piece, from [aula:bidirecional], in register form. The defence is the same: the side that cuts doesn't send back. And it is one more reason not to match by name: "Trade in Breads and Pastries Our Lady of" isn't equal to "Trade in Breads and Pastries Our Lady of Grace Ltd".

## Lines 5 and 6: standardising isn't validating

The `clean` function keeps letters and digits and turns everything into capitals. That makes things typed in different ways comparable. It doesn't guarantee that there is a company there: `clean("test")` returns `TEST`, and two records with `TEST` match.

Letters have created a new mistake. Before July 2026, a letter O in place of a zero was a visible error: letters weren't allowed. Now they are, and only the digits at the end give it away. Fortunately, they do so well. In the official calculation, each position is worth the character's code minus 48, and that is multiplied by a weight from 2 to 9 [@receitacnpj, question 14]. The O is worth 31 and the zero is worth 0. The swap changes the sum by 31 times the weight, which is never a multiple of 11, because 11 is prime and divides neither 31 nor any number from 2 to 9. The remainder always changes, and the digit almost always does. So the order is: standardise, **check the digits**, and only then compare. [aula:nfe] does the whole calculation.

## Whoever sleeps in the CRM isn't an ERP customer yet

The CRM keeps people who asked for a price. The ERP keeps people who buy. Taking every contact to the ERP looks like the finishing touch of a full integration, and it fills the register with records that have no CNPJ, no checked address and no interested owner.

The useful question is **at which event the record crosses over**. At Serra Clara, it is the first order. Before that, the contact lives only in the CRM and may be as incomplete as it likes. With the order, three things must exist: a CNPJ with its digits checked, a delivery address and whoever pays. The demand appears when the person has a reason to answer, and not in the first conversation.

One precaution about the clock is missing. Rita closes the second shop's order in the same minute that Valdir closes the first's. Both programs ask the ERP "does it exist?", both hear "no", and both create. Asking first doesn't protect you. What protects you is the ERP, with a **unique CNPJ** rule in its own database: the second creation request is refused, and the program treats the refusal as "so it already exists, I'll link". If the product doesn't let you set up that rule, make every creation go through a single queue. [aula:casoerpcrm] builds this crossing in full.

## Line 8: matching is a moment, and the link is a memory

The first pass's `if` compares the CNPJs every time. It works until the day the CNPJ changes: the bakery changes hands, the accountant corrects a record. The pair that was right yesterday stops matching today, and the program creates a new customer.

The link table stores the decision, with four things more than the pair: since when, until when, with what proof and who decided. The program shows two uses.

```sql rodar
create table link(crm text, erp text, since date, until date,
  proof text, who text);
insert into link values
 ('C-10', 'E-771', '2026-02-01', null, 'same CNPJ', 'program'),
 ('C-11', 'E-802', '2026-02-01', '2026-09-14', 'name, street', 'Neide'),
 ('C-11', 'E-771', '2026-09-14', null, 'company deed', 'Neide'),
 ('C-12', 'E-815', '2026-03-09', null, 'same CNPJ', 'program'),
 ('C-12', 'E-816', '2026-05-20', null, 'same CNPJ', 'program');
select crm, count(*) as records_in_erp,
  string_agg(erp, ' and ' order by erp) as which_ones,
  case when count(*) > 1 then 'stop' else 'go on' end as action
from link where until is null
group by crm order by crm;
select erp as in_august from link
where crm = 'C-11' and since <= '2026-08-01'
  and (until is null or until > '2026-08-01');
```

The first query finds C-12, linked to two ERP records. It is the first pass's "stop and call a person", now done over the whole database. Run it every morning, before the working day begins.

The second answers a question that always arrives: *in August, which record did we go to when the order came from this customer?* C-11 was linked by name and street, and that was wrong. Neide corrected it in September. The old link **wasn't deleted**, it was ended. Without it, nobody could explain the August orders that sit on the other bakery's account, or know which ones to move.

Notice the proof column. "Name, street" and "company deed" are different strengths. When the next doubt appears, you can reread only the weak links.

## Companies change their lives, and the link has to be able to tell the story

A person keeps their identity when they move house. A company can stop being the same one without changing address. The cases that confuse a register most are few, and it is worth deciding each one before it happens.

| What happened | What to do with the records | The common mistake |
|---|---|---|
| Changed its name, same CNPJ | same record, new name with a date | creating another |
| Changed address | same record, new address; the old one stays on old invoices | changing the address on invoices already issued |
| Opened a branch | new record, linked to the same payer | using the head office's CNPJ |
| Was sold, and the CNPJ goes on | same record; **credit goes back for assessment** | keeping the limit of whoever left |
| Another company took over the premises, with a new CNPJ | new record, with the note "succeeds" | merging, and adding one's debt to the other |
| Two companies became one | one goes on, the other is ended with a date and pointed at it | deleting the one that ended |

The fifth row deserves attention. "Succeeds" doesn't mean "is the same". The new bakery, at the same counter, with the same oven, may owe nothing of what the previous one owed. Whether it does is a legal question, and the answer changes with how the deal was done. The register keeps both facts and the relationship between them. Someone else interprets it.

## Lines 9 to 11: merging three records, in any order

With two records and one owner per field, merging is choosing. With three or more, a new question appears: does the result depend on the order they arrived in?

The program merges the same three limit records in the six possible orders, with two rules.

```python rodar
from itertools import permutations

records = [("2026-03-01", 5000), ("2026-08-10", 9000), ("2026-05-20", 7000)]


def most_recent(a, b):
    return max(a, b)


def average(a, b):
    return (max(a[0], b[0]), (a[1] + b[1]) / 2)


def results(rule):
    endings = set()
    for a, b, c in permutations(records):
        endings.add(rule(rule(a, b), c)[1])
    return sorted(endings)


print("most recent:", results(most_recent))
print("average:    ", results(average))
```

"The most recent stays" always gives the same value. "The average stays" gives three, depending on the order. Nobody wrote 6,500 anywhere. The fault isn't in the average of all three, which would be a single one. It lies in averaging **two at a time**, which is how records arrive.

Research has names for the properties that prevent this. A Stanford group treated comparing and merging as closed boxes and listed what they have to satisfy so that the result doesn't depend on the order. A recent review sums up the four properties and warns: if merging isn't associative, the final record becomes hard to interpret, because it depends on the order in which the records were merged [@christophides2020, p. 14].

::: teorema Order doesn't matter
Call the result of merging the values $a$ and $b$ $a \oplus b$. If, for any values,

$$ a \oplus a = a, \qquad a \oplus b = b \oplus a, \qquad (a \oplus b) \oplus c = a \oplus (b \oplus c), $$

then merging a set of records always gives the same value, in any order, even if some record arrives more than once.
:::

::: demonstracao
By the third equality, the brackets can go anywhere without changing the result, so the merge of a sequence depends only on the sequence. By the second, two neighbours can swap places, and swaps between neighbours produce any order. So put the repeated records side by side; by the first, each block of equals is worth a single one. What remains is the merge of the distinct values, in an order that doesn't matter.
:::

"The largest", "the most recent, with a fixed tie-break" and "the union of the lists" satisfy all three. "The average", "the last to arrive" and "the first that isn't empty" don't: the first fails on grouping, and the other two on swapping. One repeated message, one queue out of order, and the register changes without anything having changed in the world.

Satisfying all three is a condition for being **stable**, and not for being **right**. "The largest limit" is stable, and Edmilson won't like it.

## Lines 12 and 13: stopping is also an answer that spreads

Suppose the program matches similar records two at a time: A with B, B with C. If A is B and B is C, then A is C. The logic is right, and the result can be absurd.

```python rodar
names = ["Sun Bakery", "Sung Bakery", "Song Bakery", "Long Bakery", "Lone Bakery"]


def distance(a, b):
    before = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        now = [i]
        for j, y in enumerate(b, 1):
            now.append(min(before[j] + 1, now[-1] + 1, before[j - 1] + (x != y)))
        before = now
    return before[-1]


for a, b in zip(names, names[1:]):
    print(f"{a} ~ {b}: {distance(a, b)}")
print("ends:", distance(names[0], names[-1]))
```

The number is the edit distance: how many letters have to be swapped, added or removed. Each step is small. With a limit of one edit, the five names fall into a single group, and Sun Bakery becomes Lone Bakery.

The technical name is transitive closure, and the review quoted a moment ago is blunt: the technique finds more true pairs, is very sensitive to noise, and in the experiments the authors sum up had the worst accuracy among the ways of grouping [@christophides2020, p. 19 and 20]. The practical way out is to look at the **group** before accepting it. Three questions cover almost everything: does the group have more records than normal? Do the two most distant records still look alike? Are there two CNPJs with different roots inside it? One yes sends the whole group to Neide, and not only the last pair.

```svg alt="Five names in a chain, from Sun Bakery to Lone Bakery, with one letter of difference between neighbours; a direct line between the ends reads three" legenda="Follow the chain down the left: each jump is small. Then look at the line on the right, which compares the ends."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="120" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">neighbours</text><text x="330" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">ends</text><rect x="40" y="36" width="150" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="115" y="59" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Sun</text><path d="M115 70v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="87" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="92" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="115" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Sung</text><path d="M115 126v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="143" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="148" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="171" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Song</text><path d="M115 182v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="199" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="204" width="150" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="115" y="227" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Long</text><path d="M115 238v22" stroke="#a9b7c6" stroke-width="3"/><text x="136" y="255" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><rect x="40" y="260" width="150" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="115" y="283" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Lone</text><path d="M190 53H300V277H190" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="330" y="172" font-size="30" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M190 53H300V277H190"/></circle></svg>
```

# quebre
## 8,185 people with the wrong name

The first pass's mistake linked one bakery to another's account. The same design, at scale, reached the Supreme Court of the United States.

From 2002, one of the country's three big credit information companies sold an additional alert. The program compared the consumer's name with a government list of people suspected of terrorism, trafficking and other serious crimes. If the first and last names coincided, the report went out with a "potential match" alert. **No other data was compared** [@scotus2021, p. 4 of the opinion]. Not even the date of birth.

The court described the result without surprise: many false positives, thousands of law-abiding people who share a name with someone on the list [@scotus2021, p. 4 of the opinion]. One of them was buying a car with his family when the dealer read the alert.

The case brought together 8,185 people. The decision, in 2021, was about who had the right to claim damages in a federal court. That left the 1,853 whose report had been sent to third parties. The other 6,332 had the same alert on their file, kept inside the company, and the court held that, without disclosure, concrete harm hadn't been shown [@scotus2021, p. 1 to 3 of the syllabus]. The vote was five to four.

::: limite What to take from this case
It is American law, about who can sue. It doesn't say that comparing by name alone is acceptable as long as nobody sees it, and nothing guarantees that a Brazilian court would decide likewise. For the design, one observation remains: the damage grew when the wrong link **left** the system where it was born. A doubtful link can exist in a review queue. The danger is publishing it as fact.
:::

Notice too the expression "potential match". The company had Fellegi and Sunter's third answer, the "I don't know". It printed it on the report and sent it to whoever was going to decide on the sale. "I don't know" needs a person to settle it **first**, with better data. Sent onwards, it becomes an accusation.

## The opposite mistake: demanding that everything be equal

After a case like that, the temptation is to go to the other extreme: match only when every field is identical. There is a story about that too.

Binette and Steorts's review tells the case of the state of Georgia, in the United States. A law required an exact match between voter registrations and the records of other agencies. A typing error, a name spelled another way or an outdated record could leave the registration on hold. The review relates the rule to some 670 thousand registrations cancelled in 2017, and quotes a study according to which the law weighed more heavily on non-white voters [@binette2022, p. 4]. That is the authors' reading of a matter fought over in court; we didn't open the sources they cite.

The mechanism matters to any register. A rigid rule doesn't err evenly. It errs more with people whose names the system can't write, who have changed their name, who live at an address with no number. In Serra Clara's register, it is the bakery in the rural settlement, with no postcode of its own. It is the customer registered under her maiden name.

Before tightening the rule, set the rejected ones aside and look at who they are. If one group appears more than it does among your customers, the problem belongs to the rule.

## When "the most recent wins" deletes the living record

The first pass's architecture turned down the rule "the most recent change wins", because the limit would have gone from 5,000 to 9,000. There is a second defect, and it has been measured.

The study on votes examined a clean-up rule used in the United States: on finding two registrations with the same name and date of birth, cancel the **older** one. It sounds sensible. In 2012, among the duplicates confirmed by a document number, the older registration had been the one used to vote, on its own, in 2,542 cases. There were 7 double votes [@goel2020, p. 466 and 467]. The authors conclude that the rule would get in the way of more than 300 legitimate votes for each double vote prevented.

Why was the older one alive? Among other reasons, because states filled in the date with different meanings: some kept the day of registration, others that of the last change. And because people leave and come back [@goel2020, p. 466 and 467].

Take both lessons to your register. **The date of change says when someone touched it, and not who is right.** An import on a Saturday night leaves 8 thousand records "more recent". And, before ending a duplicate record, ask which one is **in use**: which has an open order, this month's invoice, money due. The ugly record, from 2014, with the old address, may be the one holding everything up.

## Merging takes a second, and separating may be impossible

If the merged record keeps only one of the two phone numbers there were, the other has gone. No program brings it back from what was left: two different histories arrived at the same result. And orders placed after the merge don't say which of the two bakeries they came from.

The remedy is not to destroy. Keep the original records, create a group number and point the records at it. "Merging" becomes writing a pointer. "Separating" becomes ending it. That is what the link table already does.

Not every product allows this. Some offer a merge function that deletes or deactivates one of the records. Before using it, do the five-minute test in a trial environment: merge two invented records, with an order and a contact, and try to go back. Whatever doesn't come back, copy first.

## The bakery that belonged to two people

Now the answer to the bet. Of the ERP's 38 duplicates, Neide found that 16 were mistakes. The other 22 had something in common: the system had warned "a customer with this CNPJ already exists", and someone clicked on continue. The scene is composite and fictional.

One of the 22 is Sun Bakery. Rita has looked after the neighbourhood shop for six years. Valdir, who covers the interior, met the owner at a trade fair and sold to the second shop, in another town. The warning appeared. He created the record anyway, with the head office's CNPJ, because the branch's hadn't come through yet.

Neide sends the list of 22 to the departments, with one sentence: *"I'm going to merge these on Friday"*. Within an hour, the phone rings.

- "Neide, leave Sun Bakery out of it", says Valdir. "At least until the quarter closes."
- "They're two records with the same CNPJ, Valdir."
- "They're two **shops**. And if you merge them, it becomes Rita's customer."

Edmilson, copied in, replies to everyone: the two records add up to a limit of 9 thousand, and he approved 5. He wants the merge today.

Rita writes nothing. She tells Neide, over coffee, that she thinks Valdir did it on purpose.

It is tempting to settle it with a rule: same CNPJ, merge. Edmilson is right, the system is left clean, and Neide loses Valdir as a source for ever. Before that, she asks the question that changes the conversation: *what does each of you lose if it becomes a single record?*

**Edmilson** loses nothing. He wants one limit for whoever **pays**. **Valdir** loses the customer he brought in, and with it the quarter's commission and the new-customer bonus. **Rita** is afraid of losing ground in an account she built. **Neide** loses her afternoons: she is the one who merges and separates, and nobody is measuring that.

The fight isn't about identity. Everyone agrees it is the same company. The program was forcing a single record to answer three questions: *who pays*, *who looks after it* and *who brought it in*. Kept apart, they hardly fight at all:

- one **paying** customer, the company, with the limit of 5 thousand;
- two **delivery places**, each with whoever looks after it: Rita in the neighbourhood, Valdir in the interior;
- a record of **origin**, with the date and the name of whoever opened each shop.

Neide proposes this on Thursday. It is better than the two proposals that were on the table, and it has a price. Their ERP keeps who looks after things **per customer**, and not per shop: until the change comes out, six weeks from now, orders from the interior will appear in Rita's report, and someone will put it right by hand at the end of the month. The limit falls from 9 to 5 thousand on Friday, and the shop in the interior, which had 3,200 outstanding, stops receiving until the owner calls. And it remains to be decided whether a second shop is a new customer for bonus purposes. Neide doesn't decide that. She writes the question down, with the 22 rows attached, and sends it to Aurora, the commercial director.

What does research help us to see? Minkyung Kim and colleagues followed 461 people who sold and collected 129,839 loans at a microcredit bank in Mexico [@kim2018, p. 13]. They knew things about the customers that the bank didn't. The incentive for bringing in new customers led them to use that knowledge against the bank, accepting worse customers. A second incentive, tied to maintenance, moderated the effect [@kim2018, p. 6]. It is another sector, another country and another decision, and nobody there was creating duplicate records. The bridge to Valdir is this lesson's: when the target pays for "new", new appears.

And, in a municipality, Riikka Vilminko-Heikkinen and Samuli Pekkola followed two master data projects for 32 months. According to the abstract, roles and responsibilities changed along the way, and the notion of who owns the data influenced how the project itself moved [@vilminko2019]. The owner table isn't filled in at one meeting. It is negotiated, case by case, and Sun Bakery is one of the cases.

::: exercicio Neide's reply
Valdir asked to wait for the quarter. Write Neide's reply, in up to five sentences. One point for each item:

1. It says what won't wait, and why, with the number.
2. It recognises what he brought in, without asking whether it was on purpose.
3. It separates what she decides from what she doesn't.
4. It says who the other part goes to, and when he can speak.
5. It warns of the effect on his shop **before** it happens.
:::

::: solucao
One that earns 5: "Valdir, the limit can't wait: the two records add up to 9 thousand, and 5 is what was approved. I'm merging the credit part on Friday, and the shop in the interior stays yours to look after, because you opened it, and that will be on record. With 3,200 outstanding, it may get stuck on the next order; call the owner today, and I'll ask Edmilson to look at her case first. Whether a second shop counts as a new customer isn't mine to decide: I've sent the question to Aurora with the 22 cases. She answers on Tuesday, and I've put your name down to be heard before that."

One that earns 1: "It's the rule. Same CNPJ, one record. Complain to the board." The number doesn't appear, and the shop discovers the block at the counter.
:::

And Rita? Neide goes back for coffee. "Whether he did it on purpose, I don't know. I know that the warning let people continue, and that 22 times somebody did. Three were yours." Rita laughs, embarrassed. Two were from the day the system froze, and she hadn't wanted to lose the order.

**One step up.** Aurora opens the list of 22 and recognises her own handwriting. The new-customer bonus is hers, from last year, created to wake up a team that had stalled. It worked. It also started paying per record created, and the system couldn't tell the difference. Whoever runs the place can order the register to be mended every month, for ever, or can change the wording of the target: *new is a CNPJ root that hasn't bought in the last twelve months*. Before signing, a good director asks Neide how long this clean-up takes, and puts the answer on the campaign's bill. It would be 22 records at 3 minutes each, one hour. The calls, the messages and the coffee took three days.

## Asking an artificial intelligence to decide

In tests published in 2025, Ralph Peeters, Aaron Steiner and Christian Bizer asked language models to say whether two descriptions were of the same thing. The best did so with few or no training examples, with results comparable to those of models trained on thousands, and did better when faced with items never seen before [@peeters2025, p. 1].

Three caveats belong in the same sentence. The data was about products and publications, and not Brazilian companies. Without training, the best model's score ranged from 76 to 98, on a scale up to 100, depending on the dataset [@peeters2025, p. 5]. And small changes in the wording of the prompt altered the results of several models a great deal; no single wording is the best for all of them [@peeters2025, p. 1, 2 and 4].

By the theorem of the two boundaries, there is room for this in the **middle** of the ruler: reading doubtful cases, gathering clues, writing a justification and putting the queue in order. The "merge" end required 99.75% certainty. And linking people's records in an outside service means handing personal data to another company: [aula:lgpd] comes before the test.

## When the central register gets in the way

The contrast is fair too. Risto Silvola and colleagues interviewed eight high-tech companies and three expert firms. The challenges that appeared in the abstract were unclear definitions of what master data is, poor quality, badly defined ownership, incoherent practices and integration between applications [@silvola2011]. Four of those five can't be bought. A central register, installed in a place that still doesn't know who answers for each field, is a third place to disagree in.

The conversation about this seldom begins at home. At Serra Clara, it began with a presentation by Tomé, from a consultancy, after a complaint from Edmilson. Forty screens, a "single view of the customer" and 300 thousand a year. The scene, once again, is invented.

Tomé wasn't deceiving anyone. The product does what he showed, and a company with nine systems would have good reasons to buy it. He is paid by project, and the proposal "a table and a better screen" doesn't exist in his catalogue. Edmilson wanted a solution that didn't depend on convincing sales. That was the part of the offer that attracted him most, and the only one no product delivers.

Neide asked a single question, with the list of 38 in her hand: *"show me what the system would do with Sun Bakery"*. Tomé answered honestly: the product would find the two records, propose a merge and wait for a rule saying who wins in each field. The rule, he said, is gathered with the departments in the first twelve weeks.

Twelve weeks of meetings were exactly what nobody wanted to do for free. The decision was to make the owner table first, in house, and to keep the proposal. Edmilson lost the solution that required no conversation. Tomé lost that year's sale and left his phone number. And the company took on a cost that appears in no budget: twelve meetings, with people who would rather not have met.

Neide's question works for any supplier demonstration. Take three cases of your own, among the worst, and ask to see.

Start with the link table. If a year from now there are five systems creating customers, it is the first chapter of the central register, and not wasted work.

# agora
## Five queries before connecting anything

Set aside a morning. Each question fits in a short query in each system, and the answers decide the project.

1. **How many customers have an empty, repeated or invalid CNPJ?** That is the size of Neide's queue.
2. **How many roots have more than one order?** Those are the chains. Here you decide the unit: shop, company or group.
3. **How many records were created in the last twelve months and never bought?** Many are contacts, and a contact needn't go to the ERP.
4. **How many records changed on the same day?** A day with thousands of changes is an import, and that day's change date is worth nothing.
5. **Who created the duplicates, and did the system warn them?** Ask in order to mend the screen and the target, and not to point at someone.

## The one-page sheet

| Item | Serra Clara, filled in |
|---|---|
| For the ERP, a customer is | the CNPJ root that pays |
| For the CRM, a customer is | the shop that buys, linked to a payer |
| When the record crosses from CRM to ERP | at the first order, with the CNPJ checked |
| Who creates in the ERP | the program, if it finds zero records with the root; Neide, otherwise |
| What it does with one record | updates only the fields whose owner is the CRM |
| What it does with two or more | stops, tells Neide and shows the records side by side |
| How it is undone | the link is ended with a date, proof and name |
| Queue deadline | one working day with an open order, five without |
| What we look at every Monday | doubled open links, queue past its deadline, records created despite the warning |

The last row measures three things nobody improves by doing the opposite of what is wanted. "Number of duplicates eliminated", the most common measure, rewards those who merge too much.

## The owner table meeting, in 50 minutes

The four-verb table isn't born by message. Nor does it need a committee. A format that works with four or five people:

1. **Beforehand.** Pick out only the fields on which the two systems disagree today. There are usually fewer than ten. Bring three real records in which each disagreement appears, with the names changed.
2. **First 5 minutes.** Say what the meeting decides and what it doesn't. "Today we choose who changes each field. Commission isn't on the agenda, and anyone with that question will have an answer from such a person, on such a day."
3. **30 minutes.** For each field, one question: *when this value is wrong, who finds out first, and who pays?* Whoever pays is a good candidate for owner. Whoever finds out first needs a way to raise the alarm.
4. **10 minutes.** The fields that two people want to be in charge of. Try splitting them in two. If that doesn't work, write down both names and take it to someone above, with a day fixed.
5. **Last 5.** Each owner reads aloud what they will do when someone points out an error. This is where you find out who accepted the title and not the work.

The person who said nothing at the meeting is usually the one who types. Ask that person, separately and beforehand, which fields they fill with a full stop or with zeros to get past the screen. Their list is worth more than the minutes.

## A screen that prevents half the work

The product usually comes with something ready. In Salesforce, a matching rule says how to compare, and a duplicate rule says what to do when there is a resemblance: warn or block. The standard rules combine exact and approximate comparison, and the documentation warns that one of them, the one for streets, works best with North American data [@sftrailhead]. Test it with Brazilian addresses before trusting it.

Warn or block? It is the theorem of the two boundaries again. With an equal CNPJ, block and offer the record that already exists, with a button saying "it's another shop of this company". It was the absence of that button that made Valdir continue. With a similar name, warn. And, in both cases, record who went ahead and the reason chosen from a short list. Within a month, the reasons show what the screen lacks.

## How far to trust after looking at 100 pairs

The program merged 3 thousand pairs on its own. You drew 100 at random, checked them against documents and found no error. What can you say? Not "zero errors".

If the true error rate were $e$, the chance of 100 random pairs all coming out clean would be $(1-e)^{100}$. Ask which rate would still be compatible with that 5% of the time: $(1-e)^{100} = 0.05$ gives $e \approx 3\%$. So, with 95% confidence, the rate is **up to 3%**. In 3 thousand pairs, up to about 90 may be wrong, with the whole sample clean.

The shortcut is to divide 3 by the sample size. With 300 checked and no error, the ceiling falls to 1%. To claim 0.1%, you would have to check about 3 thousand, that is, all of them.

The sum has two uses. It shows whether the promise fits: the program's boundary of 99.75% asks for an error below 0.25%, and 100 clean pairs don't prove that. And it says where to spend the checking. Draw more from the links that move money and fewer from those that only change a phone number. Ask two people to judge without seeing the program's decision. When they disagree with each other, you have found a case that **no** rule will settle with those fields.

## Exercises

::: exercicio 1. Which of the four?
Say whether each sentence is about matching, linking, merging or being in charge:

a) "The phone in the ERP is out of date, but I can't change it."
b) "Is this the same bakery that changed its name?"
c) "The system already knew it was the same one, and asked again."
d) "There is a limit of 7 thousand that nobody approved."
:::

::: solucao
a) Being in charge: a permission is missing, or an owner is. b) Matching. c) Linking: the decision was made and wasn't stored. d) Merging: probably an average or a sum of values from different records. If you marked "being in charge" for d), that also makes sense as a cause: someone let the program decide a field that belongs to Edmilson.
:::

::: exercicio 2. How many pairs?
A register has 20 thousand records. a) How many pairs are there to compare? b) With blocks of 50 records on average, all the same size, how many are left? c) A coincidence that happens in 1 in every 10 million different pairs would appear how many times in a)?
:::

::: solucao
a) $20000 \times 19999 / 2 = 199{,}990{,}000$. b) There are 400 blocks with $50 \times 49 / 2 = 1{,}225$ pairs: 490 thousand, or 0.25% of the total. c) About 20 times. "One in ten million" looks like proof, and in 20 thousand records it still misleads twenty times.
:::

::: exercicio 3. Move the boundaries
Edmilson says that a wrong merge costs 2,000, leaving a duplicate costs 40 and reviewing costs 5. a) Find the boundaries. b) Where should a pair with a 10% chance go? c) What happens if the cost of reviewing rises to 40, because the queue is full?
:::

::: solucao
a) $R/D = 5/40 = 12.5\%$ and $1 - R/E = 99.75\%$. b) Separate: 10% is below 12.5%. c) $R/D = 1$: the sum $R/D + R/E$ goes above 1, and reviewing stops being the best choice in every case. Between the other two, merging pays when $(1-p) \times 2000 < p \times 40$, or $p > 98.04\%$. The full queue changed the rule without anyone deciding it. That is why the cost of Neide's time belongs in the meeting.
:::

::: exercicio 4. The rule that depends on the order
A team proposes: "if the phone numbers differ, the one with more digits stays; if it's a tie, the one that was already there stays". Is the rule stable? Show it with an example, and mend it.
:::

::: solucao
No. With `3333-1111` and `3333-2222`, tied, the result is whichever came first: swapping the order changes the answer, and the theorem's second equality fails. The repair: break the tie by something that belongs to the value, and not to its arrival, such as the date of confirmation with the customer and, as a last resort, alphabetical order. Better still: keep both, with the origin of each. A phone number is a list, and the union of lists satisfies all three equalities.
:::

::: exercicio 5. The field that agreed with itself
A fictional musical instrument workshop wants to tell its new CRM the "discount band" of each music school. The band is in the ERP and in the old CRM, and the two match for 100% of the 640 customers. The manager concludes: "it's right, you can copy it". In conversation, someone mentions that the band comes out of a spreadsheet, at every change of term, and is pasted into both.

a) What does the 100% prove? b) Which question should come before "which system has the data"? c) What would you take to the new CRM?
:::

::: solucao
a) That the pasting worked. Both values were born from the same spreadsheet; the agreement between them says nothing about whether the band is right. b) **Who wrote it, and from what?** c) The data that makes up the band, such as the term's purchases and the number of pupils, and the written rule, so as to calculate it in the right place. The pasted band goes with a label, "imported on such a date", or doesn't go. If nobody can redo the sum for 20 customers drawn at random, stop: there is no master data there, there is a custom. The author's practice is to mark, field by field, who **writes** the value before deciding who is in charge of it. [aula:fonteverdade] explains why two equal numbers may be only one.
:::

## Qualifying question: two co-operatives, one register

::: exercicio 6. The merger of the coffee co-operatives
Two fictional co-operatives have joined. Alta has an ERP with 9 thousand customers, all with a checked CNPJ or CPF, the number that identifies a person. Baixa has 6 thousand, 30% without a document, and a CRM that the sales team loves. The data:

- A sample of 300 pairs with the same name and town across the two databases was reviewed: 210 were the same customer.
- 400 of Baixa's customers are farmers, private individuals, with credit based on trust and no paperwork.
- The board wants "a single database by harvest", in 90 days.
- There is one person to review, Noel, from Baixa, who knows the farmers by name. He reviews 50 cases a day.
- Alta's system requires a document to create a customer.

Write up to one page: what to match first, and by which rule; what to do with those who have no document; what is Noel's decision and what isn't; what number to promise the board.
:::

::: solucao
More than one answer can be defended. Good ones usually have the following.

**The sample.** 210 out of 300 is 70%. An equal name and town do **not** authorise a merge: three in every ten pairs would be two people on one record. Nor do they authorise throwing the pairs away. It is a key for forming the queue. Anyone who read the 70% as "high confidence" and merged automatically fails the question.

**Order.** First Baixa's 4,200 with documents: they match by checked CNPJ or CPF, without Noel, and whatever yields two or more stops. Then the 1,800 without documents. At 50 a day, that is 36 working days if all of them go to the queue, and they fit in the 90 calendar days, with little slack and a single person. Start with those who have open credit and those who buy at harvest.

**The farmers with no paperwork.** Demanding documents overnight cuts off the credit of 400 people on the eve of the harvest. Alta's system was designed for another kind of customer, and its rule isn't neutral. Defensible ways out: a provisional record, with a limit equal to today's, someone responsible and a deadline; and going out to the farmer to register them, instead of waiting for them to come.

**Noel.** He decides whether two records are the same person, and records the proof. He doesn't decide the limit. And he is a risk: what he knows isn't written down anywhere. The first week should be spent with someone beside him, taking notes. It is personal data, so what is noted needs a purpose, and [aula:lgpd] helps you choose what to leave out.

**The promise.** "A single database in 90 days" can be met by merging badly. Promise: 100% of customers with a harvest order linked, with proof; zero credit cut for lack of paperwork; and the list of what was left for later, with a date.

**Marking, from 0 to 10.** Three points for the right use of the 70%; two for the order with the queue sum; two for farmers treated as customers, and not as dirt in the data; two for separating what belongs to Noel; one for a promise that can't be met by merging too much.
:::

## A small piece of research

**Question.** In companies that sell to other companies, what share of duplicate records was created **after** a system warning, and does that change when the new-customer target changes?

**Method.** Three or four companies that keep a log of the warnings. For each confirmed duplicate: was there a warning? Who went ahead, in which week of the quarter, with which target in force? Compare the months before and after a change of target, if there was one.

**Threats.** Companies change the target and the screen at the same time. A duplicate is only "confirmed" if someone found it, and people search more where they already have suspicions. And the research must not become a list of culprits: publish by large team, never by person.

# lembrar
## What is firm and what is agreement

**Proven here, with the assumptions in view:** where the boundaries between separating, reviewing and merging lie, given three costs; and which properties make the result independent of the order.

**Measured by other people:** how misleading it is to match by name and date in one country; how much is lost with a single blocking key in one Brazilian database; how many living records the rule "the most recent stays" would end in a voter register. For company registers, we didn't find an equivalent open measurement in this search.

**A choice, and not a discovery:** what counts as one customer, who is in charge of each field, what a mistake is worth. No algorithm answers this, and every algorithm depends on it.

## The debate: mend the register or live with the doubt?

::: debate A golden record or a group with a probability?
**The business tradition** wants a single, correct record, the "golden record". Systems need one value to issue the invoice. The answer "maybe" doesn't fit in a field.

**The statistical tradition** replies that the matching decision has error in it, and that hiding the error contaminates everything that comes afterwards. Binette and Steorts argue for carrying the uncertainty through to the final analysis, and recall that evaluating these methods outside toy datasets is still hard [@binette2022, p. 7 and 28].

Both fit in the same house, at different tables. The invoice needs a CNPJ. The report on "how many customers we have" can say *between 7,400 and 7,700*, and is more honest that way. The mistake is issuing an invoice with a "maybe", or taking a round number to the board without saying how many records were in the queue.
:::

## Open questions

::: aberto How to know whether you matched well, without knowing the answer
To measure accuracy, you need pairs already judged, and judging is expensive. Araújo reduced the work and didn't beat the method used for comparison [@araujo2019, p. 64]. Binette and Steorts treat the collection of unbiased judgements as a field of research in itself [@binette2022, p. 28]. A path for your company: draw 100 pairs a month, from the ruler's three bands, and ask two people to judge without seeing the program's mark.
:::

::: aberto Linking without intruding
The same authors write that matching records runs against privacy by its nature, because it joins what was separate [@binette2022, p. 29]. For companies the risk is smaller. For the farmer, the self-employed professional and the contact with a name and a mobile number, it is the same as for any person. A simple criterion for saying when **not** to link is the right decision is still missing.
:::

::: aberto The effect of the target on the register
It is known that incentives change what salespeople do with what they know [@kim2018, p. 6]. We didn't find a measurement of how much duplication is born from targets, and not from mistakes. The research proposed in the previous part starts there.
:::

## What would make this lesson change its advice

If one day there were a reliable identifier, filled in on every record and checked at the source, the sum of evidence would lose importance, and the owner table would remain.

If your company has many systems creating customers, with departments that already agree on who answers for what, the central register starts to be worth its price.

And if the same person looks after credit and sales, half of the owner table is ceremony. In a company of five people, a single list, well looked after, beats every architecture in this lesson.

## To take with you

- Ask first: the same **what**? Shop, company, whoever pays or whoever decides.
- Coincidence isn't proof. The larger the register, the less it is worth.
- "I don't know" is an answer, as long as it has a queue, a deadline and an owner.
- Keep the link with proof and date, and never delete the old one.
- Two owners in one field are usually two fields.
- When the duplicate insists on coming back, read the target of whoever creates it.
