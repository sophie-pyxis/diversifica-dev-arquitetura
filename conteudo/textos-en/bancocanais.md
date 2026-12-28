# ideia
## A channel is a path to the same bank, and the paths connect
The first pass gave four questions to a channel. It left out what a channel is, because the word misleads. App, website, telephone, cash machine, branch, banking agent and Pix appear on the organisation chart as separate things. To someone who needs to pay a bill today, they are doors into the same building. When one sticks, the queue forms at another.

::: definicao Channel and operation, in this lesson
A **channel** is a path by which a person asks the bank for something and receives the answer. The **operation** is the set of people, rules and systems that carries out the request and protects it. A channel's measure is complete only when it includes what the channel pushes on to other channels and to people.
:::

The definition belongs to this lesson. It has a practical consequence: "the app's" dashboard cannot judge the app alone. Part of the app's cost shows up on the telephone, part at the branch and part in the customer's home.

Brazilian regulation also joins what the organisation chart separates. In Resolution 4,557, external fraud, interrupted activities, system failure and missed deadlines sit in the same list of operational risk events [@bcb4557]. Anyone who tracks the four on four dashboards, with four owners who do not talk, sees four problems where the rule sees one family.

## Four questions, four disciplines that hardly cite each other
There is a reason why the four measures live apart: each was born in a different profession, with its own books.

| Question | Who studies it | The unit they see | What tends to be left out |
|---|---|---|---|
| Does the person finish? | Service design, interaction | A session, a journey | The other door, and what comes after |
| Does the payment arrive? | Systems engineering and queues | A request | Those who gave up before asking |
| Is fraud stopped? | Statistics, security, criminology | A transaction, a case | Those who were stopped for no reason |
| Does the service come back? | Continuity and risk management | A process, an interruption | The queue that remains once the system is back |

The right-hand column is the useful part. In each row, it describes the work of another row. The fourth question leaves out the first one's queue. The third leaves out the first one's person. Reading the measures together is less a matter of dashboards and more a matter of who needs to sit at the same table. The table is this lesson's own summary.

## The cheap channel can raise the bill
The story most often told about digital channels is one of substitution. A transaction in the app costs a fraction of one at the branch. So every person who moves saves money. The premise is right, and the conclusion rests on a hidden assumption: that the person carries out the same transactions as before, only somewhere else.

Dennis Campbell and Frances Frei tested that assumption at a large bank in the United States, with customers observed over 30 months. Those who took up online banking used cash machines and automated telephone service less. They used branches and call centre staff **more**. And they carried out many more transactions overall [@campbell2010, p. 16-17].

The bank set the cost of a branch transaction at 1.00. A call centre transaction with a member of staff cost 0.94; a cash machine, 0.31; automated telephone, 0.18; online, 0.09. The sum for an active customer can be redone from the paper's table:

| Channel | Cost of one transaction | Monthly cost before | Change | Monthly cost after |
|---|---|---|---|---|
| Branch | 1.00 | 1.75 | up 9% | 1.90 |
| Call centre with staff | 0.94 | 0.29 | up 4% | 0.30 |
| Cash machine | 0.31 | 1.06 | down 10% | 0.95 |
| Automated telephone | 0.18 | 0.52 | down 59% | 0.21 |
| Online | 0.09 | 0.00 | 10 new transactions | 0.90 |
| **Total** | | **3.62** | **up 18%** | **4.27** |

The cheapest channel on the list accounted for 0.90 of the new cost. It did not replace ten expensive transactions: it created ten that had not existed. Checking a balance every morning costs little and happens thirty times. Monthly profitability per customer fell by about 6% relative to the comparison group [@campbell2010, p. 18].

So was the bank wrong to open the channel? The same paper answers: not necessarily. An active online customer had a three-year retention rate 2 points higher, which amounts to 7% fewer departures [@campbell2010, p. 19]. The channel cost more and held on to more people. A decision based only on cost per transaction would have got the number right and the question wrong.

::: limite What this study does not prove
It is one bank, in one country, in the mid-2000s, before the smartphone. Adoption was not random: those who adopt were already different, and a method with fixed effects per customer corrects only for differences that do not change over time. The costs are internal estimates that assume capacity adjusts to demand. The study is good for bringing down the automatic assumption of savings. It is no good for forecasting your app.
:::

Rômulo Rondini, in a master's dissertation at FECAP, looked at the other side of the scales in Brazil. He related the reduction in branches, about 14% in 12 years, to bank profitability and expenses. He found an association with profitability and with administrative expenses, and none with staff expenses. One explanation he raises is the hiring of specialists in technology and back office work [@rondini2024]. The two studies fit together: the building is saved, and the work changes address. That joint reading belongs to this lesson. How to read cost against income is covered in [aula:eficiencia], and cost per transaction in [aula:bancomargem].

## The door that closes also shows who depended on it
An involuntary experiment showed what happens when a channel vanishes without warning. In Brazil, gangs blow up bank branches and leave them out of action for a few months. Lucas Mariani, José Renato Ornelas and Bernardo Ricca used these attacks to measure the move to Pix. The strength of the method is that the branch did not close by the bank's decision, since a bank would pick precisely the places where customers were already digital.

Six months after an attack, the affected municipalities had about 9% more Pix transactions and 8% more value. The effect was smaller where other branches could supply cash. Branch lending and deposits did not change [@mariani2023, p. 20]. Some people began to use digital banks. The optimistic reading is that the branch had been slowing adoption. The careful reading adds that people changed because **they lost an option**.

The paper does not measure who was left behind. The authors note, citing other studies, that people who are poorer, older or have less schooling can be left out of digitalisation [@mariani2023, p. 10]. In the United States, Hoai-Luu Nguyen studied branches closed after mergers. Local lending to small businesses fell by about 453 thousand dollars a year, from a base of 4.7 million, and the effect lasted up to six years [@nguyen2019]. The two results seem to disagree about credit. They measure different things: an interruption of a few months in one case, a permanent closure in the other.

Brazil invented a door in between. Banking agents, known as *correspondentes*, are lottery shops, post offices, chemists and grocers that provide a bank's services. Eleonora Loureiro, Gabriel Madeira and Fani Bader studied their expansion between 2000 and 2008. They replaced branches and also went to lower-income regions that branches did not reach [@loureiro2016]. A dashboard that counts only branches and the app erases this door, and with it many of the people who use it.

## Fraud is not one quantity: it is three sums
"How much does fraud cost?" seems to ask for one number. Ross Anderson's group, which brought nine researchers together to measure the cost of digital crime, separates three [@anderson2019, p. 3-4]:

1. **Direct loss**: the money that left, plus the time and suffering of those who were deceived.
2. **Indirect loss**: what society stops doing out of fear or because it was blocked. The authors' examples include the honest purchase declined by a fraud engine.
3. **Defence cost**: systems, teams, warnings and the inconvenience they cause.

The case in the first pass fits this frame entirely. The 800 per fraud is direct loss. The 40 per person held is indirect loss. The team of analysts, who appeared only in the exercise, is defence cost. The sum of 184 thousand against 230 thousand compared two of the three parts.

The same group offers a result that helps to read the dashboard in "Break it on purpose". Between 2012 and 2019, payment fraud more than doubled in value and fell slightly as a proportion of what was paid [@anderson2019, p. 1]. The system grew. Both numbers were true at once, at the scale of several countries, as with Banco Alameda's virtual card.

## Instant payment changes who decides and when
With cards, the dispute comes later: the person contests, and the parties settle who pays. With instant payment, the money leaves in seconds and can be passed on to another account at once. The window for deciding sits before the money goes.

There is also a difference in who authorised it. In **unauthorised** fraud, someone else uses the victim's account. In **authorised** fraud, the victim makes the payment personally, convinced by a lie. This second kind is called authorised push payment fraud. Password, biometrics and known device protect against the first and say little about the second, because the right person is holding the right device.

The distinction organises the signals. "Is this device new?" answers the first. "Is this recipient new, and is the person in a hurry?" answers the second. A bank that measures a single fraud rate does not know which of the two defences is failing.

The Central Bank of Brazil acts on the window from several sides. BCB Resolution 142 sets a limit of 1,000 reais between 8 pm and 6 am for payments between individuals, which can be changed on request, and requires at least 24 hours to raise limits. Since 2025, it orders the rejection of payments to accounts under well-founded suspicion of fraud [@bcb142]. These rules make the channel slower **on purpose**. Anyone who measures speed alone will record them as a defect. Timing, availability and disputes in Pix have their own lesson, [aula:metricapix].

## Why improving one measure harms another
The sentence in the first pass has a theory behind it. Bengt Holmström and Paul Milgrom studied, in 1991, work in which several tasks compete for the same attention. They concluded that the incentive on one task should be weaker when the others are hard to measure. At the limit, it can be better to pay a fixed amount than to reward only what gets measured [@holmstrom1991, p. 26].

Apply it to the bank. Fraud prevented has a cash figure at the end of the month. An honest person who gave up does not. If the prevention team earns a bonus on the first, attention migrates, with nobody acting in bad faith. The reading for channels belongs to this lesson; the model is general.

There are two remedies, and both cost something. The first is to measure the hidden task, as Elis did when she was asked to find out what a held customer costs. The second is to weaken the reward for the visible task. What does not work is keeping the reward strong and asking for "balance" in a presentation. The damage done when a measure becomes a target is the subject of [aula:goodhart].

```svg alt="Bars of monthly cost per channel before and after going online: branch 1.75 and 1.90; call centre 0.29 and 0.30; cash machine 1.06 and 0.95; automated phone 0.52 and 0.21; online 0 and 0.90" legenda="Compare the two bars for each channel. Two shrink, and what they save is smaller than the new online bar. Values from table 5 in Campbell and Frei."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#94a3b8">before</text><rect x="70" y="13" width="16" height="16" rx="3" fill="#475569" stroke="#94a3b8" stroke-width="2.5"/><text x="150" y="26" font-size="15" text-anchor="start" fill="#facc15">after</text><rect x="194" y="13" width="16" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="2.5"/><text x="108" y="74" font-size="15" text-anchor="end" fill="#e6edf3">Branch</text><rect x="118" y="48" width="192" height="16" rx="3" fill="#475569"/><rect x="118" y="67" width="209" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="317.5" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">1.75</text><text x="334.0" y="82" font-size="15" text-anchor="start" fill="#facc15">1.90</text><text x="108" y="120" font-size="15" text-anchor="end" fill="#e6edf3">Call centre</text><rect x="118" y="94" width="32" height="16" rx="3" fill="#475569"/><rect x="118" y="113" width="33" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="156.9" y="108" font-size="15" text-anchor="start" fill="#a9b7c6">0.29</text><text x="158.0" y="128" font-size="15" text-anchor="start" fill="#facc15">0.30</text><text x="108" y="166" font-size="15" text-anchor="end" fill="#e6edf3">Cash machine</text><rect x="118" y="140" width="117" height="16" rx="3" fill="#475569"/><rect x="118" y="159" width="104" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="241.60000000000002" y="154" font-size="15" text-anchor="start" fill="#a9b7c6">1.06</text><text x="229.5" y="174" font-size="15" text-anchor="start" fill="#facc15">0.95</text><text x="108" y="212" font-size="15" text-anchor="end" fill="#e6edf3">Automated</text><rect x="118" y="186" width="57" height="16" rx="3" fill="#475569"/><rect x="118" y="205" width="23" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="182.2" y="200" font-size="15" text-anchor="start" fill="#a9b7c6">0.52</text><text x="148.1" y="220" font-size="15" text-anchor="start" fill="#facc15">0.21</text><text x="108" y="258" font-size="15" text-anchor="end" fill="#e6edf3">Online</text><rect x="118" y="232" width="2" height="16" rx="3" fill="#475569"/><rect x="118" y="251" width="99" height="16" rx="3" fill="#8a6d14" stroke="#facc15" stroke-width="1.5"/><text x="127" y="246" font-size="15" text-anchor="start" fill="#a9b7c6">0.00</text><text x="224.0" y="266" font-size="15" text-anchor="start" fill="#facc15">0.90</text><text x="200" y="300" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">total: from 3.62 to 4.27</text></svg>
```

# imagine
## The concert door teaches the conflict and hides four things
**Where it fits.** There are two possible mistakes, and the same person at the door answers for both. Tightening the check reduces one and increases the other.

**Where it misleads.** A fake ticket is an object. You can look, compare and decide. A payment made by someone who has been deceived is genuine in every respect: the account, the password, the person. What is false is the story they were told, and that story does not pass through the door.

**What it hides.** Four things are missing:

- **The time to discovery.** At the door, the fake shows up at once. At the bank, the victim may take months to notice.
- **The second door.** Someone who gives up on the concert queue goes home. Someone who gives up on the app rings, and the queue changes place.
- **The opponent.** The forger watches the magnifying glass and changes the ticket. Yesterday's check grows old without anybody altering it.
- **Who always waits.** If the magnifying glass falls more often on the same people, the average queue does not tell. Somebody spends every concert outside.

# preveja
## Hearing "covers 80%", people imagine the alert is nearly always right
The most common mistake in front of the sheet is to confuse two sentences. "Of the frauds, 80% became alerts" sounds like "of the alerts, 80% were fraud". The second figure, in this case, is 13%. The confusion has a name: neglect of the **base rate**, that is, of how rare the thing being sought is.

Stefan Axelsson showed the size of the problem in intrusion detection. His scenario had two intrusions a day, each leaving ten records, among a million records. A detector that caught **all** of them and erred on one record in a hundred thousand would still have a third of its alarms false. With a hundred false alarms a day, only about 2% of the alarms would be true [@axelsson2000, p. 193-194].

His conclusion holds for Banco Alameda: when the event is rare, the false alarm rate governs precision. Check it against the sheet. Under the strict threshold, 2,600 of 999,500 honest payments are held. That is 0.26%. It looks like a tiny error, and it produces 87 out of every 100 alerts.

Axelsson also supposes that, when alarms are nearly always false, the person on duty learns to ignore them [@axelsson2000, p. 193]. He offers this as a belief, not a measurement. Keep the hypothesis and measure it in your own team: does the proportion of confirmed alerts change over a shift?

The psychology of attention gives an independent reason to take the hypothesis seriously. Jeremy Wolfe, Todd Horowitz and Naomi Kenner studied visual search for rare targets, such as a knife in luggage or a tumour in a mammogram. When the target hardly ever appears, people fail to notice it disturbingly often on the day it does [@wolfe2005]. Reviewing a payment is a different task, with data and a telephone, and carrying the idea across belongs to this lesson. The shared idea is that rarity does not affect only the arithmetic of the alert. It may affect the person looking.

## Average precision answers the wrong question
There is a second, subtler stumble. Faced with 25% against 13%, many people choose the loose threshold because it "is right more often". The decision is not between two free-standing thresholds. It is between stopping at the loose one and **carrying on** to the strict one. What matters is the alerts that are added.

| | Alerts | Frauds | Precision |
|---|---|---|---|
| Loose threshold | 1,000 | 250 | 25.0% |
| Added to reach the strict one | 2,000 | 150 | 7.5% |
| Strict threshold | 3,000 | 400 | 13.3% |

The addition is right 7.5% of the time, well below the average of 13.3%. It still pays, because holding a fraud avoids 800 and holding an honest person costs 40. The next part shows where the turning point lies. Economists call this reasoning at the margin, and it goes against the instinct to compare averages.

## More warnings do not protect in proportion
Another frequent prediction: if people are warned of the risk, they stop. Jesper Akesson, John Gathergood and Edika Quispe-Torreblanca tested this with about 10,000 adults in the United Kingdom, in a simulated banking app. Warnings that appealed to fear of loss and to what other people do cut the share who fell for the scam by 18%. The effect stopped being significant when the fraud came in the third payment of the sequence rather than the first. Clear buttons to **cancel or postpone**, shown together with warnings only on higher-risk payments, cut it by 81% [@akesson2023, p. 2-3].

The price appeared in the same table. The buttons also reduced completed legitimate payments, by 14 percentage points. By contrast, showing the warning only in risky cases, without the buttons, did not reduce the scam and raised legitimate payments by 8 points, perhaps because it took useless screens out of the way [@akesson2023, p. 12]. The first pass offered three improvements, and the third was a question before the first payment to someone. The experiment suggests two more questions about it: is there a button to postpone? And how many good payments no longer happen?

::: limite A simulated screen is a simulated screen
Participants knew they were doing tasks, with no money of their own at stake and no fraudster on the telephone. The study was carried out with the body that was implementing open banking in the United Kingdom, and one of the authors worked at the consultancy that produced the report. Use the direction of the result, and measure the size in your own channel.
:::

# rodar
## The turning point depends on a ratio, not on the two costs
Mirela added up the two parts and chose the smaller. It is possible to know when her choice would change, before any new figure arrives. Call $L$ the loss from a fraud that gets through and $c$ the cost of an honest person held. The strict threshold wins when

$$ 100L + 2600c < 250L + 750c \iff \frac{L}{c} > \frac{1850}{150} \approx 12.3 $$

The right-hand side is the price of the exchange: 1,850 more honest people to catch 150 more frauds, or 12.3 people per fraud. On the sheet, $L/c = 800/40 = 20$, and the strict one wins. With $c$ above 64.9, it loses. That is the "about 65" from the meeting.

The ratio brings good news to anyone who cannot measure both costs. "How much does an honest person held cost?" is a hard question. "Is it worth stopping twelve honest people to prevent a scam of this size?" is one that a board can discuss. The answer fixes the ratio.

The sum below runs. Swap in your own costs.

```python rodar
def cost(threshold, loss, wait):
    missed, honest = threshold
    return missed * loss + honest * wait


loose = (250, 750)
strict = (100, 2600)

for wait in (20, 40, 60, 65, 80):
    a = cost(loose, 800, wait)
    b = cost(strict, 800, wait)
    best = "strict" if b < a else "loose"
    print(f"wait {wait}: {a} v {b} -> {best}")

print("break-even ratio:", round((2600 - 750) / (250 - 100), 2))
```

## The best rule looks at one payment at a time
Two ready-made thresholds are a special case. Charles Elkan wrote down the general rule in 2001, for any decision whose two mistakes have different prices: work out the probability of the event and act when the expected cost of acting is lower [@elkan2001]. For a payment with probability $p$ of being fraud, letting it through costs $pL$ on average and holding it costs $(1-p)c$.

::: teorema Cost threshold, adapted from Elkan
If holding prevents the whole loss and the team has no limit, hold the payment when $p > p^*$, where

$$ p^* = \frac{c}{L + c} $$
:::

::: demonstracao
Holding is better when $(1-p)c < pL$. Move $pc$ to the other side: $c < p(L + c)$. Since $L + c$ is positive, dividing by it keeps the inequality and gives $p > c/(L+c)$. At equality, the two actions cost the same.
:::

With 800 and 40, $p^* = 40/840 = 4.8\%$. Read that slowly: it is worth holding a payment that has a 95% chance of being honest. This settles the discomfort of the previous part. The alerts added by the strict threshold are right 7.5% of the time on average, above 4.8%, and that is why the addition pays.

The average still hides something. If those 2,000 alerts include a band that is right only 2% of the time, that band should go, even though the block as a whole pays. It is what Noa proposed without a formula: be strict only where there is risk.

## The payment's value moves the threshold, and this has an ugly side
Loss varies with value. If a scam of value $v$ costs $v$, the threshold becomes $c/(v+c)$. With $c = 40$:

| Value of the payment | Threshold for holding |
|---|---|
| R\$ 100 | 28.6% |
| R\$ 300 | 11.8% |
| R\$ 800 | 4.8% |
| R\$ 5,000 | 0.8% |

The rule protects a payment of five thousand closely and hardly looks at one of a hundred. For the bank's till, this makes sense. For someone living on the minimum wage, three hundred reais are a fortnight's food, and the table has decided that a scam against them is cheap. Replacing $v$ with a measure of harm, such as the share of a month's income lost, changes the queue. That is a choice of values, and the model does not make it for anyone. Write down who made it.

::: limite What the rule assumes
The threshold assumes a **calibrated** probability: among payments scored 5%, about 5% really are fraud. A model's score usually ranks well and calibrates badly. The rule also assumes that holding avoids the whole loss, that there is no repeat, and that the cost of each person held does not depend on how many are already in the queue. That last assumption falls in the section on the queue.
:::

## What it is worth to find Elis's number
Mirela asked Elis to measure the cost of a held customer. Is it worth the effort? This can be answered before measuring. The tool is called the **value of information**: the difference between deciding with knowledge and deciding in the dark.

Suppose nobody knows whether $c$ is 20, 40, 60, 80 or 100, and that all five seem equally likely. The strict threshold costs $1850c - 120\,000$ a day more than the loose one.

| If the cost is | Strict minus loose, per day | Better choice |
|---|---|---|
| 20 | −83,000 | Strict |
| 40 | −46,000 | Strict |
| 60 | −9,000 | Strict |
| 80 | 28,000 | Loose |
| 100 | 65,000 | Loose |

The average is −9,000: in the dark, choose the strict one. In two of the five cases you regret it, and the average regret is $(28\,000 + 65\,000)/5 = 18{,}600$ a day. That is the ceiling on what it is worth paying, per day the rule is in use, to know the number for certain. Over a quarter of 90 days, it comes to almost 1.7 million. An imperfect survey is worth less; even so, a survey costing a few tens of thousands pays for itself comfortably.

The same sum says when **not** to measure. If every plausible value of $c$ lay below 65, the decision would be the same for all of them, and the value of information would be zero. Measuring out of curiosity is legitimate. It is not urgent, though.

## An average of 800 hides the victim
The case uses a single cost per fraud. Two very different stories have that average. In the first, 100 people lose 800 each. In the second, 90 lose 100 and 10 lose 7,100. Both add up to 80 thousand.

For the bank's sum, they are equal. For the people, they are not. Ten families in the second story may have lost all their savings. An honest dashboard shows, beside the total, how many victims lost more than they receive in a month. Banks usually have declared income or the account's monthly inflow, and the measure fits on one line. What use of that data is allowed depends on the purpose the person was told about.

## The queue charges before it reaches 100%
The lesson's exercise found 42 analysts for 3,000 alerts. That sum uses averages: 3,000 divided by 72 gives 41.7. With 42 people, the team is busy 99% of the time. It looks efficient. A random queue does not forgive that number.

Alerts do not arrive at equal intervals, nor do they always take five minutes. The classic model for this, due to A. K. Erlang, assumes independent arrivals and variable handling times. The Pix deadline for reviewing a suspicion on a working day is 30 minutes [@bcbtempos]. Take away the five minutes of the review, and an alert can wait about 25.

```python rodar
import math


def queue(per_day, people, minutes=5, shift=360):
    arrive = per_day / shift
    each = 1 / minutes
    load = arrive / each
    b = 1.0
    for k in range(1, people + 1):
        b = load * b / (k + load * b)
    use = load / people
    wait = b / (1 - use * (1 - b))
    slack = people * each - arrive
    late = wait * math.exp(-slack * 25)
    return use, wait / slack, late


for n in (42, 43, 44, 46, 50):
    use, mean, late = queue(3000, n)
    print(f"{n}: in use {use:.1%}, wait {mean:.1f} min, beyond 25 min {late:.1%}")
```

With 42 people, almost 18% of alerts wait more than 25 minutes. With **one** more person, 0.1%. The jump is not a fault in the program. Close to full use, the queue has no slack to recover from a small peak, and each delay adds to the next. The full logic is in [aula:littleproc].

The consequence for choosing the threshold is direct: the cost $c$ of holding a person **grows with the threshold itself**. A threshold that produces too many alerts delays even those held for good reason. Threshold and team need to be decided in the same meeting.

::: limite The model's queue is well behaved
The calculation assumes equilibrium, reached after a long time, and a day has only six useful hours of review. It also assumes arrivals at a constant rate. On payday, the morning rate may double. Treat the table as proof that 99% is dangerous, not as a forecast. To size a team, use real arrival times.
:::

```svg alt="Columns of the share of alerts waiting more than 25 minutes: 17.7% with 42 analysts, 0.1% with 43 and zero with 44, 46 and 50" legenda="The jump between 42 and 43 is the price of working without slack. The model assumes a steady rate and equilibrium; a real peak shifts the columns."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">alerts waiting more than 25 min</text><rect x="36" y="57" width="46" height="135" rx="3" fill="#9f3a40" stroke="#fb8b8b" stroke-width="2"/><text x="59" y="47.48000000000002" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">17.7%</text><text x="59" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">42</text><rect x="106" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="129" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.1%</text><text x="129" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">43</text><rect x="176" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="199" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.0%</text><text x="199" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">44</text><rect x="246" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="269" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.0%</text><text x="269" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">46</text><rect x="316" y="189" width="46" height="3" rx="3" fill="#1d5c48" stroke="#34d399" stroke-width="2"/><text x="339" y="179" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">0.0%</text><text x="339" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">50</text><path d="M24 193H384" stroke="#94a3b8" stroke-width="2"/><text x="204" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">analysts for 3,000 alerts a day</text></svg>
```

## With a fixed team, rank by gain
Suppose there is no budget, and the team can handle only $K$ alerts a day. Which alerts should it choose? Give each payment the expected gain from reviewing it, $g = pL - (1-p)c$, with $L$ taken from that payment.

::: teorema With equal time per alert, the largest gains win
If every alert takes the same time and $K$ of them fit, the total gain is greatest when the $K$ largest values of $g$ are handled, stopping earlier if $g$ becomes negative.
:::

::: demonstracao
Take any choice of $K$ alerts that leaves out an alert $a$ and includes a $b$ with $g_a > g_b$. Swap $b$ for $a$. The time spent is the same, and the total rises by $g_a - g_b > 0$. So a choice with that inversion is not optimal. A choice without inversions contains the $K$ largest. If any of them has $g < 0$, removing it raises the total.
:::

The form recalls the proposal of Andrea Dal Pozzolo's group, which worked with a Belgian payments company. They argue that the right measure for a fraud system is how many frauds appear among the few cases that analysts can check in a day, not average performance over all possible thresholds [@dalpozzolo2018, p. 1-2]. The difference is that precision counts frauds, and $g$ counts harm avoided.

## A risk-based rule has to beat a draw of lots
The meeting's final agreement uses the strict threshold only for a new recipient or a payment outside the usual pattern. How can you tell whether the rule is good, rather than any old halfway house? There is a fair opponent: drawing lots between the two thresholds.

Apply the strict one to a fraction $q$ of payments, chosen at random, and the loose one to the rest. On average there will be $1000 + 2000q$ alerts and $250 + 150q$ frauds caught. At one half, that is 2,000 alerts and 325 frauds, with no intelligence at all. Axelsson uses the same argument for detectors: any point on the straight line between two known points can be had by drawing lots, and a useful detector has to sit above it [@axelsson2000, p. 196-197].

::: exemplo Testing the agreement
Suppose the risk-based rule produces 2,000 alerts and catches 360 frauds. It beats the draw's 325. Cost for the day: $140 \times 800 + 1640 \times 40 = 177{,}600$, below the strict threshold's 184,000, with almost a thousand fewer honest people in the queue. If it caught 325, it would cost $175 \times 800 + 1675 \times 40 = 207{,}000$, more than the strict one. The numbers are invented; the comparison with a draw works for any rule.
:::

```svg alt="Chart of alerts against frauds caught, with the loose and strict thresholds joined by a dashed line; in the middle, the draw with 325 and, above it, the risk rule with 360" legenda="Any point on the dashed line can be had by drawing lots between the two thresholds. A rule shows intelligence only when it sits above the line."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 30V220H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M150.0 113L350.0 49" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 6"/><circle cx="150.0" cy="113" r="8" fill="#6aaeff"/><circle cx="350.0" cy="49" r="8" fill="#6aaeff"/><circle cx="250.0" cy="81" r="7" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><path d="M250.0 56l10 10-10 10-10-10z" fill="#facc15"/><path d="M250.0 77V72" stroke="#facc15" stroke-width="2"/><text x="150" y="136" font-size="15" text-anchor="middle" fill="#6aaeff">loose</text><text x="356" y="72" font-size="15" text-anchor="middle" fill="#6aaeff">strict</text><text x="236" y="54" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">by risk: 360</text><text x="262" y="106" font-size="15" text-anchor="start" fill="#a9b7c6">by lot: 325</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">alerts a day, from 0 to 3,000</text><text x="56" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">frauds caught</text></svg>
```

## The other side reads the threshold and changes the amount
Every sum so far has treated fraud like rain: it falls the same whatever the roof. People who commit fraud choose. Lemonia Dritsoula, Patrick Loiseau and John Musacchio modelled detection as a game. The defence weighs catches against false alarms, and the attacker weighs the gain from the attack against the risk of being caught. Among other things, their analysis discusses why fixed rules work badly against someone who adapts, and what part chance can play in the defence [@dritsoula2016, p. 1].

A much smaller model, made for this lesson, shows the idea. The fraudster chooses the amount $v$ and is stopped with probability $d(v)$. The expected gain is $v\,(1-d(v))$. Suppose the bank stops everything from one thousand reais up and nothing below. The best scam is one of 999. The bank sees large frauds vanish, celebrates, and receives a flood of cases a little below the line.

For no amount to be preferred, the expected gain has to be the same, say $k$, at every amount above $k$:

$$ v\,(1-d(v)) = k \iff d(v) = 1 - \frac{k}{v}, \quad v > k $$

With $k = 300$, the bank would stop 70% of scams of one thousand and 94% of those of five thousand. Protection grows gradually, without a step. This can be used without the formula: **look for the heap**. A histogram of fraudulent amounts with a peak right below a known limit shows that somebody else knows it too. Public rules, such as the night limit of 1,000 reais, carry this cost and remain useful, because they reduce the largest possible scam.

## When one channel falls, the others receive the whole bill
The four questions were put to an ordinary day. On a bad day, they mix. Follow an invented sum: Banco Alameda's app stops for two hours, and 50 thousand people try to use it.

1. **Demand changes doors.** If 8% ring, that is 4,000 calls.
2. **The door is narrow.** The call centre has 60 people, each handling 12 calls an hour: 720 an hour.
3. **The queue outlives the failure.** Handling 4,000 calls takes 5.6 hours. The app is back in two, and its dashboard turns green while the call centre is still full.
4. **People repeat.** Those who give up ring again. The centre counts two calls from one person and concludes that demand has doubled.
5. **Fraud takes advantage.** Frightened customers expect a call from the bank. It is the ideal moment for someone to pretend to be the bank.

Items 1 to 4 are arithmetic. The fifth is this lesson's hypothesis, with a real case close by, told in "Break it on purpose". The system's recovery time measured the app. The **customer's** recovery time ended only when the queue did.

## Three doors on the same foundation count as one
Why did having several channels protect nobody in the example above? The usual sum says that it does. If app, telephone and branch each fail 1% of the time, each for its own reason, all three are down together $0.01^3$ of the time, once in a million.

The word holding up that sum is **independence**. All three use the same customer records, the same network and the same central system. Suppose that a tenth of failures come from that shared part. Then all three are down together about 0.1% of the time:

$$ \Pr[\text{all down}] \approx 0.1 \times 0.01 + (0.9 \times 0.01)^3 \approx 0.001 $$

That is a thousand times more than the first sum promised. The second term, for separate failures, almost disappears. Doubling the quality of each door does not touch the first.

There is an aggravation that the formula does not show: when one door falls, the load on the others rises. Even doors with separate systems fail together if one was sized for an ordinary day. The question for the meeting is concrete: if the app stops at 10 am on the fifth working day, which path stays open **for someone who needs to draw their benefit**? Designing that independence is the subject of [aula:riscooper].

# linhas
## "500 frauds" is an estimate with a use-by date
The first line of the sheet looks the most solid, and it is the most fragile. Nobody knows how many frauds there were yesterday. Dal Pozzolo's group describes the two sources a bank has [@dalpozzolo2018, p. 4]:

- **Analyst feedback**: fast, and limited to the few cases that became alerts.
- **Customer disputes**: they cover the rest, and arrive days or months later. What nobody disputes is treated as honest for want of news.

An asymmetry follows. The precision of alerts becomes known quickly, because somebody reviewed each one. Coverage depends on the frauds that got through, and those are hidden. A weekly dashboard that shows the two side by side, in the same colour and to the same decimal place, gives them an equal certainty that does not exist.

The delay is not small. In the independent evaluation of the British reimbursement policy, six months of waiting captured 80% of the reported **value** of scams from its comparison period, and three months captured 84% of the **number** [@frontier2026, p. 24]. Investment scams take longer: one survey used in the report puts the average time to report as high as 18 months [@frontier2026, p. 23].

## The same loss changes sign with maturity
Go back to the virtual card in "Break it on purpose": 3.2 million out of 8 billion, then 3.6 million out of 12 billion. The rate fell from 4 to 3 for every 10 thousand. What if the second year has not matured yet?

Suppose that only a fraction $m$ of the 2026 loss has been reported so far. The final loss would be $3.6/m$ million. The improvement disappears when

$$ \frac{3.6/m}{12\,000} = \frac{4}{10\,000} \iff m = \frac{3.6}{4.8} = 75\% $$

At 80% maturity, the final rate is 3.75, and there was still an improvement. At 70%, it is 4.29, and things got worse. The headline "we lose less per unit paid" depends on a number that is not on the dashboard. The first pass's fix remains right for two **closed** years. For the current year, add the line: "how much of the loss has appeared so far?".

There is an old recipe for estimating this. Insurers look at how much of each month's loss had appeared after 30, 60 and 90 days in older months, and apply the proportion to the new ones. The recipe breaks when the pace of reporting changes, for example with a new dispute button. In Brazil, self-service for the Pix return mechanism entered the apps in October 2025 [@bcbpix2026, p. 10]. A leap in disputes after that may mean more fraud or an easier way to report it. Comparing quarters on either side of that date without saying so misleads.

```svg alt="Curve of the final 2026 loss rate by share already reported: 5 per 10,000 at 60%, 4 at 75% and 3 at 100%, against the 2025 line at 4" legenda="The yellow curve is the same loss of 3.6 million read at different maturities. To the left of the white dot, the headline flips."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 26V210H376" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 120H366" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="8 6"/><polyline points="60,60 75,70 90,79 105,87 120,95 135,103 150,110 165,117 180,123 195,129 210,135 225,140 240,146 255,151 270,155 285,160 300,164 315,169 330,172 345,176 360,180" fill="none" stroke="#facc15" stroke-width="4"/><circle cx="172" cy="120" r="8" fill="#e6edf3"/><text x="180.5" y="104.0" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">75%: a tie</text><text x="362" y="140.0" font-size="15" text-anchor="end" fill="#6aaeff">2025: 4.00</text><text x="80" y="44" font-size="15" text-anchor="start" fill="#fb8b8b">worse</text><text x="235" y="188.0" font-size="15" text-anchor="end" fill="#34d399">better</text><text x="60.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60%</text><text x="135.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">70%</text><text x="210.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">80%</text><text x="285.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><text x="360.0" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="210" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">share of 2026 loss already reported</text><text x="52" y="65.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="52" y="185.0" font-size="15" text-anchor="end" fill="#a9b7c6">3</text></svg>
```

## Date of scam and date of complaint tell different stories
The British report found fraud falling while the banks' association was publishing a rise in claims. Both were right. The evaluation arranged scams by **the date they happened**; the association, by **the date the case was closed** [@frontier2026, p. 9]. When scams fall and old cases keep arriving, the first line drops and the second climbs.

Write the date into the indicator's name: "loss by transaction date", "complaints by opening date", "cases by closing date". They are three series. Adding them, or swapping one for another halfway through the chart, is a very common mistake and a hard one to find afterwards.

## Sampling released payments to estimate what got through takes many people
There is an honest way out of the asymmetry: draw some **released** payments at random and investigate them. It does not depend on disputes. The difficulty lies in the sum. Under the loose threshold, 250 frauds get through among 999 thousand released payments, or 0.025%.

A sample of 10 thousand would find 2.5 frauds on average. The chance of finding none is $e^{-2.5} = 8\%$, and the team would celebrate. For a relative margin of error of about 20%, some 25 cases are needed, since the relative error of a rare count is close to $1/\sqrt{25}$. That calls for 100 thousand payments investigated.

A plain draw seldom fits. The workable route is to sample **more** where the score sits right below the threshold and **less** where it is tiny, keeping the probability of each draw so as to correct the total. Each case counts as the inverse of the chance it had of being picked. Without that probability on record, the sample becomes an anecdote.

## The model's score needs one plain test
The cost threshold works only if the score is a real probability. The test fits in a spreadsheet. Split the payments into score bands, wait for them to mature and compare what was promised with what happened. The numbers below are invented.

| Score band | Payments | Fraud promised | Fraud observed |
|---|---|---|---|
| 0% to 1% | 990,000 | 0.02% | 0.02% |
| 1% to 5% | 7,000 | 3% | 1% |
| 5% to 20% | 2,500 | 10% | 5% |
| Above 20% | 500 | 40% | 34% |

The model ranks well: each band has more fraud than the one before. And it exaggerates in the middle of the scale. A bank that holds everything scored above 4.8% believes it is at the break-even line, and in the 5% to 20% band it is right on top of it, without the slack it imagined. The correction is to translate the score through the observed table and to repeat the test every month. A good score in January does not guarantee one in June, because the pattern changes.

Notice what the table does **not** show. Payments held and then cancelled by the person become neither fraud nor honest. If they are thrown away, the observed column is skewed. Count them on a separate line, and ring a sample of those people.

## Who the fraud system learns to see
Analyst feedback covers only what the system already found suspicious. Dal Pozzolo's group draws attention to this: the samples that come back fast are biased by the selection itself, and a model that learns only from them learns what it already knew [@dalpozzolo2018, p. 1]. Fraud changes, and the system keeps looking where it used to look.

Brazilian research follows the same difficulty. Rafael Cristovão, in a master's dissertation at the University of São Paulo in São Carlos, worked with card transactions from a Brazilian online shop. Updating the model in weekly batches cut the cost of chargebacks by up to 30% in periods when the fraud pattern was changing [@cristovao2023]. Alex Cerqueira Pinto, in a doctoral thesis at the University of Brasília, reviewed the literature and listed the obstacles that recur: rare frauds, real-time response, explaining decisions and scarce data with a confirmed label [@pinto2025]. The last item is the first line of the sheet, seen from inside the laboratory.

How to divide the time budget of a score within authorisation is covered in [aula:fraudelinha].

## Attempts and people give opposite answers about completion
The question "does the person finish?" has a trap of its own on bad days. Suppose that each payment attempt works half the time and that each person tries up to three times. Out of a thousand people, 500 succeed at once. Of the other 500, 250 succeed the second time. Of the 250 left, 125 the third time. In the end, 875 paid and 125 gave up.

Counting people, completion is 87.5%. Counting attempts, there were $1000 + 500 + 250 = 1{,}750$, with 875 successes: 50%. The systems dashboard shows a disaster, the product dashboard shows a weak day, and both read the same record. There remain the 375 people who paid after repeating. Some of them may have paid **twice**, thinking the first attempt had failed. The regulator recorded duplicated payments of this kind in the TSB case, told further on [@fcatsb2022, p. 19].

Show all three numbers: people who succeeded, attempts that worked and people who had to repeat. Choosing the denominator in a journey with several steps is the heart of [aula:canaldigital].

## The screen explains, and the person may not decide better
Between the alert and the decision sits an analyst with little time. It is common to suppose that showing the model's reasons helps. Kasun Amarasinghe and colleagues tested this with three fraud professionals and real e-commerce transactions, 500 in each condition.

| What the person saw | Average time | False alarms | Revenue lost to errors |
|---|---|---|---|
| Data only | 79 s | 18.7% | 9.5% |
| Data and model score | 51 s | 12.0% | 8.9% |
| Data, score and explanation (LIME) | 58 s | 8.0% | 11.6% |
| Data, score and random explanation | 56 s | 10.0% | 9.0% |

With the score, people decided almost half a minute faster and blocked fewer honest buyers. The explanation did not improve the measure that matters to the business, and the **random** explanation did about as well as the real ones [@amarasinghe2022, p. 9-10]. Look at the LIME row: it has the lowest false alarm rate and the highest loss. If the dashboard showed only the third column, it would win.

Three people are far too few to generalise, and one of the institutions had a stake in the subject: the fraud prevention company Feedzai supplied context and authors. The study's value lies in its design. It measures the outcome of the work, not whether the person liked the screen.

## What the rule asks for when it speaks of continuity
The fourth question, "does the service come back?", has a text. Article 20 of Resolution 4,557 requires an impact analysis that identifies critical processes, strategies, plans with **estimated times** for restart and recovery, communication actions, and tests at suitable intervals. The policy has to consider third-party services where relevant, and management reports include the test results [@bcb4557].

Read the words. The rule speaks of an estimated time **and** of a test. A dashboard that shows only the plan's time shows a promise. The number measured in a test is another column. Besides, communication appears inside the plan, not as another department's task. Comparing the target with the measurement is the subject of [aula:riscooper], and choosing the critical processes, of [aula:bia].

## One sheet that puts the four questions on the same page
Here is a filled-in template for Banco Alameda. The numbers are invented. Notice what is usually missing: the maturity, who suffers, what gets worse if someone forces the measure, and, in the second column, the date used for counting.

| Question | Measure | Value | Maturity | Who suffers | If forced, this worsens |
|---|---|---|---|---|---|
| Finishes? | Payments completed per person who tried | 96.1% | Same day | Those who gave up | Fraud, if screens are removed |
| Arrives? | Share within the deadline, by hour of day | 99.4% | Same day | Those who paid at the peak | Rushed reviews |
| Fraud stopped? | Loss per 10 thousand, by transaction date | 3.1 | 62% reported | Victims | Honest people held |
| Fraud stopped? | Honest people held per day | 1,640 | Within 7 days | Those left waiting | Fraud that gets through |
| Comes back? | Time until the call centre returned to normal, last test | 5 h 40 | March test | Those who rely on the telephone | Cost of spare capacity |

Fraud takes up two rows, always together. Neither leaves the dashboard without the other. The continuity row measures when the **customer** was being served again, not when the server came on. To present this to a board with an owner and an action, see [aula:execpainel].

# quebre
## TSB, 2018: one channel fell and took the others with it
In April 2018, the British bank TSB changed platform over a weekend. It had about 5.2 million customers. The data reached its destination in good order, and the services did not. Two regulators published the reconstruction in 2022, along with fines that totalled 48.65 million pounds [@fcatsb2022; @pratsb2022]. What follows comes from those documents and from the bank's annual report.

**Monday, 23 April.** There were some 900 thousand login attempts. On the website, about 10% worked. In the app, success climbed from 65% to 80% over the day. Among those who got in, 48% of payment attempts failed in the app and 59% on the website [@fcatsb2022, p. 15].

**People rang.** By 2 pm there had been 69 thousand calls. The bank had prepared for up to 50% more than usual. A configuration error left about a quarter of the lines available. Many calls never even reached the automated service. Those that did waited about 90 minutes, and 70% gave up [@fcatsb2022, p. 15-16].

**People went to the branch.** There, the card reader, the printing and the cash deposit machines were failing. Long queues formed [@fcatsb2022, p. 16].

The regulator uses the phrase "cascade effect" [@fcatsb2022, p. 3]. Return to normal was declared on 10 December, almost eight months later. Between April 2018 and April 2019, there were 225,492 complaints and 32.7 million pounds in redress [@fcatsb2022, p. 18-19].

Now read the bank's own sum. The 2018 report adds up 330.2 million pounds linked to the disruption. They include 122.4 million on extra staff and advice, 107.3 million on redress and associated costs, 33.5 million in income the bank waived and **49.1 million in fraud and operational losses** [@tsbara2018, p. 11]. The report does not say how much of that last item is fraud. Even so, it answers the lesson's question: continuity and fraud appear in the same account, produced by the same weekend.

```svg alt="Four boxes in steps: app and online with 48% and 59% of payments failing; telephone with a 90-minute wait and 70% giving up; branch with failing equipment; months later, 225,492 complaints" legenda="Follow it from top to bottom. Each door received the people the last one had failed, and all three depended on the same change. Data for 23 April 2018, except the last box."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="20" y="12" width="318" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="179" y="34" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">App and online</text><text x="179" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">48% and 59% of payments fail</text><path d="M60 65V80" stroke="#94a3b8" stroke-width="2.5"/><path d="M60 88l-6 -10h12z" fill="#94a3b8"/><rect x="34" y="88" width="318" height="52" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="193" y="110" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Telephone</text><text x="193" y="130" font-size="15" text-anchor="middle" fill="#e6edf3">90 min wait, 70% give up</text><path d="M74 141V156" stroke="#94a3b8" stroke-width="2.5"/><path d="M74 164l-6 -10h12z" fill="#94a3b8"/><rect x="48" y="164" width="318" height="52" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="207" y="186" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Branch</text><text x="207" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">reader, printer and till fail</text><path d="M88 217V232" stroke="#94a3b8" stroke-width="2.5"/><path d="M88 240l-6 -10h12z" fill="#94a3b8"/><rect x="62" y="240" width="318" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="221" y="262" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Months later</text><text x="221" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">225,492 complaints</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M34 30L48 106L62 182L76 258"/></circle></svg>
```

## The tests existed, and measured something else
The temptation is to conclude that testing was missing. The documents tell something more useful. TSB built two data centres to work at the same time. The plan was to test both together. Weeks before, it was accepted that only one would be tested, so as not to disturb services already live. The decision was taken outside formal governance, was not documented and was not escalated [@pratsb2022, p. 6].

The final test report said the real result should be **better**, because the test had used half the capacity [@pratsb2022, p. 59]. The fault lay in how the two were configured together: a person came in through one centre, and the next step landed in the other, which did not know them [@pratsb2022, p. 55]. More capacity did not help. It was the combination that broke.

The crisis exercise carries the same lesson. The bank simulated a serious failure, likened to multiple organ failure. The simulation assumed a solution within a few days, and the playbooks covered 48 hours. The central supplier did not take an active part [@fcatsb2022, p. 87-88]. None of the customer service playbooks dealt with vulnerable customers. Work to find them began four days after the migration [@fcatsb2022, p. 89].

A recovery time measured in a test is therefore worth what the test included. Ask three things of any such number: was it the real configuration? Were the suppliers there? Did anyone measure when the most fragile customer was served?

## Who is served first has to be written down beforehand
In a crisis, a first come, first served queue looks fair. It favours those with the time, battery and patience to wait 90 minutes. TSB showed that deciding this on the fourth day is late. A minimal script, suggested by this lesson, fits on half a page and answers four things:

1. **Which requests cannot wait.** Blocking an account under attack, drawing a benefit, paying for medicine, receiving wages. Choose by the harm of waiting a day, not by the value of the account.
2. **How a person says so without speaking to anyone.** An option on the first menu of the automated service, a code by text message, a marked counter in the branch.
3. **Who can grant an exception on the spot**, up to what amount, and what they record. Without this, every exception goes upstairs, and the queue goes with it.
4. **What the bank will say when it does not know how long.** TSB had messages written as if the problem were already solved [@fcatsb2022, p. 88]. Prepare the sentence for someone who has not solved it yet. Its content is the subject of [aula:primeirahora].

A separate line for scams needs care: in the confusion, it is the one most attractive to anybody pretending to be the bank. Publish the number where people already trust it, such as the back of the card.

::: debate Whose story is this?
The documents come from regulators who were imposing a fine, and the bank accepted a settlement. The text has an interest in showing management failures. TSB also commissioned an independent review, which this lesson could not open. The system was built by a company in the parent group, which seldom appears with a voice of its own. The figures for logins and calls are bank records quoted by the regulator, and deserve more trust than the judgements about intention.
:::

## Tesco Bank, 2016: the defence against fraud brought down the channel
At TSB, the failure of the service opened the way to losses. At Tesco Bank, two years earlier, the path ran the other way. The British regulator published the reconstruction hour by hour.

The attack began at 2 am on a Saturday, with 579 purchase attempts made using card numbers generated by a program. At 4 am, the fraud system worked: it sent messages asking customers to ring. Customers rang. **The calls filled the fraud prevention line** [@fcatesco2018, p. 1, 10].

The team on duty wrote to a mailbox that nobody read at weekends. The procedure said to telephone. It took 21 hours to reach the people who wrote the rules. Twenty-eight public messages on a social network complained about fraud and waiting times after the bank had stopped watching that account [@fcatesco2018, p. 10-11].

The first blocking rule came out wrong: it used a currency code in place of a country code. Nobody followed its effect, and the mistake appeared only hours later. At one peak there were 80 thousand attempts, with about 90% blocked [@fcatesco2018, p. 2]. Blocking nine in every ten still left thousands of attempts for the next rules to deal with.

To stop the bleeding, management suspended online and contactless purchases on every debit card. The suspension lasted a little over 13 hours. Some customers had blocked cards until the Wednesday [@fcatesco2018, p. 2, 12]. The fraudsters took 2.26 million pounds in 48 hours. The fine was 16.4 million.

Put the four questions to the case. **Coverage** was high. The **queue** on the fraud line was the first system to fall. **Continuity** was sacrificed to contain **fraud**. And honest online and contactless purchases went to zero for half a day. No dashboard with a single question would tell this story.

The detail most useful to your own operation is small. The fraud system had the capacity to warn thousands of people within minutes and no link to the capacity to serve them. Every alert that asks for human action is an order placed with the call centre. Treat the number of messages per hour as a limit of the channel, with the same care given to requests per second.

## Making the bank pay changed the bank, and some fraud changed place
Who should bear a scam in which the victim authorised the payment? Since October 2024, in the United Kingdom, banks have reimbursed most of these cases, and whoever **received** the money splits the cost evenly with whoever sent it. The regulator commissioned an evaluation, published in July 2026.

The value of scams fell by about 21% compared with 2023, or 73 million pounds a year. The share returned to victims rose from 54% to 65%. Banks spent between 44 and 56 million more a year on prevention and handling. The balance is between 17 and 29 million positive [@frontier2026, p. 8-11].

The evaluation did not stop there, and that is what makes it useful. International scams, outside the rule, grew by 39 million. If all of that rise were flight caused by the policy, and if a further benefit of 18 million not yet observed is added, the balance runs from **4 million negative to 8 million positive** [@frontier2026, p. 11]. The authors think a positive balance likely, because fraud would have grown without the rule. That is an argument, not a measurement.

There was a fear that people would become careless knowing they would be reimbursed. The evaluation found no evidence of it; only 24% of people knew about the rule [@frontier2026, p. 40]. Nor did it find a fall in the use of payments. It did find more friction for higher-risk payments and customers [@frontier2026, p. 47].

::: limite The rule reached everyone at the same time
Without a group of banks outside the rule, there is no clean comparison. The authors themselves say that they cannot measure the effect while isolating other factors, and that the period is one year [@frontier2026, p. 6-7]. The fall was larger at institutions that started from higher rates. That fits the incentive, and it also fits the common tendency of extreme values to return towards the average. The second reading belongs to this lesson.
:::

The history of the chip card offers a longer case. In many countries, the chip made in-person fraud harder, and fraud in remote purchases grew soon after. Fumiko Hayashi, of the Federal Reserve Bank of Kansas City, shows that in the United States the leap did not happen; the rate rose gradually between 2011 and 2021. She raises the hypothesis that, by 2015, online purchases were already large enough for the industry to have built defences [@hayashi2025, p. 2-4]. Displacement is frequent, and it is not a law. The study also shows where the bill goes: on the most used card networks, issuers' losses stayed stable, and merchants' rose from 10 to 13.4 hundredths of a percentage point [@hayashi2025, p. 4]. A bank looking only at its own loss would say that nothing had changed.

Both cases teach distrust of the indicator's border. A fraud measure that covers only some of the paths improves when fraud improves **and** when it crosses the border. Put the fraud left outside next to it, even if the measure is worse.

## What happens to the person after the scam is also operations
Sriram Somanchi, Vamsi Kanuri and Rahul Telang followed customers of a bank in the United States. Those who suffered fraud and received a resolution **without** naming who was responsible left the bank at a rate about 41% higher than those who never suffered fraud (95% interval: 24% to 57%). When the resolution did name the culprit, the rate was 62% **lower** (31% to 94%) [@somanchi2025].

The second result is surprising, and calls for caution. The bank identifies the culprit in cases that differ from those left unanswered, and those cases may have different customers. The paper's abstract speaks of association, complemented by an experiment. A question remains for the sheet: does the 800 include the person who closes the account? And the 40?

## Who pays for other people's safety
The honest customer held appears in the case as a number: 2,600. The average hides repetition. If they are 2,600 different people each day, the inconvenience is spread out. If they are always the same 5 thousand taking turns, there is a group that **lives** in the queue.

The usual risk signals have a social address. A device changed often, a recent account, irregular income, payments to many people, access through a public network. Someone who makes deliveries, sells on the street or shares a telephone with the family may light up all of them without doing anything wrong. The list belongs to this lesson, not to a study. In this search, the lesson did not find a public Brazilian measure of how held Pix payments are distributed by income or region. What can be done is to measure at home.

Three questions to begin with:

1. **Repetition.** Of every hundred honest holds, how many are of people already held that month?
2. **Distribution.** Among honest people, does the chance of being held vary with account age, region, age or type of device?
3. **Exit.** Does an honest person who was held have a way to prove it once and not repeat the proof?

The other side pays too. People who fall for a scam often hear that they "authorised it". The word describes the click and turns into a judgement. The British evaluation includes shame and anxiety among the harms that never show up in money [@frontier2026, p. 10]. Someone who feels ashamed may report late or not at all, and the count comes out smaller. If so, an operation that blames the person worsens its own data. That last step is this lesson's inference.

::: limite This is not legal advice
Who answers for the loss from a scam in Brazil depends on the facts, the contract, the Consumer Protection Code and the view of the courts, which look at each case. For a real situation, seek the consumer protection agency (*Procon*), the public defender's office or a lawyer.
:::

# agora
## Exercises with solutions
::: exercicio 1. The sentence that changed its meaning
A report says: "Our fraud system is 90% accurate". In a million payments there were 500 frauds; the system produced 9,000 alerts and caught 450 frauds. Which measure is 90%? What is the precision? Rewrite the sentence.
:::

::: solucao
Coverage is $450/500 = 90\%$. Precision is $450/9000 = 5\%$. A possible sentence: "We caught 90% of the frauds known to date. One alert in 20 was fraud, and 8,550 honest people waited." The phrase "known to date" is part of the answer, because the total of frauds may still grow.
:::

::: exercicio 2. Stop or carry on
A third threshold, **very strict**, would produce 8,000 alerts a day and catch 450 frauds. Use 800 and 40. Compare it with the strict one by the addition and by the total cost. Then say why the average precision of 5.6% does not settle the matter.
:::

::: solucao
The addition has 5,000 alerts and 50 frauds: precision of 1%, below the 4.8% threshold. It does not pay. In total: 50 frauds get through, or 40,000; 7,550 honest people are held, or 302,000. Sum: 342,000, against 184,000 for the strict one.

The average precision, 5.6%, is **above** the threshold and would suggest accepting. It mixes the good alerts already obtained with the bad ones being bought. The decision is about the last 5,000.
:::

::: exercicio 3. The maturity that flips the headline
In the first half of the year, losses of 5.0 million out of 10 billion, a closed series. In the second, 4.2 million out of 12 billion, with reports still arriving. At what maturity does the sentence "the rate fell" stop being safe? If historically 80% of the value has appeared by this date, what do you write?
:::

::: solucao
The first half's rate is 5 per 10 thousand. The same rate on 12 billion would give 6.0 million. So $m = 4.2/6.0 = 70\%$. With maturity below 70%, the rate would have risen.

At 80%, the estimated final loss is $4.2/0.8 = 5.25$ million, or 4.4 per 10 thousand. Sentence: "We estimate 4.4 per 10 thousand, against 5.0. The estimate assumes that reports arrive at the same pace as before. If only 70% has appeared, there was no fall." The sentence gives the number, the assumption and the point at which it fails.
:::

::: exercicio 4. Prove the price of a single threshold
Two groups of customers have calibrated fraud probabilities. In group A, a held customer costs $c_A$; in group B, $c_B > c_A$, because B has no other means of payment. The loss from fraud is $L$ in both. Show that a single threshold $t$ for both never costs less than two optimal thresholds, and say when they tie.
:::

::: solucao
The total cost is the sum of the groups' costs. The cost of group $i$ depends only on the threshold applied to it, $C_i(t_i)$. Let $t_i^*$ be a threshold that minimises $C_i$. For any $t$, $C_A(t) \ge C_A(t_A^*)$ and $C_B(t) \ge C_B(t_B^*)$. Adding them, $C_A(t) + C_B(t) \ge C_A(t_A^*) + C_B(t_B^*)$.

They tie when some $t$ minimises both at once. By Elkan's rule, $t_i^* = c_i/(L+c_i)$, increasing in $c_i$. So $t_B^* > t_A^*$. The tie occurs if no payment has a probability between the two thresholds, because then any value in that interval produces the same decisions.

The proof does not authorise using any personal characteristic to form groups. It shows that unequal harm justifies unequal care. Which groups are legitimate is a matter of law and ethics, and depends on who is consulted.
:::

## A qualifying case
::: exercicio 5. The quarter in which everything improved except the people
Banco Alameda, fictional, adopted the risk-based rule in July. The board wants to extend it to all card payments. You have these facts:

1. Fraud loss on Pix, by transaction date, fell from 3.8 to 2.9 per 10 thousand between the second and third quarters. For the third quarter, 62% of the value has usually been reported by this date.
2. Fraud on payment slips, measured by complaint date, rose 30%.
3. Honest people held fell from 2,600 to 1,640 a day. Of these, 41% had already been held in the same month; before, it was 18%.
4. The review queue met its deadline in 98% of cases. On the fifth working day, in 81%.
5. The call centre received 12% more calls, and staff classified them as "question about the app".
6. August's recovery test took 50 minutes. The supplier of the risk analysis did not take part.
7. July also brought the dispute button inside the app.
8. The head of prevention receives a bonus for the fall in Pix fraud.

Write a one-page opinion: did the rule work? Do you extend it? What is still unknown? There is more than one defensible answer.
:::

::: solucao
**What the facts do not support.** The headline fall. If the second quarter is closed, 2.9 at 62% maturity becomes $2.9/0.62 = 4.7$, worse than 3.8. But the new button may have sped up reports, in which case the real maturity is above 62%. The turning point is $2.9/3.8 = 76\%$. Nobody yet knows whether there was a fall.

**What suggests displacement.** Fact 2 is compatible with flight to payment slips. It uses the complaint date, and fact 1 uses the transaction date. One cannot be subtracted from the other. Rebuilding the payment slip series by transaction date is work for days, not months.

**What got worse without showing.** Fact 3 has two halves. Fewer honest people a day, and repetition more than doubled. The "outside the pattern" rule may always mark people whose lives are irregular. Repeated holds rose from $2600 \times 0.18 = 468$ to $1640 \times 0.41 = 672$ a day, in absolute numbers.

**What the average hides.** Fact 4: the fifth working day is when many people are paid. Fact 5: the name of the category erases the cause. Listening to fifty calls settles the doubt in an afternoon.

**What was not tested.** Fact 6 measures the recovery of a system with one of its parts missing. The 50 minutes cannot go on the dashboard without that note.

**Two defensible answers.** (a) *Do not extend now*: keep it on Pix, rebuild the series, create a way out for those held repeatedly, and decide in 60 days. (b) *Extend as an experiment*: apply it to a random share of cards, with the old rule on the rest, measure matured loss, repetition and calls, and define beforehand what would stop it. The second learns more and exposes more people; it needs a limit on harm and a notice. Extending to everyone now cannot be defended with these data.

**The conflict.** Fact 8 does not prove bad faith. It calls for the measure that decides the extension to be calculated by another team, and for repetition to enter the same bonus, or for the bonus to go.
:::

| Marking criterion | Weight | What is expected |
|---|---|---|
| Maturity | 25% | Works out 4.7 and the 76% point, and recognises the button's effect |
| Border and dates | 20% | Does not add series with different dates; treats displacement as a hypothesis |
| People | 20% | Finds the repetition and proposes a way out for those held again |
| Operation | 15% | Sees the fifth-day peak and the incomplete test |
| Decision | 20% | Chooses, says what would change the answer and deals with the incentive |

## A research project that fits in a semester
**Question.** Are holds on honest payments concentrated on the same people, and does the concentration fall when there is a way to prove it once only?

**Method.** With a partner bank or cooperative, six months of anonymised data. First, describe the concentration: what share of honest holds belongs to the 10% of customers held most? Compare it with what chance alone would produce if every payment had the same probability. Then offer the "single proof" to a random share of those held twice, and follow new holds, fraud matured at 90 days and abandonment of the channel.

**Size.** If 41% are held again within a month and the change brings that down to 33%, about 570 people are needed in each group to detect the difference with 80% power and 5% error. The sum uses the usual formula for two proportions.

**Threats.** "Honest" means "not disputed so far", and some may be undiscovered fraud. Those who agree to take part may be different. The partner may want to publish only a good result: agree on publication beforehand. A random draw that touches people's protection requires ethical review and a loss limit that stops the study.

# lembrar
## What is really under discussion
::: debate Measure by channel or by person?
**For the channel.** Each channel has a team, a budget and a system. A measure per channel has an owner and can be improved tomorrow.

**For the person.** Campbell and Frei show cost growing outside the channel adopted [@campbell2010, p. 16-17]. At TSB, the app brought down the telephone, and the telephone filled the branch [@fcatsb2022, p. 3]. A measure per channel sees neither.

**When each is right.** To run the day, the measure per channel. To decide on investment, close a door or judge the result, the measure per person and per request: "did those who needed to pay manage it, by any path, and with how much effort?". The difficulty is technical and legal. Records from different channels have to be linked to the same person, with a stated purpose and restricted access.
:::

::: debate Do those who pay take better care?
**For.** After British banks began to bear authorised scams, fraud fell most where it was highest, and institutions named reimbursement as a reason to invest [@frontier2026, p. 8].

**Against.** Scams often begin on a social network, in an advertisement or by telephone. People interviewed for the evaluation said the rule may miss its target by leaving out those at the origin [@frontier2026, p. 12]. And Anderson's group, looking at digital crime as a whole, argues for spending less on anticipation and more on response, including investigation and punishment [@anderson2019, p. 1].

**What separates the two.** The short answer depends on who can act at the lowest cost. The long answer includes who carries the harm while the companies argue.
:::

::: debate Is friction a defect or a protection?
Product teams learn to remove screens. Regulators order waiting: 24 hours to raise a limit, a night ceiling [@bcb142]. The experiment by Akesson and colleagues shows that the kind matters more than the quantity: the button to postpone did more than the warning, and the ill-timed warning got in the way of people paying correctly [@akesson2023, p. 2-3, 12]. The productive question stops being "how many screens?" and becomes "for whom, at what moment, with what way out?". How to measure the friction of a journey is the subject of [aula:canaldigital].
:::

## Open problems, and how to attack each one
::: aberto What does an honest person held cost?
The cost that decides the case is the least measured. **How to investigate.** Near the threshold, payments with almost equal scores receive opposite treatment: one goes through, the other is held. Comparing what those people do in the following months, such as using the channel less or leaving the bank, comes close to a random draw. **Data.** Scores, decisions and activity for six months. **Threat.** If analysts or fraudsters know the threshold, the two sides of the line stop being alike.
:::

::: aberto Does a repeated false alarm teach people to ignore?
Axelsson stated as a belief that alarms nearly always false lead people to switch off their attention [@axelsson2000, p. 193]. Akesson's experiment measured wear in warnings to the **customer**, within one session [@akesson2023, p. 2]. In this search, we did not find a measurement over months with bank analysts. **How to investigate.** Insert known cases in different proportions, with prior notice to the team, and measure detection. **Threat.** The team knows cases have been planted and pays more attention. Amarasinghe's study had three participants [@amarasinghe2022], and the size of the team will be the main obstacle here too.
:::

::: aberto Did the fraud vanish or cross the road?
The authors of the British evaluation say they cannot estimate how much of the rise outside the rule was caused by it [@frontier2026, p. 42]. **How to investigate.** Use changes that reach one means of payment at a time and follow the others, by transaction date, with equal periods to mature. **Data.** Fraud by means, amount and type, from several institutions. **Threat.** Trends specific to each means, and rules that change together.
:::

::: aberto Whose channel is it?
Studies of branch closures and attacks measure credit, deposits and transactions. What is missing is following people. **How to investigate.** Interview residents of municipalities that lost their branch, including those who do not use a smartphone, and combine that with the time spent and the money paid to others to solve what used to be one counter. **Threat.** Those who have moved away or given up do not appear in the sample.
:::

## What to do on Monday
1. **Bring precision and coverage into every conversation about fraud**, each by its name. If someone says only "80% accurate", ask: of the alerts or of the frauds?
2. **Ask for the addition.** Before tightening a threshold, how many more alerts and how many more frauds? Divide one by the other.
3. **Write the maturity beside the loss.** "62% of what usually appears has appeared."
4. **Count repetition.** Of every hundred honest people held, how many had already been held this month?
5. **Compare messages and lines.** How many warnings an hour can the fraud system send? How many calls an hour does the call centre handle?
6. **Ask what was left out of the last recovery test.** Supplier, real configuration, peak hour, service to those who depend on it most.
7. **Change the bonus target** if it rewards only one of the four questions.

**When not to use this sum.** When the decision is a legal duty, the sum does not replace it. When the harm may be irreparable, an average in money hides the case nobody accepts. And when the costs were chosen to produce the desired result, the sheet lends only an appearance of rigour.

## What would change this lesson's conclusion
The lesson holds that the four questions need to be read together, because each gain may come out of another. Three findings would weaken it. If a new signal separated scams from honest payments almost without error, the conflict between fraud and completion would shrink. If the cost of holding an honest person proved negligible in well-designed studies, strict thresholds would win nearly every time. And if channels really did replace one another one for one, measuring each separately would be enough. The evidence gathered here points against the third hypothesis and leaves the first two open.
