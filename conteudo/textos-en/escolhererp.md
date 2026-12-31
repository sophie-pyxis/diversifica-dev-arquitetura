# ideia
## A company never chooses only a system
The first pass compared three proposals. It is worth looking closely at what each proposal is. Whoever says "we chose B" has chosen four things, and they can fail separately:

| What is chosen | The question | Who suffers if it fails |
|---|---|---|
| The product | does it do today's work, with our data? | those who operate it |
| Whoever implements it | have they done this before, with these people? | the project team |
| The contract | what happens when something goes wrong, and at the end? | whoever pays |
| Life afterwards | who updates the tax rules, mends and answers? | whoever stays |

The list belongs to this lesson. It explains why two companies with the same ERP tell opposite stories. And it shows where a proof with 200 orders sees well, on the first row, and where it sees nothing, on the other three.

::: definicao Defensible choice, in this lesson
A choice in which another person, with the same papers and a year later, can say why each option went out, what was known, what was assumed and what would change the decision. It may go wrong. What it may not be is impossible to explain.
:::

## Two rules for deciding, and the order between them
The knock-out and the score are two old ways of deciding. The first is **non-compensatory**: nothing pays for a zero on something mandatory. The second is **compensatory**: one quality buys another. Write $E_1, \dots, E_m$ for the knock-outs and $v$ for the score. Enseada's rule is

$$ \text{choose } \arg\max_{p \in S} v(p), \qquad S = \{\, p : E_1(p) \wedge \dots \wedge E_m(p) \,\} $$

One consequence helps in the meeting: if a fourth proposal comes in, it changes nobody's "no". Elimination depends on the proposal and the requirement, and never on the competitors. With relative scores that can fail, and [aula:ponderar] shows how.

Kjetil Hansen, Moutaz Haddara and Marius Langseth reviewed the methods for choosing an ERP. They concluded that it is a problem of many criteria, that more than one method is usually combined and that few papers look at the selection phase alone [@hansen2023]. In Brazil, the thesis by Alberto de Medeiros Júnior proposed a multi-criteria procedure for small and medium-sized companies, starting from a difficulty that people who choose know well: the result, good or bad, appears only a long time later [@medeiros2007].

That delay is what makes the choice hard to learn from. Whoever chooses once every ten years has no second attempt to correct the first.

## The proposal nobody presents: staying
Three suppliers sent proposals. The fourth option sends no presentation, because nobody earns a commission on it: carrying on with the current system. It deserves the same sheet, with the same questions.

At Enseada, staying fails at once: the contract ends in 14 months. In many companies it does not. The old system issues the invoice, returns the data because it is in the building, and gets the 200 orders right, since it processed them. It loses on other things: nobody new knows how to use it, the next tax rule is a project, there are no spare parts for the server. Write them down with numbers.

Comparing with "staying" changes the tone of the choice. The new system stops competing with an ideal and starts competing with a familiar Tuesday. Sometimes the conclusion is to replace one part. When the version loses support, the sum has a deadline and a method of its own, in [aula:trocaversao].

## What people who choose say matters
Mark Keil and Amrit Tiwana asked managers in 126 organisations to assess hypothetical ERP profiles, 1,008 assessments in all. Functionality and reliability weighed most. Cost, ease of use and ease of customisation also counted. **Ease of implementation and the vendor's reputation did not come out as significant** [@keil2006].

Alexander Benlian and Thomas Hess repeated the idea with 358 organisations and included open source programs. There, ease of implementation and support weighed much more for the open ERP than for the proprietary one [@benlian2010]. The free ERP provokes a different question: who will look after me?

Keep one suspicion. In both studies, people were assessing index cards, with no manager, no deadline and no friendly salesperson. The next study shows real people choosing, and reputation comes back to the table in force.

## The comparison was not ready: it was built
Neil Pollock and Robin Williams followed a British council for almost a year as it chose a CRM. The method book would say: criteria, scores, winner. What they saw was a team with no ruler that worked for all three proposals. One had no finished product. Another had a product and could not show it. The third had a single customer of a similar kind [@pollock2007].

The team invented measures along the way: letters from customers, a technical proof, the opinion of a market analyst firm, visits. Each measure separated some options and left others tangled. The authors' conclusion lies between two caricatures. The decision was not a calculation. Nor was it only politics with a spreadsheet on top: the measures really did change people's preferences [@pollock2007].

Debra Howcroft and Ben Light, studying the choice of a CRM in a small company, press the other side: open power and hidden power run through the process, between senior management, IT management, vendors, consultants and users [@howcroft2006]. The two readings can live together. **The ruler is made by people with interests, and even so, once written, it holds those people.** That is why it is worth fighting over the ruler early.

## ERP and CRM: two choices, one link
The ERP is usually chosen by those who answer for money and stock. The CRM serves people who spend the day with customers. Ben Light, Christopher Holland and Karl Wills compared buying everything from one house with assembling a set of specialists, and found differences in the complexity of implementation, in the reach of the functions, in the fit with the process and in maintenance [@light2001]. There is no general winner. There is a trade: fewer links to look after, or a better fit for whoever uses it. Whether buying both from the same place pays off is discussed in [aula:erpcrm].

## What this lesson leaves to its neighbours
Writing the request for proposal, running the contest and scoring in a group belong to [aula:rfp]. Weights and sensitivity, to [aula:ponderar]. Buying, building or renting, to [aula:makebuy]. The TOTVS product lines, to [aula:totvslinhas]. Implementing, to [aula:implantarerp]. Measuring dependence and planning the exit, to [aula:lockin] and [aula:saida]. Four questions stay here: in what order to test, what a proof proves, how two systems are chosen together, and what courts and auditors found when someone chose badly.

# imagine
## What the garage door teaches, and who drives the van
**Where it is right.** Two metres are two metres. The door does not negotiate, does not change its mood and answers before anyone falls in love with the colour. And the test costs one tape measure. The best knock-out criteria are like that: cheap, clear and applied early.

**Where it misleads.** The door already exists and is measured from outside. A good part of an ERP's requirements was written by someone, years ago, for a system that is on its way out. Before turning down the tall van, the band should ask whether it will stay in that garage.

**What it hides.** The scene does not show who drives. The drummer thinks about the door; whoever spends six hours at the wheel thinks about the seat. At Enseada, nine people drive this system in ports with no signal, and none of them was at the dealer's.

# preveja
## "We saw it working"
This is the sentence most often said after a demonstration. An English court had to examine what it is worth. The Kingsway Hall, a 170-bed hotel in central London, watched two demonstrations of a reservations system, went to see it at a London club and bought it. Months later, it rejected the system.

The judge described the demonstrations like this: they showed the benefits and did **not** show the problems, or the limits, or how to deal with them. About the visit, he observed that the pressure at a club does not compare with the front desk of a busy hotel [@kingsway2010, § 178]. None of the complaints of the first month had appeared on the salesperson's screen. Part 6 tells the rest.

The right prediction is a modest one. A demonstration proves that **there is a path** on which the thing works. It does not prove that the path is yours.

## "The people who use it recommend it"
At the council studied by Pollock and Williams, the team received letters from customers of all three suppliers. Nearly all were full of praise. When they mentioned a problem, a qualification followed: the fault had been partly the customer's own. As every one of them spoke well, they were no use for separating anybody [@pollock2007].

There is a structural reason. The salesperson chooses the reference. A Brazilian master's dissertation on three companies that use an ERP shows the same filter in research, and does so honestly: the companies were reached through the vendor, and the author warns that the results cannot be generalised [@maganha2014]. If a university has to make that reservation, so does your spreadsheet.

Ask for the whole list of customers of your size and choose for yourself. Ask for one that **left**. And put your questions to those who operate, not to those who signed.

## "Everyone liked it at the training"
Cheri Speier and Viswanath Venkatesh surveyed 454 salespeople in two companies that had implemented sales force automation tools. Right after the training, opinion was positive. **Six months later, the tool had been widely rejected**, and absenteeism and voluntary departures had risen significantly [@speier2002].

It is a 2002 study, with tools from another generation, and without a group that had not received the system, as far as the abstract tells us. It serves as an alarm, not as a rate. For Lívia, the message is direct: the proof of the CRM cannot end on the day of the training. It needs a rainy Tuesday, in the port, in the third week.

## "I'll listen to all three with the same mind"
Michael DeKay sums up a line of experiments: when someone begins to prefer an option, they start to assess the next piece of information in a way that favours the favourite. The effect tends to be sizeable and also appears with more than two options [@dekay2015]. The proposal presented first, if it pleases, becomes the ruler for the others.

::: exemplo A cheap antidote
Before opening each proposal, each person writes, alone, what would make them say no to that one. After the presentation, they compare it with what they heard. It does not remove the effect. It leaves a trail that someone can question, and that already changes the conversation.
:::

# rodar
## Is one hundred and ninety-one better than one hundred and eighty-three?
In the proof, C got 191 orders right and B got 183. Eight more. Marta asks whether the difference is real or whether, with another 200 orders, the ranking could turn round.

The temptation is to compare 95.5% with 91.5%. That throws away the most valuable information: **the orders were the same**. An order that both got right separates nobody, and neither does one that both got wrong. Only the orders that one got right and the other got wrong are of interest. The idea is Quinn McNemar's, from 1947 [@mcnemar1947].

::: teorema The test of discordant orders
Let $b$ be the orders only the first got wrong and $c$ those only the second got wrong. If the two had the same chance of error, then, given the total $b + c$, the number $c$ would follow a binomial with $b+c$ trials and chance $1/2$.
:::

::: demonstracao
For each order there are four outcomes. Let $p_{10}$ be the chance that only the first errs and $p_{01}$ the chance that only the second errs. The total chances of error are $p_{10} + p_{11}$ and $p_{01} + p_{11}$; they are equal exactly when $p_{10} = p_{01}$. Given that an order is discordant, the chance that the error is the second's is $p_{01}/(p_{10}+p_{01}) = 1/2$. With independent orders, the count among $b+c$ discordant ones is binomial.
:::

B got 17 wrong and C got 9 wrong. How many of the errors are **the same orders**? Marta's sheet does not say. The program shows how much it matters: the last column is the chance of seeing a difference this large, or larger, if the two were equally good.

from math import comb


def luck(only_b, only_c):
    n, smaller = only_b + only_c, min(only_b, only_c)
    tail = sum(comb(n, k) for k in range(smaller + 1))
    return min(100, 200 * tail / 2**n)


print("both wrong  only B wrong  only C wrong  luck")
for both in [0, 3, 6, 9]:
    only_b, only_c = 17 - both, 9 - both
    chance = luck(only_b, only_c)
    print(f"{both:10}{only_b:14}{only_c:14}{chance:5.1f}%")

If the errors fell on different orders, C's advantage may be luck: it would happen in 17 proofs out of 100. If C's nine errors were also B's errors, there is hardly any doubt. **The same score, two conclusions.** The information was on the table and was lost when someone added up the columns.

```svg alt="Two panels with 17 marks for proposal B and 9 for C. In the upper one all are coloured, and the chance of seeing that difference by luck is 17%. In the lower one nine marks of each are grey, 8 of B’s remain and none of C’s, and the chance by luck falls to 0.8%" legenda="Each small bar is an order got wrong. The score is the same in both panels, 183 against 191. What changes is how many errors fell on the same order, and only the line-by-line table keeps that."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><text x="12" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">no error in common</text><text x="24" y="63" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">B</text><rect x="44.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="64.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="84.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="105.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="125.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="146.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="166.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="186.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="207.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="227.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="248.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="268.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="288.8" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="309.2" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="329.6" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="350.0" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="370.4" y="44" width="16" height="26" rx="3" fill="#6aaeff"/><text x="24" y="99" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">C</text><rect x="44.0" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="64.4" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="84.8" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="105.2" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="125.6" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="146.0" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="166.4" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="186.8" y="80" width="16" height="26" rx="3" fill="#facc15"/><rect x="207.2" y="80" width="16" height="26" rx="3" fill="#facc15"/><text x="12" y="140" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">chance by luck: 17%</text><text x="12" y="180" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">nine errors in common</text><text x="24" y="213" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">B</text><rect x="44.0" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="64.4" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="84.8" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="105.2" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="125.6" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="146.0" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="166.4" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="186.8" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="207.2" y="194" width="16" height="26" rx="3" fill="#475569"/><rect x="227.6" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="248.0" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="268.4" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="288.8" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="309.2" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="329.6" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="350.0" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><rect x="370.4" y="194" width="16" height="26" rx="3" fill="#6aaeff"/><text x="24" y="249" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">C</text><rect x="44.0" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="64.4" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="84.8" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="105.2" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="125.6" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="146.0" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="166.4" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="186.8" y="230" width="16" height="26" rx="3" fill="#475569"/><rect x="207.2" y="230" width="16" height="26" rx="3" fill="#475569"/><text x="12" y="290" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">chance by luck: 0.8%</text><text x="12" y="322" font-size="15" fill="#a9b7c6" text-anchor="start">grey: order both got wrong</text></svg>
```

Keep the proof as a table of 200 rows by three columns, with right or wrong and the reason. It is a small file, and it answers questions nobody has asked yet.

::: limite The sum assumes that the 200 orders represent something
They are from March. December's scales and the catch that only comes in July are not there. Orders from the same customer resemble each other, and that weakens independence. The test says whether the difference is larger than luck **within that drawer**. Whether the drawer is the right one, only Valdemar knows.
:::

## How to fill a drawer with awkward cases
Two hundred orders drawn at random look like a lot. If a case appears once in every 100, the chance of its not being among the 200 is $0.99^{200} \approx 13\%$. If it appears once in every 1,000, it is 82%. **A random draw finds what is common. What is rare has to be invited.**

That is why the drawer has two halves. The first is drawn from a whole month, and serves to estimate how often things go wrong. The second is chosen, and serves to find out **whether** the system copes. Do not add the two into a single percentage: the chosen half is hard on purpose.

To find the cases for the second half, ask each department:

- which order gave the most trouble this year?
- what do you do outside the system, on paper or in a spreadsheet?
- what happens only in December, at month end or when someone is on holiday?
- which case can no newcomer solve alone?

Change names and document numbers before handing over the drawer. The Brazilian personal data law limits use to the minimum needed for the purpose [@lgpd2018, art. 6, III], and a system test hardly ever needs to know who the customer is. Check the notes column too, which tends to hold a phone number, a debt, a nickname.

## The error that weighs is not the most frequent one
Of B's 17 errors, 11 vanished with a setting. That left 6 partial returns, which ask for an extra step. Six in 200 looks like 3%. See it in hours. If Enseada has 24,000 orders a year and 3% have a partial return, that is 720. At 15 minutes each, they make 180 hours: a month of one person's work, every year. If C gets 9 orders wrong on tax, those may be 9 loads standing still.

So the question after the score has three parts: **how often it happens, how much it costs each time and who pays.** A rare error that stops the lorry is worth more than a common one that annoys. The score from 0 to 10 hides all three.

## In what order to ask
There were nine systems on the long list and four questions: does it suit our size, does it issue the invoice, does it return the data, does it pass the proof with our orders? Each answer costs days of work. The order decides how many days are spent on those who will go out anyway.

::: teorema The cheapest order
Each test $i$ costs $c_i$ and has chance $p_i$ of being passed, with $0 \le p_i < 1$, and the tests are independent. A proposal stops at the first one it fails. The expected cost is lowest when the tests run in increasing order of
$$ r_i = \frac{c_i}{1 - p_i} $$
:::

::: demonstracao
Take an order in which $i$ comes immediately before $j$, and let $q$ be the chance of getting that far. Only the contribution of the two changes if they are swapped. With $i$ first: $q(c_i + p_i c_j)$. With $j$ first: $q(c_j + p_j c_i)$. The former is smaller or equal when $c_i + p_i c_j \le c_j + p_j c_i$, that is, $c_i(1-p_j) \le c_j(1-p_i)$, which is $r_i \le r_j$. What comes afterwards does not change, because the chance of passing both is $p_i p_j$ in either order. An order that is not increasing in $r$ has some neighbouring pair out of place; swapping it never raises the cost, and repeating the swap leads to the increasing order.
:::

The result is known in the inspection of factory parts, under the name of the least cost testing sequence [@kumar2004]. Here, each proposal is a part. The program's numbers are invented.

from itertools import permutations

tests = {"size": (1, 45), "invoice": (3, 60),
         "exit": (5, 50), "proof": (15, 80)}   # days, % who pass


def expected_days(order):
    arrives, total = 1.0, 0.0
    for name in order:
        days, passes = tests[name]
        total += arrives * days
        arrives *= passes / 100
    return 9 * total


orders = sorted(permutations(tests), key=expected_days)
for order in [orders[0], orders[-1]]:
    print(f"{expected_days(order):5.1f} days:", " > ".join(order))
for name, (days, passes) in tests.items():
    print(f"{name}: {days / (1 - passes / 100):.1f} days per exit")

That is 51 working days instead of 184, with the same questions and the same ones eliminated. Notice that the proof with your own data, the most revealing test, comes last: it costs fifteen days and fails few. And that the question about size, almost free, clears more than half the table.

```svg alt="Two bars of working days. Above, size, invoice, exit and proof add up to 51 days. Below, with the proof first, they add up to 184, nearly all of it on the proof" legenda="The length is the time spent on the nine systems, on average. The questions and the ones eliminated are the same. The yellow shrinks because, above, few get as far as the proof. Invented figures."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">cheap first: 51 days</text><rect x="12.0" y="42" width="16.8" height="44" fill="#34d399"/><rect x="30.3" y="42" width="23.1" height="44" fill="#6aaeff"/><rect x="54.8" y="42" width="23.3" height="44" fill="#c084fc"/><rect x="79.6" y="42" width="35.4" height="44" fill="#facc15"/><text x="12" y="132" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">proof first: 184 days</text><rect x="12.0" y="146" width="272.5" height="44" fill="#facc15"/><rect x="286.0" y="146" width="71.6" height="44" fill="#c084fc"/><rect x="359.1" y="146" width="20.4" height="44" fill="#6aaeff"/><rect x="381.1" y="146" width="3.0" height="44" fill="#34d399"/><rect x="12" y="226" width="14" height="14" fill="#34d399"/><text x="32" y="239" font-size="15" fill="#e6edf3" text-anchor="start">size</text><rect x="108" y="226" width="14" height="14" fill="#6aaeff"/><text x="128" y="239" font-size="15" fill="#e6edf3" text-anchor="start">invoice</text><rect x="204" y="226" width="14" height="14" fill="#c084fc"/><text x="224" y="239" font-size="15" fill="#e6edf3" text-anchor="start">exit</text><rect x="300" y="226" width="14" height="14" fill="#facc15"/><text x="320" y="239" font-size="15" fill="#e6edf3" text-anchor="start">proof</text></svg>
```

The sum leaves two things out. The supplier's time belongs to someone too, and asking nine companies for a two-week proof in order to hire one is an abuse that looks like rigour. And tests are not always independent: a system made for your size may well issue your invoice too. In that case, ask first whatever eliminates most **among those left**.

## How many knock-outs a list can bear
Three hundred lines marked "mandatory" look like rigour. Do the sum with nine systems and suppose, generously, that each meets 80% of the requirements, independently.

| Knock-outs | Systems left, on average | Chance that none is left |
|---|---|---|
| 2 | 5.8 | almost zero |
| 5 | 2.9 | 3% |
| 10 | 1.0 | 36% |
| 20 | 0.1 | 90% |

The mean is $9 \times 0.8^k$, and the chance that nobody passes is $(1 - 0.8^k)^9$. With twenty "non-negotiable" requirements, the likeliest outcome is that the company negotiates some of them in a hurry, in the last week, with no record. **A long list does not eliminate systems: it eliminates the rule itself.** Whoever writes the tenth knock-out should say which of the previous nine they agree to turn into a score.

## The best ERP and the best CRM may not make the best pair
Another company, also fictional, already knows it needs both. ERP X costs less than Y. The CRM sold by Y is the one that comes out cheapest, adding its price to the work it leaves on paper. Choosing the best on each list seems reasonable. The program also adds the link between the two, in thousands of pounds over five years.

erp = {"X": 1500, "Y": 1700}            # £ thousand in 5 years
crm = {"X's": 260, "Y's": 140, "separate": 240}
link = {("X", "X's"): 0, ("Y", "Y's"): 0,
        ("X", "Y's"): 380, ("Y", "X's"): 380,
        ("X", "separate"): 100, ("Y", "separate"): 100}
gap = {"X's": 180, "Y's": 90, "separate": 0}   # work on paper

sums = {}
for (e, c), bridge in link.items():
    sums[e, c] = erp[e] + crm[c] + bridge + gap[c]
for (e, c), total in sorted(sums.items(), key=lambda x: x[1]):
    print(f"ERP {e} + {c} CRM: {total}")

The pair made of the two champions, X with Y's CRM, comes fifth out of six. The link between rival products costs 380 and eats up the advantage of both.

This does not contradict the advice to separate the choices. **Test separately, decide on the total.** A salesperson's day is tested without thinking about the ERP. Stock is tested without thinking about the CRM. When the survivors of each list are known, build the pairs, with the cost of the link written by whoever will look after it. With three ERPs and three CRMs that makes nine rows. They fit on one sheet.

## What does paper cost the nine people?
Back to Enseada. The CRM that does not work without a signal costs £90,000 over three years. The other, with the link, costs £220,000. The difference is £130,000, and the meeting argues over whether "it is worth it".

Turn the question round. Nine people, 220 working days a year, three years: that is 5,940 working days. Dividing, $130{,}000 / 5{,}940 \approx 21.90$ pounds per person per day. **The dearer CRM pays for itself if paper costs each of them more than that.** Thirty minutes of typing at night, at £45 an hour, already make 22.50.

Now there is a question someone can answer: how much time do they spend at night? Lívia does not have to convince anyone that the team suffers. She needs nine watches and one week. And the sum has a side she does not like to see: if it is ten minutes, the money is on the side of the package, and the argument has to be another one, such as the contact that gets lost and the hour of rest that does not belong to the company.

# linhas
## Line 1: "today, in a test" are words of defence
The invoice knock-out has a verb, a place and a date. "Complies with the legislation" has none of the three. Rewriting a requirement until two people reach the same answer is the most useful work of the first weeks:

| How it arrived | How it ended up |
|---|---|
| "comply with the legislation" | issue, in the test environment, an invoice for fish at actual weight, checked by Socorro |
| "have good integration" | receive an order through the published interface and return its number within one minute |
| "be scalable" | process the 1,900 orders of the day before a holiday, all at once, in under an hour |
| "excellent support" | answer a ticket opened at 10 p.m. on a Friday, with invoicing stopped |

Notice the last one. It cannot be proved in a room. Ask for the ticket log of a similar customer, with opening and closing times, and accept that the answer is a sample.

In Brazil at this moment, the first row has a chapter of its own. The rules for taxes on consumption are changing on set dates, and two systems live side by side for years. Besides "does it issue today?", ask **how** the new rule gets in: does it come in an update, in a table that someone fills in, or in a project charged separately? See [aula:ibscbs].

## Each knock-out gives someone a veto
"Socorro checks it" looks like a detail of organisation. It is a transfer of power. From then on, one person in the tax team can take a proposal of nearly two million off the table with one word. That is good, as long as everyone knows it has happened.

The veto has three effects that nobody writes in the spreadsheet. Whoever receives it becomes the target of the salespeople's charm: Socorro had three lunch invitations in one week. Whoever does not receive it tries to get their own, and the list grows out of jealousy, not need. And whoever has it may use it for another reason, even without noticing, such as being tired of learning a new screen.

The defence is the same for all three: the requirement says **how** it is checked, and another person is able to repeat it. Socorro does not decide whether A is good. She shows an invoice issued or rejected, with the file. If a colleague runs the same test and reaches another result, the veto falls. **A veto that can be repeated is a measurement. One that only one person can explain is a preference with a job title.**

## Line 2: the way out has four hinges
"Hand over all the data in tables" sounds complete. Iuri found that the batch was missing. A usable exit asks for four things:

1. **The records**, including old and cancelled ones.
2. **The meaning**: what code 7 stands for in the status column.
3. **The links**: which invoice came from which order.
4. **The attachments**: the invoice file, the photograph of the damage, the signed contract.

The third is the one most often lost. Whoever receives customers, orders and invoices in three tables without the shared key has three lists, not a history. The right proof is the one Iuri ran, with one more step: load the 200 orders somewhere else and answer a real question, such as "which loads came from batch 4417?". Deadline, price and format belong to [aula:clausulas]; the full rehearsal, to [aula:saida].

## Lines 3 to 5: how much the exit weighs in the sum
The lesson added the cost of leaving and reversed the ranking: A went from £1.5 to £2.1 million, and B from 1.7 to 1.8. Marta raises her hand. "And if we never leave?"

It is a good question, and it has an answer. Let $s$ be the chance that the company has to leave within the horizon. In millions, the expected cost is

$$ A(s) = 1.5 + 0.6\,s \qquad B(s) = 1.7 + 0.1\,s $$

The two are equal at $s = 0.2 / 0.5 = 0.4$. **Below a 40% chance of leaving, A is cheaper on average; above it, B is.** Adding the whole exit, as the lesson did, means assuming certainty.

```svg alt="Two straight lines. Proposal A starts at 1.5 and rises to 2.1; B starts at 1.7 and rises little, to 1.8. They cross at a 40% chance of leaving" legenda="To the left of the yellow point A is cheaper on average; to the right, B is. Adding the whole exit, as in the first pass, means looking only at the right-hand end of the chart."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M52 230H384M52 230V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 205.0L372 55.0" stroke="#f472b6" stroke-width="3.5"/><path d="M52 155.0L372 130.0" stroke="#34d399" stroke-width="3.5"/><path d="M180.0 145.0V230" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><circle cx="180.0" cy="145.0" r="7" fill="#facc15"/><text x="308.0" y="71.0" font-size="18" fill="#f472b6" text-anchor="end" font-weight="700">A</text><text x="327.2" y="159.5" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">B</text><text x="46" y="210.0" font-size="15" fill="#a9b7c6" text-anchor="end">1.5</text><text x="46" y="160.0" font-size="15" fill="#a9b7c6" text-anchor="end">1.7</text><text x="52" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="180.0" y="252" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">40%</text><text x="372" y="252" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">chance of having to leave</text><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">average cost over 5 years, £ million</text></svg>
```

So was Enseada's decision wrong? No, for two reasons the average does not show. The horizon: over five years the chance may be 20%; over fifteen, sooner or later every system is left behind. And power: an open exit has value even when nobody goes through it, because it changes the conversation at renewal. Whoever is locked in negotiates like someone locked in, and that is the subject of [aula:lockin].

What the sum teaches is how to phrase it honestly. "B is cheaper" is false for many futures. "B costs £200,000 more and protects us from a future in which leaving would cost 600,000" is true. The second sentence stands up to Marta.

## Line 5: a promise with a date can also be an answer, if someone holds it
C swapped a "no" for "in eight months". Enseada turned it down because it did not have eight months. Another company, with two years to spare, might think differently, and there are three honest ways to receive a promise.

The first is to **wait without signing**: book a new proof for the eighth month and keep talking. It costs time, and it does not cost freedom. The second is to **sign with a condition**: the contract only starts to apply, and to be paid, when the invoice comes out in the test. Few suppliers accept. The refusal tells you something. The third is to **ask about the road**: who is doing it, what already runs, which part is missing. It is the lesson of the Sky case, which part 6 tells: a deadline is a statement about a calculation.

The dishonest way is the commonest: marking "yes, in development" in the spreadsheet and adding it up as if it were a yes.

## Line 6: from the 17 errors to the schedule of the contract
The proof is over, and the table of errors usually dies in the presentation. It ought to become a schedule. For each type of error, five fields: what happens, an example with the order number, who fixes it, by when, and how it is checked.

The 11 with actual weight become: "setting shown on 14 April; delivered switched on; checked with the same 11 orders". The 6 returns become a written choice: either the supplier changes it, with a date, or Enseada accepts the extra step and adds the 180 hours a year to B's price. What it cannot do is remain in the sentence "we'll look at that during implementation".

## The awkward orders are not an ambush
Valdemar wants to hand over the hard cases on the spot, to see the shock. Iuri would rather send them a week ahead. The two are testing different things.

With surprise, you see what the system does **today**, and also the nerves of whoever is presenting. A good system in the hands of an analyst six months into the job may do badly. With notice, you see what the supplier **manages** to do with your rule, and a doubt remains about how much was dressed up for the day.

Enseada did both: it sent twenty of the thirty cases ahead and kept ten. The gap between the two results turned into information nobody had foreseen. And Valdemar opened the morning by telling B's analyst: "Ten of these are new. We don't expect them all to pass. When it gets stuck, tell us what you would do." The price of courtesy was losing the shock. The gain showed up in the partial return, when she said "the product doesn't do this, and the workaround is poor". A cornered salesperson would not say so.

## The missing row: who will implement it
Marta's sheet does not say who installs the system. It is often a partner, and not the manufacturer. That is a second choice, with knock-outs of its own:

- are the people who came to the presentation the ones who will come to the project? For how much of their time?
- has this team already implemented **this** product in **this** trade? May we talk to the customer without them on the line?
- who writes down what is finished, and who signs that it is?
- if the partner leaves halfway, who owns what has been done?

And one question that is seldom asked out loud: **does the person helping us to choose gain if we choose one of them?** India's public auditor found that situation in a state-owned aircraft manufacturer. A company linked to it took part in the technology plan, sat in the group that decided the purchase of the ERP and was then awarded the contract to implement it. The auditor recorded that the selection was not transparent. It also recorded that the company did not obtain the system design documentation and depended on the vendor even for minor changes [@cag2008, items 3.7.1.1 and highlights].

This proves nobody's bad faith. Whoever knows the subject is, very often, whoever sells the service. The defence is to declare the interest in writing and take that person out of the vote, without taking them out of the conversation.

# quebre
## The hotel that saw everything except what mattered
The Kingsway Hall case reached court because the hotel rejected the system six months after it was installed and asked for its money back. The package had cost £49,999 [@kingsway2010, § 3 and 4].

The supplier defended itself with arguments you will hear one day: it was an off-the-shelf product; there were two demonstrations and a visit; the hotel had every chance to inspect it; even the hotel's IT manager had worked for the supplier; and the problems came from a lack of training [@kingsway2010, § 9 to 15].

The judge found for the hotel. **Group** bookings were an important part of the business, and the supplier knew it. Changing the booking of one guest in a group meant changing that guest's booking and then the group's, in a long sequence of steps, impractical at a busy desk [@kingsway2010, § 178 and 222 to 228]. The hotel had relied on the supplier's recommendation. The operating documents, which would have shown the limits, were not handed over before the signature, and the clauses that excluded liability did not apply there [@kingsway2010, § 257 and 258]. The award came to about £111,000, well below what the hotel was asking for in lost profits [@kingsway2010, § 7 and 294 and 295].

Translate that for Enseada. The group booking is the partial return: it is not the commonest case, everyone knows it exists, and nobody asked to see it on the screen. **The missing question would have fitted in one sentence: "now change one guest in this group of thirty, with a queue".** The hotel won its case in May 2010, three and a half years after installing the system. Winning a lawsuit does not give back a Christmas of wrong bookings.

## Nine months that nobody had worked out
In 2000, the British television company Sky ran a tender for a new CRM. Two proposals were left, and it chose the one from EDS. The plan was to go live in nine months and finish in eighteen. The baseline budget was £47.6 million. According to Sky, the functions were only complete in 2006, at about £265 million [@sky2010, § 4 to 6 and 14 to 19].

The judgment has more than two thousand paragraphs, and Sky lost a good part of its accusations: those about resources, cost, proven technology and method were rejected [@sky2010, § 2330 to 2334]. One stood. EDS stated that it had carried out a proper analysis of the **time** needed. It had not. The judge concluded that a director knew this, that the statement was dishonest and that Sky chose EDS relying on it [@sky2010, § 2331].

```svg alt="A timeline from 2000 to 2006. The plan bar runs from the contract, at the end of 2000, to March 2002, at 47.6 million pounds. The bar of what Sky reported runs to March 2006, at about 265 million" legenda="The dates and amounts are those the judgment attributes to the plan and to Sky itself, in paragraph 6. The gap between the bars is not all the supplier’s fault: the judgment rejected several of the accusations."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M40 40V196" stroke="#2b3646" stroke-width="1"/><text x="40" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2000</text><path d="M92 40V196" stroke="#2b3646" stroke-width="1"/><text x="92" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M144 40V196" stroke="#2b3646" stroke-width="1"/><text x="144" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2002</text><path d="M196 40V196" stroke="#2b3646" stroke-width="1"/><text x="196" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M248 40V196" stroke="#2b3646" stroke-width="1"/><text x="248" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2004</text><path d="M300 40V196" stroke="#2b3646" stroke-width="1"/><text x="300" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle"></text><path d="M352 40V196" stroke="#2b3646" stroke-width="1"/><text x="352" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">2006</text><text x="87.8" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">plan</text><rect x="87.8" y="68" width="65.0" height="30" rx="4" fill="#6aaeff"/><text x="160.8" y="89" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">£47.6m</text><text x="87.8" y="136" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">what Sky reported</text><rect x="87.8" y="144" width="274.6" height="30" rx="4" fill="#facc15"/><text x="222.0" y="165" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">about £265m</text><text x="200" y="246" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">only the statement about the timetable</text><text x="200" y="266" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">was held dishonest before the contract</text></svg>
```

It is an extreme case, and fraud is rare. The lesson for people who choose is more everyday: **a deadline is a statement about a calculation, and you may ask to see the calculation.** Which tasks? How many people, of what kind, in which month? What has to be true for it to fit? A serious supplier shows the spreadsheet, with the doubts marked. Whoever answers "it's our experience" may even be right, and you still know nothing.

The case has another uncomfortable side. Before the tender, Sky had announced to the financial market how much it would spend and that everything would be live within twelve months [@sky2010, § 14]. Whoever publishes the answer before asking the question usually hears their own voice coming back. That does not excuse whoever lied. It explains why the lie found such a ready buyer.

## The council where the system was always down
Go back to Pollock and Williams's CRM. The largest supplier had customers in the sector and a well-known name. The team travelled to see the system in use. "Unfortunately, it is down today." It went somewhere else, and the same thing happened. Part of the team returned to one of them eight weeks later, and nothing. In the end, the demonstration was given over a telephone line, at the council's own offices. It worked, and they showed the wrong thing. The supplier withdrew [@pollock2007].

The middle one impressed everybody with a technical proof. Then someone asked where the product was running. It was not: the council would be the guinea pig. What one department had found brilliant, "they will build it for us", became the flaw. The smallest won, with a single customer of a similar kind, which the whole team went to visit 200 miles away [@pollock2007].

The authors note that seeing the system work carried more weight than the information it provided. That cuts both ways. Seeing it together aligned the team, and that has value. And one good afternoon in another city says nothing about contract, exit or tax. **When the whole room suddenly agrees, ask what convinced it, and whether that was what remained to be known.**

## Free software is not free of charge, and the reason is not the licence
Juliano Correa and Mauro Spinola followed the adoption of a free ERP at a non-governmental organisation in São Paulo. The low initial cost counted in its favour. When it came to hiring services, the hourly rate was similar to that of proprietary ERPs, there were few consultancies, people who knew the program were scarce, and the adaptation to Brazilian tax rules was handled with little clarity by the firms that had made it [@correa2015].

It is a single case, of a small organisation, with the researcher inside the project, and the firms mentioned are those of its time. The question it leaves has not aged: **how many people, in my region, could fix this next week?** If the answer is one, the single supplier has come back through the back door, and now it has a person's name.

Nor is it an argument against free software. A company with a strong team, rules of its own and the will to maintain it may rightly prefer it. Enseada turned it down because it has two people and 14 months.

## The long list was also written by someone
Where did Enseada's nine names come from? Four from a search, three from the partner who helped, two from an event. Each origin has a filter. A supplier's page tells you whom it wants to sell to: the TOTVS one, for example, presents four product lines and describes the size and trade each is for [@totvs2026]. It is useful for finding candidates and says nothing about who was badly served. The partner remembers the systems it knows how to install. The event gathers those who paid for a stand.

The system missing from that list does not show up as an error. Nobody turned it down, so nobody defends it. A quick test: ask two companies in your trade, which are not customers of any of the nine, what they use and why. If a new name appears, the list had an owner. The point is not to enlarge the table. It is to know who laid it.

## When the decision has to be undone
In the purchase of an ERP for Australia's defence department, an independent review found problems in the tender to choose who would implement it. The decisions already taken were set aside, steps were added and a new board assessed everything again. The country's audit office considered the process, on the whole, largely effective [@anao2021].

Keep that example for the day someone says that going back is failure. Redoing a choice before signing costs weeks. It also costs the face of whoever had already announced the winner, and that is why hardly anyone does it. If your ruler changed halfway, there is a clean way out: write down what changed, tell everyone and judge all the proposals again by the new ruler. Changing it quietly for one of them is what cannot be repaired.

## Who loses when the choice goes well
A change of ERP that delivers everything still takes something from someone. The person in the warehouse who knew the old system's shortcuts becomes a beginner again in their fifties. The branch that had its own way of giving discounts loses it. The outside accounting office, which typed in the invoices, loses the customer. The owner of the old system, who kept it standing for eleven years, sees his photograph on a slide called "current situation".

None of these losses is a reason not to change. They are a reason **not to find out at go-live**. One question at the start of the process changes the quality of the others: "who ends up worse off if we choose well?". The people on that list are usually the ones who best know the awkward cases. If they hear first that they will lose and then that they need to help, they hand over the common cases. What the implementation does with them belongs to [aula:implantarerp].

## Lívia and Iuri: who wakes up when the link goes down
On Thursday, Iuri sends round the minutes on the choice of CRM. In the risk field for the system Lívia prefers, he wrote: "complex integration; team without capacity; high risk of losing orders". For the package: "minor limitations in offline use".

Lívia reads it in a corridor at a port, with one bar of signal. "Minor limitations" are nine of her people. She writes in the board's group chat: "Once again, technology decides how sales works." Marta answers with a thumbs-up. Nobody knows to whom.

Each of the two has a piece of the truth, and each has called their piece a fact.

Iuri did not make up the risk. He and one colleague look after everything. In the last integration there were three broken nights in a month, and his daughter learnt the word "reprocess". But the minutes do not say "who will answer in the small hours?". They say "high risk", which sounds like a measurement. It is a genuine technical objection with a fear inside it, and he did not say which fear.

Lívia is not being difficult. Two years ago her team lost a spreadsheet with 300 contacts, and was told it lacked discipline. Now, for the second time, those who work far from the office appear as a detail. But the message in the group made public something she had not yet asked him.

Marta is not neutral. The package fits the budget she defended before the shareholders.

**What to do on Friday morning?** Lívia can take the 8 scenarios to the board and ask them to decide. It is legitimate, and she may win: she will have the CRM and a colleague who does what was agreed, and nothing more. Iuri can correct the minutes and go along with her choice. It looks generous, and the broken nights still belong to nobody. The third way is slower: the two rewrite both fields together, before any meeting, with a rule from Marta: **every risk in the minutes must say who feels it, when and how much.**

It takes them an hour and a half. It starts badly. He says she exposed him in the group. She says yes, and that she would not do it again, and that "minor limitations" was also said in public. Then she asks: "what happens to you when the link goes down at three in the morning?". He tells her. He asks: "what do they do with the paper?". She is not quite sure, calls one of the salespeople, puts her on speaker, and the two of them listen to a story about a wet notebook.

The new minutes say: "Link between CRM and ERP: if it stops at night, orders wait until 7 a.m.; the delay is acceptable, as long as nothing is erased. Who answers: Iuri and a colleague, 7 a.m. to 7 p.m., no on-call. Cost: £12,000 a year plus 40,000. No offline use: 9 people type at night; time to be measured for one week."

The risk shrank because someone asked whether it was necessary to wake up. And the decision is still open. If the measurement shows ten minutes a night, Marta's package becomes the better buy again, and Lívia agreed to that rule before knowing the result. That was what she paid. Iuri paid in another way: he told the director that his team cannot sustain on-call duty, and that sentence is now in writing.

Howcroft and Light's study helps to name the scene without calling anyone a villain. In the choice of a package, power appears openly, in who votes, and also covertly, in the way the subject is presented [@howcroft2006]. Whoever writes the risk field has a power that does not appear on the organisation chart. Pollock and Williams add the good news: an agreed measure can change preferences, including those of the person who wrote it [@pollock2007].

::: exercicio Rewrite two risks
Turn each sentence into a risk with who feels it, when and how much. Then say what legitimate interest may lie behind it. (a) "The smaller supplier is not robust enough." (b) "The users will resist."
:::
::: solucao
(a) "If the supplier closes, we are left without tax changes from the law's next date; Socorro feels it within 60 days; leaving would cost about £600,000. We ask for the accounts and for a clause on handing over the code." Possible interest: whoever signs the purchase does not want to be blamed for a gamble.

(b) "Twelve people in the warehouse go from 3 to 7 taps per box; the morning shift feels it, in the first month; an estimate to be measured with two of them." Possible interest: whoever leads the warehouse fears the drop in pace, and is right.

**Marking, from 0 to 5.** Each risk with person, moment and size (1.5 each). Interest stated with respect, without accusing (1 each). Zero on an item that swaps one adjective for another.
:::

**One step up.** A principal reads the minutes, notices that the word "risk" was doing the work of "I don't want to", and changes the form for everyone. A director reads the same minutes and sees herself. Marta gave two people the work of five, called the package a "saving" before the shareholders and answered with a thumbs-up. The two departments fought over what she had not decided: how much the company pays so that nobody answers the phone at three in the morning. The answer may even be "nothing". It has to be hers, and it has to be said.

# agora
## The choice sheet, filled in
One page that another person understands a year from now. This is Enseada's, with invented numbers.

| Field | Content |
|---|---|
| Question | which ERP replaces the current one before the contract ends, in 14 months? |
| Knock-outs, and who checks them | invoice issued today, in a test: Socorro. Data back in linked tables: Iuri |
| Who went out, and why | A: returns PDFs. C: invoice in eight months. Five by size or trade; the free one, by team |
| What the proof showed | B: 183 out of 200; 11 on actual weight, 6 on returns; table by order kept |
| What the proof did **not** show | December; support in the small hours; who will come to implement |
| What we assumed | fewer than 24,000 orders a year; tax rules delivered in an ordinary update |
| What we lose | better reports and £200,000 from A; C's higher hit rate |
| Who disagreed | sales, about the order of the two choices; recorded in their own words |
| When to review | third month, if returns fail |
| Interests declared | the partner who helped with the long list represents A; it did not vote |

The rows that hurt are the fifth, the eighth and the last. They are also the ones that save someone two years later.

## Ten weeks, without stopping the company
1. **Week 1. Marta's question.** "In what case would we say no, even if the rest were perfect?" Each department brings two answers at most. Sales included.
2. **Week 2. Write down how each requirement is checked**, and who checks it. One that nobody knows how to check becomes a question, and not a knock-out.
3. **Weeks 2 and 3. Fill the drawer.** Two hundred orders drawn at random and thirty chosen, with the right answer beside them and the names changed.
4. **Week 3. Long list.** Use the suppliers' own pages to learn whom they say they serve [@totvs2026], and never as proof. Size and trade first.
5. **Weeks 4 to 6. Knock-outs**, in the cheapest order.
6. **Weeks 6 to 8. The proof**, with the two or three that are left. Each department operates; the supplier watches.
7. **Week 8. Two customers** chosen by you, preferably including one that left.
8. **Week 9. The exit rehearsal** and the pairs with the CRM.
9. **Week 10. The sheet**, read aloud to someone who did not take part.

If someone brings a new requirement after week 6, it may go in. It applies to every proposal, and it is written down who asked for it and when.

## What to ask people who already use it
Forty minutes by phone, with someone who operates it, without the supplier on the line. These questions ask for facts, and facts are harder to praise:

1. What do you still do outside the system?
2. What was the last thing that stopped, and how long did it take to come back?
3. Who came to the sale and who came to the project?
4. What did it cost that was not in the proposal?
5. How did the last change in the law get in?
6. Have you ever asked for your data back, or part of it?
7. What would you do differently in the first week?
8. Who there does not like the system, and why?

The eighth is the best. A company that answers "nobody" is being polite.

## When to do none of this
If the new system is rented by the month, can be swapped in a week and holds little, try two and keep one. If the law or the parent company has already decided, do not stage a choice: put the energy into negotiating the exit and the implementation. And if the problem is a process that nobody has agreed, no ERP will agree it for you. Settle the fight before buying the ring.

## A small company does not need a big process
Edward Bernroider and Stefan Koch studied how companies of different sizes choose an ERP. They looked at criteria, weights, team size, methods and effort, and treated small and large companies as distinct cases [@bernroider2001]. Placide Poba-Nzaou, Louis Raymond and Bruno Fabi followed a small manufacturer and concluded that highly formalised management was **not** necessary to reduce the risk. What it had was a small set of principles and practices that were really followed [@poba2008]. It is a single case.

If you are the whole team, the short version takes an afternoon and five things. Two knock-outs. Ten awkward orders, checked by hand. One call to a customer in the same trade whom you found yourself. The full export, opened in a spreadsheet, with one question answered. And the name of whoever answers when the invoice does not go out. A master's dissertation from São Paulo in 2002, written with implementation specialists, already placed a visit to companies using the system among the critical stages of the choice, and said that putting together the group that chooses was perhaps the most important [@paulo2002].

## A conversation with Marta, who already likes A
"A is prettier, cheaper, and their finance director is a friend of mine. What do I lose?"

A possible answer, in one minute: "You lose the way out. Over five years, A costs £200,000 less. If one day we have to leave, it costs 600,000 more, because they hand back ten years of orders as PDFs. The sums are level if the chance of leaving is 40%. I don't think it is that high in five years. I think that in fifteen it is almost certain, and that until then they know it at every renewal. If you get A to write into the contract that it returns tables, with the rehearsal before the signature, I'll change sides today. Would you like to make that call?"

Note what that speech does not do. It does not argue with the friendship. It does not pretend that A is bad. It states the number that embarrasses its own case, the 40%. And it turns Marta's preference into a request that only she is able to make.

## Exercises
::: exercicio 1. Knock-out, score or question?
An industrial bakery is choosing an ERP. Sort and rewrite each requirement so that two people reach the same answer: (a) "trace the flour"; (b) "modern screen"; (c) "solid supplier"; (d) "integrated payroll", given that payroll is done by an outside office that works well.
:::
::: solucao
(a) Knock-out: "given a loaf sold yesterday, show the batch of flour and the other customers who received it, within five minutes". (b) Score: "a new person records ten sales without help; measure the time". (c) A question, until it becomes something that can be checked: accounts, customers of our size, a clause in case it closes. (d) Off the list: it solves a problem the company does not have. **Marking:** one point per class with a reason; one extra point if (a) includes "other customers", which is what you need in a product recall.
:::

::: exercicio 2. The lost table
Two proposals were tested on the same 120 cases. P got 12 wrong and Q got 4 wrong. (a) If both got three of the same cases wrong, what is the chance of seeing a difference that large by luck? (b) And if none was shared? (c) What would you ask for before deciding?
:::
::: solucao
(a) Discordant: 9 only P's and 1 only Q's. With 10 trials and a chance of one half, $2 \times (1 + 10)/2^{10} = 22/1024 \approx 2.1\%$. (b) Discordant: 12 and 4. $2 \times (1 + 16 + 120 + 560 + 1820)/2^{16} = 5034/65536 \approx 7.7\%$. (c) The reason for each error, its cost and who pays, because twelve errors of pennies may matter less than four loads standing still. **Marking:** (a) 2, (b) 2, (c) 1.
:::

::: exercicio 3. Put the tests in order
Four tests: customer reference, 2 days, 70% pass; tax invoice, 4 days, 50%; exit, 6 days, 60%; price under the ceiling, half a day, 80%. Which order costs least on average? What reason would make you go against the sum?
:::
::: solucao
Ratios: price $0.5/0.2 = 2.5$; reference $2/0.3 \approx 6.7$; invoice $4/0.5 = 8$; exit $6/0.4 = 15$. Order: price, reference, invoice, exit. Reasons to go against it: asking for the price early may anchor everyone on a number before knowing whether the system serves; calling a customer spends their goodwill, and it is fair to do that only with finalists. **Marking:** ratios (2), order (1), a reason the sum does not see (2).
:::

::: exercicio 4. The tipping point of the exit
Proposal M costs 900 and has an exit of 50. Proposal N costs 780 and has an exit of 350. From what chance of leaving is M cheaper on average? What would change if N agreed to lower the exit to 200?
:::
::: solucao
$900 + 50s = 780 + 350s$ gives $s = 120/300 = 40\%$. With 200, $s = 120/150 = 80\%$: N becomes better in almost any likely future. Negotiating the exit was worth more than arguing over the entry price. **Marking:** first sum (2), second (1), the conclusion about what to negotiate (2).
:::

::: exercicio 5. The argument from the judgment
A colleague says: "The London hotel won, so if the demonstration misleads us, the court will protect us. We don't need so much testing." Answer in up to five sentences.
:::
::: solucao
One answer: "The hotel won in another country, under another law and on quite specific facts, among them the missing operating documents [@kingsway2010, § 257 and 258]. It received about £111,000, much less than it asked for, three and a half years later. During that time it ran badly, changed system and paid lawyers. The judgment teaches us what to ask for beforehand: the hard case on the screen and the documents in our hands. What Brazilian law would do for us is a question for our lawyers." **Marking:** difference of country and of facts (2), cost and time (1), a useful lesson before the signature (1), giving no legal opinion (1).
:::

## A qualifying question: the dairy cooperative
::: exercicio 6. Serra do Umbu Cooperative
Fictional: 640 producer families, 210 employees. It is going to choose an ERP and a CRM for its team of 16 field technicians. The data disagree, on purpose.

- Proposal 1: £1.9 million over five years, ERP and CRM together, 25% discount until Friday. The CRM works without a signal "in the next version".
- Proposal 2: ERP for £1.5 million. In the proof it got 14 of 150 payments to producers wrong; 13 of them because it does not accept two owners of the same milk tank.
- Proposal 3: a free ERP, with a local partner of four people. It got 9 of the same 150 wrong. One of the four is the brother-in-law of the technology manager, who told the board so on his own initiative.
- The consultancy that put the list together receives a commission from Proposal 1. That appeared in a footnote on page 38.
- The chairman has already said on local radio that "in January producers will be paid through their phones".
- Two field technicians asked to see the CRM. They were told that "the user phase comes later".
- The current system loses its tax updates in 11 months. The three proposals ask for 8 to 10.

Write one page: the recommendation, the sum you would do first, three actions for this week and what would change your mind.
:::
::: solucao
**What every good answer notices.** Paying producers is the heart of the cooperative: it is the hotel's group booking. The 13 errors have **one** cause. The question for this week is whether Proposal 2 accepts two owners by a setting, by a paid change or never. The slack is one to three months, so time eliminates more than price.

**The commission and the brother-in-law are different cases.** The manager declared it early and of his own accord; he leaves the vote and stays in the conversation. The consultancy hid it in a footnote; the long list needs to be redone by someone else, even if it arrives at the same names.

**Path A: Proposal 2, with the 13 cases solved and shown on the screen before signing**, and the CRM decided within six months, with a field proof. Defensible. It means telling the chairman that payment by phone will not happen in January.

**Path B: Proposal 3**, if the partner shows who answers when all four are on holiday, and if there is a second partner able to take over the code. Defensible with that insurance.

**Weak answer:** accepting Proposal 1 for the discount, with "next version" in place of a knock-out. Friday's deadline belongs to the salesperson. The 11 months belong to the cooperative.

**Three actions for the week:** the 14 cases reopened with supplier 2, one by one; two technicians with the CRM in their hands, on a day in a cowshed with no signal; and a private conversation with the chairman, with a ready sentence for the radio that is true.

**Marking, from 0 to 10.** Groups the 13 errors (2). Treats the two conflicts of interest differently, with a reason (2). Uses the slack in time (1). Refuses the promise of a future version (1). Puts the technicians into the proof (1). Looks after the chairman's position without humiliating him (1). Separates the two choices or justifies joining them (1). Says what would change their mind (1).
:::

## A study that fits in one semester
**Question.** Are the errors found in a proof with the company's own data the same ones that appear in the first three months of use?

**Method.** Twelve companies that ran a proof with their own cases and kept the table. Compare the list of errors in the proof with the tickets opened in the ninety days after go-live.

**Data.** Type of error, whether it was in the proof, whether it was written into the contract, cost as estimated by those who operate.

**Analysis.** Share of tickets foreseen by the proof; which types never appear in it; difference between random and chosen cases.

**Threats.** Whoever kept the table is more organised than average. Many tickets will be about training, and not about the system. And there is no group without a proof, so the study describes, and does not measure the proof's effect.

# lembrar
## What is firm, what was decided and what is a bet
**Proved.** With the same cases, only the discordant ones separate two proposals. The cheapest order of independent tests follows the cost divided by the chance of failing. The best on each list may not make the best pair.

**Decided by judges, in England.** In one case, demonstrations that showed the benefits and not the limits, added to the supplier's recommendation, weighed against it [@kingsway2010]. In another, stating a timetable without having done the analysis was treated as a false and dishonest statement [@sky2010].

**Observed, with limits.** After six months, a tool well received at the training was rejected in two companies [@speier2002]. At one council, agreed measures changed people's preferences [@pollock2007].

**This lesson's bet.** Awkward cases chosen by those who operate predict problems better than lists of functions. It seems reasonable, and in this search we found no study comparing the two. It is the research proposed above.

**How far we read.** Of the 22 works in this lesson, 12 were read only in the abstract, and about those we said only what the abstract says. The two English judgments were read in part: the hotel's, in its conclusions and a good part of the facts; Sky's, in the final summary and the passages quoted.

## What is in dispute
::: debate Is the choice a calculation or is it politics?
**It is a calculation.** Most of the literature reviewed treats ERP selection as a decision with many criteria and looks for the method that best combines them [@hansen2023].

**It is politics.** Power between senior management, technology, vendors, consultants and users runs through every stage, openly or not [@howcroft2006].

**How to join them.** Pollock and Williams show the ruler being built by people with an interest and, afterwards, holding those same people [@pollock2007]. Method does not remove politics. It obliges politics to write things down.
:::

::: debate Should the supplier's reputation count?
**It did not weigh** in the hypothetical assessments of 126 organisations [@keil2006].

**It weighed a great deal** at the council: an analyst firm said it had never heard of one of the suppliers, and the sentence went round until it brought that supplier down, although the firm itself warned that this did not make it a bad solution [@pollock2007].

**What decides.** Reputation answers a question the proof does not reach: will you still be here in ten years? Use it for that one, and for that one alone. Accounts, customers of your size and a continuity clause answer better.
:::

## Open questions
::: aberto What is a proof with your own data worth?
It costs weeks of busy people's time, and of the supplier's. **How to investigate:** in repeated purchases, such as those of chains of shops or public bodies, draw at random which ones run the full proof and which the ordinary demonstration, and compare tickets and cost in the first year. **Threat:** those left without the proof may run it on their own.
:::

::: aberto Could artificial intelligence run the proof?
It can already generate cases, fill in screens and compare results. The risk is that it generates cases like the ones everyone already knows. **How to investigate:** give the same company to a team and to a program, and count how many real problems of the first quarter each drawer would have caught. **Threat:** the supplier will use the tool too, to rehearse the demonstration.
:::

## What would make this lesson change its advice
Common, compulsory exit formats that made any ERP return loadable data: the second knock-out would become a detail. A study with a comparison group showing that a proof with your own cases does not reduce problems: ten weeks would become three. Or contracts of a few months, with cheap switching: choosing badly would stop costing ten years, and trying things out would beat analysing them.

## If you keep four sentences
1. Eliminate with questions that someone is able to check today.
2. Keep the proof line by line; the score erases what matters.
3. Test separately, decide on the total, with the link added.
4. A risk only goes into the minutes with who feels it, when and how much.
