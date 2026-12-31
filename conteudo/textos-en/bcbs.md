# ideia
## Eleven principles for banks, three for those who supervise them
The 2013 document has fourteen principles in four blocks. Knowing the blocks avoids the most common mistake, which is to treat the whole thing as a matter for technology.

| block | principles | who it speaks to |
|---|---|---|
| governance and infrastructure | 1 governance; 2 data architecture | the board and senior management |
| ability to aggregate | 3 accuracy and integrity; 4 completeness; 5 timeliness; 6 adaptability | those who produce the data |
| risk reporting | 7 accuracy; 8 comprehensiveness; 9 clarity and usefulness; 10 frequency; 11 distribution | those who decide with the data |
| supervision | 12 review; 13 remedial measures; 14 cooperation between countries | supervisors |

The first two are called **preconditions**: without them, the others do not stand [@bcbs2392013, par. 26]. And principles 3 to 6 appear again, under other names, in 7 to 11. Accuracy exists twice: in the data and in the report. A bank may have the right base and a wrong chart, and the reverse too.

The text opens with two lines by T. S. Eliot that ask about the wisdom lost in knowledge, and the knowledge lost in information. That is rare in a supervisor's document. Whoever wrote it knew that the problem was not a shortage of numbers.

## The question of 2008 was "how much do we have with them?"
When a large bank fails, all the others ask themselves the same question: how much does this company owe us, adding everything up, in every country? In 2007 and 2008, many could not answer quickly. The Committee opens the document with that finding: technology and data architecture were not up to the task of joining exposures at the level of the group [@bcbs2392013, par. 1].

The frankest portrait came out two years earlier, from a group of supervisors from ten countries. In 2010, with projects already under way, some institutions still took **days or weeks** to add up their exposures accurately, and few could do it within one working day [@ssg2010, p. 10].

The most useful part of that text is the causes. None of them is "a missing tool":

- business areas competed for the same money, and there was no agreement on the long-term strategy;
- the infrastructure budget was cut to improve the result of the year;
- whoever ran the projects changed place half way through;
- each merger brought one more system, with its own names for things [@ssg2010, p. 10].

BCBS 239 was born from that list. It looks like a document about data. It is a document about what happens to data when nobody at the top looks after it.

## Each word has a definition, and they do not replace one another
Annex 1 defines the terms, and it is worth reading slowly the five that people confuse most.

::: definicao The five terms people confuse most
**Accuracy**: how close the record is to the true value. **Completeness**: the relevant data is available for **every** part of the group. **Integrity**: the data is free from unauthorised alteration and manipulation. **Timeliness**: the aggregated data comes out in time to produce the report at the agreed frequency. **Reconciliation**: comparing items or outcomes and **explaining** the differences. These are the meanings in annex 1, in our words [@bcbs2392013, annex 1].
:::

Apply them to the Alameda case. Leasing with 180 in place of 200 fails on accuracy. The missing finance company fails on completeness. If somebody had changed 200 to 180 on purpose, the failure would be one of integrity. The same number, three different people to answer for it.

The idea of separating "what is there is true" from "everything true is there" is older than its use in banks. Amihai Motro proposed, in 1989, that the integrity of a database is the sum of two things: **validity**, which keeps out what is false, and **completeness**, which makes sure that what is true is inside [@motro1989]. Almost all the rules we write in systems look after the first. "The value cannot be negative" will never tell you that a company is missing.

## Aggregating is not adding up
For the document, to aggregate is to define, gather and process risk data according to what the report asks for. It includes sorting, merging **and breaking down** [@bcbs2392013, par. 8]. The sum is only the most common case, and it has three traps that an architect needs to know.

**Counting twice.** Alameda's bank guarantees a loan made by the finance company. If each company declares its exposure to the customer, the same risk enters twice. The group total needs a rule for what one company in the group owes or guarantees to another, and that rule belongs to accounting.

**Joining what cannot be joined.** Ten million lent, ten million in unused card limits and ten million in a contract that pays only if the exchange rate rises are not thirty million of anything. The text does not demand a single measure for every risk. It demands that each system say **how** it aggregated, so that those in charge know how to read it [@bcbs2392013, par. 42].

**Supposing that everything goes wrong together, or nothing does.** Adding up the worst losses of two portfolios assumes that the worst day of both will be the same day. Discounting too much assumes the opposite. The sum of expected losses is in [aula:perdaesperada].

When somebody says "the total is 880", there is a question that comes before checking: **a total of what, added up by which rule?**

## A principle is not a badly made rule
Whoever comes from engineering reads "timely" and asks: how many hours? The document does not say, and that is on purpose. The deadline depends on the nature and volatility of the risk, and each bank sets its own [@bcbs2392013, principle 5]. The same goes for "material", "where appropriate" and "largely automated".

Julia Black, of the London School of Economics, studied this style of regulation and showed that it lives on paradoxes. The one most often seen in banks is the third on her list: principles give freedom to choose how to comply, but doubt about what the inspector will accept leads firms to copy one another and to act as if there were a detailed rule [@black2008, p. 28]. Consultancies spread the model. The whole sector ends up with the same spreadsheet.

There is another, the fifth, that explains a great deal. This kind of regulation depends on the bank's internal controls, and it strengthens only those that were **already** strong [@black2008, p. 4 and 5]. Whoever most needed the principle is the one least able to translate it.

Your task in this lesson is the antidote. To translate a principle is to choose a meaning, write the choice down and accept being held to it. A copied control has nobody to defend it.

::: limite What the principle allows
There is a valve: trade-offs between principles are accepted in exceptional situations, such as an urgent request about a new risk, as long as they do not materially change the decision and whoever decides **knows** about them [@bcbs2392013, par. 22]. And there is room for expert judgement when data is missing, documented and open to review [@bcbs2392013, par. 25]. Delivering 880 with the gap in writing fits here. Delivering 880 in silence does not.
:::

## Who is bound, and by whom
The document addresses first the banks of global systemic importance, with a deadline of January 2016, and strongly suggests that each country also apply it to its own systemic banks, three years after they are designated [@bcbs2392013, pars. 13 to 15]. The Committee has no power to make law. The 2023 report itself recalls that not every jurisdiction requires compliance, because some did not bring the principles into their own rules [@bcbs2023, p. 1].

In the euro area, the ECB uses the principles as a benchmark of good practice and anchors its demands in European banking law. The 2024 guide says that it creates no new requirement, and describes what it regards as the minimum [@ecb2024, p. 3 and 5].

In Brazil, we looked at the central rule on risk management, Resolution CMN 4.557 of 2017, in the text on the central bank's portal read on 30 December 2026. It does not cite BCBS 239. It asks for several similar things, with the force of a rule:

| what Resolution 4.557 asks for | where | relative in BCBS 239 |
|---|---|---|
| timely reports to senior management, the risk committee and the board, with **aggregate** exposure values | art. 7, X, a | 4, 5 and 8 |
| information systems that measure and report, in **normal or stressed** conditions, the size, composition and quality of exposures | art. 7, § 2 | 2, 3 and 6 |
| that reporting **state the deficiencies or limitations** of risk estimates and of model assumptions | art. 7, § 3, III | 7 and 9 |
| systems able to **identify and aggregate, continuously**, the exposures subject to concentration risk | art. 23, XVII | 4 |
| that board, committee, chief risk officer and senior management **understand the limitations** of the information in the reports | art. 51, II | 1 |

The right-hand column is our reading, and not the regulator's [@cmn4557]. We did not search every Brazilian rule, and the resolution is often amended. Confirm the wording of the day with whoever answers for regulation in your institution. How to read a rule like this is the subject of [aula:norma].

## What stays with the neighbours
Checking two systems every day, with samples and tolerances: [aula:reconciliar]. Comparing two numbers that answer the same question: [aula:conflitonumero]. Finding out where a piece of data came from: [aula:catalogo]. Rebuilding a published indicator and explaining why it changed: the next lesson, [aula:bcbsmodelo]. Dividing those who operate, question and assess: [aula:tresLinhas]. Here the question is: **how does a sentence written in Basel become something that fails, visibly, on a Tuesday?**

# imagine
## The teacher counts with somebody else's list
**Where it is right.** The count has value only because the list comes from outside the bus. That is the heart of principle 4. And the teacher has a name to look for, which turns "people are missing" into "Caio is missing".

**Where it misleads.** In a school, the morning list still holds in the afternoon. A financial group buys and sells companies in the middle of the month, and the list grows old while the bus is moving. Besides, Caio is either there or not. An exposure may be there **in part**: 180 of 200 have arrived, and the seat looks taken.

**What it hides.** The hurry of whoever wants to go home. It is six in the evening, everybody is tired, the driver is looking at the clock. That is when somebody says "I think everyone is here". BCBS 239 was written for that hour. On a calm day, any list will do.

And who pays for the waiting? Twenty-eight children who are on the bus. The teacher who holds the departure because of one is right, and has to explain the reason to the others.

# preveja
## We predict that ten years is plenty of time
The document came out in January 2013, with a deadline of three years for the largest banks in the world. They had money, people, attentive supervisors and a recent crisis in their memory. Out of about thirty, how many met everything in 2022?

Two. And no principle, on its own, was met by all of them [@bcbs2023, p. 1 and 3].

The road there is more instructive than the final number.

```svg alt="Bars: one bank met every principle in 2016, three in 2017, none at the end of 2018 and two in 2022. A dashed line recalls the forecast of 24 more by the end of 2018" legenda="Read the forecast first, at the top; the dashed line is a reminder and not to scale. The bars go up and down because supervisors also changed how closely they looked."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Banks that met every principle</text><path d="M24 196H380" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="165" width="52" height="31" rx="4" fill="#34d399"/><text x="66" y="157" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="66" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2016</text><rect x="128" y="103" width="52" height="93" rx="4" fill="#34d399"/><text x="154" y="95" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="154" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2017</text><text x="242" y="188" font-size="22" text-anchor="middle" fill="#fb8b8b" font-weight="700">0</text><text x="242" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2018</text><rect x="304" y="134" width="52" height="62" rx="4" fill="#34d399"/><text x="330" y="126" font-size="22" text-anchor="middle" fill="#34d399" font-weight="700">2</text><text x="330" y="218" font-size="16" text-anchor="middle" fill="#e6edf3">2022</text><path d="M24 60H380" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="26" y="52" font-size="15" text-anchor="start" fill="#facc15">forecast for end of 2018: 24 more</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">About thirty banks assessed each time.</text></svg>
```

At the deadline, in January 2016, one bank met everything [@bcbs2017, p. 7]. In that report, the supervisors expected **24** others to get there by the end of 2018. At the end of 2017 there were three [@bcbs2018, p. 7]. At the end of 2018, none [@bcbs2020, p. 1]. The three had stopped being so.

That does not mean they got worse. The 2023 report gives two explanations that hold for any programme of yours: the ruler became stricter, because supervisors started to look more closely, and the pandemic showed weaknesses nobody knew about [@bcbs2023, p. 4]. The 2018 document adds that compliance is a state you can lose with a merger, a new product or a new country.

**"We are compliant" is a sentence with an expiry date.** When you hear it, ask: according to whom, measured when, and what has changed in the company since?

## We predict that the report is as good as the data
In the first self-assessment, in 2013, thirty banks gave themselves marks. Eight declared themselves fully compliant with principle 8, the comprehensiveness of **reports**. With principle 4, the completeness of **data**, zero [@bcbs2013prog, p. 4].

Think about what that states. The report covers every risk in the group. The data that feeds it does not cover every company in the group. The two sentences together make sense only if somebody completes the report by hand, or if whoever assesses the report looks at the cover.

The following year, the same survey showed marks **falling**. On principle 3, accuracy, five banks raised their mark and eight lowered it [@bcbs2015, p. 8 of the PDF]. The Committee read part of this as a good sign: they knew better what was being asked. The distance between what banks say about themselves and what supervisors see continues, and is told in [aula:catalogo].

## We predict that the house standard holds for the group
The main bank usually has everything: data owner, dictionary, panel. The leadership looks at it and stretches the picture over the group. The 2013 report found that shortcut on paper: in many cases, the self-assessment looked only at group level, without going down to each relevant company or unit. And some used their own definition of "relevant" to justify a higher mark than they deserved [@bcbs2013prog, p. 3].

The technical word is **materiality**. The document defines it by the decision: only what would not change the judgement of whoever decides may be left out, and that goes beyond size [@bcbs2392013, par. 23]. A company with 2% of the assets may hold 60% of the loans to a sector in crisis. Small on the balance sheet, enormous in the question that matters.

A quick test: ask for the list of what was left out of the report as "immaterial", with the reason and the name of whoever decided. If there is no list, materiality was used as an eraser.

## We predict that the plan knows when it ends
Go back to the 24 banks. Those who got it wrong were not amateurs: the forecast came from the supervisors, with each bank's plan in hand. The 2018 report explains the mistake in three sentences that serve as a list for your next timetable: the target moves; the effort with old systems was underestimated, and with it the dependence between projects; and the demand rose along the way [@bcbs2018, p. 7].

Notice the second item. Nobody failed to see their own project. They failed to see that it was waiting for four others. If your data plan depends on replacing the subsidiary's system, its date **is** the date of the replacement, and writing anything else is an act of faith.

## We predict that technology is what is missing
The cause given in 2023 lies elsewhere: lack of priority, little responsibility taken by the board and by senior management, programmes with little money and a small scope [@bcbs2023, p. 1 and 6]. In January 2026, the Committee listened to supervisors and banks and listed what still gets in the way: resistance to change, fragmented responsibilities and too little attention from those in charge [@bcbsnl2026].

That does not absolve technology. Old systems and many manual processes turn up in every report. It is the order that matters. **Data is bad where nobody with a budget is bothered by it.** That reading is ours, and thirteen years of reports fit it well.

# rodar
## Three problems inside two equal totals
Otávio and Marta's morning began with luck: the totals did not match. See what would have happened on an unlucky day. The program compares the two lists company by company, and then adds to the risk base a brokerage of 120 that the group sold last year and that nobody removed from the load.

```python rodar
ledger = {"bank": 700, "leasing": 200, "finance": 100}
risk = {"bank": 700, "leasing": 180}


def reconcile(reference, base):
    lines = []
    for who in sorted(set(reference) | set(base)):
        a, b = reference.get(who), base.get(who)
        if b is None:
            lines.append((who, "missing from base", a))
        elif a is None:
            lines.append((who, "not on the list", b))
        elif a != b:
            lines.append((who, "different value", a - b))
    return lines


for line in reconcile(ledger, risk):
    print(line)
print("the base against itself:", reconcile(risk, risk))

risk["brokerage"] = 120
print("totals:", sum(ledger.values()), sum(risk.values()))
for line in reconcile(ledger, risk):
    print(line)
```

On the second round, the totals are 1,000 and 1,000. The finance company is still missing, leasing is still 20 short, and now there is a company that does not exist. Three errors, zero difference.

```svg alt="Two columns of the same height. Ledger: bank 700, leasing 200, finance 100. Risk: bank 700, leasing 180 and an unknown company of 120" legenda="Compare the colours, and not the heights. Three problems fit inside two equal totals."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Two totals of 1,000</text><text x="69" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">ledger</text><rect x="14" y="70" width="110" height="150.5" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="69" y="150.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">bank 700</text><rect x="14" y="220.5" width="110" height="43.0" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="69" y="247.0" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">leasing 200</text><rect x="14" y="263.5" width="110" height="21.5" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="69" y="279.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">finance 100</text><text x="269" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">risk</text><rect x="214" y="70" width="110" height="150.5" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="269" y="150.25" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">bank 700</text><rect x="214" y="220.5" width="110" height="38.7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="269" y="244.85" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">leasing 180</text><rect x="214" y="259.2" width="110" height="25.8" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="269" y="277.09999999999997" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">? 120</text><text x="200" y="310" font-size="15" text-anchor="middle" fill="#f472b6">The pink one is on nobody’s list.</text></svg>
```

There is a theorem about this in [aula:reconciliar], with the count of how many deviations a sum cannot see. For BCBS 239, the consequence is a question: **at what level does your reconciliation compare?** If it is at the group total, you have an alarm that rings only when the errors do not cancel out. Principle 4 gives the clue when it asks for data by business line, company, type of asset, sector and region [@bcbs2392013, principle 4]. Those are the cuts at which you check.

The middle line of the output shows Alameda's panel from the inside. The base checked against itself returns an empty list. That is not bad luck. It is inevitable.

::: teorema No check from the inside finds an absence
Let $B$ be what reached the base and $M$ what should have arrived, with $B \subseteq M$. Any check that uses only $B$ gives the same result when nothing is missing and when anything is missing.
:::

::: demonstracao
The check is a function $f(B)$. In the world where $M = B$, nothing is missing, and it returns $f(B)$. In the world where $M = B \cup \{x\}$, $x$ is missing, and it receives the same $B$: it returns the same $f(B)$. As the result is equal in both worlds, it does not tell one from the other.
:::

The proof is almost embarrassingly short, and it holds against expensive tools. Row counts, percentage of fields filled in, ranges of values: all of that is $f(B)$. To see an absence you have to bring information **from outside**, which may be a list, the day before, or a total declared by whoever sent it.

## Who declares what is complete
Bringing a list from outside pushes the question along: who guarantees the list? Simon Razniewski and Werner Nutt dealt with this starting from a concrete problem in the province of Bolzano, in Italy. Each school looks after its own data, and the provincial base is always incomplete. From time to time, working from the statistical reports, the administration decides which classes open and which teachers go where. The technology department wanted to know which parts had to be complete for that report to come out right [@razniewski2011, p. 749].

Their answer is to use **statements of completeness**: somebody states that "enrolments in primary education at this school are complete". From there, a procedure says which queries can be trusted.

That changes the conversation with the subsidiaries. Instead of demanding "complete data", which nobody can promise, Alameda asks each company for one signed sentence a day: "every contract closed by six o'clock yesterday is there". The sentence may be false. But it has an hour, a reach and a name. And the board report uses only the part covered by some sentence.

## How many contracts does neither list know about?
Suppose Jussara crosses two lists of guarantee contracts, the legal department's and the operations team's. One has 80, the other has 60, and 48 appear in both. Together, they know 92. Could there be contracts missing from both?

Biologists solve a sister problem when they count the fish in a lake. They mark some, release them, fish again and see how many come back marked.

::: teorema The estimate from two lists
If the lists find contracts independently, and all contracts have the same chance of appearing in each, the total is estimated by $\hat N = \dfrac{a\,b}{m}$, where $a$ and $b$ are the sizes of the lists and $m$ is the number in common.
:::

::: demonstracao
Under independence, the share of list $b$ that is also in $a$ should be close to the share of **all** contracts that are in $a$. That is, $m/b \approx a/N$. Isolating $N$ gives $ab/m$.
:::

```python rodar
def estimate(in_a, in_b, in_both):
    seen = in_a + in_b - in_both
    total = in_a * in_b / in_both
    return seen, total


for name, a, b, ab in [
    ("independent", 80, 60, 48),
    ("copy each other", 80, 60, 58),
    ("avoid each other", 80, 60, 42),
]:
    seen, total = estimate(a, b, ab)
    print(f"{name}: seen {seen}, estimated {total:.0f}, missing {total - seen:.0f}")
```

With 48 in common, the sum gives 100: there would be 8 that nobody has seen. Look at the other lines, because the danger lives in them. If one list was **copied** from the other, the overlap goes up, and the sum says that almost nothing is missing. It is the worst mistake possible: the lists agree because they share the same blindness.

Public health has used the method for decades, and stumbles over it too. A study of tuberculosis in England crossed three sources from 1999 to 2002. The crossing improved the data. But the completeness estimated by the model fell far from what was expected by other routes, and the authors themselves questioned the validity of the method [@vanhest2008].

**Use it as a torch, and not as a scale.** A large number of "missing" tells you to look. A number close to zero does not give you leave to stop.

## How long to look before delivering
The five o'clock decision has a simple shape behind it. Investigating reduces what is unexplained. Waiting costs those who need to decide.

Call $E_0$ the value unexplained now, suppose it halves every $m$ hours of work, and suppose each hour of delay costs $c$, in the same currency. The cost of stopping at $h$ hours is $C(h) = c\,h + E_0\,2^{-h/m}$.

::: teorema The hour to deliver
The best moment is $h^* = \dfrac{m}{\ln 2}\,\ln\!\left(\dfrac{E_0 \ln 2}{m\,c}\right)$ when the fraction is greater than 1. Otherwise, deliver now.
:::

::: demonstracao
$C'(h) = c - \frac{E_0 \ln 2}{m}\,2^{-h/m}$, which grows with $h$. So there is at most one minimum. Setting it to zero, $2^{h/m} = \frac{E_0 \ln 2}{m\,c}$, and the logarithm gives the statement. If the fraction is no more than 1, the derivative already starts positive or zero, and waiting only adds cost.
:::

```python rodar
from math import exp


def loss(hours, per_hour=1.0, error0=40.0, half=3.0):
    left = error0 * exp(-0.693 * hours / half)
    return per_hour * hours + left


for name, price in [("ordinary day", 1), ("tense week", 4), ("crisis", 12)]:
    best = min(range(0, 49), key=lambda h: loss(h, price))
    rest = loss(best, 0)
    print(f"{name:12} stop at {best:2} h, with {rest:4.1f} million still unexplained")
```

The numbers are invented: 40 million unexplained, halving every three hours. On an ordinary day, it is worth working ten hours and delivering with 4 open. In a crisis, with the hour twelve times dearer, the answer is to deliver **at once**, with 40 open and written on the first page.

The model says in algebra what principle 5 says in prose: the right deadline depends on the volatility of the risk and on the situation. And it exposes what usually stays hidden. Whoever holds the report back is saying, without saying it, that the leadership's hour is cheap. Whoever lets it go is saying that the error is small. Ask both people to put a number on their own silence.

## Thursday's drill
The Committee recommends fire drills to supervisors, and some banks said that they help to find the balance between timeliness, accuracy and comprehensiveness [@bcbs2023, p. 10]. Jussara persuades Alameda to run one. The question, handed over at nine o'clock in an envelope: **"how much do we have with the builder Itaguará, across every company in the group?"**. The limit is four hours.

**9.12.** The bank answers: 41 million. Otávio smiles.

**9.40.** Leasing answers: nothing. Célio finds it odd, because he remembers cranes.

**10.30.** Somebody notices that in leasing the customer is "Itaguará Eng. e Constr. Ltda.", with another registration number. That is 13 million.

**11.15.** From the finance company, silence. The phone rings on Adélia's desk. For six years she has made, alone, the spreadsheet that goes up to the group. She is on holiday until Monday.

**12.20.** A colleague finds the file, named "final_2". There is a line with the builder and a yellow colour that nobody can explain.

**13.00.** The report goes out with 54 million, the sentence "finance company: 6 million likely, not confirmed", and four names at the foot.

In the closing conversation Raul, who runs the data programme, says it was a failure. Marta disagrees: "today we learned three things the panel did not show". The customer's name changes from company to company. One person is the finance company's system. And the colour of a cell carries risk information.

Nobody there speaks of Adélia as a problem, and that was agreed beforehand. When she comes back, Jussara goes to her office with a coffee and one question: "what does the yellow mean?". It meant that the guarantee was being disputed in court. It was the most important information in the spreadsheet, and it had never left it because **nobody had asked**.

The drill cost a morning for nine people. It showed principles 2, 3, 4, 5 and 6 failing, each in a place with an address. No hundred-page document would do that by lunchtime.

# linhas
## Twelve paragraphs become twelve Tuesday questions
To translate is to choose. The table below is our choice for the paragraphs that give the most work. The second column says what the text asks for, in our summary. The others are translation.

| par. | the text asks for | the question that tests it | the proof that stays |
|---|---|---|---|
| 22 | trade-offs between principles, known to whoever decides | does the board know what we traded for speed? | the sentence on the first page, dated |
| 23 | leaving out only what does not change the decision | who said this does not change it, and with what sum? | the sum and the name |
| 27 | service levels for risk data, in-house or outsourced | what happens if the load is three hours late? | the agreement and the quarter's delays |
| 29 | considering data in acquisitions and new products | on what day did the last product launched reach the risk base? | the launch date and the date of the first row |
| 33 | single identifiers for companies, customers and accounts | how many names does our largest customer have? | the list of names |
| 34 | an owner of the data in the business and in technology | who answers if this field is wrong at six in the evening? | the name, and the last time they answered |
| 36 | reconciling with sources, including accounting where appropriate | what was the largest difference of the month, and why? | the record with cause and owner |
| 39 | documenting the processes, manual workarounds included | how many steps depend on somebody typing? | the count, month by month |
| 43 | measuring and monitoring completeness | against which list, and who keeps it? | the list and its date |
| 47 and 70 | deadlines for normal days and for crises, tested | when was the last drill, and how long did it take? | the clock of the drill |
| 53 | an inventory of validation rules | has any rule failed this year? | the failure and what was done |
| 69 | confirming with recipients that the report is useful | which page does nobody read? | the page that was removed |

Look at the third column. No question accepts "yes" as an answer. "Do you have a data owner?" always gets a yes. "Who answers at six in the evening?" gets a name or a silence.

## A control card, filled in
A control with no card becomes a habit, and habits move with people. This is the card Alameda wrote for the finance company.

| field | content |
|---|---|
| principle | 4, completeness |
| translated sentence | every company on accounting's list has a row in the risk base, every working day |
| outside source | list of group companies, kept by accounting; changes with a corporate act |
| when it runs | at 7 a.m., before the calculation |
| what fails | company missing; company not on the list; list unconfirmed for more than 30 days |
| who receives it | the loading team; if not solved by 11 a.m., Jussara; by 3 p.m., the director of risk |
| what the report does | goes out with the absence in writing, at the previous day's value |
| proof | daily result kept, with who dealt with it |
| test of the control | one absence planted per quarter, agreed with the director of risk |
| price | 20 minutes a day of one person, and a late report from time to time |
| who can switch it off | only the director of risk, in writing, with a return date |

Three lines are usually forgotten. **The list expires too**: a complete control against a list from March does not see the company bought in May. **The control is tested**: the one that never failed may be broken, and the only way to know is to provoke it. **Somebody can switch it off**: one bad night, somebody will want to. Better that there be a path than a shortcut.

## What a European supervisor wrote with numbers
The principles avoid numbers. The ECB guide of May 2024 gave some, from what its inspectors had found.

- **Deadline.** A monthly or quarterly report that takes more than **20 working days** to be ready does not allow a timely reaction, in a normal situation [@ecb2024, p. 12 and 13]. The same guide says that in many cases the monthly report took 40 working days or more [@ecb2024, p. 2, note 7]. Do the sum: January's arrived in March.
- **Scope.** Internal, accounting and supervisory reports; the main models; and the risk appetite indicators, with the **critical data elements** underneath them [@ecb2024, p. 8].
- **Lineage.** Complete and up to date, at the level of the attribute, for the indicators in scope [@ecb2024, p. 10 and 11].
- **Register of issues.** Severity, root cause, impact in numbers, person responsible, deadline and date of the repair with evidence [@ecb2024, p. 11].
- **Manual work.** While it exists, with four eyes, documentation and a trail of changes [@ecb2024, p. 12].
- **People.** One or two members of senior management answer for the implementation, without removing the responsibility of the whole body [@ecb2024, p. 6].

The numbers hold for the banks the ECB supervises. Outside, they serve as a borrowed ruler. Say that it is borrowed.

## One base, or several that check each other?
The case refused to "replace every system with a single base". The document supports that refusal in a footnote that many sales proposals forget to quote: you do not need to have one data model; where there are several, you need robust automated reconciliation between them [@bcbs2392013, note 16]. At the same time, it asks the bank to **strive** for a single authoritative source for each type of risk [@bcbs2392013, par. 36]. The two sentences live together: one source per subject, and not one source for everything.

The sum shows where the border lies. If five systems have to match each other, two by two, that is $5 \times 4 / 2 = 10$ checks. If all of them match a reference at the centre, it is 5. With twelve systems, 66 against 12. The central reference wins quickly on **number of checks**.

And what does it cost? Everybody comes to depend on it. An error in the reference passes all twelve checks as if it were true, because all of them compare with it. It is the common blindness of [aula:tresLinhas], now in the form of a database. So, even with the reference at the centre, keep two or three direct checks between pairs that matter. At Alameda, accounting against the bank.

In either design, the piece that decides is the humblest: the **identifier**. If Itaguará has three names, no architecture adds up. The table that says "these three are the same customer" is the most valuable data product in the group, and is usually kept by somebody whom nobody remembers to invite.

## The register of differences, with seven columns
Alameda closed the morning of the case with two lines. Here they are, in the format it started to use.

| no. | where | value | cause | owner | by when | how we will know it is over |
|---|---|---|---|---|---|---|
| 31 | finance company | 100 | the load did not run; the failure tells only whoever is on call | loading team | today, 11 a.m. | row present for 5 working days |
| 32 | leasing | 20 | contract closed at 6.40 p.m.; the load reads up to 6 p.m. | Célio | the 30th | no contract after the cut-off in the month |

The last column separates repairing from promising. On line 32, "correct the contract" would take ten minutes and make the 20 disappear today. The problem would return at the next signature after six o'clock. The cause is the cut-off time, and the repair is a conversation between leasing and the loading team.

Count once a quarter how many lines have the same cause. If the words "cut-off" appear eleven times, you do not have eleven problems.

## Five questions for whoever sells the solution
Many people offer "BCBS 239 ready to use". No tool meets a principle, because the first two are about people and responsibility. Some help a great deal. These questions separate one thing from the other:

1. **"Where does the list of what should be here come from?"** If the tool only looks at what arrived, it is an $f(B)$, and the theorem in "Watch it unfold" applies to it.
2. **"Show me a failure it found, and how long somebody took to deal with it."** Finding is the cheap half.
3. **"What happens to the manual step that stays outside it?"** Ask for it to appear on the map, even unconnected.
4. **"Who, in our house, will maintain the rules two years from now?"** The name has to be somebody you know.
5. **"Can we run a drill with it before signing?"** One morning, one question in an envelope, our own data.

## Start from the decision, and go down to the data
The temptation is to start by listing fields. Thousands of them. The document suggests the other end: whoever receives the report **defines what they need** and says when it does not serve [@bcbs2392013, pars. 64 and 65].

1. **Choose one decision** the board takes with risk data. At Alameda: the credit limit per economic group.
2. **Write down what would change the decision.** An error of 5 in 1,000 does not. The absence of a whole company does.
3. **Find the indicator** and the few fields that hold it up. There are usually fewer than ten.
4. **For each field, one control sentence** and one outside source.
5. **Run a drill with a stopwatch.**
6. **Only then** move to the next decision.

The path looks slow. Compare it with the alternative: eighteen months of dictionary, four thousand terms, and the board still not knowing whether the finance company was in the total.

# quebre
## Four hundred million, and then seventy-five more
In October 2020, the American regulator of national banks fined Citibank 400 million dollars for failures in data governance, risk management and internal controls. The text names, in so many words, risk data aggregation and regulatory reporting [@occ2020, p. 1 to 4]. The bank signed without admitting or denying the facts, as is usual in such agreements.

Two findings in that document matter more than the amount.

- **Reporting to the board about the quality of the data itself was inadequate**, and that hindered the oversight the board was meant to exercise [@occ2020, p. 3 and 4]. The board did not know how much it did not know.
- **Pay programmes did not encourage effective risk management** [@occ2020, p. 3]. It is on the list of findings, beside technology.

In July 2024, another penalty, of 75 million. The regulator recorded that the bank had taken steps and was still taking them, and that progress was neither sufficient nor sustainable. It added that there were no processes to follow the **effect** of data problems on what was sent to regulators [@occ2024, p. 2 and 3]. On the same date, an amendment added demands to the 2020 order. In December 2025, that amendment was terminated [@occ2025]. The terminating document deals with the amendment, and not with the original order.

What should a company that is not a bank take from this? Four years of real work may not show, if nobody can say **which number got better because of them**. Ask your data programme for one sentence a quarter: "we used to get X wrong; now we get Y wrong". If there are only sentences about deliveries, the programme is measuring itself.

::: limite What these documents are
They are the regulator's texts, in agreement with the bank. They do not carry the bank's version or the technical details. They do not say that a customer lost money because of this. And a bank that was fined is not, for that reason, worse than one nobody examined.
:::

## The condition that got lost between two areas
In March 2013, a committee of the American Senate heard managers from JPMorgan about the losses of a derivatives portfolio the year before. One passage of the testimony reads as if written for this lesson.

The bank had a new model to measure the risk of that portfolio. The area that reviews models approved it with a condition: **automate the entry of data**. That did not happen. The author of the model himself typed the data at night, into spreadsheets that had formula errors. At the hearing, the senator asked the executive who headed the unit whether she knew of the condition. She answered that at the time she did not, and that a demand like that would have gone to the risk area [@psi2013].

Nobody ignored the control. It was carried out, by competent people, and it produced the right sentence. The sentence fell between two areas. Each could say, sincerely, that it belonged to the other.

**Approval with a condition is a debt with a date.** At Alameda, it goes into the register of differences, with an owner and a deadline, and the model loses its validity on the day the deadline falls. That is the difference between "approved, provided that" and "approved until".

## The number gets less reliable when you need it most
Taylor Begley, Amiyatosh Purnanandam and Kuncheng Zheng examined 497 bank-quarters of large banks in the United States, Europe and Canada, between 2002 and 2013. Each bank declares how much it may lose on a bad day. Then you count how many times the loss went beyond what was declared.

When a bank's own capital fell, the surprises of the following quarter rose: one standard deviation less capital came with 1.17 more surprises, against an average of 0.54 [@begley2017, p. 3 and 4]. Underestimation was more frequent in periods of high systemic risk. The authors sum it up in a hard sentence: the measures that banks report are least informative precisely when they matter most [@begley2017, abstract].

They put this down to the incentive to save capital, and use a discontinuity in the rules to support the causal claim. It is about market models, and not about Alameda's credit total. The warning holds for both. The day of the squeeze changes the data **and** changes whoever produces it. A control that depends on the goodwill of the person who will be judged by the result weakens in the same hour in which the result gets worse.

The other side of the fence matters too. Anna Costello, João Granja and Joseph Weber showed that American banks under stricter supervisors more often correct reports already filed, above all before recessions [@costello2019]. A correction is ugly, and may be a sign that somebody looked.

## The programme that becomes its own end
Patricia Bromley and Walter Powell separate two kinds of decoupling. The first is old: the rule says one thing and practice does another. The second is more common today, and harder to see: practice **follows** the rule, and nobody knows whether it leads to the result. The consequences they list describe many data programmes. The internal structure gets more and more complex, the organisation lives in permanent reform, and resources move away from the central goal [@bromley2012].

The signs, in our subject: the dictionary grows and nobody consults it; lineage is "87% complete" and nobody says of what; there is a committee to follow the committee. All of that is compliance. None of it answers how much the group has with Itaguará.

The test is that nine o'clock envelope. A half-day drill every six months measures the end. The rest measures the means.

## Green, green, green
There are six days until the board meeting. Raul, who has run the data programme for two years, sends the final version of his page. Two years of budget, eleven principles, eleven green lights. On principle 4, beside the green: "complete".

```svg alt="Three steps rising: finance firm, typed by hand, red; the programme, with a plan, yellow; the board, complete, green" legenda="Climb the steps from the left. Nobody lied at any of them. Each one rounded a little."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The colour changed on the way up</text><rect x="8" y="168" width="122" height="70" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="69" y="197" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">finance firm</text><text x="69" y="221" font-size="15" text-anchor="middle" fill="#fb8b8b">typed by hand</text><rect x="139" y="112" width="122" height="70" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2.5"/><text x="200" y="141" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">the programme</text><text x="200" y="165" font-size="15" text-anchor="middle" fill="#facc15">“with a plan”</text><rect x="270" y="56" width="122" height="70" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="331" y="85" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">the board</text><text x="331" y="109" font-size="15" text-anchor="middle" fill="#34d399">“complete”</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">The same fact, on the same day.</text></svg>
```

Jussara reads it and stops at the light for principle 4. She was there on the morning of the drill. The finance company still sends Adélia's spreadsheet. It arrives every day, which is new. It is typed by one person, which is not.

Raul is not lying. His word means "every company appears in the base". That has been true since November. He has three other things on his mind. The finance director said, in October, that there would be no third renewal. Eight people in his team have contracts until March. And last year, an honest amber from another area turned into forty minutes of questions and a budget cut.

Marta, from accounting, has already chosen a side. She wants the light to be red, because for months she has been asking for the accounting base to be the official one, and a defeat for Raul would help. She says so to Jussara in the corridor, with more frankness than she should: "you saw it with your own eyes. Say it, that is all".

Notice where Jussara stands. She answers for the architecture of the whole group. She needs Raul to put the finance company right. She needs Marta to keep the list of companies. Both want her as a witness.

Before looking for either of them, she rewrites her own sentence until it fits into something both can check: "the finance company arrives every day; the value is typed by one person; in the drill, it took more than four hours". There is no adjective in it.

Then she goes to Raul's office, on Monday, with the door closed.

"Your light is right about what it says. What worries me is what the board will understand. They will hear that they can trust the total in a crisis. Today they cannot: the finance company depends on one person."

"If I put amber, in March there is no programme. Then the finance company stays like that for ever. Is that what you want?"

It is a good question, and she has no ready answer. There are two honest paths, and both cost something.

**Change the colour.** Amber on principle 4, with one line: "the finance company arrives every day, typed by one person; automating it costs four months". Raul is exposed. He may lose the money, and with it the only team able to do the repair.

**Keep the colour and change the caption.** Green means "every company present", written underneath, with the note about the finance company on the same page. It is true, and it protects Raul. If the board does not read the caption, and boards read colours, Jussara will have signed a misunderstanding.

She proposes a third thing, which exists only because she went to talk beforehand: **split the light in two**. "Arrives" stays green, and the merit is his. "Holds in a crisis" turns amber, with Thursday's drill as proof and the request for four months beside it. The amber stops being a bad mark and becomes the case for renewal.

Raul thinks until Wednesday. He accepts, and asks to be the one who presents the drill. Jussara agrees on the spot. Marta is disappointed, and Jussara goes to talk to her too: "the discussion about the official base is a good one and deserves its own agenda. In this one, I bring only what I saw".

The board renewed for six months, and not for twelve. Nobody won everything.

Research helps to explain why the scene is so common. Frances Milliken, Elizabeth Morrison and Patricia Hewlin interviewed forty people: most had already kept quiet in front of a manager about something that worried them. The reason most often given was the fear of being seen in a bad light and spoiling relationships [@milliken2003]. On the banks' side, supervisors noticed that many judged themselves further ahead than they were, and some declared themselves compliant while they had been correcting serious problems for years. The explanation the Committee gives is a generous one: they understood the principles **narrowly** [@bcbs2023, p. 6]. Like Raul.

::: exercicio Two sentences for the corridor
Marta insists: "If you do not tell the board it is red, I will, and I will tell them you knew". Write Jussara's reply in up to four sentences. Then say what she should do in the next two hours.
:::
::: solucao
One possible reply: "What I know is written on the page, with my name on it, and the board will read it. If a fact is missing, tell me which, and I will add it today. If it is the discussion about the official base, I support it having its own hour, and you present it. I would rather you heard this from me: I will not use the finance company to settle that."

In the next two hours: tell Raul that the conversation took place, without describing the tone; check that the page does carry the fact Marta cites; and, if there was a real threat, tell Jussara's manager, with the exact words, and not with the interpretation.

**Marking, from 0 to 5.** Hides nothing the board needs to know (2). Invites correction with a fact (1). Separates the two subjects (1). Does not belittle Marta, who is right about the official base in part of the cases (1). A reply that promises silence, to one side or the other, scores zero on the first item.
:::

**Someone at principal level** notices that the conflict was in the word "complete", and that a single light could not hold two meanings. The work of architecture that week was a caption. **Whoever sits on the board** should notice something about themselves. The year before, the board punished an amber with forty minutes of questions and a cut. It taught the whole company which colour to use. If you want to know the truth about the data, start by thanking, in the minutes, the next amber light.

## Why the finance company never asked to improve
For six years, the finance company knew the load was fragile. Why did it not repair it? The quick answer is carelessness. The sum says something else.

Automating costs 12 of effort, in some unit. For the finance company itself, the gain is 5: Adélia takes a holiday in peace. For the group, the gain is 60: the leadership decides well in a crisis. Added up, it is well worth it. Only, whoever decides to spend is the finance company, which compares 12 with 5. It does not do it, and from its own point of view it is right.

It is the same mismatch supervisors saw in 2010, when they noticed areas competing for the same money and infrastructure projects cut in the name of the year's result [@ssg2010, p. 10]. And it explains why the American regulator put pay on the list of findings.

Three repairs change the sum, and each has a defect:

- **The group pays.** The finance company compares zero with 5, and does it. The defect: it asks for everything it always wanted, and calls it risk data.
- **The group orders.** It is done because it was ordered. The defect: with no new money, something disappears, and nobody says what.
- **The group measures and shows.** The target of whoever runs the finance company includes a complete load. The defect is in [aula:goodhart]: the load arrives complete, with values repeated from the day before.

Jussara usually proposes the first with a limit: the group pays for the **first** automation, the finance company pays for upkeep, and both sign. Before calling an area resistant, do the sum from where it stands.

## Who pays for the perfect total
- **The small company in the group.** The standard is designed for the bank and reaches the finance company with twelve people. The principle of proportionality exists and is worth invoking [@bcbs2392013, par. 13].
- **Whoever closes the month.** Each new check falls on the same hands, in the same week. Add up the hours before approving the tenth control.
- **Whoever types.** Adélia kept the group informed for six years and appears in the report as a "manual workaround". When her work is automated, agree beforehand what she will do next. And give her credit for the yellow.
- **The budget of everything else.** A consultancy's estimate, cited by Joerg Orgeldinger, speaks of about 230 million dollars for an average global bank and 75 million for a domestic systemic one [@orgeldinger2018, abstract]. It comes from people who sell the service. Take it as an order of magnitude.

And is it worth it? We did not find a study that measures the effect of BCBS 239 on losses. There is a neighbouring clue. Nicola Pierri and Yannick Timmer found that American banks with more technology before the 2008 crisis had fewer overdue loans during it: one standard deviation more of adoption came with 10% less, against the average [@pierri2022, p. 2]. They measure computers per person, and put the gain down to better selection of borrowers, and not to risk reporting. It is a good sign, about something else.

## When not to use BCBS 239 as a ruler
**You are not a financial group.** The ideas are useful: an outside list, a drill, a declared limit. The acronym is not. In a chain of clinics, it only adds fear.

**The decision does not depend on a sum.** If each shop decides alone, aggregating in four hours solves a problem nobody has.

**The data at the source is wrong.** Aggregating a bad record quickly delivers the error sooner. Start at the source.

**There is a specific demand.** When your supervisor says how to do it, what they said holds, and not the translation in this lesson.

# agora
## One hour on Monday
1. **Choose a number** that somebody above you uses to decide.
2. **Ask against which list it is checked.** If the answer is the system itself, stop here: this is your finding.
3. **Compare by parts,** and not by the total. Use the division in which the owners are different.
4. **Look for the typed step.** Ask "who does this when you are on holiday?".
5. **Write one control card,** only one, with the test and the price.
6. **Book a drill** of two hours, with a question in an envelope.
7. **Take to the owner of the number one sentence without adjectives** about what it does not include.

::: exemplo The note that started to appear on the first page
"Group credit exposure on 14 May: 880 million. It does **not include** the finance company (100 million the day before; the load failed at 6.50 a.m.). Leasing is 20 million below accounting, because of contracts closed after 6 p.m. With both, the total would be close to 1,000. No limit changes band with this difference. Checked by Otávio and Marta at 4.20 p.m."
:::

The sentence that makes the difference is the last but one. Saying what is missing is honest. Saying **whether it changes the decision** is useful.

## Phrases for the tight hour
- **When they want the number now:** "I have 880 now, and two parts are missing. I deliver in five minutes with the gaps in writing. Does that serve what you are going to decide?"
- **When they say "it is immaterial":** "It may be. Immaterial to which decision? If we write the reason down, I will sign with you."
- **When the subsidiary closes up:** "I do not want to replace your system. I want one sentence a day: up to what time the contracts are complete."
- **When the panel is all green:** "Good. What would turn one of these lights amber?"
- **When the drill goes wrong:** "We found out today, with coffee. Let us write down three things and book the next one."

## Exercises
::: exercicio 1. Which principle failed?
(a) The report has the right sum, but the chart uses the scale of another month. (b) The risk of a foreign subsidiary does not enter, because of a legal limit on sharing data. (c) The system answers well every month and takes three days for a new question. (d) Somebody alters a value in the base with no record. (e) The right report reaches a director who left two months ago.
:::
::: solucao
(a) 7, accuracy of the report. (b) 4, completeness; and the text asks senior management to know the limitation, the legal one included [@bcbs2392013, par. 30]. (c) 6, adaptability. (d) 3, on the integrity side. (e) 11, distribution. In (b), marking "not applicable" is the mistake: the absence has a reason, and is still an absence.
:::

::: exercicio 2. The total that comforts
Compare by company. Reference: A 300, B 300, C 400. Base: A 340, B 290, C 370. (a) What is the difference in the total? (b) And the sum of the differences without their sign? (c) A colleague proposes accepting differences of up to 1% of the total. What do you answer?
:::
::: solucao
(a) $1{,}000 - 1{,}000 = 0$. (b) $40 + 10 + 30 = 80$, or 8% of the total. (c) A limit of 1% on the net total would approve this case, in which all three companies are wrong. Apply the tolerance **by company**, and look at the sum without signs as well. The difference of 40 in A is 13% of A: whoever decides A's limit is deciding with a number that is badly wrong.
:::

::: exercicio 3. Prove it
Prove that a check that receives the base $B$ and the expected **number** of rows $n$ detects any single absence, but does not detect an absence together with an extra row. Which outside information would settle it?
:::
::: solucao
If one row is missing and none is extra, the base has $n-1$ rows, which differs from $n$: it detects. If one right row is missing and one wrong row is present, the base has $(n-1)+1 = n$ rows. As the check sees only the size and content of $B$, and no element of $B$ says whether it is due, it accepts. What settles it is the **list of identifiers** expected, and not the count. It is the case of the brokerage that was sold.
:::

::: exercicio 4. The hour to deliver
There are 24 million unexplained. The value halves every 2 hours, and each hour of delay costs 2 million. (a) Until when is it worth investigating? (b) How much stays open? (c) What is the weak point of defending that number in a meeting?
:::
::: solucao
(a) $\frac{E_0 \ln 2}{mc} = \frac{24 \times 0.693}{2 \times 2} = 4.16$. The logarithm is $1.425$, and $h^* = \frac{2}{0.693} \times 1.425 \approx 4.1$ hours. (b) $24 \times 2^{-4.1/2} \approx 5.8$ million. (c) Somebody invented the cost of an hour's delay. Show the sum with 1 and with 4 million. If the answer changes from "today at three" to "now", the meeting is about that cost, and not about the formula.
:::

::: exercicio 5. Two lists
The legal department knows 150 guarantees, operations know 120, and 100 are in both. (a) How many are there in all, by the estimate? (b) It turns out that operations receive the legal department's list every month and only add to it. What happens to your conclusion?
:::
::: solucao
(a) $150 \times 120 / 100 = 180$. Together the two know $150 + 120 - 100 = 170$, so 10 would be missing. (b) Independence falls. The overlap was manufactured, and the estimate becomes a **floor** of little use. Look for a third source with another origin, such as the public registry for a sample.
:::

::: exercicio 6. Translate a principle
Choose principle 9, clarity and usefulness. Write a control card with an independent source, a proof and a test. Avoid "satisfaction survey".
:::
::: solucao
One possible card. *Sentence:* each page of the risk report supported at least one decision or question in the last six months. *Outside source:* the committee's minutes, which are not written by whoever produces the report. *When:* every six months. *Proof:* one line per page, with the minutes that cite it. *Test:* remove a page nobody cited, with notice, and see whether anybody asks for it back within two months. *Price:* four hours every six months.

**Marking, from 0 to 5.** A source the report's author does not control (2). Something that can fail (1). A test of the control itself (1). A price (1). "The report has an executive summary" scores nothing: it describes the page, and not its usefulness.
:::

## A qualifying case: the purchase that closes in thirty days
::: exercicio 7. What does the board need to know before signing?
Grupo Mirassol, fictional, is about to buy Credifácil, which lends to small shops. The facts:

1. Credifácil has 900 million lent, in 61 thousand contracts.
2. The portfolio runs on a system of its own, from a supplier that no longer answers the phone. The only person who knows the program has resigned, leaving in 40 days.
3. Of the contracts, 7% have no valid customer registration number.
4. The group takes 6 working days to add up its monthly exposure. Credifácil's load, in a test, took 9 more.
5. The commercial director says: "integration gets solved later; the opportunity does not".
6. The finance director shows a plan in which integration costs 4 million. The data department estimates between 9 and 20.
7. The supervisor has already asked, by letter, about the timing of the group's reports.
8. The board decides in 30 days. You have one page.

Write the page. Say what you recommend, what would change the recommendation, which facts do not add up, and what to do tomorrow morning.
:::
::: solucao
**What a good text notices.** Principle 1 is about exactly this: in a material purchase, the board must consider explicitly the effect on risk data aggregation [@bcbs2392013, par. 29(b)]. Fact 2 is the most urgent: in 40 days the knowledge walks out of the door, with or without the purchase. The times in fact 4 may not add up, if the loads can run together; the honest sum is between 9 and 15 days, with the question left open. The 7% in fact 3 are about 4,270 contracts, and nobody has said **how much they are worth**. And the 4 million in fact 6 lie outside the range given by those who will do the work.

**One defensible page.** *I recommend buying on three conditions.* One: a retention contract with the person who knows the system, signed before closing, for twelve months and with a second person alongside. Two: a price that reflects integration at 15 million, the middle of the range, or a part held back until the first checked load. Three: for six months, the group's report shows Credifácil **on a separate line**, with its own timing, so that the mixture does not hide the delay. *What would change the recommendation:* the 7% holding the largest customers, or the person refusing to stay.

**Tomorrow morning:** ask for the value of the contracts with no registration, by band. It is a one-hour query, and it decides more than the whole page. And call the person who resigned, to hear why.

**It is also defensible** to ask for 30 more days, if the supervisor has already shown unease. It costs the opportunity, and the text has to say that to the commercial director with its name and its value.

**Criteria, from 0 to 10.** Treats the person's departure as a main risk (2). Asks for the value, and not only the count, of the 7% (2). Does not add the times up without a caveat (1). Uses the gap between 4 and 9 to 20 without accusing anybody (1). Conditions that can be verified (2). Tells the board what it will not see in the first months (1). Recognises the cost of its own recommendation (1). "Do not buy, because of BCBS 239" with no sum is worth at most 4.
:::

## A research project that fits in one term
**Question.** Does writing on the first page what a number does **not** include change the decision of whoever receives it?

**Method.** Invite people who decide with reports, in companies or on management courses. All receive the same credit limit case. By lot, the report brings: only the total; the total with the absence in a footnote; or the total with the absence and the sentence "this changes (or does not change) the band of the limit". Record the limit chosen, the confidence declared and whether the person asked for more information.

**Data.** About 240 answers, 80 per version.

**Threats.** A decision on paper has no consequence. Whoever agrees to take part reads more than the average. The order of cases teaches: use one case only per person. Publish the design before collecting.

# lembrar
## What is firm and what is our translation
**Firm.** The text of the document, read in full: principles, paragraphs and definitions [@bcbs2392013]. The count of compliant banks: one, three, none, two [@bcbs2017; @bcbs2018; @bcbs2020; @bcbs2023]. The proof that a base does not report its own absences.

**Measured by others.** Banks with falling capital underestimate more the risk they declare [@begley2017]. Stricter supervision comes with more corrections [@costello2019, abstract].

**Our translation.** The twelve questions, the card, the seven-column register, the limits in hours and the table that brings Resolution 4.557 close to BCBS 239. A supervisor may read it another way, and their reading is worth more.

**How far we read.** Of the 27 works in this lesson, 7 were read only in the abstract: Motro, van Hest, Costello, Bromley, Milliken, Prorokowski and Veiga's dissertation.

## Principle or rule: the discussion that does not end
On one side, those who ask for numbers. Orgeldinger criticises the document for being vague: it does not define "governance" or "risk data", and says little about how to do things. For him, this is one of the largest distances between theory and practice in the Committee's rules [@orgeldinger2018, p. 65]. Lukas and Hubert Prorokowski, after hearing 29 institutions, defend the other side: treating the principles as one more compliance task wastes what is good in them [@prorokowski2015].

The ECB guide shows what happens with time. Eleven years later, the 20 working days, the roles and lineage by attribute appeared. The principle turned into a rule from below, as Black foresaw: everybody asks "how much?" until somebody answers.

The way out that seems best to us is to write your own rule **and** to keep the principle beside it. The rule says whether you passed. The principle says whether the rule still serves.

## In Brazil, a path few have walked
A search for "BCBS 239" in the national library of theses returned zero results on 30 December 2026. That does not prove that nobody has studied it: it may go by another name. The closest work we found is Evaldo Veiga's dissertation, at Mackenzie, from 2019. He proposes a manual for continuous data reconciliation for small and medium-sized banks, from the origin of a transaction to its settlement [@veiga2019]. That is precisely the public the principles do not reach.

## Open problems
- **Does better aggregation reduce losses?** What is missing is a study that compares banks before and after, with a similar group that did not change. The difficulty is that the assessments of each bank are secret. Only the supervisor could do it, and may already have the data.
- **Whom does artificial intelligence serve here?** The Committee records that it is promising and that its use is at an early stage, and recalls that the result depends on the quality of the data that goes in [@bcbsnl2026]. A measurable question: does a model that matches customer names find more Itaguarás than a person, and how many does it invent?
- **Can the manual workaround be better?** The text prefers automation, and accepts a balance [@bcbs2392013, par. 38]. Adélia's yellow shows that the hand carries information the field does not have. Nobody has measured how much is lost in the exchange.
- **How do you add up what cannot be shared?** Data and secrecy laws stop some countries sending the detail. Totals by band help little in finding a common customer.

## What would make this lesson change its advice
A study showing that drills do not predict performance in real crises. This lesson bets on them. Or proof that reports with the absence on the first page lead to worse decisions, out of fright. The research project above would serve as a start.

## To take away
- The list comes from outside, and it expires too.
- Two equal totals can hide three errors. Compare where the owners are different.
- "Complete" needs a complement: complete against what, up to what time, according to whom.
- A four-hour drill is worth more than a hundred-page document.
- Give thanks for the amber light. That is how the next one arrives.
