# ideia
## Checking means paying to believe less
The first pass gave three questions: does it exist, does it cover, is it current? They say whether a document **can** be read. The next question is missing: after reading it, how far should I change my mind? A paper that is genuine, about the right service and made yesterday may still tell you nothing, if a bad firm would have obtained it in the same way.

::: definicao Supplier due diligence, in this lesson
The work, done **before a commitment**, of looking for the facts that would make you give up, negotiate or prepare. It ends in a written decision, with what was seen, what could not be seen and what will be watched from now on.
:::

The definition belongs to this lesson. The name used in companies, due diligence, comes from law and finance. César Martins Costa, in a master's dissertation at the Federal University of Triângulo Mineiro, took the practice from the financial market to the supplier register of a Brazilian firm in the electricity sector. His list looks at eight aspects: accounting, technical, tax, ethical, labour, legal, judicial and corporate [@costa2021, p. 8]. Notice that information security does not appear under its own name. Lists are born from what each sector has already suffered.

The European financial regulator gives it three neighbouring duties, which practice tends to mix. Before contracting technology, the institution has to assess the risks, including concentration risk; carry out due diligence on the supplier throughout the **whole** selection; and identify conflicts of interest [@dora2022, art. 28]. The NIST guide adds a warning about humility: the initial assessment should not be treated as exhaustive [@nist161, p. 41].

## Four different things arrive under the name of evidence
| What arrives | Who makes the claim | What lying costs | What you learn |
|---|---|---|---|
| A questionnaire answer | The supplier itself | Little, until someone checks | What it is willing to say in writing |
| A management system certificate | A certification body, paid by the supplier | More | That there is a way of taking care, within a scope |
| An audit report with tests | An auditor, paid by the supplier | More still | Which controls were tested, when and with what failures |
| A test done in front of you | The system | A lot | What happened on that day |

The table is not a ladder whose top step makes the others unnecessary. The recovery test done in front of you says nothing about the firm's accounts. And the questionnaire, so often criticised, does one thing the others do not: it turns silence into a signed statement that the contract can quote later. How to write that clause is a subject for [aula:clausulas].

## When anyone can get the seal, the seal attracts those who need it
The theory that organises this lesson was born in a used-car market. If the buyer cannot tell a good car from a bad one, the buyer pays an average price; at that price, the owner of the good car prefers not to sell. The name is **adverse selection**. The quality seal appears as a remedy. It works under one condition, which fits on a line.

::: teorema A certificate informs only if it is easier for those who deserve it
Let $B$ be the fact that the firm is good and $S$ the fact that it has the seal. With $0 < \Pr[B] < 1$ and $\Pr[S] > 0$, seeing the seal raises confidence, $\Pr[B \mid S] > \Pr[B]$, if and only if $\Pr[S \mid B] > \Pr[S \mid \bar{B}]$.
:::

::: demonstracao
Write $p = \Pr[B]$, $a = \Pr[S \mid B]$ and $b = \Pr[S \mid \bar{B}]$. By Bayes' rule, $\Pr[B \mid S] = \frac{ap}{ap + b(1-p)}$. Since $p > 0$ and the denominator is positive, this value exceeds $p$ when $a > ap + b(1-p)$. That is equivalent to $a(1-p) > b(1-p)$ and, since $p < 1$, to $a > b$. Each step holds in both directions.
:::

Benjamin Edelman used exactly this condition to test trust seals on the internet. He compared about half a million popular sites with an independent safety database. Among those with the best-known seal, 5.4% were not trustworthy. Among those without it, 2.5% [@edelman2009, p. 3-5]. The seal **lowered** confidence. Those who sought it most were those who most needed to look honest, and the certifier relied mainly on what the firm itself declared.

The same study brings the other half of the story. A second seal, which examined applicants more closely, did not have the problem: its sites were slightly more trustworthy than average. It was also slow, had a queue and gathered a few hundred firms [@edelman2009, p. 6]. Certification that informs is expensive and grows slowly. When a seal is quick, cheap and everyone passes, the theorem's condition deserves doubt.

::: limite From website seal to security certificate
The study dates from the 2000s, is about privacy on websites, and its measure of "trustworthy" comes from a commercial product. It says nothing about the ISO 27001 standard or about SOC reports. What travels is the **question**: what kind of firm would try to get this paper and fail?
:::

## A request compares; due diligence checks
The border with [aula:rfp] is one of timing and target. The request compares several firms by what they show. Due diligence takes one or two finalists and looks for what they did not show. A criterion score allows compensation: weak export, good price. Due diligence has questions where nothing compensates.

The neighbours on the other side are exit and risk. If the check finds a weakness you decide to live with, it becomes a line in [aula:registrorisco] and a step in [aula:saida]. Contracting artificial intelligence has questions of its own, in [aula:fornia].

# imagine
## What the report on the house next door shows and what it hides
**Where it is right.** The document is genuine and does not help. The story separates two doubts that tend to go together: "is it fake?" and "what is it about?". Almost everyone asks only the first.

**Where it misleads.** A house has a number on the door. A technology service does not. The supplier may use the same name for two products, host one of them at another firm and change address over a weekend. Finding out **which house it is** is half the work.

**What it hides.** Who paid for the report? In the story, nobody asks. If the owner chose the electrician, paid the bill and means to call again next year, the electrician has a reason not to be strict. The electrician may be honest all the same. The part about auditing shows what happened when someone measured it.

# preveja
## What was left unsaid almost never sounds like an alarm
The supplier answered nineteen of the twenty questions. Predict what the room does with the twentieth. Economic theory makes an optimistic prediction: buyers distrust silence, and so firms end up telling everything.

Ginger Zhe Jin, Michael Luca and Daniel Martin tested the prediction in a laboratory. Those with good news told it. Those with bad news kept quiet, and with reason: the people on the other side **were not suspicious enough**. Silence paid [@jin2021].

It is worth seeing why the theory was optimistic, because the proof shows the exact point where it breaks.

::: teorema If everyone is suspicious in the right measure, only the worst keeps quiet
Each firm has a quality $v$, among a finite number of possible values. It can show it with evidence or stay silent, and it cannot lie. The buyer treats silence as the average quality of those who stayed silent. Then no firm above the worst quality gains by staying silent.
:::

::: demonstracao
Suppose that firms of more than one quality stay silent, and let $s$ be their average. The best among the silent has a quality above $s$, because an average of different values lies below the highest. If it shows the evidence, it is seen as what it is, and gains. So it does not stay silent. Once it is gone, the average falls, and the argument repeats with the next one. The process stops only when all the silent firms have the same quality. If that were a quality above the worst, the worst would stay silent too, in order to look better, and there would be two qualities again. What remains is the worst.
:::

The word that holds everything up is "treats". If the buyer thinks "it is probably like the others" and gives silence the average of the **whole market**, every firm below the average has a reason to keep quiet. That is what the laboratory saw. The market does not correct this on its own. The person who corrects it is the one who reads the folder and asks: "what kind of firm would leave this row blank?".

This explains why "the recovery test did not arrive" vanishes from the minutes. An absence has no page to staple. The remedy is to give it a body: on the due diligence sheet, the row exists before the answer, and an empty field shows as empty.

## The name of the paper takes the place of its content
Another common prediction: "if they have the report, they have the control". A 2026 analysis read 103 reports of the SOC 2 type, issued by 37 audit firms. See what was written inside them.

| Control looked for | Reports that included it |
|---|---|
| Two-step verification for remote access | 77% |
| Two-step verification for accounts with administrator powers | 30% |
| Both | 24% |
| A backup that is offline or cannot be altered | 0% |

Besides that, all of them left the subcontracted providers outside the examination [@hitrust2026, p. 4, 11-14]. Reading this calls for two precautions. The publisher sells a rival certification and chose which controls to look for. And the analysis itself recognises that a control missing from the report may exist in the firm: what you cannot do is use the report to say that it does [@hitrust2026, p. 14].

Even with that discount, the table brings the prediction down. Two reports with the same name can cover different things, because **it is the supplier who describes the controls** to be examined.

## The market does not know what the certificate is worth either
If the certificate were unambiguous good news, stock markets ought to agree. They do not.

| Study | What it analysed | What it found |
|---|---|---|
| Deane and colleagues, 2019 | 111 announcements of ISO 27001 | A positive and significant reaction in share prices [@deane2019] |
| Malliouris and Simpson, 2019 | 76 ISO 27001 certifications, from 2001 to 2018 | A **negative** and significant reaction [@malliouris2019, p. 1] |
| The same authors | 145 seals from the basic British scheme | A positive reaction [@malliouris2019, p. 1] |

All three measure investors' opinion over a few days, and not security. The samples are small and come from different periods. The conclusion that fits is a modest one: anyone who says "certification raises value" or "it is useless" is quoting half the shelf. In this search we did not find a study comparing incidents in similar firms with and without the certificate.

## A ready-made score looks more precise than it is
Omer Keskin and colleagues asked four firms that calculate cyber risk from public data for a score for the **same** organisation, the university where they work. Put on the same scale, the scores were 57%, close to 62%, 68% and 80%. Two firms ranked it among the worst in the sector, one said "high risk", and the fourth gave it a B [@keskin2021, p. 14].

It is a single case, and the authors ask for larger samples. It already supports a better prediction: an outside score is good for noticing **change** in the same supplier, measured by the same firm. Comparing one firm's 68 with another's 80 means nothing.

# rodar
## Start with the cheap question that eliminates most
Ivo has five possible checks and little time. If one of them rejects the supplier, the next ones become unnecessary. In what order should he do them? Intuition says to start with the most important. The sum says to look at two things together: what each one costs and the chance that it closes the matter.

::: teorema The best order is cost divided by the chance of rejecting
Each check $i$ costs $c_i$ and rejects with probability $q_i > 0$, independently of the others. The process stops at the first rejection. The expected cost is lowest when the checks are in increasing order of $c_i/q_i$.
:::

::: demonstracao
Take any order and two neighbouring checks, $i$ and then $j$. Let $P$ be the chance of getting as far as them. The two contribute $P\,(c_i + (1-q_i)\,c_j)$. Swapped, they contribute $P\,(c_j + (1-q_j)\,c_i)$. What comes before does not change. What comes after does not either, because the chance of passing both is $(1-q_i)(1-q_j)$ in both orders. The first order is better or equal when $c_i + c_j - q_i c_j \le c_i + c_j - q_j c_i$. Cancelling the equal terms leaves $q_j c_i \le q_i c_j$, or $c_i/q_i \le c_j/q_j$. If an order has neighbours out of place, swapping them makes nothing worse. Repeating the swaps leads to the increasing order, which is therefore optimal.
:::

The numbers below are invented: hours of work and the chance, in the group's experience, that each check stops a supplier. The program works out the ratio and, to check the theorem, tries all 120 possible orders.

```python rodar
from itertools import permutations

checks = {
    "scope": (1, 0.20),
    "references": (3, 0.15),
    "intrusion": (8, 0.25),
    "accounts": (6, 0.10),
    "recovery": (40, 0.30),
}


def hours(order):
    reach, acc = 1.0, 0.0
    for name in order:
        cost, stop = checks[name]
        acc += reach * cost
        reach *= 1 - stop
    return acc


for name, (cost, stop) in checks.items():
    print(f"{name:12} {cost / stop:6.1f}")

ranked = sorted(permutations(checks), key=hours)
print("best: ", " > ".join(ranked[0]), round(hours(ranked[0]), 1))
print("worst:", " > ".join(ranked[-1]), round(hours(ranked[-1]), 1))
```

The best order takes 30 hours on average, and the worst, 51. The recovery test is the check that rejects most often and comes last, because it costs 40 hours. Reading the scope of the certificate takes one hour and comes first.

Two adaptations for real life. Checks that depend on someone else are placed by **waiting time**, and not only by hours: ask today for what takes three weeks. And if a rejection does not close the case but opens a negotiation, the rule loses strength. At that point, do first whatever changes the price or the contract most.

## When one more check is worth it
There is always one more document to ask for. The decision to stop has a sum too. Let $p$ be the chance of a serious defect, $L$ the loss if you sign with it, $A$ the cost of choosing the alternative, $d$ the chance that the check finds the defect when it exists and $c$ what it costs. It pays for itself when

$$ p\,d\,(L - A) > c $$

With $p = 10\%$, $d = 70\%$, a loss of £600,000 and an alternative that costs £100,000 more, the check is worth up to £35,000. The supervised test from the first pass, if it costs £20,000, pays off.

Each letter teaches you to shorten an argument. If the loss is small or leaving is cheap, $L - A$ shrinks, and checking too much is waste. If you would sign **whatever the result**, the check is worth nothing, however good it is: it does not change the decision. That last case is the most common. The team fills in the sheet with the signing already booked for Friday.

The formula leaves out the false alarm, which makes you turn down a good supplier. That is the subject of the next section.

## The three ways out from the first pass have a turning point
On the first pass, the recovery test was missing, and there were three routes: wait for the report, sign with a condition or pay for a supervised test. Each one bets on something. Give them letters. Let $q$ be the chance that the test fails, $I$ the installation work that is lost if the group has to leave, $T$ the price of the paid test and $W$ the cost of 15 days of lessons without a system.

| Route | Expected cost | What it depends on |
|---|---|---|
| Wait | $W$, always | On how much the school office can bear |
| Sign with a condition | $q\,I$ | On the test going well |
| Pay for the test now | $T$ | On having money and someone to watch |

The condition beats the paid test when $q\,I < T$, or $q < T/I$. With invented numbers, £12,000 for the test and £40,000 of installation, the turning point is at 30%. Whoever believes that Cajueiro really does test, and gives a 10% chance of failure, signs with a condition: the expected cost is £4,000. Whoever heard the silence on the telephone and thinks of 50% pays for the test.

The sum shows where the disagreement between Teresa and Ivo lies. They may want the same thing and hold different values for $q$. Asking "what chance do you give it?" calms people more than repeating arguments. It also hides a large assumption: it supposes that the group **really does leave** if the condition fails. After 45 days of installation, with the school year at the door, many people stay. If you know you would stay, the cost of the condition is not $q\,I$. It is the whole loss of having signed with the defect, and then the paid test wins almost every time.

## A model that is almost always right can be wrong in half its alarms
Risk tools say whether a firm is close to failing. Allisson Silva dos Santos, in a master's dissertation at the Federal University of Paraíba, tested several algorithms on an average of 299 firms a year from the Brazilian stock exchange, from 2010 to 2020. The best one, set against a well-known accounting index, found 321 of the 358 higher-risk observations and wrongly flagged 23 of the other 1,044 [@santos2021, p. 49]. The dissertation uses the names "false positive" and "false negative" the other way round from the usual convention; the sum here follows the quantities.

Those are excellent numbers. What happens if a model with that performance looks at **your** suppliers, among whom failing is rare?

```python rodar
from fractions import Fraction as F

finds = F(321, 358)
false_alarm = F(23, 1044)

print("in 1,000 firms, with the same model")
for at_risk in (255, 100, 50, 20):
    right = at_risk * finds
    false = (1000 - at_risk) * false_alarm
    share = right / (right + false)
    print(
        f"true risk {at_risk / 10:4.1f}%:"
        f" {float(right + false):4.0f} alarms,"
        f" {float(100 * share):3.0f}% right"
    )
```

On the stock exchange, with a quarter of the observations at risk, 93% of the alarms were right. If only 2% of the suppliers are at risk, more than half of the alarms fall on healthy firms. The model did not get worse. The **population** changed.

```svg alt="Two panels with 40 dots. In the first, 37 are filled and 3 are hollow. In the second, 18 are filled and 22 are hollow" legenda="Each dot is an alarm. Filled: the firm is at risk. Hollow: the alarm fell on a healthy firm. The model is the same in both panels."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Stock exchange: 25.5% at risk</text><circle cx="30" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="52" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="76" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="100" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="124" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="124" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="276" y="72" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">37 right</text><text x="276" y="98" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">3 false</text><text x="20" y="172" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Your suppliers: 2% at risk</text><circle cx="30" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="246" cy="194" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="30" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="54" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="78" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="102" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="126" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="150" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="174" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="198" cy="218" r="8" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="218" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="218" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="78" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="126" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="150" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="198" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="242" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="78" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="126" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="150" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="198" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="266" r="8" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="276" y="214" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">18 right</text><text x="276" y="240" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">22 false</text><text x="200" y="314" font-size="15" fill="#a9b7c6" text-anchor="middle">of every 40 alarms from the same model</text><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 266H252"/></circle></svg>
```

There is a second, deeper problem. The study's "firms at risk" did not fail. They were labelled that way by an index. The work compared two indices, and they agreed on only 41.6% of the observations that the first one called higher risk [@santos2021, p. 45]. The algorithm learned to imitate one ruler, and the other ruler disagrees with it. Treat the alarm as a reason to **read the accounts**, and never as a reason to refuse.

## Three papers that repeat the same source are worth almost one
Cajueiro's folder has a certificate, a letter from the certification body and a presentation that quotes both. Three documents. How much confidence do they add up to?

Bayes' rule has a form that answers without effort. Write confidence as **odds**: good against bad. If 9 in every 10 suppliers are good, the odds are 9 to 1. Each piece of evidence multiplies the odds by how many times more likely it is in a good firm than in a bad one.

$$ \frac{\Pr[B \mid E_1, E_2]}{\Pr[\bar{B} \mid E_1, E_2]} = \frac{\Pr[B]}{\Pr[\bar{B}]} \cdot \frac{\Pr[E_1 \mid B]}{\Pr[E_1 \mid \bar{B}]} \cdot \frac{\Pr[E_2 \mid B, E_1]}{\Pr[E_2 \mid \bar{B}, E_1]} $$

The last term is the one that matters. It asks how much the second piece adds **after** the first. The certifier's letter exists whenever the certificate exists, in the good firm and in the bad one. The factor is 1, and the odds do not move. The same goes for the presentation.

Compare that with two pieces from different sources, with invented numbers. An audit report with no serious exception is twice as likely in a good firm. A recovery done in front of Ivo, with data he chose, is five times as likely. The odds go from 9 to 1 to $9 \cdot 2 \cdot 5 = 90$ to 1, assuming that one does not depend on the other. Confidence went from 90% to 98.9% with two documents, and with the first three it hardly moved.

The practical rule fits in one question: **if the first piece of evidence were wrong, would this one be wrong too?** If the answer is yes, it is not a second piece. It is the same one with another cover.

## How long evidence stays valid depends on what can change
The group chose 12 months as its limit. Where does a number like that come from? From how long the thing the paper describes usually stays still. If a firm changes something important, such as cloud, owner or core team, once every $m$ months on average, and if the changes come without warning, the chance that nothing has changed after $t$ months is $e^{-t/m}$.

For a firm that changes every 30 months, a 5-month-old report still describes the present with a chance of 85%. The 20-month-old one, with 51%: heads or tails. For a young firm, which changes every 10 months, the 5-month-old report has already dropped to 61%, and the 20-month-old one to 14%.

The model is crude, because changes come in waves. It teaches two things. The same deadline for every document is a convenience, and not a truth: the accounts of a stable firm age slowly, and the list of who has access ages in weeks. And there is a better shortcut than the deadline: asking **what has changed since the date on the paper**. A signed answer makes the document young again or retires it.

## Average cash tells a different story from the last day's cash
The first pass showed that the balance hides dependence on one customer. It hides the calendar too. A firm can pay its suppliers less in December, receive money in advance and close the year with little debt. The photograph is genuine, and it was taken on the best day.

The British builder Carillion published both numbers. At the end of 2016, net debt was £219 million. The **average for the year** was £587 million [@naocarillion2018, p. 23]. The difference was in the accounts the company itself released. The whole case appears further on.

For a small firm, which publishes nothing, five questions replace a handsome balance sheet:

1. What was the **lowest** cash balance of the last twelve months, and in which month?
2. How much of the income comes from the largest customer, and when does that contract end?
3. In how many days do you pay the people who work for you?
4. If no new customer came in, for how many months could you go on?
5. Who are the owners, and does the firm owe money to anyone who could ask for it all back at once?

The third is the most surprising. Late payment to a small supplier is a sign that appears before the loss, because it is the first loan a squeezed firm takes without asking permission. The reading is this lesson's, and the case further on illustrates it.

# linhas
## Three levels of examination, chosen by how much you would miss the service
Before asking for any paper, decide how much examination the case deserves. The question that sets the level is about you, and not about the supplier: **what happens here if this service stops, leaks or gets things wrong?**

| Level | When | What is done | Working time |
|---|---|---|---|
| Light | No personal data; replaced in a day | Who the firm is, one conversation, a spending limit | 1 to 2 hours |
| Medium | Personal data, or work halted for a day | Scope of the certificate, one reference, export tested | 1 to 2 days |
| Deep | Sensitive data, money or a service that cannot stop | Everything on this page, plus a supervised test and the accounts | 1 to 3 weeks |

The times are this lesson's proposal, for you to correct with your own. The level is decided **before** you know the supplier, and it is written down. Without that, the friendly firm gets a light examination and the unknown one a deep examination, for the same service.

The level also changes later. The grading system began by keeping grades. In the second year, someone asks it to keep students' medical reports. The contract is the same, and the examination it deserves has gone from medium to deep. Note what would make the level rise.

## Confirm at the source that the paper exists
The first pass's third question, "does it exist?", has a technique: never confirm a document with whoever handed it over. The certificate has a number and an issuer; look for the record on the issuer's website, getting there on your own and not through the link in the attachment. The audit report has a firm that signs it; write to its public address. The customer who gave praise has a switchboard.

A mismatch is rarely fraud. The name changed, the certificate was renewed, the person left. Treat the first one as a question. If the explanation does not come or does not fit, the matter stops being technical. The Brazilian rule for providers connected to the financial system is explicit: a false statement, an omission or a difference between what was declared and what was found is grounds for refusing the application [@bcb498, art. 4º-B].

## A certificate has five lines that matter, and the name is not one of them
Take the security certificate from the first pass. It covered the lessons module. How did Ivo notice? He always reads the same five lines.

| Line | What to look for | Bad sign |
|---|---|---|
| Who received it | The legal entity that will sign the contract | The name belongs to the parent company or to a branch |
| Scope | The service, the place and the team you will use | "Development of solutions", with no product name |
| Who issued it | The body, and who recognises it | Nobody can say who supervises the issuer |
| Validity and last visit | Dates within your limit | Valid for three years, visited two and a half years ago |
| What was left out | The list of controls applied and the exclusions, with reasons | "It is confidential", with no alternative |

The certificate confirms that a management system exists in line with the standard, within the scope. The organisation chooses the controls and may exclude some with a justification. For that reason, the analysis already mentioned recommends checking the scope, the statement of applicability and the recognition of whoever certifies [@hitrust2026, p. 8].

An audit report calls for another kind of reading. Start at the end. The **exceptions**, the tests that failed, say more than the opinion on the first page. Then the **controls that depend on the customer**: what the report assumes you will do. If it says that the school removes the access of those who leave, and nobody at the school does that, the control does not exist. Last, the **excluded subcontractors**.

```svg alt="Five parts of the service in rows and two documents in columns. The certificate covers screen, database and support; the audit covers screen and database. Cloud and alert messages have no document at all" legenda="Read each row. A filled box with ✓ means that the document covers that part. The last two rows are the next request to the supplier."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="16" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">part of the service</text><text x="228" y="34" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">certificate</text><text x="338" y="34" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">audit</text><rect x="8" y="50" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="77" font-size="15" fill="#e6edf3" text-anchor="start">grades screen</text><rect x="204" y="57" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 71l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="57" width="48" height="28" rx="6" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="2"/><path d="M330 71l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="8" y="98" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="125" font-size="15" fill="#e6edf3" text-anchor="start">database</text><rect x="204" y="105" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 119l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="105" width="48" height="28" rx="6" fill="#c084fc" fill-opacity=".3" stroke="#c084fc" stroke-width="2"/><path d="M330 119l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="8" y="146" width="384" height="42" rx="8" fill="#17202c" stroke="#334155" stroke-width="2"/><text x="18" y="173" font-size="15" fill="#e6edf3" text-anchor="start">support desk</text><rect x="204" y="153" width="48" height="28" rx="6" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="2"/><path d="M220 167l6 6l11 -13" fill="none" stroke="#ffffff" stroke-width="3"/><rect x="314" y="153" width="48" height="28" rx="6" fill="none" fill-opacity=".3" stroke="#c084fc" stroke-width="2" stroke-dasharray="5 4"/><rect x="8" y="194" width="384" height="42" rx="8" fill="#3b1d24" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="221" font-size="15" fill="#e6edf3" text-anchor="start">cloud</text><text x="283" y="221" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nobody looked</text><rect x="8" y="242" width="384" height="42" rx="8" fill="#3b1d24" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="269" font-size="15" fill="#e6edf3" text-anchor="start">alert messages</text><text x="283" y="269" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nobody looked</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M392 60V280"/></circle></svg>
```

The drawing sums up the trap. Each document may be correct, and together they may still leave a piece of the service with nobody looking. Draw your own case before asking for papers: which parts make up the service, and which document covers each one?

## What the Brazilian rule tells institutions to check before contracting cloud
Banks and other authorised institutions follow Resolution CMN 4,893, as amended in December 2025. A school is not subject to it. The list is useful as a model because it was written by those who have to answer when something goes wrong.

Before contracting a relevant service, the institution checks whether the supplier can ensure [@cmn4893, art. 12]:

| What the rule asks for | The question Ivo would ask |
|---|---|
| Compliance with law and regulation | Which rules apply to students' data, and who tells us if they change? |
| The customer's access to the data | Can I read everything today, without asking permission? |
| Confidentiality, integrity, availability and recovery | Show us the last test of coming back after a failure |
| Certifications the institution requires | For which scope? |
| Access to independent audit reports | The whole report, or only the letter? |
| Information and resources for monitoring | Which screen or notice will we see every month? |
| Separation of customers' data | How do you stop another school from seeing ours? |
| Quality of access controls | Who, on your side, can open a grade? Do you record it? |

Four statements in the rule are worth more than the list. The check has to be proportionate to the relevance of the service and to the risks. It has to be **documented**. The institution must have people able to understand the information it receives. And an approved supplier does not take the responsibility away: whoever contracts still answers for security, confidentiality and compliance with the law [@cmn4893, art. 12 and 14].

The third statement is often forgotten. Asking for a 90-page report that nobody in the house can read is worse than not asking, because it gives the impression that someone read it. The rule is summarised here for teaching. A regulated institution works with the full text and with its risk and legal teams.

## Whoever stands behind the supplier is in your service too
The grading system runs on another firm's cloud, sends messages through a third and keeps attachments with a fourth. You signed with one and depend on all four.

Ask for a sheet with four columns: name of the subcontractor, what it does, which of your data it sees, what happens if it stops. Then mark the ones that also appear at **other** suppliers of yours. If three different contracts depend on the same cloud in the same region, you have a supplier you never chose.

The European rule for the financial sector tells institutions to assess this before signing, under the name of concentration risk [@dora2022, art. 28]. The Brazilian one obliges the supplier to give notice when it subcontracts a relevant service [@cmn4893, art. 17]. The notice helps only if someone on your side has the task of reading it.

## A conversation with a current customer is worth more than three letters of recommendation
The firm puts forward satisfied customers. That does not make the conversation useless: it makes the **questions** more important. Satisfied people report facts too.

::: exemplo A twenty-minute call with another school
**Ivo:** Thank you for your time. I am not going to ask for a score from zero to ten. I would like you to tell me about the last bad day with the system.

**Headteacher:** It was in June. It went down the day before the staff met to settle the grades.

**Ivo:** How did you find out?

**Headteacher:** A teacher rang the office. The firm told us about two hours later.

**Ivo:** And what changed after that?

**Headteacher:** They started warning us by message. It has gone down again since, briefly, and they did warn us.

**Ivo:** Is there anything you do by hand because the system does not do it?

**Headteacher:** The records of students who transfer in. Lúcia types them all.

**Ivo:** If you were starting today, what would you put in the contract?

**Headteacher:** The name of the person who looks after us. They changed three times in a year.
:::

No answer was praise or a complaint. Ivo came away with four facts: a warning time, an improvement, a manual task and a clause. Ask for a customer who **left** as well. The firm may refuse, and the refusal goes on the sheet as a fact, without interpretation.

## The recovery test is an event, with a time and a witness
"We do test it" becomes evidence when it answers five questions. What was switched off? Who chose the time? How long did it take until someone was working again? How much data was lost, in minutes? What went wrong?

The last one is the best. A test report without a single problem describes a gentle test or an incomplete report. Be less wary of a firm that shows three failures and the corrections than of one that shows a green page.

Compare the result with what the school needs, and not with a handsome number. Coming back in four hours is excellent in March and unacceptable on the day the grades are settled. How to set those limits is a subject for [aula:sla].

## An intrusion test is about whatever was attacked
Many firms offer an intrusion test as proof of security. Read it like the report on the house: what the target was, how long the testers had, what they were forbidden to touch and what happened to the findings.

| Question | An answer that helps | An answer that calls for a conversation |
|---|---|---|
| What was tested? | The grading system and its connection to the office | "The company website" |
| Who tested it? | An outside firm, named | The firm's own team |
| How long did it take? | Ten days, with a teacher's and a student's account | An automatic scan one afternoon |
| What did they find? | Seven flaws, with their severity | "Nothing relevant" |
| What was corrected? | Five, with dates; two with deadlines | "It is in progress" |

The financial system's rule turns part of this into a duty: a test at least once a year, done with independence and impartiality, with documented results and a plan for corrections [@cmn4893, art. 22-A]. A firm may have a reason for not sending the full report, because it describes how to attack it. Accept a supervised reading, on screen, with someone of yours who understands the subject. What is not acceptable is a refusal with no alternative.

## A medium check fits in ten working days
Checks tend to get lost for want of a calendar, and not for want of a method. This is a plan for the medium level, with three people working part of their time.

| Day | What happens | Who does it | What is ready |
|---|---|---|---|
| 1 | Drawing of the parts of the service; a single request with everything you want | Ivo and the firm | The drawing; the list sent |
| 2 | Confirmation at the source of what has already arrived | Rute | Certificate record checked |
| 3 to 4 | Reading of scope, exceptions and exclusions | Ivo | First sheet, with gaps |
| 5 | Two calls to customers; search for one who left | Rute | Facts, without adjectives |
| 6 | Remaining questions, in one message | Rute | A reply date agreed |
| 7 to 8 | Export done by the school; reading of the accounts | Teresa and the finance team | Time measured; lowest balance |
| 9 | One-hour conversation about the sheet | All three | Recommendation and conditions |
| 10 | Decision | The directors | Sheet signed, with an expiry date |

Two details save weeks. **A single request** on the first day, because each stray message costs the supplier another internal round. And **one person** who answers for the calendar. Without that person, the check ends when the contract deadline arrives, with whatever is in the folder.

## The firm is under examination, and its people have rights
At some point the idea comes up of investigating the owners, the background of team members or what they post online. Stop before that. Personal data has a law of its own, seen in [aula:lgpd], and curiosity is not a purpose.

Three limits help. Ask only for what changes the decision: the name of the support contact does, that person's life does not. Prefer to ask the firm to **guarantee** a precaution, such as checking the background of those with access to students' data, rather than receiving those people's documents yourself. And delete what you did not use. A due diligence folder with suppliers' personal documents is itself a leak waiting for its moment.

The Central Bank's rule requires an unblemished reputation from those who control and manage certain providers [@bcb498, art. 5º]. It is a regulator, with power given by law and a right of reply for those under examination. A school has no such power, and copying the requirement without the safeguard leaves the person without a defence.

## The due diligence sheet that fits on one page
The entries are fictional and continue the Horizonte case.

| Question | What we saw | Date and scope | What we did not see | Decision |
|---|---|---|---|---|
| Has the security management of the grades module been assessed? | New certificate, grades module | 2 months; head office and product team | The list of excluded controls | Accepted; ask for the list |
| Were the controls tested? | Audit report with 2 exceptions | 4 months; without the cloud provider | The cloud provider's report | Accepted; ask for the cloud's |
| Does the service come back after a failure? | Nothing | Not applicable | The test report | **Condition**: no real grade before it |
| Will the firm outlast the time we need to change? | Accounts; 60% of income from one customer | 8 months | The date that contract ends | Risk accepted, with an exit plan |
| Do other customers work well with it? | Two calls | This week | A customer who left; the firm gave no name | Accepted; support contact named in the contract |

**Who saw it:** Ivo and Rute. **Who decided:** the directors, on 14 April. **Valid for:** 12 months, or less if the firm changes owner or cloud, or suffers an incident.

The column that makes the difference is the fourth. A sheet with nothing under "what we did not see" was filled in by an optimist. And the last line keeps the check from becoming a picture on the wall: it says what would bring it down.

## Say what is missing in a way the firm can answer
The worst ending for a check is a list of failures sent without explanation. The firm defends itself, the conversation cools and nobody learns. Compare the two messages Rute drafted for Caíque.

::: exemplo Before and after
**Before:** "Your documentation is incomplete and out of date. Please regularise it urgently, on pain of disqualification."

**After:** "Caíque, thank you for the files. The accounts have been accepted. Three things are missing for the directors to decide: the certificate that names the grades module, an audit no more than 12 months old and the report of the last recovery test. If the test has not been done yet, tell us the planned date: we can agree on a condition. If any document is confidential, we can read it with you on screen. The directors meet on the 14th."
:::

The second says what was accepted, what is missing, why it matters and which ways out exist. It also opens a door that the first one shuts: the firm can admit that it **does not have** the document. You very much want to hear that before signing, and you will hear it only if telling the truth does not cost the contract there and then.

If the final decision is no, write a short letter with the reason that weighed most. A supplier turned down for something it can correct is a good supplier a year from now.

# quebre
## The accounts passed, and the company failed ten months later
In March 2017, the builder Carillion published its accounts for 2016. They showed a company that was profitable and able to pay what it owed. Profit before tax was £147 million. On 10 July, it announced losses of £845 million on contracts. On 15 January 2018, it went into liquidation, with about 420 public contracts under way, among them hospitals, schools and prisons [@naocarillion2018, p. 4, 7, 23].

The British government was not an inattentive customer. It had a policy for strategic suppliers, meetings every six weeks and risk ratings. Even so, the size of July's announcement was a surprise, because it contradicted what the company had been saying and the published accounts [@naocarillion2018, p. 7, 25].

Go back to the first pass's question: does it exist, does it cover, is it current? The 2016 accounts would pass all three. What would reading the content have found?

| What was in view | Where |
|---|---|
| Average debt over the year of £587 million, against £219 million on the last day | In the published accounts [@naocarillion2018, p. 23] |
| Cash generated by operations of £73 million, half the declared profit | In the published accounts [@naocarillion2018, p. 23] |
| A pension deficit that went from £394 million to £805 million in a year | In the published accounts [@naocarillion2018, p. 23] |
| Complaints of late payment to subcontractors since 2013 | In the meetings with government [@naocarillion2018, p. 21] |
| Investors betting on a fall in the share price since 2012 | In public data [@naocarillion2018, p. 21-22] |

In 2017, almost a third of invoices were paid after 60 days, according to the company itself, and the government said it had no way of checking [@naocarillion2018, p. 21].

```svg alt="Timeline from top to bottom: accounts showing a profit in March 2017, three warnings in July, September and November, and liquidation in January 2018" legenda="Read from top to bottom. The document would have passed all three questions right to the end. The losses are provisions announced by the company."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M136 40V268" stroke="#64748b" stroke-width="4"/><circle cx="136" cy="40" r="9" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="120" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">Mar. 2017</text><text x="156" y="45" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">accounts: £147m profit</text><circle cx="136" cy="97" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">10 July 2017</text><text x="156" y="102" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">losses of £845m</text><circle cx="136" cy="154" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="159" font-size="15" fill="#a9b7c6" text-anchor="end">29 Sept. 2017</text><text x="156" y="159" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">losses of £1.05bn</text><circle cx="136" cy="211" r="9" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="120" y="216" font-size="15" fill="#a9b7c6" text-anchor="end">17 Nov. 2017</text><text x="156" y="216" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">will breach loan terms</text><circle cx="136" cy="268" r="9" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="120" y="273" font-size="15" fill="#a9b7c6" text-anchor="end">15 Jan. 2018</text><text x="156" y="273" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">liquidation</text><text x="156" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">document accepted</text><text x="156" y="288" font-size="15" fill="#a9b7c6" text-anchor="start">insolvency declared</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" repeatCount="indefinite" path="M136 40V268"/></circle></svg>
```

Beware of the comfortable lesson. Once you know the ending, every sign seems to shout. Many companies have an average debt higher than the last day's, pay late and stay alive. The report also says that the accounts may not have shown the full extent of the problems, and former directors stated that almost all the practices criticised followed accounting standards or had been disclosed [@naocarillion2018, p. 25].

The conclusion that survives is narrower. An auditor's clean opinion does not answer **your** question, which is whether the company will be standing during your contract. And when the answer is uncertain, the exit plan is worth more than another round of analysis. What the government did in the final months, including the lack of a complete list of contracts, is in [aula:saida].

## The data were there, and nobody was paying for the electricity
2e2 was a British technology services company with data centres of its own. On 28 January 2013, it went into administration. Days later, customers received a letter. The twenty largest firms were to cover most of the bill, and each smaller customer, £4,000 plus tax, to keep the equipment running. The deadline was Friday, at 5pm. Without enough money, everything would be switched off at once. Moving all the data out could take up to 16 weeks [@itpro2013].

No security certificate failed in this story. The data were still intact and protected. What was missing was the money for electricity and wages. A check that asks only about technology does not see this risk, and one that looks only at finances does not ask how many weeks it takes to get the data out.

The question that joins the two: **if the firm stops on a Monday, on what day do we have our data somewhere else?** Compare the answer with how long its cash lasts. It is Teresa's sum from the first pass, with a real deadline in place of the invented one.

## Who pays for the audit changes what it finds
How far is the auditor's independence a detail? Esther Duflo, Michael Greenstone, Rohini Pande and Nicholas Ryan managed to measure it. In the Indian state of Gujarat, factories hired and paid for audits of their own pollution. The readings bunched slightly below the legal limit, and the check measurements showed higher values. In 29% of cases, the report declared a compliance that did not exist [@duflo2013, p. 4].

The experiment drew half of the 473 plants by lot for another arrangement: an auditor assigned at random, paid from a common fund, at a fixed rate, with a 20% chance of a surprise check visit and, in the second year, a bonus for accuracy [@duflo2013, p. 3]. False declarations of compliance fell by 80%. The plants in the group began to pollute less [@duflo2013, p. 4].

The most instructive detail is this: comparing the **same auditors** in both groups, the effect remained. The people were no better and no worse. The arrangement was different. The authors warn that the package was tested as a whole, so nobody can tell which piece did what, and that the result may not hold in other sectors [@duflo2013, p. 4-6].

The step to technology is this lesson's. Security reports are, as a rule, paid for by the supplier under examination, which also chooses who examines. That does not make them false. It makes it reasonable to ask who chose, whether the firm was changed recently and whether you can, from time to time, check for yourself. In a large contract, one sample test a year plays the part of the surprise visit.

The concern is not hypothetical. In December 2026, the page of the American body that maintains the SOC standard carried a notice: it is looking into allegations, published anonymously, about the practices of a company that sells compliance services linked to these reports [@aicpa2026]. They are allegations, and not findings. The practical lesson existed already: ask who signed the report and whether that firm goes through peer review.

## The supplier whose link was a person
In July 2025, criminals diverted about R\$800 million from accounts that financial institutions keep at Brazil's Central Bank. The route was a company that connected smaller institutions to the payment systems. According to the report that reconstructed the case a year later, the criminals did not need to break through the security: they recruited an employee, who gave them legitimate access. Less than two months later, another provider of the same kind suffered an attack, also with legitimate credentials, this time from technology suppliers [@finsiders2026].

Which check would have seen this? A certificate, probably not. The useful questions were different. Can one person alone move everything? Who notices an unusual order in the middle of the night? Are **your** institution's keys in the supplier's hands?

The regulator's reaction is a due diligence list with the force of a rule. Since September 2025, with adjustments in January 2026, a provider of this kind needs [@bcb498, art. 3º]:

- capital and net worth of at least R\$15 million, which can rise with volume and number of customers;
- security certification under an internationally recognised standard;
- an independent audit, with a yearly security assessment;
- delivery of that audit's reports **to the institutions that hire it**;
- insurance covering fraud and cyber incidents.

The rule also says that accreditation does not alter the provider's duties to its customers [@bcb498, art. 1º]. And institutions now have to bar service providers from access to their private keys [@cmn4893, art. 3º-A]. Notice the combination: requirements on the firm, periodic evidence and a limit on what it can touch. **Checking does not replace reducing the supplier's power.**

The report also describes the side effect: some companies asked to leave that market after the rules [@finsiders2026]. Asking for more tends to leave fewer suppliers, and fewer suppliers increase the concentration that another rule tells you to avoid.

## Nobody rang to ask about the previous contract
The first pass asks for documents. There is a plainer piece of evidence that many people skip: what happened last time. In the contracting of the American health portal that failed in 2013, the inspectorate pointed out that the agency did not thoroughly review the past performance of those who won two key contracts [@oig2015]. The report does not say that the review would have changed the choice. It says that the review was due and was not done with care.

Past performance fits in three facts per contract: the promised date and the real one, the value signed and the final one, and the reason for leaving, if there was one. Ask for the last three contracts of similar size, and not for the best three. The firm that answers "one of them ran four months late, and here is why" has given you the most useful information in the folder.

## When due diligence becomes a ceremony
Michael Power gave the phenomenon a name in the 1990s: the audit society. Twenty-five years later, he returned to the theme and asked how the idea needs to change in the face of digital surveillance, in which the borders between accounting, security and surveillance become blurred [@power2022]. The question suits supplier checks, which are moving from yearly documents to continuous monitoring.

The ceremony has symptoms you can recognise:

| Symptom | What is happening | What to do |
|---|---|---|
| Every supplier is approved | The question separates nobody | Count how many were stopped or renegotiated in the year |
| The same 300 questions for the cloud and for the caterer | The form protects whoever sends it | Three levels, by the data and by how much the service would be missed |
| The reader does not understand the subject | The paper circulates without a reader | Fewer papers, with a named reader |
| The sheet is dated after the contract | The decision came first | Do not sign the sheet; record what happened |
| The accepted risk has no owner | Accepting has turned into forgetting | A name, a date and what would reopen it |

The ceremony has victims. A firm of six people receives the same 300-item questionnaire as a multinational and spends on it the month in which it should be selling. The large one has a team to answer. A requirement meant to reduce risk ends up pushing purchases towards the biggest firms, and concentration is a risk too. Asking for less paper and running one more short test treats both sides better.

::: debate Trust or check?
**Always check.** A serious defect reaches people who did not choose the supplier: students, patients, customers. Whoever decides owes them the work of looking.

**Trust more.** Checking costs hours on both sides, teaches the supplier to produce papers and damages relationships. Much of what keeps a service standing is people who ring when they notice a problem.

**Where each side is right.** Before the contract, with little shared history and much to lose, checking is respect for those who will be affected. After years, with incidents reported at once, the supplier's candour is evidence no seal can give. A good sign is how it reacts to the first difficult question.
:::

# agora
## Exercises, from scope to the panel case

::: exercicio 1. Three papers, three requests that go back
A credit cooperative is going to use the collections app of a firm called Umbu. What arrived: (a) a security certificate in the name of "Umbu Participações", when the contract will be with "Umbu Tecnologia"; (b) an audit report covering January to June of last year; (c) a letter from the bank saying that Umbu has been a customer for ten years. For each one, write what it proves and the message that goes back.
:::

::: solucao
(a) It proves that someone in the group went through an assessment. Message: "The certificate is in the name of the parent company. Does it include the activities of Umbu Tecnologia and the collections app? If so, show us the passage in the scope. If not, what does cover the app?"

(b) It proves how the controls worked in that half-year. Message: "Is there a report for the following period? If it is not out yet, send a signed statement of the changes since July: owners, cloud, team, incidents." The statement is not an audit. It creates a claim that the contract can quote.

(c) It proves that the account has existed for ten years. It says nothing about debt, late payment or balance. Message: "Thank you. For the financial part, we need the lowest balance of the last twelve months and the share of income that comes from the largest customer."
:::

::: exercicio 2. The seal everyone gets
Among the suppliers in a sector, 90% are good. A seal is obtained by 95% of the good ones and by 90% of the bad ones. (a) How much does confidence rise on seeing the seal? (b) What if certification became stricter and only 30% of the bad ones passed? (c) In case (a), which tells you more: having the seal or not having it?
:::

::: solucao
(a) $\Pr[B \mid S] = \frac{0.95 \cdot 0.9}{0.95 \cdot 0.9 + 0.90 \cdot 0.1} = \frac{0.855}{0.945} \approx 90.5\%$. It rose by half a point.

(b) $\frac{0.855}{0.855 + 0.03} \approx 96.6\%$. The chance of being bad fell from 10% to 3.4%.

(c) Not having it. Without the seal, the chance of being good is $\frac{0.05 \cdot 0.9}{0.05 \cdot 0.9 + 0.10 \cdot 0.1} = \frac{0.045}{0.055} \approx 81.8\%$. Its absence moves confidence by 8 points, and its presence by half a point. That is what to expect of a seal that almost everyone has: it works as a coarse sieve, and not as praise. Even so, 8 in every 10 firms without the seal are good, and refusing them all would have a price.
:::

::: exercicio 3. The order, with waiting times
Use the five checks in the program. (a) A colleague proposes starting with the recovery test, "which is the most important". How many extra hours does that cost on average, keeping the others in the best order? (b) The intrusion report takes three weeks to arrive. Does that change the order of the **requests** or the order of the **reading**?
:::

::: solucao
(a) With recovery first, the cost is $40 + 0.7 \times$ (the cost of the other four in the best order). The four cost $1 + 0.8 \cdot 3 + 0.68 \cdot 8 + 0.51 \cdot 6 = 11.9$. Total: $40 + 8.33 = 48.3$ hours. In the best order it is $11.9 + 0.459 \cdot 40 = 30.3$. Rushing to the most important check costs 18 hours per supplier.

(b) The order of the requests. Ask for the report on the first day, together with the certificate. The reading follows the ratio of cost to chance. The two orders differ because asking costs almost no hours and waiting costs calendar time.
:::

::: exercicio 4. The value of a test that sometimes fails
Show that a check that finds the defect with chance $d$ and never gives a false alarm, when it finds nothing, reduces the chance of a defect from $p$ to $\frac{p(1-d)}{1-pd}$. Work it out for $p = 10\%$ and $d = 70\%$. What would you say to someone who claims "it passed the test, so it is safe"?
:::

::: solucao
Finding nothing happens in two ways: there is no defect, with chance $1-p$, or there is one and it escaped, with chance $p(1-d)$. The sum is $1 - p + p - pd = 1 - pd$. By Bayes' rule, the chance that there is a defect, given that nothing was found, is $\frac{p(1-d)}{1-pd}$.

With the numbers, $\frac{0.03}{0.93} \approx 3.2\%$. The risk fell to a third of what it was and still exists. The sentence for the colleague: "before, it was 1 in 10; now, it is 1 in 31. With student data inside, I still want to know how we get out if it turns out to be that one."
:::

## Qualification case: the firm the hospital loves
Boa Vereda Hospital is fictional, and the numbers are invented. It wants to contract Lumeeira, whose system organises the nursing rota and the queue for examinations. Two head nurses have used the system elsewhere and are asking for it. The contract is for three years, and changing would take nine months.

What arrived:

1. A security certificate for the right product, 4 months old.
2. An audit report with three exceptions. One of them: "in 2 of 25 cases, the access of a leaver was removed after 30 days".
3. The cloud where everything runs is outside the report. Lumeeira sent the address of a public page from the cloud provider.
4. Accounts: £6 million in cash on 31 December. In conversation, the finance director said that the lowest balance of the year was £0.9 million, in October. The firm spends £1.4 million a month.
5. Two customers praised it. A third, found by the hospital's team and not put forward by the firm, left last year and said it took six months to receive the complete data.
6. An outside cyber risk score: 61 out of 100, "below the sector average".
7. Lumeeira answered everything within two days and reported, without being asked, a six-hour failure in March.

The board wants to sign in ten days. The current contract ends in 60 and can be extended by three months, at a cost of £90,000.

::: exercicio 5. Write the opinion
In no more than one page: classify each item, say what is still missing, recommend and write the conditions. Say too which new fact would make you change your position.
:::

::: solucao Worked answer with comments
**The item in charge is number 4, together with number 5.** December's balance covers 4.3 months of spending if nothing comes in. October's covered less than three weeks. The hospital would take nine months to change, and a former customer waited six for its data. If the firm stops, the hospital has no time. That weighs more than all the security papers.

**The others, in order of weight.** Item 3 is a real gap: the part that holds the data has not been seen. A public page is not a report, and cloud providers usually supply one on request. Item 2 is a good sign with a task attached: 8% of access removed late, in a system with patient data, calls for the correction and the date. Item 7 is the best evidence of character in the set, because telling cost the firm something. Item 6 is worth little: it is a score, without the reasons, and another scoring firm might give 80. Ask for the list of findings and hand it to Lumeeira. Item 1 passes.

**What is missing.** The sequence of monthly balances and the end date of the largest customer's contract. A complete export test, timed. The cloud provider's report. The result of the last recovery test.

**Recommendation.** Do not sign in ten days. Extend the current contract by three months. The £90,000 buys time for the export test and for the conversation about cash. Sign afterwards, with four conditions: a complete export done by the hospital itself and repeated every six months; notice if cash falls below two months of spending; correction of the access problem before real data goes in; the cloud report every year.

**What to say to the head nurses.** They are right about the system. The doubt is about the firm that keeps it standing. Ask them to draw how the rota would work for a week without it. That paper is the beginning of the exit plan, and nobody would do it better.

**Another defensible answer.** Sign now for one year, and not three, starting on a single ward, with no patient data until the export test. It accepts the financial risk because it reduces its size. It depends on the one-year price being acceptable.

**Weak answer.** "Approved: certificate, audit and references in order." Or "rejected: a score of 61 and exceptions in the audit", which punishes the firm for showing its failures.

**What would change the position.** For the better: a new signed contract that doubles the lowest balance, or a complete export done in one day. For the worse: a refusal to show the monthly balances or to run the export test.

**Marking criteria (10 points).** Connects lowest cash, time to change and time to get the data (3). Identifies the cloud outside the report and asks for the right document (1.5). Reads the exception as a task, and not as a failure (1). Gives little weight to the outside score, with a reason (1). Recognises the value of candour (0.5). Conditions that can be checked, with a date and an owner (1.5). Answers the people who want the system (0.5). Says what would change the position (1).
:::

## A research project that fits in six months
**Question.** Does asking "show us" instead of "do you have it?" change what the check finds?

**Method.** With three organisations that contract software, draw the next 60 suppliers by lot between two forms of the same length. One has yes-or-no questions. The other asks for a document or a demonstration on the same subjects. Whoever analyses uses the same decision sheet.

**Measures.** Number of gaps found, conditions written into the contract, days to the decision and hours spent on both sides. Record too how many suppliers give up on answering, by size.

**Analysis.** Compare the groups as they were drawn, including those who gave up. Define beforehand what counts as a gap.

**Threats to validity.** The analyst knows which form arrived and may look harder where a find is expected. Ask a second person to classify a sample of the gaps without seeing the form. More gaps do not mean fewer incidents either, and six months are not enough to observe incidents.

**Care.** A confidentiality agreement with the suppliers, no names in the publication and ethics approval where the institution requires it.

# lembrar
## What is in dispute
**A yearly document or continuous watching?** A report from twelve months ago is about another firm. Automatic monitoring is about today, and only about what can be seen from outside. Outside scores look at open ports and expired certificates on the internet, and in the only case compared here they differed by more than 20 points [@keskin2021, p. 14]. Power asks what happens when auditing and surveillance mix [@power2022]. For suppliers, there is a concrete version: how far may the customer look inside the firm it has hired, and what does it do with what it sees about the people who work there?

**Does requiring certification improve the market?** The answer from the study of internet seals is that it depends on how closely the certifier examines [@edelman2009, p. 6]. The one from the Indian experiment is that it depends on who chooses and pays the auditor [@duflo2013, p. 4]. Neither says that the certificate is useless. Both say that it is a product, made by someone with an incentive, and that the incentive can be designed.

**Whose task is it?** The Brazilian regulator answered with requirements on the provider and also on the institution that hires it. There is an argument for checking once on behalf of everyone: a hundred schools sending a hundred identical questionnaires to the same firm is repeated work. And there is one against: when everyone trusts the same check, its error belongs to everyone too.

## Open problems and how to attack each one
| Question | How to investigate | Main threat |
|---|---|---|
| Do firms with ISO 27001 suffer fewer incidents than similar firms? | Pair firms by sector and size and follow public incident notices | Certified firms may detect and report more |
| Do outside risk scores predict incidents in Brazil? | Keep today's scores and compare them with notices over the next three years | Incidents that are not disclosed |
| Does changing who chooses the auditor change security reports? | Adapt the Gujarat design to a group of buyers who pay jointly | Few firms, which know about the test |
| Does late payment to small suppliers foreshadow failure? | Link databases of protested debts and court-supervised recovery | Late payers may be large and strong |
| How much does it cost a small firm to answer due diligence? | A diary of hours with firms of up to 20 people | Only the survivors answer |

The questions were formulated in this lesson from the limits the works themselves declare. Keskin and colleagues ask for larger samples to test the consistency of the scores [@keskin2021, p. 15-16]. For the others, we found no answer in this search, which does not prove that none exists.

## What would change this lesson
- A large study linking certification to fewer incidents, with comparable firms, would raise the certificate's weight in the opening table.
- If outside scores from different firms came to agree and to predict incidents, they would stop being only a reason to ask.
- The new version of the SOC 2 criteria was out for public consultation in December 2026 [@aicpa2026]. If it starts to demand specific controls, the table of the 103 reports will age.

## Questions for Monday
1. Which parts make up this service, and which document covers each one?
2. What bad firm would try to get this paper and fail?
3. What did we not see? Is it written on the sheet?
4. If the result is bad, do we change the decision? If not, why are we checking?
5. What was the lowest cash balance of the year, and in how many weeks can we get out of here?
6. What can this supplier do alone in our system, and does it really need to be able to?
7. Who reads the next report, in which month, and what would make that person ring someone?

**When to check less.** The service is cheap, keeps nobody's data and can be replaced in a day. One conversation, one test and a spending limit are enough. Save the hours for the supplier that, if it stops, takes the school with it.
