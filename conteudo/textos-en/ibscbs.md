# ideia
## A tax rule answers two questions that start with "when"
The first pass ended with two dates: since when the rule applies, and since when you knew about it. Seen up close, the two dates form a plane. On one axis is the day of the event, for example the delivery of a bag of cement. On the other is the day on which somebody did the sum. The same delivery gets different answers depending on the day you ask, and none of them needs to be wrong.

The database field has studied this for decades and has named the axes. **Valid time** says when something is true in the world. **Transaction time** says when the database came to know it. A table with both is **bitemporal**. Krishna Kulkarni and Jan-Eike Michels, from IBM, show the version that entered the SQL standard in 2011. Their example is an employee who changes her name on marriage: the wedding has one date, and the change in the records has another [@kulkarni2012, p. 41].

::: definicao The bitemporal record of a tax
For one tax, call $H$ the set of stored versions. Each version is a pair $(k, P_k)$: $k$ is the instant at which it was recorded, and $P_k$ is the list of periods with their mode and rate. For an instant $s$, let $k^*(s)$ be the largest $k \le s$. The answer for an event on day $d$, with what was known up to $s$, is

$$ R(d, s) = P_{k^*(s)}(d) $$
:::

The definition chooses to store the **whole list** at every change, and not the row that changed. It takes a little more space and spares you a thankless job: finding out which rows lived together on a given day. A decision that touches January, February and March becomes one new version, complete, with a single source.

```svg alt="A plane with the day of the event across and the day it is known going up. At the bottom, a band with no rate; in the middle, charge 10.4% all year; at the top, January and February shown and charged from March onwards" legenda="Pick a column, for example 20 January, and go up. The event is the same. The answer goes from charge with no rate to charge 10.4%, and then to show only. That climb is what is lost when somebody updates the rule in place. Not to scale."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="22" text-anchor="start" font-size="15" fill="#a9b7c6">day it is known</text><text x="12" y="76" text-anchor="start" font-size="15" fill="#34d399" font-weight="700">21 Dec</text><text x="12" y="154" text-anchor="start" font-size="15" fill="#6aaeff" font-weight="700">11 Dec</text><text x="12" y="232" text-anchor="start" font-size="15" fill="#a9b7c6" font-weight="700">Jan 2025</text><rect x="92" y="36" width="126" height="70" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="173" y="66" text-anchor="middle" font-size="15" fill="#e6edf3">show</text><text x="173" y="88" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10.4%</text><rect x="222" y="36" width="166" height="70" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="305" y="66" text-anchor="middle" font-size="15" fill="#e6edf3">charge</text><text x="305" y="88" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10.4%</text><rect x="92" y="114" width="296" height="70" rx="6" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="290" y="144" text-anchor="middle" font-size="15" fill="#e6edf3">charge</text><text x="290" y="166" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">10.4%</text><rect x="92" y="192" width="296" height="70" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2.5"/><text x="290" y="222" text-anchor="middle" font-size="15" fill="#e6edf3">charge</text><text x="290" y="244" text-anchor="middle" font-size="15" fill="#e6edf3">rate not set</text><path d="M124 268V44" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><text x="124" y="286" text-anchor="middle" font-size="15" fill="#facc15">20 Jan</text><text x="222" y="286" text-anchor="middle" font-size="15" fill="#a9b7c6">1 Mar</text><text x="384" y="286" text-anchor="end" font-size="15" fill="#a9b7c6">Dec 2027</text><text x="240" y="314" text-anchor="middle" font-size="15" fill="#a9b7c6">day of the event</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M124 262V44"/></circle></svg>
```

## The same delivery had three answers in four weeks
The case of the 2027 CBS is a rare example, because the changes all arrived close to the deadline. Everything below was read on 30 December 2026.

- **16 January 2025.** Complementary Law 214 says that the 2027 CBS will have the rate set for the federal level, minus 0.1 points [@lc214, art. 347]. The number does not exist yet. It depends on a calculation by the federal audit court, the Tribunal de Contas da União, and on a Senate resolution [@lc214, art. 349].
- **11 December 2026.** The official gazette publishes the Senate resolution that sets 10.5% [@res61]. With the cut, 10.4%. The audit court had worked out 11.3468% [@conjur2026].
- **18 December.** The full bench of the STF, the Supreme Federal Court, refuses the postponement by 7 votes to 3 and keeps 1 January [@conjur2026].
- **21 December.** The reporting judge approves a settlement between the government and the business confederations. Charging moves to 1 March. On the same day, the ruling that would confirm the approval is sent to an in-person sitting with no date [@agenciabrasil2026].
- **24 December.** The federal tax authority and the body that runs the IBS publish guidance: until 28 February, PIS and Cofins carry on, and the new taxes appear on the invoice as a test [@comunicado2026].

Between the decision of the 18th and the one of the 21st there are three days, one a Saturday and one a Sunday. Whoever took the first as the end of the story was right for a weekend.

Notice also what did **not** change. The rate stayed at 10.4%. The mode changed: what was going to be charged is now only shown. A system with nothing but a rate column would have nowhere to write the news.

## The law has more clocks than the table
"Since when it applies" still hides at least three dates. A law is **published** on one day, **enters into force** on another and **takes effect** on a third, sometimes a different one for each article. Complementary Law 214 does this in one go: it enters into force on publication and spreads its effects over groups of articles, from 2025 to 2033 [@lc214, art. 544].

Logic reached the same conclusion by another road. Guido Governatori and Antonino Rotolo propose two timelines: one inside each version of the legal system, and another that follows how the system itself changes [@governatori2009]. They needed both to tell apart two acts that conversation mixes up:

- to **repeal** is to remove the rule from then on;
- to **annul** is to treat it as if it had not produced certain effects, reaching back into the past.

With a single date, the two acts look alike in the table. With two, the difference shows: a repeal changes the answer for future events; an annulment changes the answer for old events, seen from today, and preserves the answer given yesterday. We read the abstract of this paper, not the proofs.

For the ERP, then, a rule row needs four dates, and each has an owner:

| Date | Question | Who sets it |
|---|---|---|
| Publication | When did the text come out? | The official gazette, the court |
| Start and end of validity | Which events does it apply to? | The rule itself, read by the person responsible for tax |
| Recording | When did it enter the system? | The clock of the machine, and nobody else |
| Approval | When did calculations start to use it? | Whoever approves the change |

The third looks like red tape. The section "Line by line" proves that, without it, the promise to explain the past is false.

## The law itself orders you to look back
Keeping the history is something the calculation demands, and not a taste of people who design databases. The Código Tributário Nacional, the Brazilian tax code of 1966, says that the assessment, the act of formally working out the tax, refers to the date of the taxable event and follows the law in force on that day, even if it was changed or repealed afterwards [@ctn, art. 144]. Whoever audits a 2027 sale in 2030 will ask for the 2027 rule.

The new law repeats the idea in cases from the shop counter:

| Situation | Date that picks the rate | Where it is |
|---|---|---|
| Ordinary sale | that of the supply | [@lc214, art. 10] |
| Purchase by direct public administration, in certain cases | that of the payment | [@lc214, art. 10, § 2º] |
| Payment before delivery | that of the invoice for the payment or that of the payment, whichever comes first, and a settling-up on delivery | [@lc214, art. 10, § 4º] |
| Return or cancellation | that of the original operation | [@lc214, art. 17] |

The last row brings down the idea of deleting an expired rule. In April somebody returns a tap bought in another period. The system needs the rate of the purchase, not the one of April.

There are exceptions in which a new law reaches the past, such as one that stops treating an act as an offence, if it has not been finally judged [@ctn, art. 106]. Deciding whether a case fits there is a job for the person responsible for tax. The role of the system is to be able to calculate with either law and to say which one it used.

## Neighbours that look like the same thing
- **A dimension that changes over time**, in [aula:scd]: it keeps what the shop or the customer was like in each period. It usually has a single axis, and answers reports well. It fails when the question is "what did we know on that day".
- **Version control of the code**, with `git`: it keeps when the text changed, not which events the rule applies to. If the date is inside the program, the history exists and does not answer a query.
- **An audit trail**: it says who changed what. It helps an investigation and does not calculate.
- **A change freeze**: it protects the program at a bad time of year. The law is not a party to that agreement.

The electronic invoice and the digital books use these rules and have lessons of their own: [aula:nfe] and [aula:sped]. The subject here is what lies behind them: the rule, time, and the life of two tax systems side by side.

# imagine
## What the posters teach and what they hide
**Where they are right.** The posters keep the date of the timetable apart from the date of the notice. And nobody tears down the old one. Whoever complains about the bus missed the day before can prove what was on the wall.

**Where they mislead.** At the bus stop, the wrong poster costs a wait, and the next bus solves it. In tax, a sum done from the wrong poster travels on: it enters the invoice, the price, the credit of the buyer and the books. Correcting the wall does not correct what has already left it.

**What they hide.** The wall does not say who does the pasting. The bus company rules the timetable and rules the notice. At Casa do Prumo, nobody rules the law, and several people can touch the table. The question missing from the picture is: who holds the paste, who checks the poster, and who explains it to the passenger?

There is also a passenger who never reads the poster. Lia works at the till in shop 9. In January, the invoice shows a line of CBS that the customer does not pay. "So why is it here?" The right answer takes twenty seconds, with a queue. The design of the system decides whether she has that answer in print, on the screen, or nowhere.

# preveja
## Three predictions that fail with experienced people
**"If the law changed, the text of the law changed."** That is reasonable, and false in this case. On 30 December 2026, the text of Complementary Law 214 on the portal of the Chamber of Deputies carries the changes made by another law in January. And it still says that the old rules are repealed from 1 January 2027 [@lc214, art. 542], and that the turn of the year divides one system from the other [@lc214, art. 408]. The postponement came from a court decision. Whoever reads the law alone, complete and up to date, arrives at the wrong date.

**"The Constitution, at least, stays put."** It moved in December. The article that organises the change in 2027 carries wording from Constitutional Amendment 143, of 2026 [@adct, art. 126]. A table filled in during November with a citation of that article already points to a text that is no longer the same. That is why the row keeps the source **and the date on which it was read**.

**"The official text on the internet is current."** Max Prior and colleagues, at the Technical University of Munich, measured this in Germany. They linked 1,776 amendments, in four federal laws, to dated copies of the portal that publishes the consolidated text. In at least 578 cases, or 32.5%, the portal still showed the old text after the change had taken effect. In the income tax law it was 52.5%. The median delay lay between 3 and 7 days [@prior2026, p. 6].

The study has limits that the authors state: these are four laws from one country, and the portal warns that it is not the authoritative source. You cannot carry the number over to Brazil. You can carry the question: when you say "I read it in the law", did you read the gazette, the consolidated text or a summary by someone else? The work came out in December 2026, with no peer review that we could find.

::: limite What this does to an AI assistant
An assistant that consults the consolidated text and answers "the CBS is charged from 1 January" has read an incomplete source correctly. Always ask for the date of the version and the type of act. Prior and colleagues also tested language models for applying the amendments to the text: their main arrangement got 56.4% of the units exactly right, and they conclude that human review is still needed [@prior2026, p. 7-8].
:::

## The costliest mistake is to predict a single row
Put the question "what is the rate in February?" to a team. Most people look for **one** number. The right question returns a list: PIS and Cofins charged, CBS shown, IBS shown, ICMS charged or ISS, as the case may be. The defect starts in the signature of the function: whoever writes `rate(day)` has already promised that the answer is a number.

Another poor prediction is that a word such as "final" closes the matter. The guidance of 24 December calls the date of 1 March definitive and not open to extension, and the same note says that the settlement still has to go to the full court [@comunicado2026]. Both sentences are true at once: one states the intention of those who signed, the other the standing of the act. The system stores the second.

# rodar
## The grid: three event days, three days of knowledge
The program below puts the definition to work. Each version keeps the complete list of CBS periods, the source and the day on which Casa do Prumo recorded it. Rates are in tenths of a point (104 is 10.4%) so as not to depend on decimals. The sources are the real ones, read on 30 December 2026. The day of recording follows the publication or the decision, to keep the sum short.

```python rodar
versions = {
    "2025-01-16": (
        "Complementary Law 214",
        [
            ("2026-01-01", "2026-12-31", "show", 9),
            ("2027-01-01", "2027-12-31", "charge", None),
        ],
    ),
    "2026-12-11": (
        "Senate Resolution 61",
        [
            ("2026-01-01", "2026-12-31", "show", 9),
            ("2027-01-01", "2027-12-31", "charge", 104),
        ],
    ),
    "2026-12-21": (
        "settlement approved at the STF",
        [
            ("2026-01-01", "2026-12-31", "show", 9),
            ("2027-01-01", "2027-02-28", "show", 104),
            ("2027-03-01", "2027-12-31", "charge", 104),
        ],
    ),
}


def rule(event, knowing_up_to):
    known = [k for k in versions if k <= knowing_up_to]
    if not known:
        return "no version known"
    source, periods = versions[max(known)]
    for start, end, mode, tenths in periods:
        if start <= event <= end:
            if tenths is None:
                return f"{mode}, rate not set yet"
            return f"{mode} {tenths / 10:.1f}%"
    return "no rule for the day"


for knowing in ["2026-11-30", "2026-12-15", "2026-12-27"]:
    print("knowing up to", knowing)
    for event in ["2026-12-30", "2027-01-20", "2027-03-05"]:
        print("   event on", event, "->", rule(event, knowing))
```

Read the middle row of each block: the delivery of 20 January. In November, the system knows that there will be a charge and admits that it does not have the rate. **"Rate not set yet" is an answer**, and much better than zero. Zero would enter a commercial quote without a sound.

The event of 30 December 2026 gets the same answer in all three blocks. A very good sign: a new version should not touch a period that it does not discuss. That is worth an automatic test: before approving a version, compare the old answer and the new one for a list of dates, and show the person **only what changed**. In the case of the settlement, the list would have one sentence: "from 1 January to 28 February 2027, from charge to show". That is the sentence somebody signs.

## Two engines, one sale, and a link nobody drew
The design of the first pass has the old system and the new one reading the same sale and writing separate results. That is a good start. One link is missing, and today it is in dispute.

IBS and CBS are calculated **on top**: the tax is added to the price and does not enter its own base. Until the end of 2032, their base also leaves out ICMS, ISS, PIS and Cofins [@lc214, art. 12, § 2º]. ICMS is calculated **from inside**: it is part of its own base. And the reverse question was left without an express answer in the law: do IBS and CBS enter the ICMS base?

- The tax department of the state of São Paulo answered yes, **when they are effectively due** [@sp40123].
- The state of Espírito Santo answered yes, from 2027, and gave a worked example [@es770].
- Elba Oliveira, in a dissertation at the Universidade Federal do Ceará, argues that including them goes against the full credit for tax paid earlier that the reform promised [@oliveira2026, p. 158].
- There are court decisions both ways, and a bill in Congress to exclude them. We do not know how it ends.

The program repeats the Espírito Santo example, with goods worth 200 reais and ICMS at 17%, and changes one thing at a time.

```python rodar
from decimal import Decimal as D, ROUND_HALF_UP


def cents(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


def invoice(goods, cbs, ibs, icms, included):
    new = cents(goods * cbs) + cents(goods * ibs)
    inside = goods + (new if included else 0)
    base = cents(inside / (1 - icms))
    return new, base, cents(base * icms)


cases = [
    ("ES opinion, 11.2%, included", "0.112", True),
    ("Senate, 10.4%, included", "0.104", True),
    ("Senate, 10.4%, not included", "0.104", False),
]
for name, cbs, included in cases:
    new, base, tax = invoice(D("200"), D(cbs), D("0.001"), D("0.17"), included)
    print(name)
    print(
        "   IBS and CBS:",
        new,
        "| ICMS base:",
        base,
        "| ICMS:",
        tax,
    )
```

The first case matches the official opinion: a base of 268.19 and ICMS of 45.59. The opinion is dated 23 November and uses a reference rate of 11.3%, the number the audit court had proposed, minus 0.1 points. The December resolution set another rate. The official example grew old in 18 days, and nobody made a mistake: it was the right answer for what was known in November.

Now compare the second and the third: 45.27 against 40.96. That is a difference of **4.31 reais** of ICMS on a sale of 200, because of an interpretation. And the mode comes back on stage. In January and February the CBS is shown, not charged. By the São Paulo wording, it is not yet due, and the sum would be the one in the third case. That reading is ours; check it with the person responsible for tax. For the design, the consequence is firm: **the engine of the old system needs to read the mode of the new one**. "Separate results" does not mean calculations with no link.

```svg alt="One sale feeds two engines. The new one produces CBS and IBS with a mode, charge or show. A yellow arrow takes that result to the old engine, which works out the ICMS. Both write to separate places" legenda="Follow the sale to both sides. The yellow arrow in the middle is the link missing from many drawings: ICMS may depend on the new result and on its mode. The position of each state decides whether the arrow holds."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="130" y="12" width="140" height="42" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="39" text-anchor="middle" font-size="15" fill="#e6edf3" font-weight="700">one sale</text><path d="M160 54L96 92M240 54L304 92" stroke="#94a3b8" stroke-width="2.5"/><rect x="12" y="96" width="156" height="66" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="90" y="122" text-anchor="middle" font-size="15" fill="#34d399" font-weight="700">new engine</text><text x="90" y="146" text-anchor="middle" font-size="15" fill="#e6edf3">CBS and IBS</text><rect x="232" y="96" width="156" height="66" rx="8" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="310" y="122" text-anchor="middle" font-size="15" fill="#6aaeff" font-weight="700">old engine</text><text x="310" y="146" text-anchor="middle" font-size="15" fill="#e6edf3">ICMS, PIS, Cofins</text><path d="M168 129H220" stroke="#facc15" stroke-width="3"/><path d="M218 122l14 7-14 7z" fill="#facc15"/><path d="M200 135V182" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="84" y="182" width="232" height="50" rx="6" fill="#332c12" stroke="#facc15" stroke-width="1.5"/><text x="200" y="202" text-anchor="middle" font-size="15" fill="#facc15">amount + mode:</text><text x="200" y="222" text-anchor="middle" font-size="15" fill="#e6edf3">charge or show</text><path d="M40 162V252M360 162V252" stroke="#94a3b8" stroke-width="2.5"/><rect x="12" y="254" width="156" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="90" y="278" text-anchor="middle" font-size="15" fill="#e6edf3">new result</text><rect x="232" y="254" width="156" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="310" y="278" text-anchor="middle" font-size="15" fill="#e6edf3">old result</text><text x="200" y="318" text-anchor="middle" font-size="15" fill="#a9b7c6">two results, one dependency</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.2s" repeatCount="indefinite" path="M170 129H222"/></circle></svg>
```

And that changes the table. The ICMS rule no longer has a date alone: it now has **the state, the position followed and the document that supports it**. A company with a court order of its own calculates one way, and the company next door, without an order, another. If the order falls, the row of that company gains a new version, and the others do not.

## How many systems are "two systems"?
The expression suggests an old one, a new one and a day of change. The Constitution and the law describe something else. The table sums up the situation read on 30 December 2026, for CBS, IBS, PIS, Cofins, ICMS and ISS. It leaves out IPI (the federal tax on manufactured goods), the new selective tax, special regimes and the simplified regime for small firms.

| Period | What is charged | What appears as a test | Source |
|---|---|---|---|
| 2026 | PIS, Cofins, ICMS, ISS | CBS 0.9% and IBS 0.1%, with no payment for those who meet the obligations | [@lc214, art. 343, 346 and 348] |
| January and February 2027 | the same | CBS 10.4% and IBS 0.1% | [@comunicado2026] |
| March to December 2027 | CBS 10.4%, IBS 0.1%, ICMS, ISS | nothing | [@comunicado2026; @res61] |
| 2028 | CBS to be set, IBS 0.1%, ICMS, ISS | nothing | [@adct, art. 127 and 130] |
| 2029 | CBS and IBS to be set; ICMS and ISS at 9/10 | nothing | [@adct, art. 128] |
| 2030 | the same, at 8/10 | nothing | [@adct, art. 128] |
| 2031 | the same, at 7/10 | nothing | [@adct, art. 128] |
| 2032 | the same, at 6/10 | nothing | [@adct, art. 128] |
| 2033 onwards | CBS and IBS | nothing | [@adct, art. 129] |

That makes **nine periods and eight turning points**. From 2029 to 2032 the reform changes its proportions every year, and in each year the reference rates are set again [@adct, art. 130]. Whoever builds a project for March 2027 and disbands the team in April will hire it back in 2028.

The test bill grows with that. For each period, three minimum operations: an ordinary sale, a return of a sale made in the previous period, and an advance payment with delivery in the next period. That is 27 combinations before you mention product, municipality or tax regime of the company; minus two that fall off the ends of the table. Nobody tests that by hand over a weekend in December.

## The turn has an hour, and the country has more than one
"From 28 February to 1 March" looks like an instant. For a system, it is several questions.

**Midnight where?** Brazil has more than one time zone. A delivery recorded at 23:30 in the state of Acre happens when the server, on Brasília time, already shows 1:30 on the following day. If the program uses the clock of the server, that sale changes period. Store the instant with its zone and work out the date at the place of the event. Which place and which date count for the rule is a question for the tax team, in writing.

**Which event?** The order came in on the 26th, the invoice went out on the 27th, the lorry delivered on the 1st. Three dates in the same sale, and only one picks the rule. The path from one document to the next belongs to [aula:pontaponta]. What matters here is that the function receives the date with a name, `supply_date`, and never `date`.

**What was already halfway?** Returns, contingency invoices and advance payments cross the line. They deserve a queue of their own in the first week, with somebody watching.

The preparation fits into one night of rehearsal. Run the real sales of the last week with the date changed, in a test environment, and compare with the result of today, row by row. It is the parallel run of [aula:sombra]. Expected differences gain a written reason. A difference with no reason stops the changeover.

Prepare also for what does not depend on you. In the official timetable, updated on 24 December, the service invoice for digital platforms is mandatory from 1 March, and on the 30th its layout was listed as **not published** [@cronograma2026]. Whoever depends on that document has a date and no format. The most you can do is get ready whatever comes before it, name the person who will look at the page every week, and tell the directors now.

## The third participant receives the money
Until now there were two systems doing sums. The reform brings a third into the conversation: the payment service provider. In **split payment**, the bank or the card acquirer sets the tax aside at the moment the money changes hands and passes on only the rest to the seller [@lc214, art. 31]. Before releasing the amount, it checks how much of the debt has already been settled [@lc214, art. 32].

For the design, this changes three things:

- **The tax amount becomes a contract between systems.** A 10 cent mistake on the invoice stops being an internal matter: another company will set that amount aside.
- **A sale in instalments carries the rule for months.** The split is proportional, in each instalment [@lc214, art. 34]. The September instalment needs to find the version used in March.
- **Cash shrinks before the end of the month.** Whoever used the tax money until the payment date loses that breathing space. The warning is for the treasury, and it is up to architecture to give it early.

On 24 December, the official guidance said that split payment was not yet fully available at financial institutions [@comunicado2026]. It is one more validity row, this time with no start date. Leave room for it in the table and do not promise the day.

## How much notice does the law promise? That number is a requirement
A systems team is used to receiving the date and asking for more time. It is worth reading first how much notice the rule itself guarantees, because that is the time the company has to fit into.

For the reference rate, the law draws up a calendar. The audit court sends the calculation to the Senate by 15 September, and the Senate sets the rate by 31 October of the previous year. The rule that gives 90 days between a new law and the charge is set aside here [@lc214, art. 349, § 1º]. By the calendar, there would be two months of notice. In 2026, the resolution came out on 11 December: **21 days**. The judge who voted for the postponement used that interval as an argument, and the majority held that the duty to set the rate in the previous year protected taxpayers enough [@conjur2026].

The law even foresaw a delay. If the Senate goes past 22 December, the rate worked out by the audit court applies. The Senate rate, when it comes, starts only in the second month after that [@lc214, art. 349, § 2º]. Read this as system design: the rule has a **fallback plan with a date of its own**. In November 2026, the table at Casa do Prumo should have held two futures. One with the Senate rate, without a number. Another with 11.3468% minus 0.1 points, marked as a reserve, which would come into play by itself on 23 December.

Three requirements follow that no meeting wrote down:

- to change rate and mode in **less than 21 days**, counting festivities and holidays; in the case of the 21st, in hours;
- to accept a version in a "reserve" state, which enters no calculation and is visible to whoever plans;
- to alert a person when a date foreseen in law goes by without the expected act. On 1 November, the silence of the Senate was already news.

Notice time also measures fairness. Twenty-one days are enough for a chain with a tax team and a support contract. For the sand supplier, with one accountant shared among sixty clients, it is almost nothing.

## Prepare for which future? A sum about waiting
After the 21st, Casa do Prumo had three paths. Prepare the ERP for **March only**. **Wait** for the full court. Or build the **table switch**, which accepts any date. And three futures: March is confirmed; the court sets a new date; or the settlement falls and charging counts from January again.

The costs below are invented, in thousands of reais, and add up work, corrected invoices and delay. So are the chances: each line is the belief of one person at the table.

```python rodar
costs = {
    "March only": {"March": 60, "new date": 150, "back": 210},
    "wait": {"March": 190, "new date": 70, "back": 230},
    "table switch": {"March": 85, "new date": 90, "back": 95},
}


def expected(plan, chances):
    return sum(costs[plan][f] * p for f, p in chances.items()) / 100


for chances in [
    {"March": 90, "new date": 8, "back": 2},
    {"March": 70, "new date": 25, "back": 5},
    {"March": 30, "new date": 65, "back": 5},
    {"March": 5, "new date": 95, "back": 0},
]:
    sums = {p: expected(p, chances) for p in costs}
    best = min(sums, key=sums.get)
    print(list(chances.values()), sums, "->", best)

futures = ["March", "new date", "back"]
lowest = {f: min(c[f] for c in costs.values()) for f in futures}
for plan, c in costs.items():
    print(
        "largest regret,",
        plan,
        ":",
        max(c[f] - lowest[f] for f in futures),
    )
```

With 90% certainty about March, the switch is waste, and the person who says "do the plain thing now" is right. With 95% certainty about a new date, waiting wins. In the middle, the switch wins. What is interesting is the size of the middle. Suppose that a return to January has no chance, and call $q$ the chance of a new date. The switch beats "March only" when

$$ 85 + 5q < 60 + 90q \iff q > \frac{25}{85} \approx 0.29 $$

and beats "wait" when $85 + 5q < 190 - 120q$, that is, $q < 0.84$. The quarrel in the meeting changes shape: instead of "will it change or not?", it becomes "do you think the chance of a change is above three in ten?". Two people can disagree about the chance and agree on the plan.

The last three lines do without the chances. The **largest regret** is how much each plan loses, in the worst future, against somebody who had guessed right. The switch loses 25 at most. The other two go above 100. Whoever refuses to bet on a court can decide that way, knowing that they are paying for insurance.

### What economics says about waiting
Ben Bernanke showed in 1983 why waiting can be sensible: if an investment cannot be undone and information is still on its way, you invest now only when the cost of delay exceeds the value of what you are going to learn [@bernanke1983]. Kevin Hassett and Gilbert Metcalf found an important limit. When the uncertainty of tax policy comes in **jumps**, and not as a continuous wobble, more uncertainty can even bring investment forward [@hassett1999]. A date set by a court looks more like a jump than a wobble. We read the abstracts of both papers. They deal with investing in capital, not with adjusting an ERP: the bridge is ours.

What the sum does not show is who pays each column. If the cost of waiting falls on the shop, in invoices corrected one by one, and the cost of the switch falls on the technology budget, the spreadsheet adds them up and the meeting does not. Write the name of the department next to each number.

# linhas
## Why nobody may move the recording date back
The promise of this lesson is a strong one: any old calculation can be explained. It depends on a condition, and both sides can be proved.

::: teorema Adding at the end preserves the past
Let $H$ be a set of versions and $H'$ the set obtained by adding versions recorded at instants greater than $s$. Then, for every day $d$, the answer $R(d, s)$ is the same in $H$ and in $H'$.
:::

::: demonstracao
The answer uses the version with the largest instant among those with $k \le s$. The new versions have $k > s$, and none enters that selection. The set of candidates is the same in both cases, so the largest instant is the same, the version chosen is the same, and so is the answer for $d$.
:::

::: teorema Without that condition, the promise falls
If it is allowed to add a version with instant $k \le s$ after the answer $R(d, s)$ was given, there is a case in which the answer changes.
:::

::: demonstracao
One example is enough. Take $H$ with one version, recorded on 11 December, that orders a charge from 1 January onwards. For $d$ = 20 January and $s$ = 22 December, the answer is "charge". Now add a version with instant 21 December that orders a charge from 1 March. The largest instant up to 22 December becomes 21, and the answer turns into "no charge".
:::

The program runs the counterexample, with an honest alternative beside it.

```python rodar
def answer(rows, event, knowing):
    seen = [r for r in rows if r["recorded"] <= knowing]
    latest = max(seen, key=lambda r: r["recorded"])
    return "charge" if event >= latest["charge_from"] else "no charge"


rows = [{"recorded": "2026-12-11", "charge_from": "2027-01-01"}]
question = ("2027-01-20", "2026-12-22")
print("answer given on 22 December:", answer(rows, *question))

honest = rows + [{"recorded": "2026-12-28", "charge_from": "2027-03-01"}]
print("with the real recording date:", answer(honest, *question))

backdated = rows + [{"recorded": "2026-12-21", "charge_from": "2027-03-01"}]
print(
    "with the date moved back to 21:",
    answer(backdated, *question),
)
```

The third line is the most dangerous. Somebody in good faith typed on the 28th a rule decided on the 21st and wrote "21" in the field, because "that is when it changed". Now the system swears that, on the 22nd, the shop already knew. If the quote of the 22nd went out with CBS, the record says that the shop charged knowing that it was not due.

The way out is to separate the fields. The date of the decision goes into `published_on`, typed by people. The instant of recording comes from the clock of the database, and no user writes to it. The SQL standard of 2011 treats transaction time this way: the system fills in the columns, and the user does not change them [@kulkarni2012, p. 39 and 41].

::: limite What the theorem does not guarantee
It guarantees the **same answer**. It does not guarantee that the answer was right, nor that the sum used the table alone. If the program, the price or the product record has changed, reproducing the number also needs their versions. Store with the sale: the version of the rule, the version of the program and the input values.
:::

## Gap and overlap: the proof of the check
The challenge in the first pass compared neighbouring pairs and warned of a limit. Here is the complete version. Sort the periods of one tax by their start: $[a_1, b_1], \dots, [a_n, b_n]$, in days, with both ends included. Call $M_i = \max(b_1, \dots, b_i)$ the **latest end seen so far**.

::: teorema One pass finds everything
1. There is no uncovered day between $a_1$ and $M_n$ if, and only if, $a_{i+1} \le M_i + 1$ for every $i$ from 1 to $n-1$.
2. No day has two rules if, and only if, $a_{i+1} > M_i$ for every $i$ from 1 to $n-1$.
:::

::: demonstracao
**(1)** If $a_{i+1} > M_i + 1$ for some $i$, the day $M_i + 1$ is uncovered: the periods up to $i$ end before it, and the following ones start at $a_{i+1}$ or later. For the converse, suppose the condition holds and show by induction that the first $i$ periods cover every day from $a_1$ to $M_i$. For $i = 1$ it is immediate. If it holds for $i$, the next period starts at $M_i + 1$ at the latest and goes to $b_{i+1}$; the union covers from $a_1$ to $\max(M_i, b_{i+1}) = M_{i+1}$.

**(2)** If $a_{i+1} \le M_i$, some period $j \le i$ ends at $M_i$ and starts at $a_j \le a_{i+1}$. The day $a_{i+1}$ is in both. Conversely, if two periods $j < m$ share a day $x$, then $a_m \le x \le b_j \le M_{m-1}$, and the condition fails at $i = m - 1$.
:::

The cost is that of sorting, $O(n \log n)$, plus one pass. In SQL, the latest end seen so far is a window function.

```sql rodar
with p(sample, start_day, end_day) as (
  values ('good', date '2027-01-01', date '2027-02-28'),
         ('good', date '2027-03-01', date '2027-12-31'),
         ('long', date '2027-01-01', date '2027-12-31'),
         ('long', date '2027-02-01', date '2027-02-28'),
         ('long', date '2027-04-01', date '2027-12-31')
), v as (
  select *, max(end_day) over (partition by sample
    order by start_day, end_day
    rows between unbounded preceding and 1 preceding) as latest_end
  from p
)
select sample, start_day, end_day, latest_end,
  case when latest_end is null then 'first'
       when start_day > latest_end + 1 then 'gap'
       when start_day <= latest_end then 'overlap'
       else 'joined' end as situation
from v order by sample, start_day;
```

Look at the "long" table. The period of the whole year swallows the other two. Whoever compares neighbours alone sees February end on the 28th and April start on the 1st, and reports a gap in March that does not exist. The latest end is still 31 December, and it avoids the false alarm.

```svg alt="Three stacked bands: the first covers the whole year, the second February alone, the third April to December. A dashed yellow line marks the latest end seen, always at the end of the year. March appears covered by the first band" legenda="Compare the second band with the third: March seems to be missing between them. Look up: the first band covers everything. The yellow line keeps the latest end, and the next start is compared with it."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="24" text-anchor="start" font-size="15" fill="#a9b7c6">Jan</text><text x="91.5" y="24" text-anchor="middle" font-size="15" fill="#facc15">Mar</text><text x="386" y="24" text-anchor="end" font-size="15" fill="#a9b7c6">Dec</text><rect x="76" y="34" width="31" height="166" fill="#facc15" opacity="0.13"/><rect x="14" y="42" width="372" height="38" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="214.0" y="67" text-anchor="middle" font-size="15" fill="#e6edf3">the whole year</text><rect x="45" y="98" width="31" height="38" rx="6" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><rect x="107" y="154" width="279" height="38" rx="6" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="246.5" y="179" text-anchor="middle" font-size="15" fill="#e6edf3">April to December</text><text x="115" y="123" text-anchor="start" font-size="15" fill="#6aaeff">February only</text><path d="M386 36V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="386" y="226" text-anchor="end" font-size="15" fill="#facc15">latest end seen so far</text><text x="200" y="250" text-anchor="middle" font-size="15" fill="#a9b7c6">March is covered by the first band</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M386 42V200"/></circle></svg>
```

The database can refuse the overlap before any program does. PostgreSQL 18 accepts a key in which the last column is a period that cannot overlap, with `WITHOUT OVERLAPS` [@postgres18]. The passage below is for reading and was not run on this page. To use text and numbers in the key, the documentation tells you to install the `btree_gist` extension.

```sql
CREATE TABLE rule_period (
  version  integer,
  tax      text,
  applies  daterange,
  mode     text NOT NULL,
  tenths   integer,
  PRIMARY KEY (version, tax, applies WITHOUT OVERLAPS)
);
```

The `version` column has to be in the key. Without it, the database would refuse the version of 21 December, because its periods overlap those of the version of the 11th. And that is exactly what you want to keep. Notice what the key does not do: it prevents two owners for the same day and **does not warn of a gap**. The previous check is still needed.

## The ends of the period, and the month with no 31st
The `end` column stores 28 February, included. Another convention stores 1 March, excluded. Both work, and mixing them costs a day of tax. The SQL standard works with the start included and the end excluded [@kulkarni2012, p. 35]. Tax people read "until 28 February" better. One way out is to store in the format of the database and show in the format of the law, with the test of both ends written beside it.

Deadlines in months are worse. Raphaël Monat, Aymeric Fromherz and Denis Merigoux added two years to 29 February 2004 with common tools. The Java date library answered 28 February 2006. The `date` program, from Coreutils, answered 1 March [@monat2024, p. 2]. Neither warned that there was a doubt. They also prove that adding a day and then a month may give a different result from adding a month and then a day [@monat2024, p. 9].

Their position works as a design rule: deciding which way to round a date is a legal rule, and needs a source [@monat2024, p. 21]. The tool they built stops instead of choosing in silence. In the ERP, "due in three months" calls for the question: three months counted how, under which article?

## The cent: by line or on the total?
Multiply each item by 10.4%, round and add up. Now add up the items, multiply once and round. Both paths can be defended, and they may disagree.

```python rodar
from decimal import Decimal as D, ROUND_HALF_UP


def cents(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


def compare(price, how_many, rate=D("0.104")):
    by_line = sum(cents(price * rate) for _ in range(how_many))
    on_total = cents(price * how_many * rate)
    return by_line, on_total


for price in ["1.20", "1.40", "2.50"]:
    line, total = compare(D(price), 100)
    print(f"100 items at {price}: by line {line}, on the total {total}, difference {line - total}")
```

::: teorema How far the difference can go
With $n$ lines and rounding to the nearest cent, the difference between adding the rounded amounts and rounding the sum is at most $(n+1)/2$ cents.
:::

::: demonstracao
Each rounding is off by half a cent at most. The sum of the $n$ rounded lines is within $n/2$ cents of the exact sum. The rounding of the total is within half a cent of it. By the triangle inequality, the distance between the two is at most $n/2 + 1/2$.
:::

With 100 lines, the ceiling is 50.5 cents, and the first case reached 48. The difference does not vanish with more precise numbers: it comes from the order of the operations. The rule on which order to use is in the documentation of the invoice format, which changes version. In December 2026 alone, nine technical notes on the NF-e and the NFC-e (the electronic invoices for goods and for retail) had a new version published, according to the list on the portal read on the 30th. Treat the way of rounding as one more rule with validity and source. The basics of money in a program are in [aula:dinheiro].

## When a row is not enough: exceptions, reductions and languages for the law
The table in this lesson fits into a few rows because it left out what gives trouble: reductions by product, regimes by activity, exceptions to the exception. The law is written like that, with a general rule and cases that push it aside, sometimes many articles later.

Merigoux, Nicolas Chataing and Jonathan Protzenko created the language **Catala** to follow that shape: each piece of the program sits next to the piece of law, with the general rule and the exception as parts of the language. While translating a French family benefit, they found a defect in the official calculation [@merigoux2021, sections 1 and 2].

Members of the same team opened up the system that works out income tax in France. The in-house language dates from 1990. The 2018 version had 92,000 lines in 48 files. As it could not cope with a case that crosses different years, an addition of 1995 in the C language grew to 35,000 lines, which were never published [@merigoux2021m, sections 1 and 2]. Understanding how the system treated empty fields took more than a year.

The case brings two lessons for Casa do Prumo. The first: a rules language ages, and **what crossed time was precisely what did not fit into it**. The second: the repair depended on a set of test cases built by hand, year after year, by lawyers [@merigoux2021m, section 5]. Whoever holds the checked examples can change engines. Whoever holds the engine alone is tied to it.

| Form | Works when | Stops working when |
|---|---|---|
| Table with validity | dates, rates and modes change | each product asks for an exception |
| Table plus named functions | there are few ways of calculating | the functions go beyond a few dozen |
| Engine or service from the supplier | another company maintains the rules | you cannot see the source of an answer |
| A language for the law | the rule is large, public and disputed | no lawyer is willing to read along |

The table is an inference of ours, not the result of a study. In any row, demand the same thing: given an old calculation, state the rule, the source and the date it became known.

# quebre
## Who signs the row?
The quote nobody can explain was born from a click: somebody changed the date in place. Before the click there was a conversation, and it explains why the click looked like the way out. The people and the messages are fictional. The public dates are real.

**Monday 21 December, 22:10.** Nair, in tax, writes in the group: "The reporting judge has approved the settlement. Charging only in March. I need the new row early tomorrow; the shop opens at 8 with quotes for January."

**22:24.** Tobias, who looks after the ERP: "We are frozen until 5 January. On Friday the court decided the opposite, 7 to 3. I will change it when there is a final document."

**22:31.** Nair: "It applies from today."

**22:40.** Tobias: "Then send it signed by you."

**22:41.** Nair read the message and did not answer.

**Tuesday, 7:15.** Ivone, from the consultancy: "The project is ready to switch on 1 January, as contracted. A change of scope we can quote for."

**7:50.** Celso, the finance director: "Folks, I told the board we would go in January. Sort it out among yourselves."

**8:02.** Someone with access to the table changes the date over the old one. It works. Nobody writes in the group who did it.

### The silence of 22:41
It is tempting to read fear into Nair, stubbornness into Tobias and cunning into Ivone. Start with the plainest explanation: each was guarding a real risk, and no risk had an agreed owner.

- **Nair knows the rule and does not control its future.** Signing "it applies from today" is true. The request from Tobias sounds like "if it falls, it is your fault". The decision is provisional, and she knows it.
- **Tobias answers for the system in the worst part of the year.** Last year, a small change stopped the shops for a morning, and nobody remembered who had asked for it. The freeze is the only protection he managed to get.
- **Ivone has a contract with a date.** Redoing the work with no agreed price is free labour by her team. Saying so at 7:15, with the shop about to open, was bad timing and good information.
- **Celso promised a date that was not his.** His "sort it out" passes on a problem with his name on it.
- **The person of 8:02 solved it.** Without them, the shop would have opened charging wrongly. The price was a company left with no history and an anonymous change.

Garry Gray and Susan Silbey offer a lens for this. They brought together three long studies: a factory, lorry drivers and university laboratories, with hundreds of interviews. The same regulator appears as an **ally**, a **threat** or an **obstacle**, depending on the position of the speaker: how much they know of the subject, how much autonomy they have and how often they deal with the regulator [@gray2014, p. 96, 110 and 114]. Within one organisation the readings vary. Those who handle the matter every day tend to see an ally. Those with authority of their own who hardly ever meet the regulator tend to see an obstacle.

The study is about safety at work in North America, not about tax in Brazil; the transfer is ours. It helps you to hear the conversation. Nair read the notice as guidance from people who know. Tobias saw an outside force that changes its mind between Friday and Monday. Lia, at the till, will see a line on the invoice that she has to defend without having chosen it. All three are talking about the same rule.

### Three signatures in place of one
The request "send it signed by you" packs three different statements into one person. Separate them:

1. **"I read the source, and it says this."** Nair can sign that without fear. It is her trade, and the statement stays true if the court changes in February.
2. **"The table says the same as the sheet, and the sample sums passed."** The approver signs, after seeing the sentence with what changed. Dalva, a tax analyst who did not write the row, will do. So will Tobias.
3. **"We are following a provisional decision, and the company accepts the risk that it falls."** That one belongs to neither of the two. It is for Celso, with the board informed.

```svg alt="Three cards. Nair signs that she read the source. Dalva signs that the table matches. Celso signs that the company accepts the risk. An arrow shows that if the decision falls only the third card is reopened" legenda="Each card has one sentence and one name. If the full court changes everything, the first two stay true. The third goes back to the table, and it belongs to someone with the authority to accept risk."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="28" y="39" text-anchor="start" font-size="16" fill="#34d399" font-weight="700">Nair</text><text x="28" y="63" text-anchor="start" font-size="15" fill="#e6edf3">I read the source; it says this.</text><path d="M322 56q8-22 14 0t14-4t18-2" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="12" y="92" width="376" height="68" rx="8" fill="#1d4468" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="119" text-anchor="start" font-size="16" fill="#6aaeff" font-weight="700">Dalva</text><text x="28" y="143" text-anchor="start" font-size="15" fill="#e6edf3">The table matches the sheet.</text><path d="M322 136q8-22 14 0t14-4t18-2" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="12" y="172" width="376" height="68" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="28" y="199" text-anchor="start" font-size="16" fill="#facc15" font-weight="700">Celso</text><text x="28" y="223" text-anchor="start" font-size="15" fill="#e6edf3">We accept the risk it falls.</text><path d="M322 216q8-22 14 0t14-4t18-2" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M200 292V252" stroke="#fb8b8b" stroke-width="3"/><path d="M193 254l7-13 7 13z" fill="#fb8b8b"/><text x="200" y="314" text-anchor="middle" font-size="15" fill="#fb8b8b">if the decision falls, only this reopens</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M200 294V250"/></circle></svg>
```

The freeze also changes shape. Tobias is right not to want a new program in December. A table row is another kind of change: it goes through a short test, can be reversed in minutes and swaps no code. Call it the **tax data lane**, open during the freeze, with two signatures and a checklist. If the change asks for a new formula, it leaves the lane and joins the ordinary queue.

**The price of this way out.** It takes up an evening of Celso, who would rather not have that sheet. It costs on-call duty for the tax team in December, with time off and pay agreed. It opens an exception in the freeze, and every exception attracts requests that have nothing to do with tax. And it leaves Ivone with a hard conversation: did the contract date change through force majeure or by choice? That is read in the contract, with someone from legal.

The opposite way out can also be defended. A company with two shops and ten quotes a month can stop the January quotes for two days, wait for the guidance of the 24th and correct by hand. That costs less than setting up a lane, on-call duty and three signatures.

### What the anonymous change deserves
Somebody will propose hunting down the author of the click at 8:02. Before that, ask what the person would have had to do to act properly at that hour. The answer was: talk to four people, and the only one with the power to accept the risk had written "sort it out among yourselves". That is the rule to mend. Ask the person to tell what they saw, remove direct access from **everybody** and create the short path on the same day. Removing the access without creating the path repeats that Tuesday morning in March.

**One step up.** A principal hears "send it signed" and sees a decision without an owner, not a quarrel between colleagues. She takes the third sentence to Celso already written, with the cost of each side, and asks for an answer by 8. A director looks at 7:50. Celso took to the board a date that depended on the court, and then handed the embarrassment back to two people with no power to accept the risk. The correction starts with his next visit to the board: "the date belongs to the public authorities; what I promise is how long we take to change". A company in which tax can only get things right in silence was designed that way by somebody with a title.

## The record that explains also accuses
Tobias has another reason to dislike the new column, and takes a while to say it. "If the system shows that the rule was read on the 22nd and used on the 24th, the inspector will ask about the two days." He is right. The same column that saves an honest sum exposes a delay.

Gray and Silbey recount a similar case, studied by Katherine Kellogg in two hospitals. A rule limited the working hours of junior doctors. The directors of both at first avoided recording the hours, for fear of producing evidence against themselves [@gray2014, p. 133-134]. Without a record, what was left was compliance as a stage set.

The difference between the hospitals appeared later. In one of them, people from different levels talked in shared spaces, such as the lunchroom, and reached a common reading of the rule. Hours fell there. In the other, the hierarchy stayed intact, and so did the stage set [@gray2014, p. 134]. These are two hospitals, and the conclusion does not become a law. It points to where to look: the obstacle is rarely a missing field in the table.

For Casa do Prumo, there are three paths, all with a price. Not recording protects for a while and leaves the company with no defence when the question comes. Recording and using each delay against whoever typed guarantees that the next delay will be hidden. Recording, and agreeing in writing that the interval serves to mend the path, asks the directors to bear the sight of their own numbers. The third calls for a caution: what the record means before the tax authority is a matter for the lawyer, **before** the column is switched on, and not after. Nobody should delete or alter a record to improve appearances. If somebody asks for that, the channel is legal or integrity.

## Putting a lawyer in the team helps less than it seems
The usual recipe is to bring together those who know the law and those who program. Nel Escher and colleagues, at the University of Michigan, tested the recipe. They gave 15 teams the same passage of United States bankruptcy law to turn into a program. Nine teams had computing people alone; six paired one computing person with one from law.

- Of the nine, **eight** built a program with the wrong structure.
- Of the six mixed ones, **five** also got it wrong [@escher2024, p. 18-19].
- Those who erred did not notice. Of the 19 computing participants, 15 would accept that a court used the program to decide cases. Among the six from law, none [@escher2024, p. 24].

What happened in the mixed teams is the useful part. The legal person understood the text, explained it aloud and handed over an outline with gaps. The computing person followed the paper, even against a spoken correction. The paper became the law [@escher2024, p. 19-20]. In one group, the explanation lasted less than a minute. In another, it went beyond twenty, with invented examples and discussion, and there the programmer refused to release the program as a judge [@escher2024, p. 25].

These are 25 people, many of them students, with five hours at most and a single subject. Do not use it to prove that mixing is useless. Take three cautions to the tax table: write sample cases together with somebody who knows the rule; treat a spoken correction as a change to the paper, on the spot; and ask the programmer "what does this program **not** know how to decide?".

## Postponement also sends a bill
Two more months look like a gift. The case of the United Kingdom shows the sum. The programme that was to make three taxes on companies and the self-employed digital was announced in 2015, to be ready in 2020. In December 2022, the part on the annual return was postponed for the fourth time. The estimated cost reached 1.3 billion pounds, up 400% in real terms since 2016 [@nao2023, p. 9].

The body that audits for Parliament recorded the effect on those who made the programs. In August 2021, some software companies had little appetite to develop for the pilot: they had lost confidence that it was worth investing, because the timetable of the obligation was unclear. The pilot expected 15,500 taxpayers and ended with 15 [@nao2023, p. 33]. The conclusion is that the repeated delays undermined the credibility of the programme and raised its cost [@nao2023, p. 13].

There is another side, in the same report: postponing was, in 2017, a sensible step, because the task was larger than people had thought [@nao2023, p. 7]. It was the first deadline that was not realistic. A postponement well used buys testing. A postponement with no plan buys disbelief, and next time nobody prepares for "1 March" because they expect another.

It is one case, told by a body that assesses the government, in another country and with other taxes. It does not serve as a forecast for the CBS. It serves as a question for the next meeting: **what will we have ready on 28 February that we would not have had on 31 December?** If the answer is "the same progress reports", the two months are already spent.

## Who pays for the change nobody voted for
Aldo Bertolucci and Diogo Nascimento asked listed Brazilian companies what it costs to comply with tax law, leaving out the tax itself. On average, for the 25 that answered, 0.32% of gross revenue. Among the smaller ones in the group, up to 100 million reais a year, 1.66%. And, if the legislation stopped changing, the companies estimated a saving of 16.35% of that cost [@bertolucci2002].

The authors warn that the sample is small and does not stand for the country, and the data are from 1999, before the electronic invoice. The pattern, however, appears in surveys from other countries that they cite: the weight falls on the smaller ones. The reading for architecture is ours. Casa do Prumo has Nair, Tobias and a consultancy. Its sand supplier has an accountant who serves sixty clients. If Casa demands from him, in January, a perfect invoice with the new fields, it will push the cost onto those least able to pay. You can send a filled-in example, accept corrections for two months and say whom to talk to.

## Other defects that pass the test
**Adding up what is a test.** The buyer receives a February invoice with 104 reais of CBS shown and books the credit. There was no charge. The mode has to travel with the amount as far as accounting.

**Offsetting what cannot be offset.** CBS credit does not pay IBS, nor the reverse [@lc214, art. 47, § 1º]. A single column called "new taxes" erases the difference.

**Fixing the municipality of the shop.** The IBS rate is that of the destination of the operation: the state and the municipality, added together [@lc214, art. 15]. In 2027 the rate is the same everywhere, and the defect sleeps. It wakes up in 2029.

**Storing "10.4%" in the contract.** A quote with the number in print promises a rate that the company does not control. "Taxes according to the rule in force on delivery" and the date of the calculation say more.

**Correcting the old quote in silence.** An exercise in "Your turn" shows the price.

## When this structure is too much
An office with one service, one city and one regime lives well with the system of the supplier and a folder with the rules it has read, each with a date. Two dates in every table of the ERP also get in the way: the phone number of the customer rarely needs that. Use them where the question "what did we know on that day?" has consequences in money, in rights or in trust. And, if your table has more than a hundred rows written by hand, stop: the rule may already be asking for another form, one of those compared in the section "Line by line".

# agora
## For Monday: the record card of one row
Before asking for a rules engine, fill in one card per change. The example is that of 21 December, at Casa do Prumo. The sources are real, and the people fictional.

| Field | Filled in |
|---|---|
| What changes, in one sentence | CBS from 1 January to 28 February 2027: from charge to show |
| What does **not** change | the rate of 10.4%; the 2026 rule; the one from March onwards |
| Type of act and source | settlement approved by decision of the reporting judge, subject to the full court; joint guidance of 24 December |
| Date of the act and date of reading | 21 December; read on the 30th |
| Recording | filled in by the clock of the database |
| Sample sums | sale on 28 February, sale on 1 March, return in March of a February sale |
| Who read, who checked, who accepted the risk | Nair; Dalva; Celso |
| What would make the row change | a ruling by the full court; a new law; a new joint act |
| Who needs to know today | tills, sales, accounting, suppliers with no tax team |

Start with the second field. "What does not change" is what the test compares, and it is where the damage shows. The last field is the one most often left blank. For Lia, at the till, it becomes a card of two lines: "This amount is a test of the reform. It is not part of what you pay until 28 February."

The card does not replace an opinion. It records who decided, with which source, and leaves the tax decision with the person who answers for it.

## Four numbers to follow the changeover
A screen with four measures says more than a progress report.

| Measure | How to count | What it is for |
|---|---|---|
| Time to rule | from the published act to the version in use | shows whether the company fits into the notice the law gives |
| Sales with no version | sales of the day whose rule was not stored | any value above zero is a defect |
| Differences with no reason | rows in which rehearsal and current calculation differ with no written explanation | blocks or clears the changeover |
| Open questions | legal doubts with no answer, with owner and age | keeps a doubt from turning into a silent rule |

The first needs care in its use. If it becomes an individual target, somebody will move the recording date back to improve the number, and the theorem of the section "Line by line" falls with it. Measure the path, publish the median and the worst case, and put no names on the screen.

## Exercises
::: exercicio Which date chooses?
Casa do Prumo has four cases in March 2027. (a) Delivery of cement on 3 March, with a quote from 15 December. (b) Return, on 8 March, of a door delivered on 20 February. (c) Review, on 10 March, of an invoice from December 2026. (d) A customer paid half on 25 February, for delivery on 12 March. For each, give the event date that picks the rule, and what you would ask Nair.
:::

::: solucao
(a) 3 March: the supply. The quote is a promise about price, not the taxable event. The question is a commercial one: who absorbs the difference, if the quote said nothing about tax?

(b) That of the original operation, 20 February [@lc214, art. 17]. On that day the CBS was shown, with no charge. There is no CBS to give back in money. Ask how the return document should show that.

(c) The date of the invoice, in 2026. The December rule has to be in the table in March [@ctn, art. 144].

(d) This is the hard case. The law provides for an advance on payment, with the rate of the invoice for the payment or of the payment itself, whichever comes first, and a settling-up on delivery with the rate of the day of delivery [@lc214, art. 10, § 4º]. On 25 February the new taxes did not apply yet, by the December guidance. On 12 March, they do. We did not find in the guidance an answer for a payment that crosses that date. This is the question to take in writing, **before** March. Whoever invented an answer here lost the point.
:::

::: exercicio The settling-up on delivery
In a case with **invented** rates, the rate is 10.4% until December 2028 and 11.8% in 2029. The customer pays 4,000 in November 2028 and 6,000 in January 2029. Delivery is in February 2029. Work out the advances, the final amount and the difference. Then say what the system needs to have stored in November.
:::

::: solucao
```python rodar
def advances(instalments, delivery, rates):
    def rate(day):
        return next(r for a, b, r in rates if a <= day <= b)

    paid = sum(v * rate(day) for day, v in instalments) / 1000
    final = sum(v for _, v in instalments) * rate(delivery) / 1000
    return paid, final, final - paid


rates = [
    ("2028-01-01", "2028-12-31", 104),
    ("2029-01-01", "2029-12-31", 118),
]
instalments = [("2028-11-10", 4000), ("2029-01-10", 6000)]
print(advances(instalments, "2029-02-05", rates))
```

The advances add up to 416 + 708 = 1,124. The final amount is 10,000 at 11.8%, or 1,180. There are 56 missing, which enter as a debit. If the rate had fallen, the difference would favour the company, and the law tells you to follow the rule on overpayment [@lc214, art. 10, § 4º].

In November, the system needs to have stored the amount paid, the date, the rate used, the version of the rule and the link to the sale. Without the link, the February delivery charges 1,180 all over again.
:::

::: exercicio Where did the 4.31 come from?
In the ICMS program, the difference between including and not including was 4.31 reais. Call $V$ the value of the goods, $c$ the sum of the new rates and $t$ the ICMS rate from inside. Find the formula of the difference without rounding, work it out for $V = 200$, $c = 0.105$ and $t = 0.17$, and explain why the result is not the same.
:::

::: solucao
When included, the base is $V(1+c)/(1-t)$. When not, $V/(1-t)$. The difference in ICMS is

$$ \Delta = V c \cdot \frac{t}{1-t} $$

With the numbers, $21 \times 0.17 / 0.83 \approx 4.301$, or 4.30. The program gave 4.31 because it rounded the base to the cent and then the tax, in each of the two cases. There are two roundings on each side, and the errors added up.

The formula teaches more than the cent does. The difference grows with $c$. In 2027, $c$ is 10.5%. It will change in every year in which the reference rates change, while ICMS shrinks.
:::

::: exercicio Two versions in the same second
Two analysts record versions of the same tax at the same instant $k$. Show that the definition of $R(d, s)$ stops giving a single answer. Propose a rule that mends it, and say why "the last to arrive" calls for care.
:::

::: solucao
The definition picks the version with the largest instant $\le s$. If two have the same $k$ and it is the largest, both are candidates. If $P$ and $P'$ differ on some day $d$, the formula points to two answers for $d$.

The repair: number the versions of each tax with an integer that only grows, given by the database inside the transaction, and pick the one with the largest number among those recorded up to $s$. The first theorem of the section still holds, with the number in the role of the instant.

"The last to arrive" calls for care because the second person may have started from the previous version, without seeing that of the colleague. The number breaks the tie in the sum and hides the loss. Ask each version to say **which version it replaces**, and refuse one that points to a version already replaced. It is the same idea as two people who changed the same line of a file.
:::

::: exercicio The 320 quotes
Between 12 and 21 December, Casa do Prumo sent 320 quotes for delivery in January, with an average value of 1,850 reais and CBS of 10.4% added to the price. By the rule recorded on the 22nd, that CBS will not be charged in January. Sales proposes to keep quiet: "if someone complains, we redo it". Work out the amount involved and write the message to customers, in up to six sentences.
:::

::: solucao
The amount is $320 \times 1850 \times 0.104 = 61568$ reais.

One version: "On 15 December we sent you a quote with 192.40 reais of CBS, the new contribution. On the 21st, the charge was postponed to 1 March. For deliveries until 28 February, that amount leaves the quote; the new one is attached. A decision by the Supreme Court may still change the date. If it changes before your delivery, we will tell you before charging any difference. Questions: Rui, on the shop phone."

**Marking, from 0 to 5.** Says what changes in the pocket of the person, with the amount (1). Does not blame the law or the system for the old quote, which was right on the day (1). Tells the uncertainty without alarming (1). Promises something the company controls (1). Sends the redone quote, instead of waiting for a complaint (1).

Silence has a defence: redoing 320 quotes costs hours in a week of festivities, and many people would not have closed the purchase anyway. The price is that only those who know how to complain get their money back. And 61,568 reais added to the margin through an error the company knows about stop being an error. A middle way is to correct in batches, start with the nearest deliveries and tell the others with a short message.
:::

## A qualifying question: Rede Ipê on 26 December
Rede Ipê, fictional, sells electrical supplies in three states. On 26 December 2026, you receive this picture:

- the ERP has a table of rates with a start date, and with no end, no version and no source;
- in State A, the tax department says to include IBS and CBS in the ICMS base from the effective charge; in State B, there is no published answer; in State C, one branch has a provisional court order that excuses it from including them;
- the supplier promises a "complete" update for 15 February, with two weeks of testing;
- the sales director wants a price list for the whole year, in print, by 5 January;
- the tax team has two people, and one goes on leave in February;
- a purchase by a city hall, with delivery in April, will be paid in 60 days.

Write, in up to two pages: what will be ready by 31 January and what is left for later; what you refuse; the questions you cannot answer and to whom they go; and what would make you change the plan.

::: solucao One answer that can be defended
**First, stop losing history.** This week, copy the current table as version 1, with the instant of recording and the note "source unknown". From then on, new versions only. That fits into days, even with the product of the supplier still open.

**By 31 January.** Columns for end, mode, source, state and position followed. The check for gaps and overlaps. Twenty sample sums signed by tax: sale, return and advance at the turn from February to March, in each state, and one for the branch with the court order. The twenty are also the test of whatever the supplier delivers.

**What is left for later.** Validity periods for 2029, with no rate: the table accepts "not set yet". The project records the date on which somebody returns to the subject.

**What I refuse.** The price list for the whole year with tax built in. I offer prices without the new taxes and a lookup by delivery date. The cost is real: sales loses a plain sheet, and travelling representatives will need a phone signal. A printed sheet valid until 28 February is an honest halfway house.

**The questions I do not answer.** To tax and to the lawyer: what to do in State B with no published position; whether the order of the branch reaches the others; what happens to the invoices issued if it falls; which special rule follows the sale to the city hall and on what date the tax arises. To the supplier: whether the update keeps version and source, and what happens to my rows.

**The people.** Two people in tax, with one leaving in February, is the largest risk in the picture, and it appears in no technical item. I ask the directors for a third person for three months, or for another delivery to be taken off the two. The leave is not up for discussion.

**What would make me change.** The full court rules; the supplier shows, with my twenty sums, that it already does everything; or State B publishes a position.

**Marking criteria, from 0 to 10.** Stops the loss of history before building (2). Tells apart what is a date, what is a mode and what is an interpretation by state (2). Uses sample sums as the acceptance criterion for the supplier (1). Declares the legal questions and where they go (2). Refuses with an alternative and with the cost stated (1). Treats the lack of people as a project risk (1). Says what would change the plan (1). Anyone who states an answer for State B or for the city hall with no source loses two points.
:::

Another good answer waits for the supplier and spends January on sample sums and the gathering of sources alone. It bets on the date of 15 February, with two weeks to spare. Defend it by saying what you would do on the 16th if the package did not come.

## A research project that fits into one term
**Question.** How much time passes between a change in a federal tax rule and its appearance in the official consolidated text, in Brazil?

**Method.** Repeat the measuring part of the German study [@prior2026]. Choose two laws that are often amended. List the amendments of a period from the official gazette, with the date on which they take effect. Keep one dated copy of the consolidated text per day and record the first day on which each amendment appears.

**The Brazilian addition.** Mark the changes that came from a court decision, which may never appear in the text of the law, and see whether the portal carries any warning.

**Data.** Public. Respect the access rules of the portal and the load on it: one reading a day is enough.

**Threats to validity.** Measuring from a single portal; losing amendments that were never incorporated; confusing the date of the page with the date on which it became visible; and choosing restless laws, which lag more than the average.

**What each result would change.** If the delay is a matter of hours, the consolidated text works as a starting source for the ERP. If it is days, the table row has to cite the gazette. If court decisions do not appear, the table needs a second watch list, with an owner.

# lembrar
## What is firm, what was measured and what is a choice
| Statement | What kind of thing it is |
|---|---|
| With a record that only grows, the old answer does not change | proved in this lesson |
| The latest end seen so far finds every gap and every overlap | proved in this lesson |
| The assessment follows the law of the date of the taxable event | text of law [@ctn, art. 144] |
| A return uses the rate of the original operation | text of law [@lc214, art. 17] |
| Charging starts on 1 March 2027 | provisional decision and guidance, read on 30 December 2026 |
| IBS and CBS enter the ICMS base | position of some states, in dispute |
| The consolidated text can lag | measured in four German laws [@prior2026] |
| Joining law and computing does not guarantee a right program | small experiment, with 15 teams [@escher2024] |
| Three signatures, tax data lane, record card | a proposal of this lesson, with no study that compares it |

**How far we read.** Of the 24 works and rules cited here, three were read in the abstract alone, and each says so. The laws were read in the articles cited, not in full.

## What grows old, and when to read again
This lesson has an expiry date, like the rules it talks about.

- **Before 1 March 2027:** see whether the full bench of the STF has ruled on the settlement, and whether a new act has come from the tax authority and the body that runs the IBS.
- **Every week, until March:** the version of the technical notes for the document you issue, on the portal of each one.
- **At the end of each year:** the Senate resolution with the reference rate for the following year [@adct, art. 130].
- **Before 2029:** the IBS rates by state and municipality, and the position of your state on the ICMS base.

No tax decision should come out of this page. It teaches you to build a system that can take the change. What is due, in each case, is a matter for the accountant, the lawyer or the tax team of your company, who answer for it.

## What is still in dispute
**Table, language or supplier?** The Catala team argues that law and program should be written side by side, by lawyer and programmer [@merigoux2021]. Escher and colleagues look at teams at work and ask for more scepticism: the translation depends on the people and the disciplines, and error is a structural part of the job [@escher2024, p. 26]. They do not contradict each other entirely. Catala offers a common paper, and the experiment shows what happens when the common paper is poor. What is missing is the test that would compare the two with the same passage of law; we did not find it in this search.

**Who interprets when the text is silent?** The ICMS case shows that the program cannot stay neutral. Including is following the tax department. Excluding is following a legal argument. "Ask at every invoice" is stopping the shop. Every option is a legal position, and the system should show which one it is using, and on whose orders.

**Does postponing help?** Economics has arguments for both sides, and so does the British report. A Brazilian study of what companies did with the two months would be valuable, and cannot exist yet.

## Open questions, and how to investigate them
1. **How much of tax change fits into data?** Take twelve months of changes in an ERP and classify each one: date, rate, mode, formula, file format. Threat: whoever classifies knows the system and tends to see data where there was a program. Use two people and measure their agreement.
2. **Does a divided signature reduce anonymous changes?** Compare branches before and after. Threat: the extra attention during the study changes behaviour.
3. **Who pays for the January mistake?** Follow corrected invoices by size of supplier. Threat: the smaller ones correct by phone, and nothing is recorded.

## What would make this lesson change its advice
- If ERP suppliers start to deliver version, source and instant of recording by default, a table of your own loses its reason.
- If the public authorities publish the rules in a format that a computer reads, with date and version, the typing by Nair becomes checking.
- If most of your changes are to formulas, the table with validity solves the small part of the problem, and an engine becomes worth its price.
- If a study shows that the second signature turns into a rubber stamp, drop the signature and add tests.

## Five questions to take away
1. Which rule did the system use on this invoice, from which source, and since when did we know it?
2. If the date changes tonight, who reads, who checks and who accepts the risk?
3. Does the mode, charge or show, get as far as accounting?
4. Which of our rules follows a disputed position, and who chose it?
5. Who outside the room will explain this line to a customer, and have they been given the explanation?

**One step up, to close.** A principal swaps the promise "we will be ready in March" for one that depends on the company: "we take four hours between the published decision and the rule in use, with two people". A director asks why those four hours used to be four days, and looks at her own diary. In December, the missing answer was the one from the directors.
