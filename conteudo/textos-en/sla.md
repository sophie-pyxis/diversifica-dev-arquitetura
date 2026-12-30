# ideia
## A service level agreement is a promise with conditions
The first pass defined the SLA by three parts: a measure, a target and a consequence. A real contract has more parts, and the ones missing from that definition decide who gets paid.

::: definicao Service level agreement, in this lesson
A set of seven written choices. The **measure**: what is counted and what qualifies as a failure. The **period**: the window over which it is added up. The **target**: the number that separates kept from missed. The **exclusions**: what stays out of the count. The **proof**: who measures, who demonstrates and by when. The **consequence**: what happens next. The **reach**: whether that consequence is the only one there is or comes on top of others.
:::

The definition is the lesson's own. It is there to show that "99.9%" fills one part out of seven. Two contracts with the same 99.9% can promise things as different as a policy that covers fire and another that covers fire on Tuesdays.

The authors who define the term disagree about what is essential, and the difference changes what you look for on the page.

| Who defines it | What an SLA is | What is left out |
|---|---|---|
| ITIL glossary, 2011 edition [@itil2011, p. 69] | An agreement between an IT provider and a customer: it describes the service, records targets and divides responsibilities | The financial consequence is not part of the definition |
| Mogul and Wilkes, of Google [@mogul2019, p. 1] | A service level objective plus its consequences, usually money | Without a consequence, what remains is an objective |
| Microsoft's guide [@microsoft2026] | A set of conditional commitments: if the customer meets certain requirements, the provider commits to a level | Whoever misses the requirement is not covered |

ITIL sees the SLA as a tool for a relationship: the parties agree on what good service is. Mogul and Wilkes see it as a tool for holding someone to account. Microsoft, which sits on the side that makes the promise, draws attention to the conditions. All three readings fit in the same document, and the quarrel starts when each party signed with a different one in mind.

The neighbouring acronyms, such as SLI and SLO, belong to [aula:slxkpi]. Here they appear only when a clause needs them.

There is also a difference of origin. Marco Comuzzi, Guus Jacobs and Paul Grefen interviewed six specialists at a Dutch consultancy and checked their conclusions with four IT executives. They separate the **bilateral** agreement, which is negotiated, from the **unilateral** one, which the public cloud puts on a page and the customer accepts or does not. In the second case, the customer can still use the text to compare offers, educate their own team and watch the supplier [@comuzzi2013, p. 2-5]. The sample is small and old, and the distinction remains useful: before you prepare for a negotiation, find out whether there is anybody on the other side with the power to move a comma.

## The supplier knows what you cannot see
Why not trust the goodwill of whoever is selling? The most common answer comes from **agency theory**, the branch of economics that studies hiring someone whose effort you cannot observe. The one who hires is called the principal; the one who is hired, the agent.

Mogul and Wilkes, two engineers, use exactly this theory to explain the cloud. The provider has to share the same machine among many customers to keep the price low. The customer wants predictability. Their interests drift apart, and the agreement exists to bring them closer. They add an awkward observation: most commercial agreements talk about availability and leave aside the effect of sharing the machine, which was the original conflict [@mogul2019, p. 1].

Bengt Holmström and Paul Milgrom showed why this is to be expected. When a job has several dimensions and only some can be measured, a strong incentive on the measured part draws effort away from the part nobody measures. Their example is teachers paid according to their pupils' test scores [@holmstrom1991, p. 25]. Replace the test with availability. A supplier paid to stay up will stay up. Slow responses, muddled support and badly written failure reports do not enter the sum, and they wait.

This does not condemn measurement. It warns that the SLA steers the supplier's attention, and that choosing the measure means choosing what will be forgotten.

## A consequence can have four jobs, and each needs a different size
When Ester, of the Maré shop, asks whether the credit is "too small", she assumes it exists to pay for the loss. That is one job out of four.

1. **Compensate.** Give back what the customer lost. The right size is the customer's loss.
2. **Motivate.** Make it worthwhile for the supplier to avoid the failure. The right size depends on the cost of avoiding it, and the part on the agreement from the inside works that out.
3. **Signal.** Show that the supplier bets on its own service. Mogul and Wilkes describe this effect: the contractual promise tells the market that the provider believes in the target enough to put money on it [@mogul2019, p. 2]. A lot of money helps the signal, and a little money that is very likely to be paid also informs.
4. **Open the door.** Give the customer an agreed reason to leave, to renegotiate or to call in the supplier's senior management. The amount matters little. What matters is repetition: several months below target within a year, for example.

The split into four is the lesson's own. It settles a common argument. A 10% credit is poor at the first job and may be reasonable at the third. Whoever negotiates without saying which job they want done spends the whole afternoon asking for the wrong percentage.

```svg alt="Four boxes in two rows. Compensate needs the size of the loss. Motivate needs the cost of avoiding failure. Signal needs visible money. Open the door needs repeated failure" legenda="Each box holds one job and, below it, the ruler that suits it. Before you discuss the percentage, choose the box."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="12" y="14" width="182" height="90" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="103" y="52" font-size="18" text-anchor="middle" fill="#f472b6" font-weight="700">Compensate</text><text x="103" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">size: the loss</text><rect x="206" y="14" width="182" height="90" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="297" y="52" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">Motivate</text><text x="297" y="80" font-size="15" text-anchor="middle" fill="#e6edf3">the cost to avoid</text><rect x="12" y="116" width="182" height="90" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="103" y="154" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">Signal</text><text x="103" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">money that shows</text><rect x="206" y="116" width="182" height="90" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="297" y="154" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">Open the door</text><text x="297" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">repeated failure</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">One percentage cannot serve all four.</text></svg>
```

## The refund can have three legal natures
The word "credit" hides a question that changes the outcome in court: what is this money, legally? In Brazil there are at least three possible answers, and the wording of the contract weighs on the choice. What follows was read in the Brazilian Civil Code, as updated by the Chamber of Deputies, on 28 December 2026. It explains the law and is not legal advice: the person who says which rule applies to your contract is a lawyer.

**A price adjusted to what was delivered.** The service came out worse, so it costs less. On this reading, the credit punishes nobody. It is the logic of the results-measurement instrument used in Brazilian public contracts. Jéssica Szulzevski's dissertation, at the Federal University of Santa Maria, reproduces the advice of two authors in the field: do not call the reduction a fine, a sanction or a penalty, because the correct terms are reduction, adjustment or discount [@szulzevski2021, p. 62].

**An agreed penalty.** This is the amount settled beforehand for a breach, called *cláusula penal* in Brazil. The Civil Code gives it its own rules. The party receiving it does not have to claim a loss (article 416). The amount cannot exceed that of the main obligation (article 412). The judge must reduce it if the obligation was partly fulfilled or if the amount is manifestly excessive (article 413) [@cc2002].

**Damages.** With no agreed amount, whoever suffered the breach claims what they lost and what they reasonably failed to earn (article 402). They have to prove both [@cc2002].

The provision that most surprises technology buyers is the sole paragraph of article 416. If the loss is greater than the agreed penalty, the creditor **cannot** claim the difference, unless that was agreed. If it was, the penalty stands as a minimum, and they prove whatever goes beyond it. If Maré's credit is treated as an agreed penalty and the contract is silent, the 25 thousand may be the end of the conversation, not the start.

## Enforcing it in England follows another ruler
The comparison helps because many technology contracts choose foreign law. For a century, English law refused clauses that served to threaten instead of estimating the loss. In 2015, the Supreme Court of the United Kingdom remade the test in *Cavendish v Makdessi*. The question became whether the clause imposes on the party in breach a detriment out of all proportion to any legitimate interest of the other party. That interest may go beyond being compensated, and punishing for the sake of it does not count as one [@makdessi2015, par. 32].

The judges added a presumption: in a contract negotiated between properly advised parties of comparable strength, they are themselves the best judges of what is legitimate [@makdessi2015, par. 35]. Brazilian law has a similar idea. Since 2019, article 421-A of the Civil Code has presumed that civil and business contracts are between equals and has required the parties' allocation of risk to be respected, until concrete facts displace the presumption [@cc2002].

The two laws come close and are not the same. The Brazilian one obliges the judge to reduce the excess. A case law page of the Court of Justice of the Federal District, read on the same date, collects rulings of this kind: in one, 10% of the total value of a contract was held excessive; in another, the court states that the judge may reduce the penalty without being asked, and cites the Superior Court of Justice [@tjdft2026]. The cases concern property, events and debts, not technology. It is the reasoning that matters: a huge penalty on paper may shrink in the judgment.

## The OLA carries the promise inside the house
The ITIL glossary puts three documents in a row [@itil2011, p. 51, 69 and 84]:

- the **SLA** links the IT provider to the customer;
- the **OLA**, operational level agreement, links the provider to another part of the **same** organisation, such as the service desk and the group that resolves the incident;
- the **underpinning contract** links the provider to a **third party** and sets the targets the SLA needs.

The difference between the last two is practical. With a third party there is a contract, an invoice, a court and the possibility of suing. Between two areas of the same company there is none of that. Nobody sues the network team. The OLA draws its force from elsewhere: a shared boss, reputation and a record of what was agreed.

That is why an OLA copied from an SLA tends to fail. An internal fine moves money from one pocket of the company to another, and the energy goes into proving that the neighbour was to blame. This is the lesson's own judgement. Charging between areas, with what research has found, is covered in [aula:showback].

```svg alt="A chain of three links. The person buying is linked to the shop by the promise on the website. The shop is linked to the network team by an OLA and to the payment supplier by a contract" legenda="Read from top to bottom. Each line is a promise, and the label says what gives it force. The promise at the top holds only if the ones below fit inside it."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="110" y="12" width="180" height="46" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200.0" y="41" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Person buying</text><path d="M200 124V68" stroke="#94a3b8" stroke-width="3"/><path d="M200 58l-7 12h14z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M200 124V68"/></circle><text x="214" y="97" font-size="15" text-anchor="start" fill="#f472b6">promise on the site</text><rect x="110" y="126" width="180" height="46" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200.0" y="155" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Maré shop</text><path d="M92 238L150 180M308 238L250 180" stroke="#94a3b8" stroke-width="3"/><path d="M155 174l-14 5l9 9zM245 174l14 5l-9 9z" fill="#94a3b8"/><text x="104" y="206" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">OLA</text><text x="296" y="206" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">contract</text><rect x="12" y="240" width="176" height="46" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100.0" y="269" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Network team</text><rect x="212" y="240" width="176" height="46" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="300.0" y="269" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Payment firm</text><text x="100" y="310" font-size="15" text-anchor="middle" fill="#a9b7c6">same company:</text><text x="100" y="330" font-size="15" text-anchor="middle" fill="#a9b7c6">a shared boss</text><text x="300" y="310" font-size="15" text-anchor="middle" fill="#a9b7c6">another company:</text><text x="300" y="330" font-size="15" text-anchor="middle" fill="#a9b7c6">law and invoice</text></svg>
```

## Paying for results was born in aircraft maintenance
The idea of paying for the result, instead of paying for parts and hours, became known in aviation. José Guajardo and colleagues describe the model: the airline pays the engine manufacturer in proportion to the hours flown. An idle engine earns nothing. Under the traditional contract, the manufacturer made money on every repair [@guajardo2012, p. 2].

The United States military made this design mandatory for new systems from 2003, according to Kim, Cohen and Netessine [@kim2007, p. 2]. The cloud inherited the language and changed one important thing. In aviation, the whole payment depends on the result. In the cloud, a slice of the invoice does, and only when the customer asks. The name is similar, and the strength of the incentive is not. The part on what goes wrong shows what research found in engines and how much of it carries over to software.

# imagine
## What the parcel teaches and what it hides
**Where it is right.** The refunded postage follows the carrier's price list, and the dress is worth what it is worth to the person who was going to wear it. Those are two rulers. The courier does not even know what is in the box, and so could not have charged for the right risk.

**Where it misleads.** A parcel is lost once. A digital service fails a little every week, and the question is no longer "did it arrive or not". It becomes how much failed, when, for whom and for how long at a stretch. The analogy has nothing like the measurement period, which is where much of the surprise lives.

**What it hides.** The customer can declare the value of the dress at the counter and pay a little more. The cloud's standard contract almost never has that counter. And the story leaves out the dressmaker, the mother who paid in instalments, the friend who lent the shoes. It is the same at the Maré shop: whoever lost a purchase on Friday did not sign the SLA, will receive no credit and may not even know that it exists.

# preveja
## Four predictions that tend to fail
**"99.9% is a lot."** The percentage talks about what worked. The shop lives with the rest. Turning the percentage into minutes changes the conversation: 99.9% of a 30-day month leaves 43.2 minutes; 99.5%, 216; 99%, 432. Always write the minutes beside it.

**"If they promise 99.9%, that is what they usually deliver."** Mogul and Wilkes warn that the contractual target sits far from expected behaviour, because it was built to cover disaster. Few customers would be happy with a service that did no more than meet its contract [@mogul2019, p. 2]. The opposite also happens. Haryadi Gunawi and colleagues gathered 597 unplanned outages at 32 popular services, between 2009 and 2015, from news and public reports. On the yearly average, 25 of the 32 services fell below 99.9% [@gunawi2016, p. 1 and 4]. The authors call the figure a minimum, because not every outage makes the news. And they ask readers not to use it to compare services: the best known appear more often in the press [@gunawi2016, p. 3-4]. The data is a decade old, and it supports a modest conclusion: a promise of three nines was not a picture of what was being delivered.

**"Same availability, same loss."** This is the most treacherous one, and it has a clean demonstration in Axel Kieninger's thesis at the Karlsruhe Institute of Technology. He imagines a warehouse where lorries arrive every five minutes. The longer the outage, the longer the queue, and the cost grows faster than the time. With the same 99% in the month, or 432 minutes down, the sum looks like this [@kieninger2015, p. 43-44]:

| Shape of the outage | How many in the month | Cost of each | Cost of the month |
|---|---|---|---|
| 4 minutes | 108 | 2.81 euros | 303 euros |
| 8 minutes | 54 | 8.82 euros | 476 euros |
| 16 minutes | 27 | 30.42 euros | 821 euros |

We redid the sum with the function he publishes, and it checks out. The same availability number stands for one loss or for almost three times as much. The amounts come from an example built by the author, and the lesson is about shape: a monthly percentage adds up minutes, and the business feels **episodes**.

Ulrik Franke found the same variety in real organisations. He studied the cost of IT outages at 11 transport companies, 9 food companies and 19 government agencies in Sweden. Some organisations had only a fixed cost per outage, whatever its length. Others lost almost only working time, or almost only revenue. In the public sector, lost revenue is often negligible [@franke2020]. We read the abstract, which does not give the amounts. It is already enough for a useful question: where you work, does an outage cost by the **occurrence** or by the **minute**?

**"Somebody will let us know and the credit will come."** Microsoft's guide is blunt: providers do not usually apply the credit by themselves, do not watch for breaches on your behalf and do not file the claim. The common deadline runs from 30 to 60 days after the end of the month of the failure [@microsoft2026]. Whoever predicts that the money will arrive stops keeping the evidence.

::: experimento Measure your own prediction
Before you open the contract for your team's most important service, ask three people to write down, without talking to each other: the target, what counts as an outage, the maximum credit and the deadline for claiming. Then read it together. The number of different answers says more about the risk than the target does. If nobody knows the deadline, your credit is worth nothing today.
:::

# rodar
## The credit climbs in steps and the loss climbs a ramp
Maré lost 432 thousand and would receive 25 thousand. That was one point. To see the whole contract, work out both amounts for several durations.

```python rodar
MONTH = 43_200  # minutes in 30 days
INVOICE = 100_000
LOSS_MINUTE = 800


def credit(minutes):
    available = 1 - minutes / MONTH
    if available < 0.99:
        return 0.25 * INVOICE
    if available < 0.999:
        return 0.10 * INVOICE
    return 0


print("outage    credit      loss      cover")
for m in [40, 44, 120, 432, 433, 540, 1440]:
    c, p = credit(m), m * LOSS_MINUTE
    print(f"{m:4} min {c:8,.0f} {p:9,.0f} {c / p:8.1%}")
```

Compare the second and third columns. The loss grows with every minute. The credit stands still, jumps and stops again. Between 44 and 432 minutes it does not move: the shop loses from 35 thousand to 346 thousand and receives the same 10 thousand.

The last column holds something that goes against intuition. The **best** cover, 28.4%, appears for the shortest outage that still counts. After that, the worse the month, the smaller the share covered, with a breather at the next step. The contract protects most in the case where the shop needs it least.

```svg alt="Chart of two lines against minutes down. The loss climbs a ramp and leaves the frame. The credit stays close to the floor, in two steps, at 43 and 432 minutes" legenda="Across, minutes down in the month. The pink line is the shop's loss; the green one, in steps, is the credit. Look for the stretch where the green line is flat: there, taking longer costs the supplier nothing under the contract."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 24V226H386" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52 158H386" stroke="#243041" stroke-width="1.5"/><text x="44" y="163.0" font-size="15" text-anchor="end" fill="#a9b7c6">20k</text><path d="M52 90H386" stroke="#243041" stroke-width="1.5"/><text x="44" y="95.0" font-size="15" text-anchor="end" fill="#a9b7c6">40k</text><path d="M52 226L95 30" stroke="#f472b6" stroke-width="4"/><path d="M52 224H78V192H311V141H386" fill="none" stroke="#34d399" stroke-width="4"/><text x="110" y="44" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">loss: 800 a minute</text><text x="200" y="178" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">credit stands still</text><text x="78" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">43</text><text x="311" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">432</text><text x="219" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes down in the month</text></svg>
```

The step also says what happens to the supplier. Past 43 minutes, the next change in price comes only almost 389 minutes later. In that stretch, repairing in one hour or in six makes no difference by the letter of the contract. People who work to repair it sooner do so for other reasons: reputation, pride, fear of losing the account. Those exist and carry weight. The contract, on its own, has gone silent.

## The same downtime pays different credits
Now change the **shape** of the outages and leave the expected total alone. Two imaginary suppliers are down for 40 minutes a month, on average. The first stumbles eight times, for five minutes each. The second falls once every two months, for eighty minutes.

The program uses a classic model, with invented numbers: outages arrive at random, at a constant rate, and their length varies around the mean. The result comes from a formula, with no random draws.

```python rodar
from math import exp, factorial


def exceed(limit, outages, length):
    """Chance that the outages add up to more than the limit.
    Number of outages: Poisson. Length: exponential."""
    x, total = limit / length, 0
    for n in range(1, 120):
        n_arrive = exp(-outages) * outages**n / factorial(n)
        sum_exceeds = sum(x**k / factorial(k) for k in range(n))
        total += n_arrive * exp(-x) * sum_exceeds
    return total


cases = {"many short": (8, 5), "few long": (0.5, 80)}
for name, (outages, length) in cases.items():
    band1 = exceed(43.2, outages, length)
    band2 = exceed(432, outages, length)
    year = exceed(43.2 * 12, outages * 12, length)
    credit = 10_000 * band1 + 15_000 * band2
    print(f"{name} | mean downtime: {outages * length:.0f} min")
    print(f"  month below 99.9%: {band1:.1%}")
    print(f"  year below 99.9%: {year:.1%}")
    print(f"  mean credit a month: {credit:,.0f}")
    print(f"  mean loss a month: {outages * length * 800:,.0f}")
```

Three readings.

**The mean loss is identical, and the mean credit is not.** In this model, where every minute costs 800, both suppliers cause a loss of 32 thousand a month. The one with short outages pays about 3.9 thousand in credit, and the one with long outages, 2.7 thousand. The contract reacts to shape, and here the loss reacts only to the total.

**The window chooses who is punished.** Measured by month, the supplier with short outages misses the target more often: 38.9% of months against 25.9%. Measured by year, the order flips: 27.2% against 39.0%. Neither changed its behaviour. The size of the window changed.

**The target is not the expected value.** Both are down for 40 minutes on average, less than the 43.2 allowed. Even so, they miss the target in more than a quarter of months. Whoever promises exactly what they usually deliver will fail often, by pure chance.

The explanation for the flip is relative variation. Many small outages even out over the year, and the total stays close to the mean. A few large outages do not even out: some years bring three, others eight. A long window helps whoever fails a little and always. A short window forgives whoever fails rarely and badly, because the empty months save nothing for the bad one.

::: limite What this model leaves out
Real outages do not arrive at a constant rate: they cluster after a big change and on busy days. Nor is the loss per minute constant. The model serves to show that shape and window matter, not to predict your month.
:::

## Three measurement rules, three answers for the same month
The clause that defines "unavailable" looks technical. It changes the result more than the target does. The program below creates a fictional month, minute by minute. There was a busy spell in which, for 30 minutes, 60% of requests failed. And there were 11 scares of 40 seconds with the whole service out.

```sql rodar
create table minute_log as
select m,
  case when m between 1000 and 1029 then 900 else 100 end as requests,
  case when m between 1000 and 1029 then 540      -- 60% fail
       when m % 4000 = 5 then 67                  -- 40 s down
       else 0 end as failures
from range(43200) t(m);

select 'no request gets through for a minute' as rule,
  round(100 * avg((failures < requests)::int), 3) as available
from minute_log
union all
select 'more than 5% errors in the minute',
  round(100 * avg((failures <= 0.05 * requests)::int), 3) from minute_log
union all
select 'requests served over total',
  round(100 * (1 - sum(failures) / sum(requests)), 3) from minute_log;
```

With a target of 99.9%, the first contract says the month was perfect. The second says it was kept by a whisker. The third says it was missed. Nobody lied, and nobody got the sum wrong.

The three rules have real relatives. Google's SLA for virtual machines, in the version of 20 December 2026, counts only periods of one minute or more without external connection or without access to the disk; anything shorter than a minute stays out [@gcpsla2026]. The team at Google that looks after measurement cites one of the company's own agreements, for its office suite, which treated as downtime any period with more than 5% of users seeing errors, and criticises the cut: 5.1% errors weighs the same as 99%, and 5% weighs the same as almost nothing [@hauer2020, p. 3]. The ratio of requests served to total requests avoids the cut and brings another bias: the most active customers, who make up to a thousand times more requests than the least active, rule the result [@hauer2020, p. 1 and 3].

The study of those biases, and the measure the authors propose, is in [aula:metricapix]. For the contract, one working rule remains: **ask to have the target worked out on your last bad month**. If the supplier's rule says that month was excellent, the target can have five nines and still not protect you.

## Claiming the credit is a process with a deadline
Maré's Monday ended with Nádia saving the day thanks to a notebook. A notebook is luck. The script below brings together what the texts from AWS, Google and Microsoft require, read on 28 December 2026 [@awssla2026; @gcpsla2026; @microsoft2026].

1. **Before.** Find out which measure the agreement uses and record that measure on your side. If it talks about external connection, test the connection from outside. Keep the clock in one time zone.
2. **Still before.** Check whether your configuration is entitled to the target you quote. The 99.99% from Google and AWS applies to machines spread over more than one zone. For a single machine, Google promises 99.9%, or 99.95% in the memory-optimised family; AWS, 99.5%.
3. **During.** Write down the start, the end, the exact error and the resource identifier. Save the supplier's notices, because the status page changes.
4. **After.** Do the sum with **their** formula. Take out what the exclusions take out. If the target was missed, carry on; if not, keep the record for the renewal conversation.
5. **Within the deadline.** Google asks for notice within 60 days. AWS requires the claim to arrive by the end of the second billing cycle after the incident, with a subject line in words it has set. Whoever misses the deadline loses the credit.
6. **Once a quarter.** Add up what was claimed, what was paid and what nobody claimed. The third number is usually news to the board.

Is it worth the work? Do the sum. If the invoice for the service is 800 a month, 10% is 80, and an hour of somebody's time costs more than that. Automate it, or give it up knowingly. There is one reason to claim all the same: the claim is the formal record that the target was missed, and three of them tell a story at the renewal table.

# linhas
## A real SLA read clause by clause
Maré's contract had two lines. Real ones have pages. The two below cover virtual machines, are public and were read on 28 December 2026. They change: Google's page lists more than ten earlier versions. Check yours before using any number from here [@awssla2026; @gcpsla2026].

| Part | AWS, virtual machines | Google Cloud, virtual machines |
|---|---|---|
| Target across zones | 99.99% per month and region | 99.99% on the premium network; 99.9% on the standard one |
| Target for one machine | 99.5% | 99.9%; 99.95% in the memory-optimised family |
| What failing means, across zones | **All** your machines, in two or more zones, with no external connection at the same time | **All** the machines in use with no external connection or no disk, for one whole minute or more |
| Credit, across zones | 10% below target; 30% below 99%; 100% below 95% | 10% below target; 25% below 99%; 100% below 95% |
| Form of payment | Discount on future invoices | Discount on future invoices |
| Who proves it | The customer, with logs | The customer, with logs |
| Other remedies | The credit is the only one, unless the main contract says otherwise | The credit is the only one |

Four lines deserve a pause.

**"All at the same time."** You spread ten machines over two zones. One zone falls entirely. Five machines vanish, your site slows down, and the regional agreement is still being kept, because five still answer. The clause protects against catastrophe and leaves degradation with you. It also says something about the building work: the supplier is telling you that losing a zone is normal and that your design has to cope. Microsoft's guide suggests reading the SLA that way, as an engineering clue and not as a guarantee [@microsoft2026].

**"Commercially reasonable efforts."** The AWS text promises to use efforts of that kind to reach the target. It does not promise the target. The number serves to trigger the credit, and the main obligation is to try. Whether that distinction changes anything in your case is a question for a lawyer, under the law the contract chose.

**"Sole and exclusive remedy."** Here the agreement closes the door on damages. It does what the sole paragraph of article 416 would already do in Brazil with a silent agreed penalty, only on purpose. Whether that closure survives in a standard-form contract under Brazilian law is a legal discussion that is open in each case: article 424 voids an advance waiver of a right that follows from the nature of the deal, and 421-A requires the allocation of risk between companies to be respected [@cc2002]. The cap on liability and its recent history in the courts are in [aula:clausulas].

**One line that works by itself.** AWS states that it does not charge for the hour of a machine that was unavailable for more than six minutes of that hour, with no claim from the customer. It is the logic of the adjusted price, applied per machine and per hour. It shows that automatic credit is possible when the supplier wants it.

## What a minute of failure should cost
Suppose you could choose any penalty. Which would be the right one? The classic answer fits on one page and deserves a proof, because almost every negotiation goes against it.

Let $x$ be the expected minutes of downtime. Avoiding downtime costs the supplier money: $c(x)$ is the cost of keeping downtime at $x$, and it climbs faster and faster as $x$ approaches zero. The customer loses $L$ per minute. The contract requires a payment of $\pi$ per minute.

::: teorema The penalty per minute that leads to the best joint result is the loss itself
Suppose $c$ is differentiable, decreasing and strictly convex, that $-c'$ takes the values $L$ and $\pi$, and that both parties are indifferent to risk. If $\pi = L$, the supplier chooses the same $x$ that minimises the total cost of the two parties. If $\pi < L$, it chooses more downtime than that; if $\pi > L$, less.
:::

::: demonstracao
The total cost is $c(x) + Lx$. Since $c$ is strictly convex, the minimum $x^*$ is unique and satisfies $-c'(x^*) = L$. The supplier, for its part, minimises $c(x) + \pi x$ and chooses $x_\pi$ with $-c'(x_\pi) = \pi$.

With $\pi = L$, the two conditions are the same, and $x_\pi = x^*$. The function $-c'$ is strictly decreasing, because $c'$ is increasing. So if $\pi < L$, then $-c'(x_\pi) < -c'(x^*)$ and $x_\pi > x^*$. The case $\pi > L$ is the same with the sign reversed.
:::

The penalty money does not appear in the total cost: what one pays, the other receives. It acts through the decision it provokes.

Put in some numbers. If $c(x) = K/x$, the choice is $x_\pi = \sqrt{K/\pi}$. On Maré's Friday, the contract paid 25,000 for 540 minutes, or 46 per minute, against a loss of 800. The loss is about 17 times greater. In this model, a supplier moved only by the contract would accept $\sqrt{17} \approx 4.2$ times more downtime than is best for the two together. The form $K/x$ is the lesson's choice, and another curve would give another number. The direction of the conclusion does not change.

The idea has a history. Charles Goetz and Robert Scott opened the modern discussion in 1977, and Aaron Edlin and Alan Schwartz tell what came next. The first models arrived at a multiplier of one: penalty equal to loss. Later ones showed reasons for less and for more. Less than one can be efficient when different customers want to pay for different protection, and can be abuse when the customer did not notice what they accepted. More than one may be needed so that the parties invest in what the contract requires, and may be a move to keep competitors out. Their conclusion is that the **size** of the penalty, on its own, does not say whether it is good. You have to ask what it is for [@edlin2003, p. 35-37].

## What happens when penalty and loss do not match
Kieninger took the problem to IT procurement and showed, with numerical examples, two less obvious effects.

The first is choosing the wrong supplier. In his example, a long outage costs the customer 10 thousand euros. With a penalty and a bonus of 10 thousand, the customer chooses the offer with the lowest total cost. With 9 thousand, the prices shift slightly and they choose the other one, which is worse and looks better [@kieninger2015, p. 100-102].

The second is the polite lie. If the penalty is smaller than the loss, it pays the supplier to **promise fewer outages than it expects** and build the penalty into the price. The example in the thesis: it expects 5 long outages, the customer loses 10 thousand on each, and the penalty is one thousand. If it declares the 5, the customer sees a total cost of 100 thousand. If it declares none and raises the price by 5 thousand, the customer sees 55 thousand. The service is identical [@kieninger2015, p. 104-106]. An aggressive target paired with a tiny credit may be exactly that: advertising paid for with a cheap penalty.

When penalty and loss match, the trick stops paying, because hiding an outage costs the supplier the same as revealing it. The author calls this the one-to-one rule and warns about the conditions: a supplier indifferent to risk, a penalty that does not unbalance the price, and a method tested in a constructed setting, not in real contracts [@kieninger2015, p. 108 and 144].

## Why almost nobody signs the ideal penalty
If the sum is so clean, why do real contracts sit so far from it? There are four reasons, and only the third is ill will.

**The supplier does not know your loss.** A minute costs Maré 800 and a blog perhaps 8. One contract for both is wrong for one of them. Declaring your loss in a negotiation also reveals how much you depend on them.

**The risk adds up on the same day.** Kieninger points out that a large supplier spreads the risk over many different customers [@kieninger2015, p. 144]. Spreading works if each customer's failures are independent. In a regional cloud, they are not. On 19 and 20 October 2025, a defect in the naming system of an AWS database, in the Virginia region, affected other services of the company and the customers that depended on them for much of a day [@aws2025]. If the credit covered everyone's loss, everyone would claim together. The link between the two texts is the lesson's own. It explains why the ceiling exists even when the supplier is honest.

**The supplier is stronger.** In a standard-form contract, whoever writes it chooses the parts that favour them.

**Whoever is protected may take less care.** Guajardo and colleagues call this moral hazard on both sides: the customer who does not pay for the repair may treat the equipment worse [@guajardo2012, p. 9]. A shop with full credit would have less reason to build the order queue.

The practical result is a trade. Instead of asking for 100% of the loss, which nobody gives, look for what changes behaviour and costs the other side less: the right to leave without a penalty after repeated failure, a report on causes within a short deadline, automatic credit, someone who can decide present at the incident meeting. None of them shows up in the percentage, and almost all of them take less effort to obtain.

## The budget of minutes divides the promise between the areas
The exercise in the first pass divided 43 minutes between platform, network and data. That division has a justification that does without the assumption of independence.

::: teorema The sum of the budgets is enough
Take a service that stops whenever any of its $n$ parts stops. If part $i$ is down for at most $b_i$ minutes in the period, the service is down for at most $b_1 + \dots + b_n$ minutes. That ceiling holds for any relationship between the failures.
:::

::: demonstracao
The set of minutes in which the service is down is the union of the sets of minutes in which each part is down. The size of a union is at most the sum of the sizes. If no outages coincide, equality holds.
:::

The consequence is harsh for anyone with an outside supplier. Maré's payment service promises 99.9%. That is 43.2 minutes, **the entire budget** of the 99.9% promised to the customer. Nothing is left for platform, network and data. Either the shop promises less, or it finds a way for payment to stop without the purchase stopping, which is what the queue does: it takes one part out of the set "if any one stops, everything stops".

The theorem also protects against vanity arithmetic. Three OLAs of 99.9%, signed with pride, add up to as much as 130 minutes. The director sees three targets kept, and the customer sees two hours down.

## Deadline targets in a queue do not combine the way they seem to
Many OLAs talk about deadlines, not minutes down: the service desk forwards the ticket, the network team investigates, the supplier repairs. Suppose the desk and the network team each have a target of finishing 90% of cases within 2 hours. Can you promise the customer 90% within 4 hours?

No. The guarantee that remains is smaller. A ticket goes past 4 hours only if at least one of the areas goes past its 2. The cases in which the desk fails are at most 10%; those of the network team, at most 10%. Together they are at most 20%. What can be promised safely is **80%** within 4 hours.

::: teorema Deadlines in sequence
If stage $i$ finishes within $t_i$ in at least a fraction $p_i$ of cases, the whole case finishes within $\sum t_i$ in at least $1 - \sum (1 - p_i)$ of cases.
:::

::: demonstracao
If the total goes past $\sum t_i$, some stage went past its own $t_i$. The fraction of cases in which that happens is at most the sum of the fractions for each stage, $\sum (1-p_i)$.
:::

With four areas and 90% in each, the safe promise falls to 60%. The real result may be better, because a quick stage makes up for a slow one. Measure before you promise more. The way out by design is different: fewer handovers. Each extra area in the queue charges its share of uncertainty, even if all of them keep what they agreed.

## The repetition clause is a statistical test in disguise
Three bad months in twelve give the right to leave. The sentence looks like a ruler. It is a test, and every test errs in two ways: it condemns the good and acquits the bad. Mogul and Wilkes make this comparison and ask people to think less like a lawyer and more like a statistician [@mogul2019, p. 1 and 4].

The program works out how often the clause is triggered for suppliers of different true quality. Outages last 30 minutes on average and arrive at random; the target is 99.9% in the month.

```python rodar
from math import comb, exp, factorial


def bad_month(outages, length=30, limit=43.2):
    x, total = limit / length, 0
    for n in range(1, 60):
        n_arrive = exp(-outages) * outages**n / factorial(n)
        total += n_arrive * exp(-x) * sum(x**k / factorial(k) for k in range(n))
    return total


def at_least(k, chance, months=12):
    return sum(
        comb(months, i) * chance**i * (1 - chance) ** (months - i) for i in range(k, months + 1)
    )


print("mean/month  bad month  3 in 12  5 in 12")
for outages in [0.2, 0.5, 1, 2, 3]:
    p = bad_month(outages)
    print(f"{outages * 30:6.0f} min {p:10.1%} {at_least(3, p):8.1%} {at_least(5, p):8.1%}")
```

Look at the third row. This supplier is down for 30 minutes a month on average, better than the 43.2 it promised. Even so, "three in twelve" is triggered in almost two years out of three. For that supplier, the clause does not measure poor quality. It measures bad luck. A supplier that can do this sum will refuse the clause or charge for it, and will be right.

"Five in twelve" errs less against the good one and still catches the bad one, down for 90 minutes a month, almost every time. The price is waiting longer to act. There is no cut without error. There is a cut chosen knowing how much it errs on each side, and the history of the service helps to choose it.

This also explains why the contractual target sits so far below what the service usually delivers. The distance is a margin against chance. When a supplier proposes a target equal to its own average, either it has not done the sum or it has already put the penalty in the price.

## The agreement's clock stops on Friday, and the customer's does not
A time target has a part that is hardly ever read aloud: **during which hours the clock runs**. "Within 3 hours" can mean three hours on the wall or three working hours. On a Tuesday afternoon, the two are the same. The difference lives at the weekend.

Maré promises on its site: "refund started within 3 hours". On the inside, Ester's area processes requests in cycles, on working days, at 8 am, 10 am, noon, 2 pm, 4 pm and 6 pm. Each cycle takes half an hour. The case and the numbers are invented.

| When the person asks | When the cycle ends | Wait |
|---|---|---|
| Tuesday, 1 pm | Tuesday, 2.30 pm | 1 h 30 |
| Tuesday, shortly after 8 am | Tuesday, 10.30 am | 2 h 30 |
| Friday, shortly after 6 pm | Monday, 8.30 am | 62 h 30 |

The internal agreement between finance and customer service, the OLA, was met for 99% of requests. Its clock stops at 6 pm and starts again at 8 am. Nádia, in customer service, has 40 messages from people who asked on Saturday. **The report is green, and the promise is broken.** Both use the words "3 hours" with different clocks.

The author's practice is to test a promise about time **at the worst minute of the week**, and not on an ordinary day. If you like the sum in another setting, there is one in [aula:atributos]. What matters here is what to do when two areas have signed papers that do not fit together.

### Who gives up what
Ester is telling the truth: the team has three people, and nobody agreed to work on Saturdays. If the site's promise holds as it stands, they are the ones who pay for it with their weekend. So is Nádia: she is the one reading "you stole my money". And there is the person who wrote the sentence, during a campaign, with a sales target. She asked nobody, and nobody told her that there was a question.

| Path | Gains | Loses |
|---|---|---|
| Cycles every day, day and night | The site's sentence becomes true | A rota for few requests, and three people pay for a campaign |
| Change the sentence: "Monday to Friday, 8 am to 6 pm, within 3 hours; outside those hours, by 9 am on the next working day" | A promise kept at the worst minute | A longer sentence, and the competitor looks faster |
| Automate only small, undisputed requests, every day; the others follow the cycle | Most people do not wait for the weekend | Six weeks of work, and a value limit to agree with finance |

They chose the second at once, and the third with a date. The rhythm and the promise are discussed together, at the same table: changing one without the other is what created the problem. And the internal agreement gains a second measure, in hours on the wall, beside the first. Ester agreed on one condition: the new measure is not used to assess her team, because what it shows is the rota, and not the effort.

### Does promising a time help? It depends on keeping it
Piyush Kumar, Manohar Kalwani and Maqbool Dada studied waiting-time guarantees in laboratory experiments, with animated queues on a screen. A guarantee that was met raised satisfaction at the end of the wait. A broken one left people **less** satisfied than those who waited with no guarantee at all [@kumar1997]. We read the abstract. These are simulated queues, from 1997, and not refunds. The direction still serves as a warning: the site's short sentence may have been making Saturday's wait worse, which without it would have been only a wait.

::: exercicio Which clock?
A repair service promises "a reply within 8 hours". It is open from Monday to Friday, 9 am to 5 pm. A request arrives on Thursday at 4 pm and gets a reply on Friday at 3 pm. Was it met? Work it out on both clocks, rewrite the promise, and say which measure each side should see.
:::
::: solucao
On the working clock: 1 hour on Thursday and 6 on Friday, 7 in all, within the 8. On the wall clock: 23 hours. The sentence leaves both readings standing, and each reader picks the one that suits them. One version: "we reply by the same time on the next working day, or sooner". It covers the case, because 8 working hours are one whole working day. The team sees the working hours, to look after its own queue. The management also sees the wait on the wall, to decide whether the opening hours serve.

**Marking, from 0 to 5.** Does both sums (2). Rewrites without ambiguity (1). Tests the weekend: a request on Friday at 4 pm is answered by Monday at 4 pm (1). Separates the team's measure from the rota's measure (1).
:::

**One step up.** A principal asks for one line in every agreement with the worst minute of the week already worked out. A director asks who was allowed to promise on finance's behalf. If a campaign can create an obligation without speaking to those who will have to meet it, there will be another next month, and the next sentence will be short and pretty too.

## A one-page agreement, filled in
This model is the lesson's own, for Maré and the payment supplier. The numbers are invented. Use it as a list of questions, and take it to whoever looks after legal matters.

| Part | What is written | Why |
|---|---|---|
| Service | Authorise card payments through the interface in use | Support and reporting have targets of their own |
| Failure | A minute in which more than 5% of valid requests end in error or take over 10 seconds | It counts slowness, which also loses sales |
| Period | The month, and also the worst day of the month | The month alone hides the episode |
| Target | 99.9% in the month; no day with more than 60 minutes | Two targets, because there are two pains |
| Exclusions | Maintenance announced 5 working days ahead, up to 60 minutes a month, outside 8 am to 11 pm | An exclusion with no limit becomes an allowance |
| Proof | Both parties measure; if they differ by more than 10 minutes, a third party chosen beforehand decides | Nobody referees their own match |
| Credit | 10%, 25% and 50% of the invoice, applied without a claim | The claim stops being a trap |
| Repetition | Five missed months in twelve, or two days in a row down, give the right to leave without penalty, with help in the transition | It is the consequence that weighs most, and the number came from the test above |
| The shop's duties | Announce campaigns 10 days ahead; do not resend requests without a pause; keep a contact who answers | The service depends on both sides |
| Explanation | Probable cause within 2 working days; full report within 10 | Learning is worth more than the discount |
| Other rights | The credit does not replace damages for intent or gross negligence | A limit to discuss with a lawyer |
| Review | Every year, with the episodes on the table | The loss per minute changes |

For people who work in government in Brazil, minimum levels also have to fit the public contract. Normative Instruction 94, of 2022, requires the management model of federal IT contracts to set minimum service levels, the withholding of payment when they are not met and, separately, the sanctions, in proportion to the damage [@in942022, art. 19]. The rule separates the two things that the word "penalty" tends to merge.

# quebre
## Multiplying targets is a guess, and its size can be known
Ester replaced "the worst of the three" with "the product of the three", and improved the estimate. The product, however, assumes independent failures. What can be stated **without** that assumption?

::: teorema The limits of a purchase that depends on everything
If part $i$ is down for a fraction $u_i$ of the time and the purchase needs all of them, the availability $A$ of the purchase satisfies

$$ 1 - \sum_i u_i \;\le\; A \;\le\; 1 - \max_i u_i $$
:::

::: demonstracao
The purchase is down in the union of the periods in which some part is down. That union is at most as large as the sum, which gives the lower limit. And it contains the period in which the worst part is down, which gives the upper limit. The lower limit is reached when outages never coincide; the upper one, when all of them fit inside the largest.
:::

For Maré, the numbers are 99.75% and 99.9%. In minutes: between 43 and 108 a month. The product gave almost 108, and sits right against the pessimistic limit. That is no coincidence. With small fractions, product and sum are nearly tied.

Now notice a point that is often told the wrong way round. People say that correlated failures make the sum optimistic. For parts **in sequence**, the effect is the opposite. With two parts, the chance that both are up is $A_1 A_2$ plus the covariance between them. If they tend to fall together, the covariance is positive, and the purchase is available for **more** time than the product says: the outages overlap instead of adding up.

Where correlation hurts is in **redundancy**. Two payment suppliers with 99.9% each would give, if they were independent, 0.1% of 0.1%, a joint outage of seconds a month. If both use the same region of the same cloud, the fall of the region takes both, and the backup was not there.

Microsoft's guide advises against multiplying SLAs and says the result often makes the system seem more reliable than it is [@microsoft2026]. The conclusion holds, and the strongest reason lies in the second half of their argument: each SLA has its own definitions, conditions and exclusions. The 99.9% in the contract is not the availability of the part. It is the point at which money is paid, measured in a way that ignores the partial outage, the broken minute and the maintenance. The algebra above holds for measured availabilities. Fed with contract targets, it calculates with precision something that does not exist. The distinction between sequence and redundancy is the lesson's own.

## The sentence on the website promises too
Ester wrote "the shop is up 99.9% of the time" the way people write a slogan. In Brazil, the sentence may count as a contract. The Consumer Protection Code says that sufficiently precise information or advertising binds the supplier that puts it out and becomes part of the contract (article 30). The consumer may demand that it be fulfilled, accept something equivalent or undo the deal, with a refund and damages (article 35). And the service supplier answers for harm caused by defects in the service, even without fault, with the exceptions the law itself lists (article 14) [@cdc1990]. Whether an availability percentage is "sufficiently precise" in a given case is for the courts to decide and for a lawyer to advise on.

The contrast deserves attention. Between Maré and the payment supplier, both are companies, and the written allocation of risk tends to be respected. Between Maré and the person who bought the present, there is a consumer relationship, and the shop cannot pass on to them the sole-remedy clause it accepted. The law forbids any contract clause that prevents, excuses or weakens the duty to compensate (article 25) [@cdc1990]. The shop is in the middle: it answers in full downwards and receives a small credit from above. That mismatch is the true risk of the SLA, and neither end sees it alone.

## The percentile contract teaches you to abandon whoever has waited
Joseph Milner and Tava Olsen started from a strange case. A call centre had customers with a contract, who paid for priority, and customers without one. It gave priority to the first group only outside busy hours, exactly when priority was worth least.

They asked whether this was sloppiness or calculation. With a queueing model under heavy load, they showed that the behaviour is **rational** when the contract measures a percentile of waiting time, the most common type in the sector. And they proposed other contracts, in which a term on the variation of the wait protects the customer better [@milner2008].

An example of the lesson's own shows the mechanism. The contract requires 80% of calls to be answered within 20 seconds. One person has already been waiting for 21. For the target, they are lost: answering them now or in ten minutes counts the same. The next person, who has only now called, can still save the number. Whoever obeys the contract answers the second. The target was met **because** the first was abandoned.

The remedy is not to throw away the percentile. It is to pair the target with a limit for the rest: 80% within 20 seconds **and** nobody above 3 minutes. The general discussion of measures that turn into targets is in [aula:goodhart].

::: limite What we read of this study
We read the published abstract, not the whole article. The example of the 21-second calls is ours, to explain the mechanism, and is not data from the authors.
:::

## Whoever measures their own failure has a conflict
Mogul and Wilkes, who worked at a provider, write without hedging: the customer should not trust the provider to report whether the target was met, and should prefer measures they can check by themselves [@mogul2019, p. 3].

What is known about the distance between the two views? Sacheendra Talluri and colleagues, of the Vrije Universiteit Amsterdam, gathered failure reports from providers and from users of clouds, websites and games. The large failures appear in both sources. Looking at **all** failures, the overlap is small [@talluri2025, p. 5]. This does not prove that anyone hides anything. The provider records failures that almost nobody felt. At one global network operator, 18 months of measurement found 700 thousand incidents, and only 2,855 customer cases [@evang2024, p. 80]. On the other side, people complain about problems that may lie in their own network. The two lists answer different questions, and the contract has to say which one counts. The article is a preprint, published in 2025.

There is research that tries to settle the conflict with technique. João Pedro Curvelo, at the Federal University of Paraná, built a monitor that collects processor and memory use inside a protected area of the processor, so that not even the owner of the machine can alter the numbers. It worked, at a considerable cost in performance [@curvelo2025, p. 49]. Fernando Castillo and colleagues, of Berlin and Tartu, add cryptographic proofs: someone can check that the target was missed without seeing the data behind it [@castillo2025, p. 1-2].

Both proposals guarantee that the number was not tampered with **after** it was measured. Neither guarantees that the chosen measure represents what the customer feels. The problem of the previous section still stands, now with a digital signature.

## Thousands of targets met and a poor service
In the early 2000s, the Dutch telephone operator KPN handed over more than 40 critical systems to Atos. Henk Akkermans, Willem van Oppen, Finn Wynstra and Chris Voss tell what came next. There were **thousands** of service level agreements, all technical and narrow. If a server kept its own, there was nothing to charge for, even with complaints rising [@akkermans2019, p. 28 and 31].

And they were rising. At the end of 2003, 15% of basic requests, such as moving house, turned into complaints. The call centre resolved 82% of calls first time, against a norm of 95%. Internal satisfaction with the supplier was 3.9 out of 10. The contract also guaranteed Atos a minimum revenue, with a penalty for KPN if it bought less. The operator went as far as contracting services it had doubts about, to escape the penalty [@akkermans2019, p. 28-29].

```svg alt="Two frames. On the left, a grid of servers, all marked as on target. On the right, the person who moved house, with 15 per cent complaints" legenda="On the left, what the agreements measured. On the right, what the customer lived through. Both frames describe the same contract: a sum of good parts is not a good service."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="10" y="12" width="184" height="216" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="206" y="12" width="184" height="216" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="102" y="38" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">What was measured</text><text x="298" y="38" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">What was lived</text><rect x="26" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="56" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 73l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="26" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="98" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 115l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="26" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M34 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="66" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M74 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="106" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M114 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><rect x="146" y="140" width="32" height="32" rx="5" fill="#12302a" stroke="#34d399" stroke-width="1.5"/><path d="M154 157l6 6l11 -13" fill="none" stroke="#34d399" stroke-width="3"/><text x="102" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">every server on target</text><text x="102" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6"></text><circle cx="252" cy="82" r="14" fill="#e6edf3"/><path d="M228 140q0 -38 24 -38t24 38z" fill="#6aaeff"/><path d="M306 100l26 -22l26 22v38h-52z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="325" y="116" width="14" height="22" fill="#facc15"/><text x="298" y="170" font-size="15" text-anchor="middle" fill="#e6edf3">moving house:</text><text x="298" y="192" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">15% complain</text><text x="298" y="214" font-size="15" text-anchor="middle" fill="#a9b7c6">in 2003</text></svg>
```

The way out changed the question. Instead of "did the server comply?", "was the customer served?". The two sides designed together a few indicators for the whole service, and **both** began to be measured. KPN also paid when it did not do its part, because Atos depended on it to work well. Complaints fell from 15% to 5% in two years, and first-time resolution rose to 95%. Of the 17.9 million euros paid to Atos, 3.2 million came from KPN's own failures [@akkermans2019, p. 30-32].

::: limite Who tells the story
Two of the four authors led the change, and one of them was KPN's purchasing director. This is intervention research, in which those who study also act, later repeated in two other places. There is no comparison group. The removal of the guaranteed revenue and a threat to change supplier happened together with the new indicators [@akkermans2019, p. 29-30], and nobody can separate the effects.
:::

A cheap question remains for today: is there any target in the contract that talks about what the person being served wanted to do? If they all talk about servers, the green dashboard proves nothing.

## TSB read the breach as a hiccup
In April 2018, the British bank TSB changed platform. All its branches and a large share of its 5.2 million customers were affected at the start, and operations only returned to normal in December [@fcarelease2022]. The case appears in other lessons, such as [aula:cobit] and [aula:bancocanais], from other angles. Here one thread of the regulator's case matters: the service level agreements.

The bank had two contracts with a technology company in its own group. One covered building and moving; the other, operation, with agreed performance targets. Before the day of the move, parts of the service were already live, and some missed the targets. The regulator records that the bank did not question the supplier's readiness enough and took comfort in the idea that the platform would mature by the date. The breaches were treated as expected dips [@pra2022, p. 11-12].

There was more. The supplier depended on another 85 companies, 11 of them for critical or important functions. The bank had no contract with any of the 85. It asked for written comfort about the ability to meet the targets. It received a letter that, according to the regulator, contained in part good intentions and expectations, not facts about what was already done [@pra2022, p. 67-70].

The two regulators fined the bank 48.65 million pounds: 18.9 million from one, the author of the notice cited above, and the rest from the other [@pra2022, p. 1; @fcarelease2022]. The bank also paid 32.7 million in redress to customers up to April 2019 [@fca2022, p. 19].

Three lessons for anyone who signs.

1. **An early breach is information.** The credit treats the failure as a bill to settle. It was also the best available warning of what was coming. Somebody has to read the series of breaches and have the power to stop the project.
2. **"We will comply" is not "we tested and we comply".** Ask for facts with dates: what was tested, under what load, by whom, with what result.
3. **Responsibility does not travel along.** The regulator held the bank to account, not the supplier. In Brazil, Resolution CMN 4,893 says the same about relevant cloud services: whoever contracts answers for availability and secrecy [@cmn4893, art. 14].

::: limite Where this story comes from
The source is the regulators' final notice, written to justify fines and accepted by the bank in a settlement. It does not give the credit amounts between the companies in the group. That the agreement existed and did not hold back the move is documented. That a harsher agreement would have prevented the crisis is not.
:::

## What is known about paying for results
The underlying question is whether performance contracts improve performance. One of the rare studies with real data is by Guajardo and colleagues, with Rolls-Royce engines between 2002 and 2007. The main sample has 305 engines that suffered at least one unplanned removal, out of 763. About 79% were under a performance contract [@guajardo2012, p. 10-11].

The raw comparison shows little: the mean time between unplanned removals is about 10% longer under performance contracts [@guajardo2012, p. 14]. But the airlines chose the contract, and those who choose may differ from those who do not. With that effect corrected, the estimated improvement lies between 25% and 40% [@guajardo2012, p. 27]. The results fit two explanations: more frequent planned maintenance and more care in each one.

What does this allow you to say about your cloud? Less than it seems. The study covers one manufacturer, with expensive, regulated and closely watched equipment. It does not measure cost, because the data was not released. It does not see the text of the contracts. And there the **whole** payment depended on use, while the cloud credit is a slice. The study shows that a strong incentive can work. It does not show that a 10% discount works. We did not find, in this search, a study that measures the effect of the size of SLA credits on the reliability of a cloud provider.

## Bonus and penalty are not the same money with the sign changed
For the sum in the earlier section, a reward of 100 and a penalty of 100 push equally. People do not react like that.

Torsten Steinbach, Carl Marcus Wallenburg and Florian Urmetzer asked managers at German logistics companies about a contract they knew well. The larger the possible bonus, the greater the reported effort to improve on their own initiative. The size of the penalty showed no effect, and penalties were on average twice the size of bonuses [@steinbach2017, p. 12-13]. The authors' explanation: the penalty takes the supplier up to the agreed standard, and nothing takes it beyond. Revising the targets often was also linked to more initiative.

Read this with three cautions. There are 114 contracts, from 231 replies to 2,203 invitations. The effects of the bonus and of revising targets pass only a loose criterion, of 10%. And those who answered were the suppliers, speaking about themselves [@steinbach2017, p. 8-15].

Dennis Fehrenbacher tested the framing in an experiment with scenarios, with professionals and novices. The same agreement described as a penalty, not as a bonus, reduced willingness to share knowledge and part of the commitment, and increased commitment directed at the client [@fehrenbacher2016]. The penalty makes people look at the client and close their mouths. For a service in which your team depends on the supplier saying early that something is going wrong, that is a bad trade.

It remains to ask whether companies already know this. David Fitoussi and Vijay Gurbaxani studied real IT outsourcing contracts and found what Holmström and Milgrom predicted. Where there are objectives that are hard to measure, the direct incentive on what can be measured is weaker [@fitoussi2012]. A contract with a lukewarm incentive, then, may be prudence, not laziness on the part of the negotiator.

The relationship has been studied too. Jahyun Goo, Rajiv Kishore, Raghav Rao and Kichan Nam surveyed IT executives in South Korea. Well-structured SLAs went along with more trust and commitment, which contradicts the idea that a detailed contract spoils the partnership. There was one exception: clauses that try to foresee changes seemed to **replace** the relationship and to reduce trust [@goo2009]. It is opinion research, in one country, from one side of the table. The German study found the opposite for one kind of change: adjusting targets often went along with more initiative. The two may not be in conflict. Writing down today every future change is one thing; sitting down each quarter to change the target is another. Detail what is measured and who decides, and leave change to a conversation with a date in the diary. This joint reading is the lesson's own.

## On paper and in practice
Brazil has a large and little-told experience of measuring results in contracts. Since 2017, federal service contracts have been able to use an instrument that ties payment to results. Szulzevski heard 10 managers and 94 contract inspectors at federal higher education institutions, in early 2021. The instrument was in use according to 52% of the inspectors. Another question measured knowledge: 34% did not know it and 24% knew it a little. The dissertation's conclusion swaps the two figures and speaks of 24% who do not know it; we follow the results section. One manager said that it existed in the tender and not in practice [@szulzevski2021, p. 85-86, 103 and 112].

The reason was not ill will. Most inspectors looked after three or more contracts. Almost half were trained only after taking on the role, and 91% received nothing extra for it. An SLA without somebody who has the time, the preparation and the data to measure it is decoration. The sample is made up of volunteers from one sector, and does not estimate the country. The question it leaves works in any company: **who, by name, will measure this next month?**

## Who is left out of the sum
The SLA protects those who sign. It is worth asking about three who are absent.

**Those who use it.** The person who could not pay for their medicine does not receive the credit the shop received. If your company gets compensation and the customer does not even get an explanation, the outage has turned into revenue.

**Those who work the shift.** The contractual penalty may reach the front line as pressure on whoever is on call, who rarely chose the design that failed. We did not find, in this search, a study that measures that transfer in IT. Treat it as a risk to watch: ask the supplier how it organises on-call work and what it does after an incident.

**The small supplier.** A penalty that a giant absorbs breaks a company of twelve people. Whoever demands from the small one the contract they cannot get from the large one is aiming at those who cannot refuse.

# agora
## Exercises, from the basics to the qualifying level
::: exercicio 1. From percentage to minutes
A service promises 99.95% a month. (a) How many minutes does that leave in a 30-day month? (b) And in a 365-day year, if the target were yearly? (c) Does a single outage of 90 minutes miss the monthly target? And the yearly one?
:::
::: solucao
(a) 0.05% of 43,200 is 21.6 minutes. (b) 0.05% of 525,600 is 262.8 minutes. (c) It misses the monthly target, because 90 is above 21.6, and meets the yearly one, because 90 is below 262.8. The same outage is failure or success depending on the window. If the supplier proposes swapping month for year "because it is simpler", ask for something in return.
:::

::: exercicio 2. The budget that does not add up
Maré promises its customers 99.9% a month. The purchase depends on the app, the network and payment. The payment supplier guarantees 99.95%. (a) How many minutes are left for app and network, without assuming independence? (b) Management wants to split them equally. How much does each area get? (c) The network team says it can only promise 15 minutes. List three ways out.
:::
::: solucao
(a) The promise allows 43.2 minutes. Payment may spend 21.6. That leaves 21.6. (b) 10.8 minutes for each area. (c) First: lower the promise. With 15 for the network, 10.8 for the app and 21.6 for payment, it comes to 47.4 minutes, or 99.89%; promise 99.8% and keep some slack. Second: take one part out of the sequence, with the queue that keeps the order. Third: pay for a redundant network, checking that the two paths do not share the same point. What does not help is writing 10.8 in the network's OLA and hoping.
:::

::: exercicio 3. Does correlation help or hurt?
Two parts have 99% availability each. (a) If the purchase needs both, what are the lowest and highest possible availabilities? (b) And if one of them is enough, as in a backup? (c) In each case, would you rather they failed together or apart?
:::
::: solucao
(a) Between $1 - 0.02 = 98\%$, if they never fail together, and 99%, if they always do. (b) The purchase stops only when both stop. If they never fail together, 100%. If they always do, 99%, and the backup was no use at all. (c) In sequence, together: the losses overlap. In a backup, apart. The same correlation is good in one design and terrible in the other. That is why "are the failures correlated?" has no useful answer before "how are the parts connected?".
:::

::: exercicio 4. The right penalty and its price
A supplier can reduce expected downtime to $x$ minutes a month by spending $c(x) = 72{,}000/x$. The customer loses 80 per minute. (a) Which $x$ is best for the two together? (b) Which $x$ does the supplier choose with a penalty of 5 per minute? (c) How much do the two lose together, per month, with the low penalty? (d) If the customer starts to demand a penalty of 80, what happens to the price?
:::
::: solucao
(a) $x^* = \sqrt{72{,}000/80} = 30$ minutes. (b) $x = \sqrt{72{,}000/5} = 120$ minutes. (c) At 30 minutes, the total cost is $2{,}400 + 2{,}400 = 4{,}800$. At 120, it is $600 + 9{,}600 = 10{,}200$. Together they lose 5,400 a month. (d) The supplier spends 1,800 more on prevention and pays 2,400 in penalties on average, instead of 600. It has to charge 3,600 more a month to come out level. The customer loses 7,200 less in outages and receives 1,800 more in penalties. They end up 5,400 better off after paying the increase. If someone offers a high penalty **without** touching the price, be suspicious: either the margin was large, or there are exclusions that make the penalty rare.
:::

## Qualifying case: the clinic and the two truths
The Aurora group of clinics, fictional, uses an outside booking service. The invoice is 60,000 a month. The contract says:

- target of 99.9% a month, with a 30-day month;
- unavailable means a period of **five consecutive minutes or more** in which **no** request is served;
- maintenance announced 48 hours ahead stays out of the count;
- the credit is 10% below 99.9% and 25% below 99.5%, on request, within 30 days;
- the credit is the only remedy for unavailability.

The clinic's log shows, for the month:

| Day | What happened | Duration |
|---|---|---|
| 4 | The whole service down | 22 minutes |
| 11 | 40% of accesses failing | 90 minutes |
| 19 | Twelve total drops of 3 minutes | 36 minutes |
| 27 | Maintenance, announced 30 hours ahead | 60 minutes |

The supplier's report says 99.95%. The medical director says the month was 99.5% and that "they are lying". Each minute of total outage costs the group 150, in rebooking and empty slots. A backup booking method, on a shared spreadsheet with training, would cost 4,000 a month.

::: exercicio 5. Write the opinion, in no more than two pages
(a) Redo both sums and explain where the difference comes from. (b) What amount do you claim, and with what argument? (c) Compare it with the loss. (d) Is the supplier lying? (e) What do you renegotiate, in what order? (f) Do you contract the backup?
:::

::: solucao A defensible answer, with what a panel would discuss
**(a)** The director adds everything up: $22 + 90 + 36 + 60 = 208$ minutes, or 99.52%. The supplier counts only the 22 of day 4: 99.95%. Neither applied the whole contract. Day 11 does not count, because 60% of accesses worked. Day 19 does not count, because no drop reached five minutes. Day 27 **does** count, because the notice went out 30 hours ahead, not 48. By the text, it is $22 + 60 = 82$ minutes, or 99.81%.

**(b)** 99.81% is below 99.9% and above 99.5%: 10%, or 6,000. The claim cites the maintenance clause and attaches the notice with its date and time. Do not claim for days 11 and 19 as if the contract covered them. Mention them in a separate letter, for the review.

**(c)** In minutes equivalent to total outage: $22 + 0.4 \times 90 + 36 + 60 = 154$. At 150 each, that is 23,100. The credit covers 26%. The weight of 0.4 assumes that the loss follows the fraction of accesses that failed; if those who failed gave up for good, the loss is larger.

**(d)** There is no sign of lying on days 11 and 19: the supplier applied the definition both signed. Day 27 is its mistake, or a bet that nobody checks. The word "lying" is expensive and does not help to collect the 6,000.

**(e)** First the definition of failure, because 126 of the 208 minutes escaped through it. Then maintenance, with a monthly ceiling and outside opening hours. Then automatic credit and the right to leave after repetition. The percentage comes last.

**(f)** The backup costs 48,000 a year. If every month were like this one, the loss would be 277,200, and the backup would pay for itself by avoiding 17% of it. If this month recurs three times a year, the loss is 69,300, and it would have to avoid 69%. The answer depends on the frequency, which nobody stated. A good answer asks for twelve months of logs and proposes a low-cost trial meanwhile. There is also an argument that does not fit in the sum: a lost booking at a clinic may be a delayed treatment.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Arithmetic | Uses one of the two ready-made numbers | Arrives at 82 minutes and 6,000 | Shows which clause weighs on each day |
| Use of the text | Argues about who is right | Cites the clause for each incident | Separates what is claimed from what is renegotiated |
| Uncertainty | States the loss as fact | Declares the assumption behind the 0.4 weight | Redoes the decision with another frequency |
| People | Accuses or ignores | Speaks respectfully to the supplier | Brings those who were badly served into the decision |

## A research project that fits in one term
**Question.** What share of the failures an organisation feels enters the count of its supplier's SLA?

**Method.** Choose three outside services and one organisation willing to take part. For 90 days, record every failure felt: automatic tests from outside and users' tickets. For each episode, two people apply the contract's definition, separately, and classify it as "counts", "does not count" or "the text does not allow a decision". Compare the classifications and count the minutes in each group.

**Data.** Your own logs, public standard-form contracts and the supplier's status page.

**Threats to validity.** Three services do not represent the market. The automatic test may measure your network instead of the service: use two measuring points. Those who classify know what is expected: ask that one of the two people does not know the hypothesis.

**What would change the conclusion.** If almost everything people feel enters the count, this lesson's criticism of the definition of failure is worth less than it suggests. The third category, the text that does not decide, may be the most useful finding.

# lembrar
## What is under debate
**Promise results or declare risk?** Mogul and Wilkes think the field may be solving the wrong problem. They propose that the contract cover only what is entirely in the provider's hands, and that the rest become an **expectation** on both sides: what the customer can expect of the service and what the provider can expect of the use. The guarantee holds only if the agreed use was respected [@mogul2019, p. 4-5]. The gain is honesty about what depends on whom. The cost is more clauses and a new door for the supplier to say that the customer was to blame. The authors themselves present the idea as a proposal for discussion, untested.

**A strong contract or a strong relationship?** The Korean survey suggests that the two grow together, except in change clauses [@goo2009]. Incentive theory suggests that a strong measure pushes into the corner what is not measured [@holmstrom1991, p. 25]. Both may be true. The first is about the clarity of the agreement; the second, about the strength of the reward. A very clear agreement with a moderate reward escapes both traps. This reconciliation is a hypothesis of the lesson's own.

**Who should hold the large risk?** If the supplier will not take it and the customer cannot bear it, insurance remains. Franke links the shape of outage costs to cyber insurance cover [@franke2020]. Castillo and colleagues point out that the insurer suffers from the same problem of proof: reports written by those with an interest in them [@castillo2025, p. 2].

## Open problems and how to approach each one
::: aberto A measure the customer understands and the supplier can meet
**Who treats it as open.** Mogul and Wilkes, in the text itself [@mogul2019, p. 3-6].

**How to investigate.** Show people who buy services the same month described by three measures and ask them to predict the loss. The measure that leads to the predictions closest to the truth is the most useful. Threat: a prediction in a laboratory is not a decision with one's own money.
:::

::: aberto Proof that neither side controls
**Who treats it as open.** Curvelo leaves to future work the guarantee that the data is authentic at the moment of collection [@curvelo2025, p. 49].

**How to investigate.** Install the protected monitor beside the ordinary one in a real contract and count the disputes each one settles. Threat: those who agree to take part already trust their partner.
:::

## For Monday
1. Open the agreement for the service that hurts most when it stops. Look for the definition of unavailable and apply it to your last incident.
2. Write the minutes beside the percentage, for the month and for the worst day.
3. Add up the targets of everything your promise needs. If the sum goes past what you promised, the promise is wrong today, not on the day of the failure.
4. Find out the deadline for claiming the credit and who, by name, claims it.
5. Take three questions to the next meeting with the supplier: what do you count as a failure, what did you discover in the last one and what changed after it.
6. Ask the area that serves the public what **they** call an outage. Compare it with the contract.

**When not to spend time on this.** A service with a small invoice, a substitute one day away and no sensitive data: accept the standard contract and invest in being able to switch. A service without which the company stops: the SLA is the smaller part of the conversation, and the larger one lies in the design and in [aula:saida].

What would change this lesson's message? A study showing providers with larger credits failing less, controlling for size and price. If it exists, the percentage deserves more attention than we gave it here.
