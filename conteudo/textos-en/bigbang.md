# ideia
## The phrase "all at once" hides three decisions
Tobias proposed a Sunday, and the meeting discussed the Sunday. His proposal contains three choices, and each can be made without the others.

The first is **building everything before switching anything on**. It is a choice about when you learn. The second is **switching everything on for everyone at the same instant**. It is a choice about how many people feel a defect. The third is **switching the old system off at that same instant**. It is a choice about the way back.

| Choice | What it concentrates | Can it be done differently without changing the others? |
|---|---|---|
| Building everything first | The doubt: nobody has used anything until the end | Yes: a real pilot, with real people, months earlier |
| Switching everything on for everyone | The reach: a defect catches every person | Yes: the same version, for one district |
| Switching the old one off the same day | The way back: it ends when the new one starts | Yes: the old one stays up, with its data current |

Cesar de Souza and Ronaldo Zwicker, of the University of São Paulo, had already separated two of these dimensions when studying business management systems. One is functional scope, how many modules go in together. The other is geographical, how many sites go in together. Halfway between lies what they called a *small bang*: everything at once, in one small site [@souza2003, p. 14-15]. The third dimension, the way back, is added by this lesson. The cases in the "Break it on purpose" part show that it decides more than the other two.

::: definicao Single switch, in this lesson
A change in which, within one short interval, a new system takes over **all** functions for **all** people and the old one can no longer take back control. If one of the three conditions is missing, the switch is partial in some dimension. **Gradual** is a switch in which each step can be undone, lives alongside the old system and is measured before the next.
:::

The definition has a practical effect. The question "all at once or bit by bit?" asks for a side. The question "in which of the three dimensions shall we concentrate?" asks for a design.

## The bad reputation has a date, authors and an interest
In the early 1990s, Michael Brodie, of GTE Laboratories, and Michael Stonebraker, of Berkeley, wrote a report on how to replace old systems. They called the complete replacement *Cold Turkey*, slang for giving up a habit overnight, and the piecemeal one *Chicken Little*. Their list of reasons against the first is still current [@brodie1993, p. 2-3]:

1. You must promise a **better** system, because nobody pays a lot for an equal one. The promise adds size.
2. The business does not wait. The old system keeps changing while the new one is written.
3. A specification almost never exists. The code is the only document.
4. There are dependencies nobody recorded. In one of the authors' cases, 1,200 systems used the old one.
5. The data may be too large to copy in the time the business accepts being stopped.
6. A large project is hard to manage.
7. Lateness is not tolerated, and the project is cancelled when nearly ready.
8. A large project attracts groups that are not part of it.

Reread the list with the three dimensions in hand. Seven of the eight reasons are about **building** everything first. Only the fifth is about the night of the switch, and none is about the way back. The classic criticism is aimed at the long, blind construction. It says little about a proven system that changes places over a weekend.

The evidence is missing too. The report states that the complete switch has failed many times in large organisations, with no number and no source [@brodie1993, p. 3]. The authors were presenting a rival method. That does not make the statement false. It makes it necessary to look for whoever counted, and that is what the "Break it on purpose" part does.

The second source of the bad reputation is consulting experience. Ian Cartwright, Rob Horn and James Lewis describe the programme that promises to rebuild the system exactly as it is. Finding out what exists already takes a huge effort, and the plan ends in one switch at the end [@cartwright2021]. In one delivery company, much of the work went into rebuilding the handling of parcel types the business had already decided to drop [@cartwright2021]. These are accounts from people who sell the gradual path, and they count as accounts.

In Brazil, too, the comparison circulated as a table before it circulated as a measurement. Valdirene Fontanette, in a master's dissertation at the Federal University of São Carlos, compared the two paths on six criteria, and gradual won on nearly all of them, above all on recovering from errors and on team size [@fontanette2005, p. 26-27]. Manoel Mendonça, at the Federal University of Pernambuco, drew up another table, for data: the single switch avoids keeping both sides current and takes the system down; the piecemeal one does the opposite [@mendonca2009, p. 9]. Both are honest analyses by people who know the trade. Neither counted projects.

## Those who defend the single switch have good arguments
Bing Wu and colleagues asked the awkward question: do the two systems really need to run together? Their method does without the pieces that connect old and new and spares people from using both. The final cut-over happens all at once, and Stefan Strobl, who examined it in a thesis, notes that the risks of the single switch come back through that door [@strobl2019, p. 19-20]. The lesson [aula:dualrun] tells the story of that dispute and works out the cost of coexistence.

Souza and Zwicker gather three more arguments. The single switch avoids temporary interfaces, which consume resources and go in the bin at the end. The time needed is shorter. And the certainty that there is no return unites the company: the possibility of everything stopping would help people find defects and solve them quickly [@souza2003, p. 14 and 17]. The third argument is the most curious, because it treats the lack of a way back as an advantage.

There is a fourth, less often quoted. A phased switch keeps **two states of mind** alive at once. Those still implementing want to change everything. Those already using it want nothing to change. As the parts are connected, the alteration requested by a new module disturbs a module that was already stable [@souza2003, p. 16].

::: debate Does having no way back motivate or blind?
**It motivates.** With the bridge burnt, nobody spends energy defending the old system. Souza and Zwicker heard this from companies that saw the single switch as a driver of success [@souza2003, p. 17].

**It blinds.** Those who cannot go back have one more reason to believe they will not need to. The British regulator recorded that TSB would not have gone ahead had it thought an incident of that size possible, and that its preparation was inadequate as a result [@fca2022, p. 8].

**Where each side is right.** The first listened to those who reached the end. The second examined those who fell. Both can be true in the same company: urgency helps **after** the switch, to repair, and hinders **before** it, to decide. Separate the moments. The person who decides to go should not be the one who loses most from a delay. This reading is the lesson's.
:::

## Economists had the same argument, about countries
In the early 1990s, whole countries were leaving planned economies. The doubt was Wagner's: reform all at once or in parts?

Kevin Murphy, Andrei Shleifer and Robert Vishny modelled **partial** reform. Some producers could already sell at free prices, while state companies still bought at fixed ones. In the model, inputs flee to whoever pays the free price, even when the state would value them more, and total output can fall. The same model offers an explanation of why partial reform worked in China and failed in Russia [@murphy1992]. The trouble lies in having **two sets of rules open at the same time**, with people free to choose whichever suits them.

Mathias Dewatripont and Gérard Roland arrived at the other side. With incomplete information and people who must approve each step, the gradual path can be part of the optimal reform [@dewatripont1992]. Splitting gives what a single vote does not: the chance to approve the second step after seeing the first.

Translate with care, because a database is not a country. Two ideas survive the translation. **Two open systems create room for choice**: front-line staff use the one where the rule is looser, and divergence is born there. **And a small step buys consent**, as well as safety. Wagner accepted the plan in parts because he could stop halfway. We read the abstracts of the two papers.

## Neighbours that look after the rest
Diverting one journey at a time belongs to [aula:strangler]. The cost of keeping two worlds is in [aula:dualrun]. What makes a step possible to undo is in [aula:reversivel]. How to lead people through the change is in [aula:mudar] and [aula:kotter]. The plan for the night, with rehearsal, point of no return and way back, belongs to [aula:corte]. What remains here is the question that comes before them all: when is concentrating the risk in one instant a mistake, and when is it the best choice available?

# imagine
## What the locks show and what they hide
**Where it is right.** The faulty mould is a single defect, repeated forty times. This is the strongest part of the analogy: the block does not suffer forty pieces of bad luck, it suffers one with forty victims. Changing floor by floor turns forty families in the corridor into ten.

**Where it misleads.** Each door works alone. The key to flat 12 does not depend on the lock of flat 34. In a billing system, the reading feeds the rate, which feeds the collection, and half new with half old requires someone to translate in between. The block of flats has no such cost.

**What it hides.** Imagine a different job: changing the building's voltage from 110 to 220. Here there is no "one floor at a time" without a transformer at every boundary, and an appliance in the wrong socket burns out. There are changes in which the mixed state is **more dangerous** than either extreme. That is the first question for anyone choosing the size of a switch: is the middle of the road habitable?

# preveja
## Thirty per cent is the case in which failures do not know each other
Nádia's sum multiplies chances, and the sheet warns that this assumes independent failures. The idea that a whole works only when every part works has a name in economics: Michael Kremer's *O-ring* theory, in which a mistake in any task spoils the entire product [@kremer1993].

In practice, failures do know each other. The same tired team, the same badly converted data and the same undersized machine spoil several parts together. What happens to the 30%? Almost everyone answers that it gets worse. The right answer is surprising.

::: teorema Dependence raises the chance of a clean night
Suppose that, given a condition of the night $\theta$ (team, data, machine), each of the $n$ parts works with chance $\theta$, independently, and that $\theta$ varies from night to night with mean $p$. Then
$$ \Pr[\text{no failure}] = E[\theta^n] \ge p^n $$
with equality only when $\theta$ does not vary.
:::

::: demonstracao
Given the condition, the chance that all parts work is $\theta^n$. The total chance is the mean $E[\theta^n]$. The function $x^n$ is convex on $[0,1]$ for $n \ge 1$, and for a convex function the mean of the values is greater than or equal to the value at the mean (Jensen's inequality): $E[\theta^n] \ge (E[\theta])^n = p^n$. For $n \ge 2$ the convexity is strict, and equality requires a constant $\theta$.
:::

It sounds like good news. It is only half of it. The expected number of failures is still $n(1-p) = 1.2$, with or without dependence. If there are more clean nights and the mean has not moved, the other nights have become worse. The program below uses a distribution in which the condition of the night varies a little or a lot, always with a mean of 97%.

```python rodar
from math import exp, lgamma

PARTS, FAIL = 40, 0.03


def lb(a, b):
    return lgamma(a) + lgamma(b) - lgamma(a + b)


def chance(k, loose):
    a, b = FAIL * loose, (1 - FAIL) * loose
    n = PARTS
    choices = lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1)
    return exp(choices + lb(k + a, n - k + b) - lb(a, b))


print("dependence    clean   5 or more   10 or more")
for name, loose in [("none", 1e6), ("weak", 50), ("medium", 10), ("strong", 3)]:
    p = [chance(k, loose) for k in range(PARTS + 1)]
    print(f"{name:11} {p[0]:6.0%} {sum(p[5:]):10.1%} {sum(p[10:]):11.1%}")
```

Read the last line. With strong dependence, the clean night goes from 30% to 77%. And the chance of ten or more parts breaking together, which was negligible, becomes **one night in every 26**.

```svg alt="Four rows, from no dependence to strong dependence. The clean night goes from 30 to 77 per cent; five or more failures together go from 0.7 to 8.5 per cent" legenda="Move down the rows. Both columns grow at once: more perfect nights and more disastrous ones. The bars in the two columns use different scales. The average stays at 1.2 failures."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="150" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">clean night</text><text x="326" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">5 or more</text><text x="326" y="44" font-size="15" fill="#fb8b8b" text-anchor="middle">failing together</text><text x="84" y="82" font-size="15" fill="#a9b7c6" text-anchor="end">none</text><rect x="94" y="62" width="45" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="116.5" y="82" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">30%</text><rect x="284" y="62" width="5" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="296.55" y="82" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0.7%</text><text x="84" y="124" font-size="15" fill="#a9b7c6" text-anchor="end">weak</text><rect x="94" y="104" width="62" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="124.75" y="124" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">41%</text><rect x="284" y="104" width="23" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="314.75" y="124" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3.5%</text><text x="84" y="166" font-size="15" fill="#a9b7c6" text-anchor="end">medium</text><rect x="94" y="146" width="92" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="139.75" y="166" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">61%</text><rect x="284" y="146" width="53" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="344.65" y="166" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8.1%</text><text x="84" y="208" font-size="15" fill="#a9b7c6" text-anchor="end">strong</text><rect x="94" y="188" width="116" height="28" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="151.75" y="208" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">77%</text><rect x="284" y="188" width="55" height="28" rx="3" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="347.25" y="208" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8.5%</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">how far failures share a cause</text></svg>
```

Two corrections for the meeting follow. The first: Nádia's 30% is a **floor** for this kind of dependence, and whoever says "the sum exaggerates" may be right. The second: the reason for splitting the switch was never the average night. It is the bad night, in which everything that could fail fails for the same reason. Splitting takes the parts that share a cause out of the same instant.

::: limite What the model leaves out
The distribution was chosen for convenience, and the degree of dependence is invented. Nobody at Nascente knows which row they are in. The model also treats the parts as equal. A failure in duplicate bills is a nuisance; one in rates stops the company.
:::

## Large changes fail more, and the board approves them all the same
The British financial regulator analysed more than a million technology changes made in 2019 by a sample of firms in the sector. On average, 1.6% of them caused an incident. Among those the firms themselves classed as **major**, nearly 68,000, it was 3.8% [@fca2021]. More than double, despite receiving more scrutiny.

The same study found that firms releasing smaller, more frequent changes had higher success rates. And it looked at the board that approves changes: it approved more than 90% of the major ones it examined, and in some firms it had not turned one down all year [@fca2021].

Read this with care. It is a correlation among firms that agreed to take part. A large change is also a difficult change, and part of the difference would appear anyway. Firms that release often may have better teams. The study does not prove that cutting one large change into ten pieces lowers the total risk. It shows that the label "major" separates what breaks quite well, and that a unanimous approval tells you little.

The lesson for your next meeting fits in one question: "when did this board last say no?".

## Three forecasts that tend to be wrong
**"The defects we did not find in testing are small."** At TSB, the configuration that brought down digital access existed only with the two data centres working together. The load test was run with one [@fca2022, p. 63-64]. The defect was enormous, and the test could not see it.

**"If it goes wrong, customer service will cope."** The bank expected 2,000 complaints in the first week and received about 37,000 [@fca2022, p. 91]. The forecast was out by a factor of more than eighteen.

**"The problems will be gone in a few days."** TSB's crisis exercises assumed a fix within days, and many events took weeks [@fca2022, p. 9]. Operations were considered normal only on 10 December, almost eight months after the switch [@fca2022, p. 3].

All three have the same shape. The team forecast how **often** failure would come and forgot to forecast its size.

# rodar
## Splitting buys reading time, and nothing else
Nádia corrected Wagner in the fourth step: in parts, the same amount fails. That is true of independent defects. The key mould is another case, and it explains what splitting really buys.

Separate defects into three families. The classification is this lesson's.

1. **Local.** It spoils one part and affects those who use it. It appears once, with or without waves. Splitting only spreads it over the calendar.
2. **Systemic.** It is in the mould: a badly converted rule, a wrong configuration. It affects every person who passes through it. If the first wave reveals it, the others do not feel it.
3. **Threshold.** It exists only above a certain load. With 5% of the traffic, everything looks perfect. Small waves do not show it: it waits for the large one.

The gain from splitting lives in the second family, and depends on a single quantity: how long the defect takes to be seen.

::: teorema What the waves expose
A plan switches on the fraction $w_i$ of people on day $t_i$, with $0 = t_1 < t_2 < \dots < t_k$ and $\sum w_i = 1$. A systemic defect present from the start is noticed $\delta$ days after the first wave, and at that moment the plan stops. The fraction exposed is
$$ W(\delta) = \sum_{i \,:\, t_i < \delta} w_i $$
If the defect causes harm $D$ when it reaches everyone, splitting avoids $D\,(1 - W(\delta))$. If $\delta > t_k$, the switch in waves exposes as much as the single switch.
:::

::: demonstracao
A wave feels the defect if it was switched on before the discovery, that is, if $t_i < \delta$. The sum of those fractions is $W(\delta)$. In the single switch, the fraction is 1. The difference, multiplied by $D$, is the harm avoided. If every wave starts before $\delta$, the sum is 1 and the difference is zero.
:::

The proof is three lines long and brings down many approved plans. **The number of phases does not appear in the formula as protection.** What protects is the space between them, compared with $\delta$. Look at four waves, of 5%, 20%, 25% and 50%, on two calendars.

```python rodar
WAVES = [5, 20, 25, 50]  # % of people in each wave


def exposed(gap, delay):
    total = 0
    for i, size in enumerate(WAVES):
        if i * gap < delay:
            total += size
    return total


print("days to notice   waves every 60 days   every 15 days")
for delay in [5, 20, 40, 70, 130]:
    a, b = exposed(60, delay), exposed(15, delay)
    print(f"{delay:14}   {a:18}%   {b:12}%")
```

```svg alt="Two staircases. With waves every 15 days, exposure reaches 100 per cent on day 45. With waves every 60 days, it climbs slowly. A line at day 40 crosses the first at 50 per cent and the second at 5" legenda="The yellow line is the day the defect is noticed. Where it crosses each staircase is the share of the city that has already felt it. Both staircases have the same four waves."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M50 214H384M50 214V36" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 129H384" stroke="#2b3644" stroke-width="1.5"/><text x="44" y="134.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><path d="M50 44H384" stroke="#2b3644" stroke-width="1.5"/><text x="44" y="49.0" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M50 206H84V172H119V129H154V44H384" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M50 206H188V172H326V129H384" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M142 40V214" stroke="#facc15" stroke-width="2.5"/><circle cx="142" cy="129" r="6" fill="#facc15"/><circle cx="142" cy="206" r="6" fill="#facc15"/><text x="150.0" y="149.0" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">50%</text><text x="150.0" y="197.5" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">5%</text><text x="376" y="34.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">every 15 days</text><text x="196.0" y="193.5" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">every 60 days</text><text x="142.0" y="234" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">day 40</text><text x="384" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">days to notice</text></svg>
```

A rate defect at Nascente shows up only when the first bill arrives and someone complains: 40 days. With waves every 60 days, 5% of the city feels it. With waves every 15, half does.

The government plan that best illustrates the formula is Canada's payroll, which returns further on. There were two waves, in February and April 2016. Two months separated the first from the second, and the warnings already existed. The second went ahead all the same [@senado2018, p. 13]. There is a technical $\delta$, the day the defect appears, and a **political** $\delta$, the day someone with the power to stop accepts what they have seen. The second is usually longer.

## Waves also teach, if somebody comes back to tell
The sum of 1.2 failures assumes that the last part has the same chance of failing as the first. With waves this can change, because the team on the fourth wave has already seen three.

The department that serves veterans in the United States gives a measure of the pace. It is replacing the health record of 170 medical centres. The first six took from October 2020 to March 2024, with a pause of about three years to correct the system and standardise the work. In 2026, it was **13 centres in six months** [@gao2026, p. 2 and 12]. Part of the official explanation is human: 156 people who already used the system elsewhere went, as volunteers, to sit beside those starting in the first group of 2026 [@gao2026, p. 16].

Two reservations. The audit did not check the quality of the performance data, and the satisfaction survey was not yet finished [@gao2026, p. 3 and abstract]. Speed is not correctness. And the learning was expensive: the same source reports that the thirteen centres had already been preparing before the pause [@gao2026, p. 13]. Even so, there is something no single switch offers. **In a single switch, experience arrives when there is nowhere left to use it.**

So adjust Nádia's sentence. Splitting does not reduce failures **by itself**. It does so when the lesson of one wave changes the next, and that requires an interval, a record and the same people.

## When the sum favours the Sunday
The theorem gives a criterion. Call $s$ the chance that there is a serious systemic defect, $D$ the harm if it catches everyone, and $C$ the **extra** cost of the gradual path: coexistence, temporary pieces, double work. Waves pay for themselves when
$$ s\,D\,(1 - W(\delta)) > C $$

With Nascente's figures, $C = 540$ thousand. Suppose $s = 50\%$, $D = 1{,}500$ thousand and $W = 5\%$. The gain is $0.5 \times 1{,}500 \times 0.95 = 712$ thousand, and the waves win. Change one thing at a time:

| If this changes | Gain from the waves | Who wins |
|---|---|---|
| Nothing | 712 thousand | Waves |
| Waves every 15 days ($W = 50\%$) | 375 thousand | Single switch |
| The maximum harm falls to 900 thousand | 428 thousand | Single switch |
| The chance of a systemic defect falls to 30% | 428 thousand | Single switch |

Three of the four rows hand victory to the Sunday. The first pass, with a different sum, said the opposite by 90 thousand. The decision is close to the border, and that is information: **what decides is less the preference for a method than three numbers the company can improve**. See sooner ($\delta$), make the harm smaller ($D$) and make coexistence cheaper ($C$).

The sum also shows what rehearsals do. A complete rehearsal, with real data and no customers, finds some of the systemic defects and reduces $s$ before the night. If it takes $s$ from 50% to 30%, the single switch starts to win. That is the door through which the success stories of the next part come in.

::: limite What is left out
The sum adds up money. A wrong water bill in the home of someone living on the edge does not fit into $D$ without distortion. It also assumes the company can survive the worst case. If 1,500 thousand breaks the company, the average is of no interest, and the choice goes to the option that does not break it.
:::

## When the average loses the right to decide
The limit above deserves a sum. Suppose Nascente has 1,200 thousand in cash and that the worst case of the single switch costs 1,500 thousand, with a chance of 5%. On average, that is 75 thousand: it looks cheap. But the company does not live the average. It lives one night, and in one of every twenty such nights there is no Tuesday.

Ask two questions, in this order. **Does the worst case fit?** If not, the option leaves the table, or comes back with insurance, a reserve or a limit on its reach. **Among those that fit, which costs least on average?** Only then is the sum of $s$, $D$ and $C$ of use.

Splitting into waves has its best argument here. With the first wave at 5% and time to see the defect, the worst systemic case falls from 1,500 to 75 thousand. The average barely moves. What changes is that the company still exists to put things right. For a health service, a bank or a payroll, replace "company" with "the person with the least reserve among those served". The limit of what fits is usually theirs.

# linhas
## Line 1: forty parts, and four hundred possible patches
The supplier wrote "40 parts", and the sum used the number as a count of things that can fail. It also measures the cost of the opposite path. When half the parts are new and half are old, those that talk to each other need a translator.

::: teorema The middle of the road is the most expensive point
If $m$ of the $n$ parts have already migrated and any two parts may talk to each other, there are up to $m(n-m)$ conversations between one side and the other. The maximum occurs at $m = n/2$ and is worth $n^2/4$.
:::

::: demonstracao
Each conversation that crosses the border links one of the $m$ new parts to one of the $n-m$ old ones: that is $m(n-m)$ pairs. Write $m = n/2 + x$. Then $m(n-m) = (n/2+x)(n/2-x) = n^2/4 - x^2$, which is greatest when $x=0$.
:::

With 40 parts, the worst point has 400 possible pairs. A real system links only a fraction of them; if it is one in ten, that is 40 patches to build, test and throw away. With 10 parts migrated, it would be 30.

The theorem says where it hurts and what helps. **Do not stop in the middle.** And choose cuts that cross few conversations: one wave that takes readings and rates together may need fewer translators than two separate waves. The order of the waves is a design decision before it is a calendar decision.

This is where the single switch has its best technical reason. When almost every part talks to almost every other, the gradual path builds a second system, made only of patches.

## Line 2: where the 97% comes from
The sheet warns that the number is optimistic. A serious team would try to measure it with rehearsals. How many clean rehearsals prove 97%?

::: teorema What n clean rehearsals allow you to state
If $n$ independent rehearsals, identical to the real night, ended without failure, the greatest risk of failure still compatible with that result, at the 95% level, is
$$ q = 1 - 0.05^{1/n} \approx \frac{3}{n} $$
:::

::: demonstracao
If the risk per rehearsal were $q$, the chance of seeing $n$ clean rehearsals would be $(1-q)^n$. Risks that make this result rarer than 5% are discarded. The limit solves $(1-q)^n = 0.05$. For small $q$, $\ln(1-q) \approx -q$, and $q \approx -\ln(0.05)/n = 3.0/n$.
:::

| Clean rehearsals | Risk still possible |
|---|---|
| 1 | 95% |
| 3 | 63% |
| 10 | 26% |
| 30 | 10% |
| 59 | 5% |

Three complete and perfect rehearsals are a luxury in any project. They are still compatible with a night that fails more than half the time. That does not make rehearsal useless. It **finds** defects, and that is its job. What it does not do is **prove** that none is left. Whoever presents "three rehearsals with no errors" as a guarantee is using the wrong tool.

The argument has a consequence for the design. As proof in advance is weak, protection has to come from somewhere else: from how many people are exposed, or from the way back. If neither exists, the rehearsals carry a weight they cannot bear.

## Line 3: the assumption nobody signs
"A failure in one part does not change the chance of the others." The sentence is a working assumption and, on the supplier's paper, it looks like a fact. The previous part showed which way it pulls: the average stays, the bad night grows.

Ask for the list of **common causes**. What things, if they failed, would bring down several parts at once? The data conversion, the network, the password system, the team on duty, the same supplier. At TSB, the piece that broke was the one that checks who is coming in, on the path of almost everyone using the app and the website [@fca2022, p. 61-62]. Five common causes in writing are worth more than a chance with two decimal places.

## What fits into no night at all
The supplier's sheet lacks the word **data**. Forty new parts will read records written by the forty old ones, over decades, under rules that changed.

Mendonça followed the replacement of the system that controls goods in transit at the Pernambuco state treasury. Before copying, the team wrote one audit program for each of the 145 target tables, plus 43 complex business rules [@mendonca2009, p. 104-105]. The first reaction was negative: why invest in a system that was about to be switched off? The audit found periods in which the **meaning** of some columns had changed, with nobody remembering when, and it required 32 more correction programs [@mendonca2009, p. 102 and 106].

The imposed deadline was eight months. The work took eighteen [@mendonca2009, p. 101].

That effort is the same on both paths. The difference is when it appears. In waves, the first one already reveals that the data is worse than people thought. In a single switch, the plan has to **force** someone to look early. If the proposal for one Sunday has no line for auditing real data months beforehand, it is not daring. It is incomplete.

## Lines 4 and 5: the size and the people
Line 4 fixes the choice and line 5 says who pays. Between them one is missing: **how long the harm lasts**. The damage is the product of three things, the people reached, the harm per day and the days until it is corrected. Splitting into waves reduces the first. Monitoring and people on duty reduce the third.

A plan that cannot reduce the first must spend more on the other two. That is what the central banks in the next part did.

## Line 6: "never rehearsed" may mean "does not exist"
A way back that was never tested is a problem of discipline. There is a worse case, in which it does not exist. At TSB, contract and technology closed both doors. The bank had notified its former provider that it would leave, and after the data was copied there was a very short window before the old platform was disabled. According to the regulator, going back was essentially impossible [@fca2022, p. 27].

The board knew. The minutes of December 2015 record that the bank could not be put in a position where it had given up the alternative and the migration did not work [@fca2022, p. 27]. The sentence predates the switch by more than two years. The risk was written down, and the plan walked to the very position the minutes wanted to avoid.

The difference changes Nascente's sheet. "Never rehearsed" is solved with a Saturday's work. "Does not exist" is solved with a contract, money and design, months earlier. Ask which of the two is written on your line 6. The lesson [aula:reversivel] separates the kinds of way back.

## Nascente's sheet, rewritten
The supplier delivered six lines. These are the ones the meeting should have received. The figures are invented.

| Line | Before | After |
|---|---|---|
| Parts | 40 | 40, with 38 conversations between them; 3 common causes listed |
| Chance per part | 97% | A guess; two earlier launches had 2 failures in 25 parts, or 92% |
| Dependence | None | The data conversion affects 22 parts |
| Date | One Sunday | Sunday, with refusal possible until 6 pm on Friday under a written criterion |
| Harm | Wrong bills | Up to 310,000 bills; noticed within 40 days |
| Way back | Never rehearsed | Possible until the first bill is issued; after that, no |

The last line changed the subject of the meeting. The way back has a deadline, the deadline ends with the first bill, and a rate defect takes 40 days to appear. **The way back ends before the defect is seen.** None of the six original lines said so, and none of them was wrong.

# quebre
## TSB, April 2018: a plan with phases that ended in one weekend
TSB was born in 2014, separated from a larger group, and went on renting its former owner's systems. In 2015 it was bought by a Spanish bank that had already moved other banks onto its own platform. The idea was to repeat the recipe in the United Kingdom by the end of 2017 [@fca2022, p. 2].

The platform needed a new version. The buyer's standard was to move all the data in a single weekend. TSB adopted a **predominantly single** form: some services went earlier, from 2017, among them faster payments, the app and the cash machines. The rest, with the mass of customers, would go together [@fca2022, p. 26].

The reasons were reasonable. Moving in stages between two different providers was difficult and expensive. The bank believed its former owner would resist. And, if it split by product or by branch, people would no longer see everything they have in one place [@fca2022, p. 26]. None of these reasons is foolish.

The plan fell behind from the start. In September 2017, the team decided to replan. Nine days later, before the replanning was finished, it announced the new date in public, in the first quarter of 2018 [@fca2022, p. 4]. The tests, designed to run in sequence, came to run at the same time. The last one finished the day before the decision [@fca2022, p. 4].

On Sunday 22 April, digital access opened at around 6 pm. At 7 pm, the bank took it down: about 40 people had reported seeing data from someone else's account [@fca2022, p. 14].

The copying of the data worked [@fca2022, p. 14]. Hold on to that, because it is what people fear most and it was not what failed. What failed was the configuration of the piece that shares access between two data centres. A person came in through one, and the next request landed in the other, which did not know them [@fca2022, p. 61]. With digital access unstable, everyone phoned; with the phones full, everyone went to a branch; and the branch was slow too [@fca2022, p. 3].

| What was measured | Value |
|---|---|
| Customers at the time | about 5.2 million |
| Complaints up to April 2019 | 225,492, close to 4.3% of customers |
| Paid in redress in the period | £32.7 million |
| Return to normal operation | 10 December 2018 |
| Fine from this regulator | £29.75 million, after a 30% discount |

Sources for the table: [@fca2022, p. 1, 3 and 13].

### The detail that brought access down
The team planned to test the load with both data centres together, as it would be in real life. But some services already migrated were running there. The test would take the cash machines down for three or four hours. It was decided to test only one of the centres, on the assumption that the two were identical and that, if one coped, two would cope better [@fca2022, p. 63-64].

The decision was taken outside the responsible forum and was not recorded as a risk. It was seen as a technical matter [@fca2022, p. 65]. According to the regulator, the full test would probably have shown the defect [@fca2022, p. 65].

Notice the irony. The stages that were meant to reduce the risk created a service that could not stop, and that service prevented the test that would have protected the large stage. Badly separated phases can **get in the way** of the last one.

And they had spoken earlier. A report from October 2017 found problems in the services already live, with configuration defects that testing had not seen and recovery that was too slow. Even so, the bank did not reassess the supplier's capability [@fca2022, p. 77-78]. The small waves did their job. Nobody had agreed what to do with the answer.

::: limite What this case does not prove
The source is the decision of the body that imposed the penalty, accepted by the bank in a settlement with a discount. The bank disagreed on several points with another investigation, an independent one, that it had commissioned itself [@fca2022, p. 12]. We do not know what would have happened in waves. We do know that the regulator did not fine the choice of a single switch. It fined the planning, the testing, the management of the supplier and the preparation for a crisis with no way back.
:::

## Phoenix, 2016: two waves and no reading between them
The government of Canada replaced a 40-year-old payroll system with an adapted off-the-shelf package. At the same time, it gathered into a single centre the work of specialists spread over 46 bodies. That meant 290,000 people, 105 labour agreements and more than 80,000 pay rules [@senado2018, p. 9 and 11].

See how the two changes closed in on each other. About 1,200 specialist posts were eliminated and replaced with 460 in the new centre. Very few people agreed to move town, and the centre hired staff with little experience [@senado2018, p. 13]. In January 2016 there were already 95,589 requests waiting, more than double the year before [@senado2018, p. 13].

In February, 34 bodies went in. In April, with visible problems and warnings from employees and unions, 67 more did [@senado2018, p. 13]. The contractor had asked for nine more months. A consultancy recommended, in the month of the launch, implementing gradually and keeping the old system in reserve; those running the project did not consider the report. To fit the deadline and the budget, critical functions, part of the testing and the **pilot** had already been removed [@senado2018, p. 16-17].

The minister later explained that there had been no choice: there was no longer an old system to stay with, because there were no longer people to run it [@senado2018, p. 16-17]. The way back was not lost on the night of the switch. It was lost months earlier, in the notice letters to the specialists.

What followed was a queue. The waiting requests reached 494,534 in June 2017 and 633,000 in January 2018 [@senado2018, p. 13-15]. The project was to cost 310 million Canadian dollars and save 70 million a year. The Senate committee estimated 2.2 billion in unplanned spending [@senado2018, p. 6]. That is more than thirty years of the promised saving.

A contrast in the same report shows that the software does not explain everything. The statistics agency kept its specialists: 20% of its people had pay problems, and the number was falling. The prison service let its own go and has complicated shift rules: more than two thirds were paid incorrectly [@senado2018, p. 15]. **The same system, with more than three times the harm where the knowledge had left.**

### Ten years on, coexistence is frightening too
In September 2025, the queue still held 233,653 requests, two thirds of them more than a year old [@oag2026, p. 8-9]. The government is preparing to replace the replacement. This time, the plan was for groups of bodies to go in waves, as each became ready, with both systems side by side until 2034 [@oag2026, p. 1-2].

In January 2026, the schedule was shortened by about three years. One of the reasons was to avoid the complexity and cost of running two payroll systems for so long. The auditor general asked for attention to the risk that a shorter calendar repeats the story [@oag2026, p. iii]. It is this lesson's debate, whole, inside a single government.

## HealthCare.gov, 2013: the date was in the country's diary
Not every single switch replaces something. On 1 October 2013, the United States opened a portal for buying health insurance. There was no old system, and it opened to everyone on the same day.

The piece that created accounts could not cope: there were almost half a million people in the first two and a half weeks [@gao2015, p. 14]. It is the **threshold** defect of the "Watch it unfold" part. In some weeks of that month, the portal was down for an estimated 60% of the time [@gao2015, p. 16]. The repair was largely capacity: from 25 to 400 terabytes a month. By December, the portal could take more than 1.8 million visits a day [@gao2015, p. 17].

The audit adds the saddest fact. Independent assessments in December 2012 and June 2013 had already pointed out weak capacity planning [@gao2015, p. 14]. The agency knew about the problems and opened all the same, to meet the date [@gao2015, p. 13].

Here, waves would have been possible: by state, by first letter of the name, by invitation. The choice to open to everyone did not come from the technology. It came from a promise.

## The announced date becomes a part of the system
Put the three falls side by side and look only at the calendar. TSB announced the new date before finishing the new plan. Canada had given its specialists notice with a date on it. The health portal had a day fixed for the country. In all three, the information that the system was not ready **existed beforehand**, on paper, and reached someone who could no longer delay without losing something.

At the two central banks, the date was public too, and it was moved six times in all. Delay cost money and criticism: British participants complained of having been told late about timeline changes [@nao2025, p. 10]. It cost less than not delaying.

Hence a design rule, which is this lesson's. Treat the date as you treat a part of the system: it can fail, it needs an alternative and it has an owner. **A single switch without the right to delay is not a decision. It is an appointment.**

## How a "no" becomes an "almost" on its way to whoever promised
The rule above says that the date has an owner. What is missing is why the news that it will fail takes so long to reach them. The scene is composite and fictional, with invented numbers.

A chain of 64 supermarkets is going to replace every till on 1 November. The date was born in August, on the stage of a convention. Otília, the chief executive, promised 300 suppliers that their discount coupon would work in every shop from that day. She got a standing ovation. Nobody from technology was in the room.

Follow one piece of information through a week in October:

1. **Monday, the test team:** "of the 50 till scenarios, 41 passed. Among the nine missing is selling with the internet down".
2. **Tuesday, Priscila, who runs the project, in the report:** "82% of scenarios complete; some contingency points remain".
3. **Wednesday, Sandro, director of shops, in the corridor:** "over 80%, home straight".
4. **Thursday, Otília's sheet:** a green circle.

Nobody lied. Each sentence is an honest and slightly shorter version of the one before. Priscila swapped "internet down" for "contingency" because Sandro does not like detail. Sandro rounded because, in September, he brought a problem and heard "I want solutions". Otília saw green and confirmed the date to one more supplier.

Charalambos Iacovou, Ronald Thompson and H. Jeff Smith asked 561 project managers how they reported the situation to the people above them. Making it look better damaged the quality of the report. And three things about whoever **receives** it bore directly on selective reporting: the power they hold, the trust they inspire and the quality of their communication [@iacovou2009]. We read the abstract; it is what people say of themselves, in a questionnaire. The useful question stops being "who dressed it up?" and becomes "what happened to whoever brought the last bad news?".

Nor is silence a law of nature. In a laboratory experiment, ChongWoo Park, Ghiyoung Im and Mark Keil saw the willingness to tell change with whose fault it was and how much hurry there was. When the blame lay with an outside supplier who could not hide everything, telling could become **more** likely [@park2008]. We read the abstract here too. The consequence is uncomfortable: if bad news only travels fast when somebody else is to blame, your company will hear first about other people's mistakes.

### The question that opened up the date
Priscila asks Otília for twenty minutes, with Sandro there and told of the subject beforehand. She brings one sheet.

**Priscila:** "Today, if a shop's internet goes down, the new till stops. With all 64 shops switched, one bad December afternoon, at 95,000 a shop, costs 6 million in sales. With six shops, 570,000."

**Otília:** "I gave my word, on a stage."

**Priscila:** "Of what you promised, which can they not lose: the date, the 64 shops or the coupon at Christmas?"

The chief executive takes her time. "The coupon at Christmas. That's what they were clapping for."

The question split the promise into three, and only one of them was precious. The proposal: six shops on 1 November, chosen in the cities of the largest suppliers; the other 58 on 12 January; at Christmas, the coupon works in those 58 by typing the code into the old till.

This costs money. The suppliers would have paid 420,000 for the full campaign and deduct the share of the 58 shops, 381,000. Keeping two kinds of till for ten weeks comes to another 180,000. That is 561,000 to buy the right to fail small, and perhaps nothing would have failed. Typing a code makes queues in December, and the person at the till is the one who hears the complaints. Otília will have to ring five suppliers, herself, before they learn it from others. The alternative, going with all 64 and a team on standby in each region, is defensible too, as long as somebody writes down how much they accept losing in one afternoon.

::: exercicio Undo the rounding
Rewrite Thursday's sheet for Otília, in up to five lines, with no coloured circle. Then write the question she ought to ask every week of whoever brings her green.
:::
::: solucao
One version: "Decision by Friday: keep all 64 shops on 1 November or not. 41 of 50 scenarios have passed. What is missing and matters most: selling with the internet down, which today stops the till. Fixing and testing takes four to six weeks. I recommend six shops in November and 58 in January, at a loss of 561,000."

The question: "what does not work yet, and who would tell me if it got worse?".

**Marking, from 0 to 5.** It opens with the decision and its date (1). It says what is missing by its effect in the shop, and not by its technical name (2). It gives a time range and the price of the recommendation (1). The question asks for what is missing, and not for the percentage (1). A sheet that swaps green for amber and does not say why is worth nothing.
:::

**One step up.** A principal looks for the original sentence behind each green and pastes it, unsummarised, onto the sheet of whoever decides. Otília can order people to "bring problems sooner", and nothing will change. What she caused was something else: she promised in public before asking in private, and she met the first bad news by asking for solutions. Those below learnt quickly. Thursday's green was made by four sets of hands, and one of them had been on the stage.

## When the Sunday works
If the single switch were always a mistake, these cases would not exist.

### Bank of England, April 2025
The system that settles payments between banks in the United Kingdom moves about £790 billion a day. The old and the new **could not operate at the same time**: a bank's money cannot exist in two ledgers. The national audit office calls the launch by its name, *big bang*, and classes it as a high-risk element [@nao2025, p. 5 and 17].

It worked. The new system went live on 28 April 2025. The road there, according to the audit:

- **It separated the changes.** The new message format came in June 2023, with the old system still standing. The system itself was replaced almost two years later. The programme was designed in transition states, each able to work on its own if the next never came [@nao2025, p. 6 and 40].
- **It delayed without shame.** There were four replans and about 18 months of delay [@nao2025, p. 8].
- **It rehearsed with the users.** The dress rehearsals tested functions, procedures and contingency plans with the participating banks [@nao2025, p. 42].
- **It put the decision close to those who knew.** The last word lay with the programme's senior owner and technical director, within written criteria checked by outsiders [@nao2025, p. 7 and 26].

It cost £431 million, 15% above the approved budget [@nao2025, p. 8].

There is a gain that rarely enters the comparison. Having a plan to dismantle the old system was one of the readiness criteria for the launch. The dismantling began in May 2025 and was largely complete by September [@nao2025, p. 43]. The single switch has no last mile. The old system does not survive through forgetfulness, because nobody can use it any more.

### The euro area, March 2023
The euro's large-value payment system processed €2.2 trillion a day on average [@ecbnota2023]. Every country changed over the same weekend, in a migration that the European Central Bank also called a *big bang*. The launch had been rescheduled twice, by one year and then by four months [@ecb2023].

The migration plan set out times, a check of balances by each central bank and then by each participant, and tests with minimum amounts. Everything went according to the plan. On the first day, about 400,000 transactions went through, the normal volume. The close ran late, and the system reopened for the night only at 11.10 pm [@ecb2023]. A success seen from close up has problems too; time and people had been set aside for them.

### Brazil, 1 July 1994
Whoever lived through the arrival of the real, Brazil's currency, took part in a single switch with the whole country inside it. The law fixed the day. From then on, the cruzeiro real was no longer the currency [@lei8880, art. 3].

Look at what came before. From 1 March to 30 June there was the **URV**, a unit of account with no banknote. Prices could be shown in it, many contracts came to be written in it, and payment continued in cruzeiros reais, at a rate published every day [@lei8880, arts. 1, 4, 7, 8 and 10]. For four months, the country learnt to think in the new currency while using the old one. On the day of the switch, one real was worth one URV, and the name changed.

In system terms: the **format** migrated gradually, with a daily translator, and only the **means of payment** changed in one day. Even that change had a touch of coexistence, because the old notes stayed valid, at a fixed rate, until they were collected [@lei8880, art. 3]. The logistics began in April. An anniversary news report speaks of about 900 million banknotes ready for the first day [@correio2024]. The economic plan has critics and defenders, and this lesson does not judge it. What matters here is the shape of the switch.

### Sweden, 1967
In 1967, Sweden stopped driving on the left and moved to the right. A gradual switch, lorries first and cars later, would be a joke. The mixed state kills.

Felix Roesel compared Swedish accidents with those of other European countries. By his method, driving on the right cut the risk of death, injury and accident by about 30%, and an earlier switch would have saved more than 4,000 lives between 1953 and 1966 [@roesel2017]. We read the abstract. It is a single country, with a comparison group built by statistics. The figure brings something that accounts of failure hide: **waiting has victims too**.

## What differs between those that fell and those that landed
| Question | TSB | Phoenix | Bank of England | Euro |
|---|---|---|---|---|
| Why all at once? | Cost, difficulty, single customer view | Date of the redundancies | The two cannot coexist | Everyone needs the same system |
| How many changes together? | Platform, data centres, supplier | System, single centre, new team | Format separated from system | Format, accounts and platform |
| Did the deadline give way? | Only to a date already announced | Once, by a few months | Four times | Twice |
| Did testing mimic the real day? | No: half of the data centres | Reduced; pilot cancelled | Dress rehearsals with participants | Connections and minimum amounts |
| Who uses it? | 5.2 million people | 290,000 people | Financial institutions | Banks and central banks |
| And if it fails? | No way back and no plan for the size | No people to go back to | Rehearsed contingency | Plan with slack |

The date row deserves an explanation. In the Canadian case, the launch was planned for October and December 2015 and moved to February and April [@senado2018, p. 16]. The table is this lesson's reading of different sources.

Three differences repeat. Those that landed **changed one thing at a time before the day**, so that the night replaced only what could not be divided. Those that landed **could say "not yet"**, and did. And those that landed had on the other side **people who were trained, warned and obliged to prepare**, and not the public.

The third is uncomfortable, because it is the one least often copied. The success stories are systems between institutions. The participant rehearses, reads the manual and has an operations desk. Someone with a water bill has none of that.

::: limite Four cases do not make a law
We chose the cases after knowing the ending. The two successes have reports because they are important, and the two failures because they hurt. We do not know how many medium-sized single switches worked without anyone writing about them. The table is for generating questions. It is not for calculating your own chances.
:::

## Seventeen hospitals in a single day
To move beyond hand-picked cases, you need a set. Michael Barnett, Ateev Mehrotra and Anupam Jena looked at hospitals in the United States that switched on a new electronic health record **in a single day**. They found 17, with a verifiable date between 2011 and mid-2012, and compared admissions in the 90 days before and after with those of 399 hospitals in the same regions. The hypothesis was that deaths would rise [@barnett2016].

They found no significant change in deaths within 30 days, in readmissions or in safety events [@barnett2016]. It is the best evidence we found in favour of switching in one day.

Now read the interval. Adjusted mortality changed by 0.43 percentage points, with a 95% interval between **−0.11 and +0.99** [@barnett2016]. The data is compatible with a slight improvement. It is also compatible with almost one extra point, on a base of 7%. In the 26,453 admissions of the later period, the upper limit would represent about 260 deaths; the central value, 114. "We found no effect" and "there is no effect" are different sentences.

The authors themselves add three cautions. Most of the candidate hospitals had no single date, because they seemed to have implemented gradually, and were left out. The result may reflect an expensive effort to compensate for the disruption. And one hospital alone tells you nothing: any two of the 17 could lead to opposite conclusions [@barnett2016]. That last warning applies to this whole lesson.

Across the sea, splitting was no rescue. Morten Hertzum, Gunnar Ellingsen and Åsa Cajander analysed documents on the implementation of a large health record in Denmark and Finland. Five and three years after the first launch, the situation was still troubled, and 32% of users in Denmark remained dissatisfied or very dissatisfied [@hertzum2022]. The harm there does not come from the night. It comes from the system, and no way of switching on repairs a system that hinders the work.

## What the large sets of projects say
### Size is less frightening than the tail
Bent Flyvbjerg and colleagues gathered 5,392 technology projects finished between 2002 and 2014. The median did not overrun: it cost what was forecast. The mean cost 1.8 times as much. The worst, 280 times [@flyvbjerg2022, p. 609 and 616]. The lesson lives between the first two numbers: almost everything goes reasonably well, and a small piece explodes.

Does project size change that? When they separated the sample by size, the tails were similar, with no significant difference [@flyvbjerg2022, p. 620]. That contradicts the phrase "small projects do not overrun". The most extreme relative overrun was in a job budgeted at 1,500 dollars [@flyvbjerg2022, p. 616].

The explanation proposed is **interdependence**. When the parts are loose, the problem stays in one. When they are connected, one problem pulls another [@flyvbjerg2022, p. 614]. The model in the "Predict" part says the same thing with different mathematics.

Two limits. Cancelled projects were left out, and the data came from 29 of the 367 companies approached, plus the United States government [@flyvbjerg2022, p. 615]. And the study measures cost. It does not say who switched all at once.

### Delivering bit by bit helps the large ones more
Magne Jørgensen asked participants at a seminar in Norway about their most recent project. There were 101 complete answers. Among small projects, 72% of the agile ones had an acceptable result and 60% of the non-agile ones. Among medium and large ones, the agile projects had 46% and 67%. The non-agile ones, **zero** [@jorgensen2018, p. 7-8 of the PDF].

Zero out of how many? Nine. The author gives the warning: a convenience sample, perception instead of measurement, too few observations to test significance, and perhaps the most competent teams choose agile methods [@jorgensen2018, p. 5-7 of the PDF]. Treat it as a hint that size is worse for those who learn only at the end.

### In Brazil, most went all at once
Souza and Zwicker received answers from 53 Brazilian companies implementing the same management package, in 2001. They expected few single switches. They found **71%** [@souza2003, p. 18-19].

```svg alt="Bars: 71 per cent of companies went live all at once, 15 per cent with a small bang, 8 per cent in phases and 6 per cent some other way. Below, 11.9 months for those that went all at once and 27.3 for the rest" legenda="At the top, how 53 companies went live. At the bottom, how long they took. The lower chart does not compare like with like: those that split were larger. Drawn for this lesson from Souza and Zwicker's data."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">53 companies in Brazil, 2001</text><text x="114" y="61" font-size="15" fill="#facc15" text-anchor="end">all at once</text><rect x="124" y="42" width="213" height="26" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="345" y="61" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">71%</text><text x="114" y="95" font-size="15" fill="#6aaeff" text-anchor="end">small-bang</text><rect x="124" y="76" width="45" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="95" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">15%</text><text x="114" y="129" font-size="15" fill="#34d399" text-anchor="end">in phases</text><rect x="124" y="110" width="24" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="156" y="129" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8%</text><text x="114" y="163" font-size="15" fill="#a9b7c6" text-anchor="end">other</text><rect x="124" y="144" width="18" height="26" rx="4" fill="#232b36" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="163" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">6%</text><path d="M20 190H380" stroke="#2b3644" stroke-width="2"/><text x="20" y="214" font-size="15" fill="#a9b7c6" text-anchor="start">months to go live, on average</text><text x="114" y="245" font-size="15" fill="#facc15" text-anchor="end">all at once</text><rect x="124" y="226" width="90" height="26" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="222.44" y="245" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">11.9</text><text x="114" y="279" font-size="15" fill="#6aaeff" text-anchor="end">the rest</text><rect x="124" y="260" width="207" height="26" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="339.48" y="279" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">27.3</text></svg>
```

Those that went all at once took on average 11.9 months to implement. Those that split, 27.3 [@souza2003, p. 22]. That is more than double. Before taking the number to the board, look at who is in each group. Below 150 users, almost all went all at once, with one exception. The group that split had more users [@souza2003, p. 23 and 25]. Part of the difference in time is a difference in size.

The study has two important absences. It does not ask whether it worked. And only the single-switch companies answered about the time to stabilise, some two months on average after removing four much slower cases, of 26 to 40 weeks [@souza2003, p. 22]. The honest answer to "what works better?" is that this survey did not ask.

::: limite What we did not find
We looked for a large set of system replacements in which someone had recorded the mode of the switch (single, pilot, waves) and the result, adjusted for size. We did not find one in this search. The sentence "most single switches fail", repeated in presentations, did not appear with a sample and a method in any of the sources we opened. Nor did its opposite.
:::

## The success its own author does not recommend
Stefan Strobl, in his doctoral thesis in Vienna, tells of the replacement of a university's system. The core went in whole at the start of the academic year, the only possible date. A delay would have meant another year. It worked [@strobl2019, p. 74 and 77].

And he writes that the choice is difficult to justify. The cut-over could not be tested, because nobody can stage the first day of term for an entire university. When success is measured by having survived, he says, that is a sign in itself. The alternative would have been to delay by a year and write the main data back into the old system, which would have given a path of return. With a risk of its own: half the university staying in each system for ever [@strobl2019, p. 78].

Hold on to that gesture. **A good result does not prove a good decision.** Those who win a bad bet tend to repeat it.

## Blaming the night is convenient
After a fall, the explanation "it was because they changed everything at once" ends the conversation. Paul Beynon-Davies studied one of the most quoted failures in the field, London's ambulance despatch system. His conclusion goes against haste: failure has many faces, and looking only at technology limits what you learn [@beynon1999].

The cases in this part confirm the warning. At TSB, the mode of the switch appears alongside reduced testing, a poorly known supplier and a short crisis plan. In Phoenix, alongside the departure of the specialists. Had both gone in long waves with the same people and the same incentives, they might have fallen more slowly. The size of the switch **amplifies** what is already there. Whoever corrects only the size carries the other problems into the next wave.

## Who pays for the night
The reports speak of transactions and complaints. The Canadian Senate's also brings two stories. One person on leave after an accident had their pay interrupted, returned to work and went two months without being paid. Another spent fifteen months repairing their own pay after the birth of a child [@senado2018, p. 18].

They were on no committee. The decision to concentrate risk in one instant is taken by people whose salary is guaranteed at that instant. That does not make it wrong. It requires three things to go on the sheet: who feels it first, who has least margin to wait for the repair, and what that person receives **on the same day**, without having to prove anything. An automatic advance costs little and fits in the plan. After the switch, it becomes a patch.

# agora
## A sheet for deciding the size of the switch
This sheet fits on one page and comes before any timetable. The right-hand column is filled in with Nascente; the figures are invented.

| Question | Nascente's answer |
|---|---|
| 1. Is the mixed state habitable? | Yes: a city can have two districts on different systems |
| 2. How many conversations cross the cut? | 6, if readings go first; 19, if rates do |
| 3. What will change together and could change earlier? | The bill format. It leaves the project and goes in March |
| 4. Which defect reaches everyone at once? | Rate conversion; sending of charges; customer service password |
| 5. In how many days would it be noticed, and by whom? | 40 days, by those who complain; 3 days, with 200 bills checked by hand |
| 6. Until when can you go back? | Until the first bill is issued |
| 7. Who can say "not yet", and what do they lose by saying it? | Nádia. She loses nothing; Tobias's bonus does not depend on the date |
| 8. If it goes wrong, what does the person receive that same day? | Fines and disconnections suspended for 60 days, automatically |

Answer 5 pays the most. Checking 200 bills by hand takes detection from 40 days to 3, and that holds for waves and for a Sunday. **Before choosing the path, shorten the time to see.**

### When to recommend the single switch
Recommend it without embarrassment when most of these lines are true:

- the two systems cannot say different things at the same time, not even for a day;
- the system is small, or can stop for a night without serious loss;
- what could change earlier has already changed, and the night replaces one thing only;
- there is a way back until a known moment, and the serious defect appears before it;
- the users are few, trained and warned;
- the date can give way, and has already done so at some point.

### When to refuse, even with a date booked
Refuse when the main reason is a contract's calendar, when the full rehearsal has been exchanged for a partial one, or when nobody can write down what would happen on the worst day. The sentence for the meeting: "I support the single switch with one full rehearsal and a Friday on which we can call it off. Without those two things, I do not".

### How to say "not yet" without freezing the room
Friday, 5 pm, decision meeting at Nascente. The people are fictional.

**Tobias:** "Everything is green. Can we go?"

**Nádia:** "Of the nine criteria, eight passed. The load one is missing: we tested with 60% of Monday's volume."

**Tobias:** "Sixty passed with room to spare. A hundred will pass."

**Nádia:** "It may. Today I do not know, and what we agreed was to know. What do we lose if we go in 14 days?"

**Wagner:** "Forty-five thousand a month for the old one. About 21 thousand."

**Nádia:** "And we gain the missing test and the chance to go back calmly. I propose we delay. If you decide to go, I will record that we went with one criterion open, and who decided."

Three things made the sentence fit. The criterion was written beforehand, and nobody had to argue about whether it was fair. The delay had a price, and the price was small. And she offered a record, without a threat: whoever decides to proceed with an open criterion signs the decision.

## On Monday, in thirty minutes
1. Take the plan of a switch that has already been approved.
2. Look for the sentence "it is possible to go back". Write beside it until which day, and who has already gone back once.
3. Count the phases. Then measure the days between them and compare that with the time a defect takes to be seen.
4. Ask question 7 out loud.

## Exercises
::: exercicio 1. Better parts
The Nascente team improves each part from 97% to 99%. What is the chance of a clean night with 40 parts? How many failures are expected?
:::
::: solucao
$0.99^{40} = 0.67$. The expected failures fall from 1.2 to $40 \times 0.01 = 0.4$. Notice that a third of the nights still have a failure. Improving the parts helps a great deal and does not remove the need for a plan for the bad night.
:::

::: exercicio 2. Phases stuck together
A plan has five waves of 20%, one every 7 days. A systemic defect takes 18 days to be seen. How much of the base is exposed? What minimum interval keeps the exposure at 20%?
:::
::: solucao
The waves start on days 0, 7, 14, 21 and 28. Before day 18, three had started: exposure of 60%. For only the first to count, the second must start on day 18 or later. The plan goes from 28 to 72 days. Another way out is to shorten detection to less than 7 days, and that is usually cheaper than waiting.
:::

::: exercicio 3. Three rehearsals
Tobias says: "we did three rehearsals without a failure, the risk is below 5%". Correct the sentence and propose another.
:::
::: solucao
Three clean rehearsals are compatible, at the 95% level, with a risk of up to $1 - 0.05^{1/3} = 63\%$. To state less than 5%, you would need 59 independent rehearsals identical to the real night. A defensible sentence: "the three rehearsals found 11 defects and we corrected them, the last found none, and if something escapes we go back by 6 am". It exchanges a proof that does not exist for three facts that can be checked.
:::

::: exercicio 4. A piece in the middle
In the theorem about conversations, suppose a central piece receives every conversation, and each part speaks only to it. How many translators are needed at the worst moment? What does this solution cost?
:::
::: solucao
Each part has a single conversation, with the central piece. If the piece speaks both languages, one translator per old part would do, at most $n$, instead of $n^2/4$. With 40 parts, 40 instead of 400. The price is that everything passes through one point, which needs capacity, care and a day of removal. That is the subject of the lesson on the facade, in [aula:fachada].
:::

::: exercicio 5. When dependence helps and when it hinders
Two companies have 40 parts at 97% each. In company A, failures are independent. In B, they depend heavily on the same cause. If 1 to 4 failures cost 100 and 5 or more cost 5,000, which is in the worse position? Use the table in the "Predict" part.
:::
::: solucao
In A: clean 30%, 5 or more 0.7%, from 1 to 4 the other 69.3%. Expected cost: $0.693 \times 100 + 0.007 \times 5{,}000 = 104$. In B, strong dependence: clean 77%, 5 or more 8.5%, from 1 to 4 the other 14.5%. Cost: $0.145 \times 100 + 0.085 \times 5{,}000 = 440$. The company with more clean nights expects a loss four times larger. Anyone measuring only how often nights are clean would choose B.
:::

::: exercicio 6. Read the hospitals' interval
A director reads the study of the 17 hospitals and writes: "it is proven that switching on in one day is safe". Point out two mistakes and rewrite.
:::
::: solucao
First mistake: the absence of a significant difference is not proof of absence. The interval runs from −0.11 to +0.99 points, and the upper limit would be serious. Second: the study compared before and after in hospitals that switched on in one day; it did not compare "one day" with "gradually". A correct version: "in 17 hospitals in the United States that switched on in a single day, no clear rise in deaths was seen within 90 days; the data does not rule out a rise of up to about one point, and does not say whether switching gradually would be better".
:::

::: exercicio 7. Prove the limit of the pilot
A defect appears only when more than $L$ people use the system at the same time. The waves add up fractions $w_1, w_1+w_2, \dots$ of a base of $N$ people. Show that waves smaller than $L/N$, cumulatively, do not reveal it, and propose a test.
:::
::: solucao
After wave $j$, use is at most $N(w_1+\dots+w_j)$. If that value is below $L$, the condition for the defect does not occur, and no observation from that phase can show it. The defect appears in the first wave in which the cumulative share passes $L/N$, which tends to be the largest. The remedy is to generate artificial load **above** the next cumulative share before each wave, in an environment with the same configuration as the real one. That was the piece missing at TSB: the load existed, and the configuration was not the same.
:::

## A case with more than one defensible answer
::: exercicio 8. Qualifying question: the payroll of the Serra Alta council
Serra Alta is fictional. The council is going to replace the system that pays 9,400 people, among teachers, health teams and pensioners.

**The facts.** The old system's contract ends on 31 December and can be extended for six months, at 210 thousand a month, three times the current price. The supplier of the new one proposes a single switch on 1 December, to run the extra year-end salary, a legal right in Brazil, "already in the right system". Local law has 312 pay rules; 41 appear only in December. In two rehearsals with the August payroll, the difference between the systems was 2.1% and then 0.6% of the payslips. The old team has five people, and three have already accepted another post from January. The union asks to start with the council chamber, which has 180 staff with straightforward rules.

**The people.** The finance secretary wants the switch in December, because of the contract. The head of payroll prefers April. A councillor recalls that, in the last switch, pensioners went three weeks without being paid.

Write the recommendation in up to one page: size of the switch, date, way back, cost and what would change your mind.
:::
::: solucao
**What the data says.** 0.6% of 9,400 is about 56 people with a wrong payslip, in an **ordinary** month. The rehearsals used August, and 41 of the 312 rules exist only in December: 13% of the rules have never been rehearsed, and would make their debut in the month with the largest amounts. The mixed state is habitable, because each person is paid by one system only. The full extension costs $6 \times 210 = 1{,}260$ thousand. The departure of three of the five people is the true deadline: after January, the way back exists on paper and not in practice.

**One defensible answer.** Extend for four months, 840 thousand, and pay to keep two of the three people until April. Reprocess last year's December in the new system, with the extra salary, before any launch. Start in January with the chamber, in February a department with difficult rules, and the rest in March and April. The chamber alone does not serve as proof: straightforward rules hide the 312.

**Another defensible answer.** A single switch in February, the month with fewest special rules, with two full rehearsals on real December and January, a criterion of at most 0.05% of explained difference and a way back until the 20th. It costs less and avoids paying for two systems for months. It requires the five people to stay until the end of February.

**Answers that do not pass.** Switching in December because the contract ends: it puts the supplier's date above the pay of 9,400 people. Starting with the chamber and switching on the rest thirty days later, without saying what you expect to see. Extending for six months without keeping anyone: it buys time and loses the way back.

**Marking criteria.** Did you see that August does not rehearse December? Did you turn 0.6% into people? Did you treat the team's departure as the deadline of the way back? Did you notice that the first group is too gentle to teach anything? Did you give a criterion, a date and a person responsible? Did you write what a person without pay receives that day? A recommendation of a single switch can earn full marks if it answers all six.
:::

## A research project that fits in one term
**Question.** Among public-sector system replacements, is the mode of entry (single, pilot, waves) associated with the time to normal operation, after allowing for size?

**Method.** A documentary study. Gather 30 to 50 replacements described in reports by audit bodies from three countries. Code this lesson's three dimensions, the number of people, the interval between phases and the existence of a way back. Two people code separately and measure agreement before discussing.

**Data.** Reports from courts of accounts and national audit offices. For the outcome, the date on which the body declared the situation normal.

**Threats to validity.** The largest bias is selection: auditors look for what went wrong. Compensate by looking for programmes assessed by rule and not by complaint. Nor is the mode of entry drawn at random: systems that are hard to divide tend to switch all at once. The result will therefore be an association, and the most useful part may be the description of the intervals between phases, which almost nobody publishes.

# lembrar
## What is firm and what is a bet
**Proven.** With independent failures, the chance of a clean night is $p^n$; with a common cause, it rises and the bad night gets worse. Waves protect only against a defect that is seen before the next wave.

**Measured, with limits.** Major changes cause an incident more than twice as often in the British regulator's sample. The tail of overruns is long in projects of every size. In 17 hospitals that switched on in one day, no clear rise in deaths was seen, and the interval is wide.

**Told in cases.** Single switches in systems between institutions worked after delays and rehearsals. Switches with phases failed when nobody read the first one.

**This lesson's bet.** The dimension of the way back weighs more than the other two. The cases point in that direction; no study we opened has tested it.

## What is still debated
::: debate Can rehearsal replace the waves?
**It can, in part.** A rehearsal with real data and the real configuration finds systemic defects without exposing anyone. Both central banks bet on that.

**It cannot.** People's behaviour cannot be rehearsed. At TSB, it was the crowd phoning after failing to log in that brought down the second channel. Strobl says the same of the first day of term [@strobl2019, p. 78].

**What decides.** If the feared defect comes from the machine, invest in rehearsal. If it comes from people's reactions, only real people show it, and they need to come in small numbers.
:::

## Open problems
::: aberto What is the right interval between two waves?
The theorem asks for an interval longer than the time to see the defect, and nobody knows that time beforehand. **How to investigate:** in an organisation with many changes, measure the days between go-live and the first record of each defect, by type. **Threat:** a defect nobody noticed is not in the record.
:::

::: aberto Why does the signal from the first wave not stop the second?
TSB and Phoenix had warnings. **How to investigate:** compare programmes that stopped with programmes that went on, looking at who received the information, what they would lose by stopping and whether the criterion was written beforehand. **Threat:** those who stopped in time leave fewer documents.
:::

## What would make this lesson change its advice
A set of comparable replacements in which the single mode was better for large systems too, with a wide public and a habitable mixed state. Or a rehearsal technique that reproduced people's reactions. Or a cost of coexistence that fell so far that the second half of the sum stopped mattering.

## If you keep four sentences
1. A single switch concentrates three things: the doubt, the reach and the way back. Ask about each.
2. A phase without reading time is a single switch with more meetings.
3. Change beforehand everything that can change beforehand; leave for the night only what cannot be divided.
4. A good result does not prove a good decision, and neither does a bad one.
