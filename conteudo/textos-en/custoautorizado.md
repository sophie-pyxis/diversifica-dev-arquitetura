# ideia
## Authorising a recurring cost means granting a right with a term
In the first pass, Zuleica refused one request for having no owner and held another for adding up to too much. Both decisions look like bookkeeping. Beneath them lies an older question: when someone receives permission to use something that costs money, does the permission **end by itself**, or does it **have to be taken away**?

Three fields of knowledge answered, without talking to one another.

**Computing.** In 1989, Cary Gray and David Cheriton needed several computers to keep copies of a file without one broken machine holding up all the others. The solution was to give each one a *lease*: a contract that grants specific rights for a limited period [@gray1989, p. 202]. Whoever wants to carry on renews. Whoever has vanished loses the right when the time runs out, and nobody has to go after them. The idea now supports a good part of distributed systems.

**Public law.** Since the 1970s, many states in the United States have passed laws under which a body ceases to exist on a date, unless the legislature votes to keep it [@quandt2026]. The name is a *sunset* clause. Brazil chose another road, which appears in the "Line by line" part.

**Behavioural economics.** Researchers watched what people do when a contract renews by itself. The short answer: they stay. It appears in "Predict", with numbers.

::: definicao Authorised recurring cost, for this lesson
A right to spend that is born with five parts: **purpose**, **total until the end**, **owner**, **date** and **way of ending**. While all five stand, the spending is legitimate. When one is missing, the authorisation has expired, even if the charge goes on.
:::

The definition is the lesson's own. Notice the last sentence. It separates two things that the bill mixes: *being charged* and *being authorised*. A forgotten service is charged every month and is authorised by nobody.

## The monthly amount is a price; what gets authorised is a commitment
Davi looked at 90 a month. Baobab's rule looks at 1,080. Both numbers are right, and they answer different questions. When there is no end date, the second question seems to have no answer. It has one.

Let $m$ be the monthly cost and $i$ the return the money would have per month in another use. A payment that never ends is worth today

$$ \sum_{t \ge 1} \frac{m}{(1+i)^t} = \frac{m}{i} $$

With $i = 1\%$ a month, an assumed value, 90 a month for ever is equivalent to **9,000 today**. That is the size of what gets signed when someone writes "it is only ninety". Twelve months, by the same sum, are worth 1,013. The difference between the two signatures is almost nine times, and the form shows the same number in both. The calculation of money over time is in [aula:vpl].

Nobody believes the photo archive will last for ever. The point is another. **A request with no date hands to the future the task of deciding when to stop**, and the person signing does not see the price of that transfer.

## Four ways for a cost to end
Every recurring cost ends in one of these ways. The request should say which.

| End | Who acts | Example at Baobab | Risk |
|---|---|---|---|
| **natural** | nobody: the reason disappears | the fair ends | the reason ends and the charge does not |
| **by term** | nobody: the right expires | search trial, two months | stopping something still useful |
| **by review** | someone looks and decides | photo archive | the review becomes a rubber stamp |
| **by discovery** | someone stumbles on the bill | a service nobody recognises | months or years paid |

The fourth row is the most common where nobody chose one of the others. It is also the only one that depends on luck.

## The provisional levy that lasted eleven years, and ended because it needed a vote
Brazil has a famous example, on the revenue side. In 1997 a levy on bank transactions began to be charged. The first word in its name was **provisional**. The CPMF was extended several times and stayed in force for eleven years. In 2007 the lower house approved extending it until 2011, and the Senate defeated the proposal. In that last year it had raised 37.2 billion reais [@senadocpmf].

The lesson does not discuss whether the tax was a good one. What matters is the mechanism. At each extension there was more budget resting on the money, and so more people to defend the next one. **The provisional creates its own reasons to continue.** And it ended because the rule required a positive act: without enough votes, the charge stopped. Had the default been the other way round, with a vote needed to *end* it, the same ballot would have kept it.

Bring this to the search trial. Over twelve months, someone connected a report to it, and someone else mentioned the service in a presentation. None of those uses was in the request. All of them will appear as arguments on the day someone talks about switching it off.

## What this lesson does not do
**Who may approve up to what amount** is the level of authority, the subject of [aula:alcada]. **Ending a whole initiative**, with people and attachment, is in [aula:matar]. **Forcing the date in code**, so that nothing is born without it, is [aula:custocodigo]. **The rhythm** of alerts and meetings is [aula:operarcusto]. **A one-year commitment in exchange for a discount** is the opposite of what is done here, because it buys permanence; it is in [aula:compromisso]. And **leaving a supplier** has a plan of its own in [aula:saida].

Here the subject is smaller and more frequent: the medium-sized request that someone approves in two minutes, and that will cost money, or not, for years.

# imagine
## Where the scaffolding gets it right
The scaffolding shows the asymmetry that makes this lesson exist. **Putting it up is an occasion; nobody is waiting for it to come down.** On the day it goes up there is an ugly wall, a painter with folded arms and a family watching. On the day the scaffolding stops being useful, nothing happens. The wall looks lovely. The sign that it is time to act is the absence of a problem.

It is right about the price too. One day's hire looks small beside the cost of the painting, and so nobody discusses it.

## Where it misleads
**Scaffolding gets in the way.** It blocks the window, and one day someone complains. A forgotten server takes up no space in the living room. The cloud removed the last warning that the physical world used to give for free.

**There is only one scaffold.** A small association has thirty things switched on, and a medium-sized company has thousands. Nobody keeps that list in their head.

**Returning the scaffolding does not bring the house down.** Stopping one service may bring down another that depended on it without anyone knowing. The fear of breaking something explains a good deal of the forgetting that looks like carelessness.

**The scaffolding firm would call.** It needs the poles back so that it can hire them to somebody else. The cloud provider has capacity to spare and no commercial reason to ring.

# preveja
## How long people pay after something has stopped being useful
Zuleica's sheet asks Mei to answer for the last day. The natural prediction is that she will remember. What is known about this comes from personal subscriptions, where the question was measured with care.

Stefano DellaVigna and Ulrike Malmendier followed 7,752 people at three health clubs in the United States, for three years. Those who paid by the month could leave whenever they liked. Between the last visit and the cancellation, **2.31 full months** went by on average, with 187 dollars paid in between. For one person in five, it was at least four months [@dellavigna2006, p. 708]. And the surprise that gives the case its fame: those who signed up by the month were 17% more likely to carry on after a year than those who signed for a year [@dellavigna2006, p. 694]. The freedom to leave at any moment became, in practice, the absence of a moment to leave.

The second study found an experiment hidden in the card system. When a card expires, the subscription stops unless the person types in the new number. It is a renewal that requires action, and it happens by chance. Liran Einav, Ben Klopack and Neale Mahoney examined ten subscription services. In the month of the card change, **cancellations shot up** [@einav2025, p. 1]. The reading: many people no longer wanted the service, and only needed a reason to think about it.

They estimated the chance of a person paying attention to the subscription in any given month. It ran from 0.04 to 0.50, depending on the service [@einav2025, p. 2]. Translate that into time. If the chance per month is $\lambda$, the average wait until someone notices is $1/\lambda$.

| Chance of noticing in the month, $\lambda$ | Months until noticing, on average | Trial at 300 a month, paid while unused |
|---|---|---|
| 0.50 | 2 | 600 |
| 0.25 | 4 | 1,200 |
| 0.10 | 10 | 3,000 |
| 0.04 | 25 | 7,500 |

```svg alt="Four horizontal bars with the months paid until someone notices: 2 months when the chance of noticing is 50%, 4 with 25%, 10 with 10% and 25 with 4%" legenda="Compare the lengths, not the percentages. Each bar is the average wait until someone notices that the service is no longer useful. The sum comes from a model; the limits of 4% and 50% come from the subscription study."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">chance of noticing in a month</text><text x="58" y="66" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">50%</text><rect x="70" y="44" width="18" height="30" rx="4" fill="#34d399"/><text x="96" y="65" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 months</text><text x="58" y="112" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">25%</text><rect x="70" y="90" width="36" height="30" rx="4" fill="#6aaeff"/><text x="114" y="111" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 months</text><text x="58" y="158" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">10%</text><rect x="70" y="136" width="90" height="30" rx="4" fill="#facc15"/><text x="168" y="157" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">10 months</text><text x="58" y="204" font-size="17" text-anchor="end" fill="#e6edf3" font-weight="700">4%</text><rect x="70" y="182" width="225" height="30" rx="4" fill="#fb8b8b"/><text x="303" y="203" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">25 months</text><text x="200" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">average wait until someone notices</text></svg>
```

The reminder case in the first pass has ten months paid while unused. That is equivalent to attention of 10% a month, in the middle of the study's range. The lesson's number was made up. It was not exaggerated.

## The same person who forgets knows they will forget
The tempting conclusion is that people are naive. A field experiment suggests the opposite, and changes what should be done.

Klaus Miller, Navdeep Sahni and Avner Strulov-Shlain offered a promotion to 1.4 million people who read a European newspaper. By lot, some received a contract that renewed by itself, and others one that cancelled itself [@miller2026, p. 2]. Three results:

- with automatic renewal, **35% fewer people accepted** the promotion [@miller2026, p. 3];
- among those who accepted and stayed, the chance of *not* cancelling in a month, even when they wanted to, was 85% [@miller2026, p. 3];
- over twenty months, the newspaper ended up with 23% fewer subscribers than it would have had with automatic cancellation [@miller2026, p. 1].

People forget, know they will forget, and avoid whoever tries to take advantage. Take that inside the company. A team that has seen a trial turn into an eternal cost stops asking for trials, or asks without telling. **The automatic end also protects the appetite for trying things out.** Whoever approves says yes more readily to something they know will end.

## A default is a decision taken by whoever wrote the form
Mei's silence counted as renewal. In the fix, the same silence came to count as the end. All that changed was what happens when nobody does anything. Does that really weigh so much?

A meta-analysis brought together 58 studies on pre-selected options, with 73,675 participants. The average effect was considerable, with $d = 0.68$ and an interval from 0.53 to 0.83 [@jachimowicz2019]. To give a sense of scale, with bell-shaped curves an effect like that puts the median person of one group above 75% of the other. The authors add a caution that matters: variation is wide, some studies found no effect, and two found the opposite. The default works better when it looks like a recommendation from someone who knows, or when it looks like the normal state of affairs.

Both conditions exist in the cloud. "On" is the normal state. And a form with the term field already filled in as "two months" looks like advice from the house.

## Hospitals tested the reminder against the stop order
The comparison between reminding and stopping was made with something more serious than a server. A urinary catheter is useful for a few days and dangerous when it stays longer than needed, because it makes infection more likely. It resembles our problem: putting it in has a reason and a time, and taking it out depends on someone noticing that it is no longer needed.

Hospitals tried two remedies. The **reminder** says that the catheter is still there. The **stop order** removes the catheter, or authorises the nurses to remove it, unless someone justifies keeping it. Jennifer Meddings and colleagues brought the studies together [@meddings2013]:

- with either of the two, infections per day of use fell by **53%**, with an interval from 36% to 70%, in eleven studies;
- time with the catheter fell clearly in the studies with a stop order;
- in the studies with a reminder, the average fall even looked larger, but varied so much that it could not be told apart from chance;
- no important harm from removal appeared.

Read the third item with care. It does not prove that reminders do not work. It says that in some places they worked very well, and in others, not at all. **The stop order delivered a less spectacular and more reliable result.** The comparison is between two groups of studies, and not between two wards of the same hospital.

The other side has been measured as well. Three hospitals had a rule that ended antibiotics by itself after seven days, and they removed it. On checking records from the period with the rule, they found 9 patients in 150 with days of treatment **missed unintentionally**. Without the rule, none in 150. Total use of antibiotics rose a little when it went [@adugyamfi2020]. The work was presented at a conference, as an abstract.

The two stories together are this lesson's thesis in hospital clothes. Removing the catheter early showed no important harm in the studies. Missing days of a necessary antibiotic is another category of mistake. The same automatic default is good in one case and risky in the other, and what separates the two is the **harm of stopping**.

## Does this hold for companies?
All those studies are about people with their own money. In a company there are budgets, accountants and audits. The optimistic prediction is that organisations do not forget.

Brazil's federal audit court, the TCU, took a look. In 2022, it examined 41 software contracts in 24 federal organisations, worth 1.89 billion reais. **In 77% of them there were licences bought and little used.** In 28%, use went beyond what had been contracted. And in 73% there were weaknesses in the calculation that justified the quantity [@tcu980].

The audit office of the United States Congress put a simpler question to nine large agencies: do you know whether you bought too many licences or too few? **None of the nine** could answer in full about its five most used programs [@gao2024, p. 23].

These are two portraits of the public sector, with samples chosen for size and risk, and not by lot. They do not say how much a private company forgets. They say that having budgets and audits does not solve the matter by itself. The problem also changes shape: in a person, attention is missing; in an organisation, attention exists and **belongs to nobody in particular**.

# rodar
## The three requests, with the end included in the sum
Zuleica compared totals: 360, 600 and 1,080. They assume that each service will cost the same every month and will end on the agreed day. Redo the comparison with what tends to happen. The numbers are made up.

**The amount grows.** A photo archive receives photos. If the cost goes up 3% a month, twelve months add up to 1,277, not 1,080. In two years it is 3,098, against 2,160 in the plain sum. Every service that stores things has this shape.

**The end is late.** If Mei has a 10% chance a month of noticing that the trial is over, the expected bill is the 600 authorised plus 3,000 paid while unused.

**Leaving costs.** Copying the photos elsewhere, warning the people who use them and checking the copy is two days of somebody's time.

| Request | On the sheet | With growth and delay | What was not asked |
|---|---|---|---|
| fair dashboard | 360 | 360, if it ends with the fair | who switches it off the next day? |
| search trial | 600 | 3,600 | what happens if nobody answers? |
| photo archive | 1,080 | 1,277, plus the exit | how much does it grow, and where does it go next? |

The order of the requests changed again. On Zuleica's sheet, the archive was the largest. With real habits in the sum, the largest is the trial.

## Stop by itself or stay on: the sum that decides
Baobab chose to stop trials by default and to review the services for the public. The choice looks like good sense. It also comes out of a sum, and the sum says *when* each default wins.

There are two possible mistakes. If the default is to **carry on**, you pay for something that is no longer useful, until someone notices. If the default is to **stop**, you pay in renewal work and in the harm of stopping, by mistake, something that is needed.

Call the monthly cost $m$. At each renewal there is an expected **snag** $A$: the effort of renewing plus the chance of forgetting times the damage of stopping. Suppose each service lasts twelve months on average and nobody knows beforehand the month it will end. The program tries every term from 1 to 36 months and shows the best. The last number in each row is the cost of staying on, with a 10% chance of someone noticing each month.

```python rodar
from math import ceil

END = 1 / 12


def cost(monthly, snag, term):
    total, alive = 0, 1
    for months in range(1, 400):
        chance = alive * END
        alive -= chance
        periods = ceil(months / term)
        extra = periods * term - months
        total += chance * (monthly * extra + (periods - 1) * snag)
    return total


cases = [("search trial", 300, 40), ("internal dashboard", 30, 40), ("photo archive", 90, 1020)]
for name, monthly, snag in cases:
    best = min(range(1, 37), key=lambda p: cost(monthly, snag, p))
    stop = cost(monthly, snag, best)
    print(f"{name}: term {best},", f"stops by itself {stop:.0f},", f"stays on {monthly * 10}")
```

The snags came from these assumptions. For the trial and the dashboard, renewing costs 20, forgetting happens one time in twenty, and stopping by mistake costs 400: $20 + 0.05 \times 400 = 40$. For the archive, losing the photos would cost 20,000: $20 + 0.05 \times 20,000 = 1,020$.

Read row by row.

- **Search trial.** The best term is **two months**, the same that Mei asked for. Stopping by itself costs 367, and staying on, 3,000.
- **Internal dashboard, at 30 a month.** The best term rises to five months. Asking for renewal every two, to save so little, would spend more on forms than on cloud.
- **Photo archive.** The best term would be thirteen months, and *even so* stopping by itself loses: 1,133 against 900. **Here the right thing is to stay on and review.**

It is Baobab's decision, found by another road. Change the cost of stopping by mistake and watch the row turn.

## The yearly clear-out and the stock that comes back
Many organisations deal with this through a clear-out once a year. Everybody stops, switches off what is left over and celebrates. It is worth working out what happens afterwards, with made-up numbers.

In a medium-sized company, four services a month lose their purpose. Each useless service has a 10% chance a month of being noticed and switched off. The number of dead services still running grows until as many leave as arrive: $0.10 \times E = 4$, and so $E = 40$. If each costs 90, that is 3,600 a month, for ever. **Waste has a level of equilibrium, and it does not depend on any particular carelessness.**

The clear-out brings the stock to zero. And then?

| Months after the clear-out | Dead services back |
|---|---|
| 3 | 11 |
| 6 | 19 |
| 12 | 29 |
| 24 | 37 |

In one year, almost three quarters of the problem has returned. The clear-out acts on the *stock*, and what fills it is the *flow*. Only two things change the equilibrium: fewer useless services per month, which is the work of a well-made request, or a greater chance of leaving. If the automatic end takes that chance from 10% to 40%, the equilibrium falls from 40 to 10, with no clear-out at all.

This does not condemn the clear-out. It is the right first step for anyone who has never looked, and the script in the "Your turn" part shows how to do one in two hours. It condemns stopping there.

## What the cloud's clock can do, and what it cannot
One idea comes up at once: if the problem is spending too much, set a spending limit and be done. The three large providers offer budgets with alerts. The conditions below were read in the documentation on 28 December 2026, and they change.

| Provider | What the budget does | Declared delay |
|---|---|---|
| AWS | warns; can trigger an action, automatic or approved by someone [@awsacoes] | data updated up to three times a day, usually 8 to 12 hours after the previous update [@awsorcamento] |
| Azure | warns; resources are not affected and consumption does not stop [@azureorcamento] | cost available in 8 to 24 hours; evaluation every 24 hours [@azureorcamento] |
| Google Cloud | the alerts-only budget limits neither usage nor spending; there is a type with a cap, for services that accept it [@gcporcamento] | check the service's page |

Two conclusions. The first: **a warning is not a brake**, and the word "budget" misleads anyone coming from finance, where whatever exceeds the budget is refused. The second: even with a brake, there is a blind interval. A resource switched on by mistake at 50 an hour, with a delay of 24 hours, has already cost 1,200 when the first message goes out.

And none of the three solves this lesson's case. The search trial cost 300 a month, *within* the budget, for twelve months. An amount limit catches what shoots up. What stays quiet is only caught by a **date**.

## The provider chooses the stop default when it is the one paying
There is an instructive coincidence in the rules for free accounts, read on 28 December 2026. On the AWS free plan, the account ends after six months, or when the credits run out. It is **closed automatically**, and the content is kept for ninety days before being deleted [@awsgratis]. On Azure, services are **disabled** when the credit runs out or at the end of thirty days, unless the person changes plan [@azuregratis].

Compare that with what happens after you enter a card. The default becomes the opposite: everything stays on until someone acts. There is no malice in it. A provider that switched off paid services for lack of an answer would lose customers in the first week. The lesson is in the shape. Whoever designed the free plan had a recurring cost with no revenue and needed to limit their own risk. They did what this lesson recommends, in the right order: **term, notice, suspension, waiting, deletion**. Copy the design for your trials.

## The request comes back with another face
The end of the story changed one field on the form. Two months later, Baobab sees the effect, with made-up numbers.

**Before**, the form asked for "amount per month". Nine requests came in one quarter. Two had a date. The largest total was the one with the smallest monthly amount.
**Afterwards**, with "total until the end" at the top, eight came. All had a date. Three asked for fewer months than the person had said they would ask for in conversation. One request vanished: on writing down the total, the person who was going to ask realised that a spreadsheet would do.

Nobody forbade anything. The question changed place: it left the desk of whoever approves and went to the desk of whoever asks, who is the one who knows the answer.

# linhas
## Line 1: where a ceiling of 500 comes from
"Up to 500 over the whole term, the coordinators approve." Why 500? A ceiling tends to be a round number that someone said in a meeting. You can do better, with two questions.

**What does it cost to send the request up?** Half an hour of the board's time, a week of waiting for whoever asked. Say 150 in all.
**How often does the board change anything?** If it refuses or reduces one request in ten, the chance is 10%. Suppose that, when it changes something, it avoids the whole cost.

Sending the request up pays when the expected saving exceeds the cost of sending it. With total $T$, chance $p$ of a change and cost $c$:

$$ p\,T > c \quad\Longleftrightarrow\quad T > \frac{c}{p} $$

| Chance that the board changes something | Ceiling that makes sense |
|---|---|
| 5% | 3,000 |
| 10% | 1,500 |
| 30% | 500 |

A ceiling of 500 assumes that the board changes three requests in ten. If over a year it approved them all untouched, the ceiling is too low and the board has become a rubber stamp. The first pass said to review the ceiling when more than half of the requests went up. Add this second sign: **review it too when nothing that goes up comes back different.**

The rule uses the total, and that creates an incentive nobody planned. We return to it in "Break it on purpose".

## Line 2: why the owner comes before the price
"A request with no owner goes back to whoever made it." Zuleica did not even discuss the amount of the trial. There is a reason for the order. The amount of a request depends on how long it will last while unused, and that depends on $\lambda$, the chance of someone noticing. **With no owner, $\lambda$ is almost zero, and the total written on the form is fiction.**

A name helps, but for how long? People change department and change jobs. If one in five changes post each year, an assumed value, the chance that the original owner is still there is 80% after one year, 51% after three and 33% after five. A three-year request with a single name is a coin tossed in the air.

That is why the field asks for three things:

- **the role**, which does not hand in its notice: "archive coordination";
- **today's person**: Davi;
- **who takes over if Davi leaves**: the deputy, who knows that she is one.

Google treats the problem from both sides. The tool that looks for abandoned projects checks usage over the last 30 days. If it is low, it suggests deleting. If it is *high* and none of the owners is active, it suggests **giving it a new owner** [@gcpabandono]. The second case tends to be forgotten. A service that is heavily used and has no owner is not waste. It is an accident with a date on it, because nobody will notice the expiry warning.

## Lines 3, 4 and 5: the best term, proved
The program found two, five and thirteen months by brute force. There is a formula that shows *why*, and it fits on a napkin.

::: teorema The term that balances the two mistakes
A service costs $m$ a month and is needed for $D$ months on average. Each renewal brings an expected snag $A$. With term $\tau$, suppose the end of the need falls at any point of the last period with equal chance. The expected cost of the stop default is
$$ S(\tau) = \frac{m\,\tau}{2} + \frac{A\,D}{\tau} $$
The best term is $\tau^* = \sqrt{2AD/m}$, with cost $S(\tau^*) = \sqrt{2mAD}$. The stop default beats the carry-on default, which costs $m/\lambda$, if and only if
$$ m > 2\,\lambda^2 A\,D $$
:::

::: demonstracao
**The cost.** The need ends, on average, in the middle of the last period, and $\tau/2$ months are left paid for: hence $m\tau/2$. In $D$ months there is room for $D/\tau$ renewals, each with snag $A$.

**The minimum.** The average of two positive numbers is never smaller than the root of their product. So $S(\tau) \ge 2\sqrt{\frac{m\tau}{2}\cdot\frac{AD}{\tau}} = \sqrt{2mAD}$. Equality requires the two parts to be equal: $m\tau/2 = AD/\tau$, or $\tau^2 = 2AD/m$.

**The comparison.** Stopping wins when $\sqrt{2mAD} < m/\lambda$. Both sides are positive. Square them: $2mAD < m^2/\lambda^2$. Divide by $m$ and multiply by $\lambda^2$: $2\lambda^2AD < m$.
:::

The formula rounds things off. It counts fractional terms and one renewal too many, and so it gives 1.8, 5.7 and 16.5 months where the program, month by month, gave 2, 5 and 13. The shape is what matters.

```svg alt="Graph of expected cost against the term. A straight line rises with the term and stands for what is paid while unused. A curve falls and stands for the snag of renewing. The total is U-shaped, with its bottom near two months" legenda="The blue line is what gets paid after the service stopped being useful. The purple curve is the work and risk of renewing. The yellow one is the total. The best term is the bottom of the U. Numbers from the search trial."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M52 24V216H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M63 211L67 210L71 208L75 207L79 205L82 203L86 202L90 200L94 199L98 197L101 196L105 194L109 192L113 191L117 189L120 188L124 186L128 184L132 183L136 181L139 180L143 178L147 177L151 175L155 173L158 172L162 170L166 169L170 167L174 166L177 164L181 162L185 161L189 159L193 158L196 156L200 155L204 153L208 151L212 150L215 148L219 147L223 145L227 144L231 142L234 140L238 139L242 137L246 136L250 134L253 133L257 131L261 129L265 128L269 126L272 125L276 123L280 122L284 120L288 118L291 117L295 115L299 114L303 112L307 110L310 109L314 107L318 106L322 104L326 103L329 101L333 99L337 98L341 96L345 95L348 93L352 92L356 90" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M63 48L67 90L71 115L75 132L79 144L82 153L86 160L90 166L94 170L98 174L101 177L105 180L109 182L113 184L117 186L120 188L124 189L128 191L132 192L136 193L139 194L143 195L147 196L151 197L155 197L158 198L162 199L166 199L170 200L174 200L177 201L181 201L185 202L189 202L193 202L196 203L200 203L204 203L208 204L212 204L215 204L219 205L223 205L227 205L231 205L234 206L238 206L242 206L246 206L250 206L253 206L257 207L261 207L265 207L269 207L272 207L276 207L280 208L284 208L288 208L291 208L295 208L299 208L303 208L307 208L310 209L314 209L318 209L322 209L326 209L329 209L333 209L337 209L341 209L345 209L348 210L352 210L356 210" fill="none" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><path d="M63 43L67 84L71 107L75 123L79 133L82 140L86 146L90 150L94 153L98 155L101 157L105 158L109 159L113 159L117 160L120 160L124 160L128 159L132 159L136 158L139 158L143 157L147 156L151 156L155 155L158 154L162 153L166 152L170 151L174 150L177 149L181 148L185 146L189 145L193 144L196 143L200 142L204 140L208 139L212 138L215 137L219 135L223 134L227 133L231 131L234 130L238 129L242 127L246 126L250 124L253 123L257 122L261 120L265 119L269 117L272 116L276 115L280 113L284 112L288 110L291 109L295 107L299 106L303 104L307 103L310 101L314 100L318 99L322 97L326 96L329 94L333 93L337 91L341 90L345 88L348 87L352 85L356 84" fill="none" stroke="#facc15" stroke-width="4"/><path d="M120 160V216" stroke="#e6edf3" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="120" cy="160" r="7" fill="#facc15"/><text x="128" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="204" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="280" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="356" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="216" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">term in months</text><text x="176" y="120" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">total</text><text x="330" y="156" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">unused</text><text x="330" y="200" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">renewing</text></svg>
```

Three readings are worth more than the calculation.

**The term falls with the root of the price.** A service four times dearer calls for half the term, and not a quarter. The rule "everything renews every three months" squeezes the cheap ones too hard and the dear ones too little.

**The bottom of the U is shallow.** Getting the term wrong by 50% on the long side costs about 8% more. Choose 1, 3, 6 or 12 months and move on. The argument between two months and three is not worth the meeting.

**The final condition is Zuleica's criterion, written down.** With $\lambda = 0.1$ and $D = 12$, stopping wins if $m > 0.24A$. For the trial, $0.24 \times 40 = 9.6$, and 300 clears it with room to spare. For the archive, $0.24 \times 1,020 = 245$, and 90 does not. The word "public" in Baobab's rule was a short way of saying *the harm of stopping is large*.

The sum has distinguished relatives. Gray and Cheriton faced the same trade-off in 1989: a short term limits the damage from a machine that has vanished, and a long term saves renewals. In the system they measured, ten seconds already removed nine tenths of the checking traffic [@gray1989, p. 203-205]. Factory stock has used the same square root for even longer. The loan to cloud costs is this lesson's, and so are the assumptions: the need may always end at the end of the year, and forgetting may come in flocks, in the week of the fair.

## Why nobody looks at ninety a month
There is an explanation for forgetting that does not go through carelessness. Checking a service costs time: finding who uses it, asking, waiting for an answer. Say 100, in people's hours. If the chance of it being useless is 10%, and stopping it would save 90 a month for ten months, the expected gain is $0.10 \times 900 = 90$. Checking makes a loss of 10. **Each person who decides not to look is right.**

Now add up thirty such services. Three are useless on average, and together they take 270 a month. Everyone acted logically, and the organisation loses. An economist recognises the figure: the cost of attention is per item, and the waste is in the sum.

Two ways out change the sum. **Check in batches**, because asking about thirty rows in one meeting costs 300, not 3,000. And **ask at the start**, when the answer is free: on the day of the request, Davi knows who will use it, for how long and what the parts are. The form looks like bureaucracy. It is the early purchase of a piece of information that will become expensive.

## What the right to leave every month is worth
The supplier offers Davi a yearly plan with a 15% discount. The short sum says to accept. It forgets that some services end earlier. If the chance of the service ceasing to be useful in a month is $q$, the average number of months one would pay on the monthly plan, within a year, is $\left[1-(1-q)^{12}\right]/q$. The yearly plan only pays if the discount covers the months that would be left over.

| Chance of ending each month, $q$ | Months used on average, out of 12 | Smallest discount for the yearly plan to pay |
|---|---|---|
| 2% | 10.8 | 10% |
| 5% | 9.2 | 23% |
| 10% | 7.2 | 40% |

For the archive, which should last, 15% is a good deal. For a trial, it is less than half of what is needed. The table assumes that the monthly plan is switched off at the right time, which this whole lesson shows does not happen by itself. **The right to leave only has value for those who exercise it.** When the commitment is large and the coverage needs working out, go on to [aula:compromisso].

## What Brazilian law demands of whoever creates a continuing cost
Baobab is an association and chose its own rules. A public body does not choose. The Brazilian Fiscal Responsibility Law, from 2000, treats the subject with a rigour that few companies have. The reading below is of the updated text from the Chamber of Deputies, on 28 December 2026.

| What the law asks for [@lrf, art. 16, 17] | The field on our form |
|---|---|
| an estimate of the impact in the year it starts **and in the two that follow** | total until the end |
| assumptions and method of calculation together with the estimate | where the number came from |
| a declaration by whoever orders the expense that it fits the budget | owner, with a signature |
| the source of the money, for a compulsory expense lasting more than two financial years | what leaves so that this can come in |

An expense that does not meet these articles is considered unauthorised, irregular and harmful to public assets [@lrf, art. 15]. It is the definition from the start of this lesson with the force of law.

The finest detail is in a paragraph of one line. **Extending an expense created for a fixed term counts as an increase in spending** [@lrf, art. 17, § 7º]. Think about what that does. The two-month trial, on being renewed, becomes a *new* request again, with an estimate, assumptions and a source for the money. The law closes the door through which the provisional turns permanent: treating renewal as continuation.

Copy the rule, even if you are not obliged to. "Renewing means asking again" fits on a form.

The Public Procurement Law of 2021 completes the design for continuing service contracts, and says that it also applies to computer programs [@lei14133, art. 106]:

- the contract may last up to five years, and extensions up to ten [@lei14133, art. 106, 107];
- **at the start and in every financial year**, the administration certifies that there is budget *and that keeping it is still advantageous*;
- if it stops being so, it may leave at no cost, on the anniversary date of the contract, with at least two months' notice;
- an open-ended term is reserved for public services provided under a monopoly [@lei14133, art. 109].

Read the second item again. The law asks someone to *affirm* every year that it is still worth it. Silence will not do. Whether that happens in fact is another question, and "Break it on purpose" brings a clue. This passage is here to teach the design of rules. To apply the law to a case, go to the legal or procurement department of the body concerned.

## The closing list has an order, and one of the orders opens the door to thieves
The challenge in the first pass closed a project with four parts: server, disk, backup and address. What is missing is why the sequence matters.

Parts depend on one another. The address points to the server, the server uses the disk, the backup came from the disk. The general rule is **let go first of whatever points, and then of whatever is pointed at**. Whoever does it the other way round leaves a loose pointer.

On the internet this has a name and measured damage. A record that links a name to a machine may outlive the machine. The address goes back into the provider's stock, someone else receives it, and your name starts taking visitors to them. Daiping Liu, Shuai Hao and Haining Wang found 467 records exploitable in this way, in 277 of the ten thousand most visited domains of the time and in 52 university zones [@liu2016]. Whoever takes the address controls the subdomain and can even obtain a valid security certificate.

Was it theory? Eight years later, another team looked for real attacks on popular clouds and found **20,904 cases** of hijacked resources. Three in every four were used to manipulate search engines [@friess2024]. Organisations closed a service, stopped paying and left the name pointing at nothing.

```svg alt="Two sequences. In the upper one, the name is deleted first and the machine is given back afterwards, and nothing is left loose. In the lower one, the machine is given back with the name still pointing, and a stranger takes the place" legenda="Compare the two rows. Above, whatever points leaves first. Below, the machine left and the name stayed: the arrow now leads to a stranger. The saving on the bill is the same in both cases."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">right: the name goes first</text><rect x="16" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="68" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">name</text><rect x="148" y="44" width="104" height="44" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="72" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">machine</text><text x="270" y="62" font-size="15" text-anchor="start" fill="#e6edf3">1. name</text><text x="270" y="84" font-size="15" text-anchor="start" fill="#e6edf3">2. machine</text><text x="16" y="114" font-size="15" text-anchor="start" fill="#a9b7c6">nothing points anywhere</text><path d="M16 134H384" stroke="#2b3a4a" stroke-width="2"/><text x="16" y="162" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">wrong: machine goes, name stays</text><rect x="16" y="180" width="104" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68" y="208" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">name</text><rect x="270" y="180" width="104" height="44" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="322" y="208" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">stranger</text><path d="M120 202H258" stroke="#fb8b8b" stroke-width="3"/><path d="M256 195l12 7-12 7z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M120 202H258"/></circle><text x="190" y="192" font-size="15" text-anchor="middle" fill="#a9b7c6">visits</text><text x="16" y="250" font-size="15" text-anchor="start" fill="#a9b7c6">the old address has a new occupant</text></svg>
```

The full list, with the order justified:

1. **Warn** whoever uses it, with a date. It is the only step that reveals a dependency nobody recorded.
2. **Keep** what the rule says must be kept, in a place with its own owner and term.
3. **Suspend** without deleting, for a whole cycle of use.
4. **Release the pointers**: names, permissions, keys, scheduled tasks that call the service.
5. **Delete** server and disk, and give back the address.
6. **Check** the next bill: the project's row at zero, or with the backup only.

The third step has a sum of its own. How long should you suspend for? A task that runs every $P$ days escapes an observation of $W$ days with chance $1 - W/P$.

| The task runs | Chance of not appearing in 30 days of observation |
|---|---|
| every month | 0% |
| every quarter | 67% |
| once a year | 92% |

Thirty days of silence prove almost nothing about a yearly report. If you suspect a long cycle, ask the person who closes the year, because waiting twelve months costs more than a conversation.

## A company that deletes without waiting for "go ahead"
The one that takes the stop default to its limit is an enormous company. Meta keeps a system that looks for unused data and programs. When it finds some, it opens a notice for the team responsible, waits for a configured time, **blocks** reading and writing as a dress rehearsal, waits again and deletes. **It does not wait for anyone's confirmation** [@metadados]. The published justification: the longer something goes unused, the smaller the chance of anyone needing it, and a process that depends on manual approval cannot cope with the volume.

The declared figures are 12.8 million types of data removed in one year and more than one hundred million lines of code in five [@metaproduto]. They come from the company itself, in a text that presents the system with pride. We did not find a count of the mistakes there, only the claim that they are rare and that backups serve as a last protection.

What makes it defensible is the part least often quoted. The system checks usage in two ways, in the code and in the traffic, and the reversible block comes *before* the loss. **Copy the block first, and only then the courage.** An association with thirty services and no measurement of use that adopts automatic deletion is copying the dangerous half.

# quebre
## The review that never ends anything
Baobab swapped the reminder for an automatic end in trials and kept the yearly review for services for the public. The review has its own way of failing: taking place, on the date, with minutes, and changing nothing.

The sunset laws of the American states are the largest known experiment on this. Each body had a date to end, unless someone defended its continuation. What happened? There are two readings, and they disagree.

**It worked, for another reason.** Jonathan Waller, in a doctoral thesis at Clemson University, compared states with and without these laws. He found lower spending where they existed. The gain, according to him, seems to come from **oversight** during the reviews, and not from closing obsolete bodies. That is why it was larger where more was reviewed [@waller2009].

**It worked at first, and became routine.** Tanner Jones and Ryan Quandt analysed about sixty years of data. In a summary of the work, Quandt reports large economic gains that run out about five years after adoption. His explanation: the first reviews cleared the backlog, the bodies **learned to survive the review**, and the process became a formality [@quandt2026]. The summary itself warns that the average effect shrinks a good deal when a stricter comparison is required. The text came out through a research centre that argues for less regulation, and that calls for attentive reading.

The two agree on a point that serves Baobab: a date only has force if the end is really possible. You can measure that in one line. **What fraction of the year's reviews ended in a cut, a reduction or a closure?** If in forty reviews nothing changed, there are two hypotheses. Either the organisation is impeccable, or nobody is reviewing.

## What makes someone sign the renewal
Why does a review become a signature? A Brazilian study asked the people who sign. Najla de Sá, at the Federal University of Pará, heard 198 public managers in charge of continuing service contracts, in 2024, and measured what weighs on the intention to renew [@sa2024, p. 26].

The strongest factor was not the assessment of the contract. It was **subjective norms**, that is, what the person perceives that others expect of them, with a coefficient of 0.393. Their own attitude to renewing came next, at 0.267, and the feeling of being in control, at 0.172. Distrust of the supplier pulled downwards, at −0.126 [@sa2024, p. 29-31].

Read it with three cautions. The sample was one of convenience [@sa2024, p. 21]. The study measures intention, and not renewals made. And everything comes from the same questionnaire, answered in one go. Even so, the result speaks to what the law asks for. The law orders people to certify an advantage every year. Whoever certifies first looks sideways, to see what is expected of them.

Hence a small change on the form. Replace "do you confirm the renewal?" with two questions that have no expected answer: **"who used this in the last ninety days?"** and **"if it did not exist, would we ask for it today?"**.

## Asking for everything again, every year, has been tried too
"If it did not exist, would we ask for it today?" The question has a surname. It is the idea of **zero-base budgeting**, in which no expense enters the following year for having been in the previous one. The comparison with sunset reviews is an old one in Brazil: a dissertation at FGV, from 1982, already studied the two together, in São Paulo and in Texas [@santos1982].

The difficulty shows in practice. Correios, the Brazilian postal company, adopted the method after losses that added up to 3.9 billion reais between 2013 and 2016. Haroldo Meira Júnior, at the Federal University of Espírito Santo, asked 250 people from the company in that state what they knew about it. Among those working on the front line, **82% had never heard of it, or had a vague idea at most** [@meira2020, p. 65]. And 78% said they were willing to take part in projects to improve processes and reduce spending [@meira2020, p. 69].

It is one state only, and the survey measures perception. The contrast, though, is hard to forget. The people who knew where the slack was wanted to help, and nobody had told them there was a question. The author also points out that joining similar expenses into large packages got in the way of looking at each activity.

Two lessons for Baobab. The zero question has to reach **those who use** the service, and not only those who sign. And it tires people: redoing everything every year, for each service, produces the same old rubber stamp with a larger form. Keep the full question for the largest ones and for those that changed. The others get a review month and one line.

## Money already gone has no vote
The second question fights a stubborn habit. "We have already spent 3,000 on this trial, we cannot stop now." Past spending is the same whether you stop or not. It does not separate the options and should leave the conversation.

Knowing that and acting on it are different things. Research on escalation of commitment is more than 35 years old and has a meta-analysis of its own [@sleesman2012]. In Brazil, Nelson Monteiro repeated at the Federal University of Minas Gerais an international experiment on sunk cost and the willingness to continue a project with bad news. The effect appeared here too, and the country's culture did not seem to change it [@monteiro2014].

Renewing a small cost is the miniature version of the same trap, with a remedy that large projects do not have: the amount already paid **does not need to appear on the form**. Show only what is still to be spent and what is expected in return. Anyone who wants to defend the past will have to write it in by hand. The full treatment, with projects and people, is in [aula:matar].

## The ceiling teaches people to slice requests
Rule 1 has a side effect. Up to 500, the coordinators settle it. A request for 1,080 needs the board. A request for five months, at 450, does not. The first pass offered that way out to Elias, as a means of learning early. It is legitimate, and it has a twin that is not: the same request repeated every five months, so that it never goes up.

This has been measured in public procurement. Ján Palguta studied Czech contracts from 2005 to 2010, when the law came to require competition above certain amounts. **Contracts piled up right below the thresholds**, almost at the moment the thresholds appeared. The manipulation reached 8.6% of the purchases below the limit and was concentrated in few bodies, which he reads as a sign compatible with corruption [@palguta2013, p. 1, 5]. In Brazil, Dimas Fazio counted **17 times more purchases** right below the federal threshold than right above it, obtained by splitting a purchase of similar products into several [@fazio2023, p. 4].

```svg alt="Bars with the number of requests by amount. They grow gently up to 400, shoot up between 450 and 500 and almost vanish between 500 and 550. A line marks the ceiling of 500" legenda="Look at both sides of the yellow line. A heap right before it and a hole right after it say that the amount was chosen to fit the rule. Numbers made up; the pattern is the one Palguta found in Czech contracts."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M24 206H384" stroke="#64748b" stroke-width="2"/><rect x="30" y="156" width="24" height="50" fill="#6aaeff"/><rect x="59" y="152" width="24" height="54" fill="#6aaeff"/><rect x="88" y="148" width="24" height="58" fill="#6aaeff"/><rect x="117" y="141" width="24" height="65" fill="#6aaeff"/><rect x="146" y="134" width="24" height="72" fill="#6aaeff"/><rect x="175" y="127" width="24" height="79" fill="#6aaeff"/><rect x="204" y="120" width="24" height="86" fill="#6aaeff"/><rect x="233" y="62" width="24" height="144" fill="#fb8b8b"/><rect x="262" y="192" width="24" height="14" fill="#34d399"/><rect x="291" y="177" width="24" height="29" fill="#34d399"/><rect x="320" y="181" width="24" height="25" fill="#34d399"/><rect x="349" y="184" width="24" height="22" fill="#34d399"/><path d="M259.5 36V214" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="267.5" y="50" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">ceiling: 500</text><text x="38" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="154" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">300</text><text x="259.5" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><text x="368" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">700</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">request amount; height: how many</text></svg>
```

Brazilian law knows the trick. To decide whether a purchase fits the limit for skipping a tender, it orders the adding up of **everything the unit spent in the year on objects of the same kind** [@lei14133, art. 75, § 1º]. Bring the rule to Baobab: the ceiling applies to the sum of requests with the same purpose over twelve months. The second five-month request goes up, because 450 plus 450 is more than 500.

Before tightening further, listen to the other side, which has data from Brazil.

- The same study by Fazio compared the two sides of the threshold. Purchases with more freedom came out 16% dearer, and about two fifths of the difference came from **better products**. Hospitals that used the freedom to buy essential medicines had lower mortality among inpatients [@fazio2023, p. 1]. He also saw favouritism towards firms with political connections [@fazio2023, p. 3-4]. Both things live together in the same data.
- Nathalia Sales, in a thesis at PUC-Rio, looked at municipalities in the pandemic, when the law loosened the limits. Use of the freedom grew fast. She **found no** sign of favouritism, nor of higher prices for a set of products linked to the crisis [@sales2024, p. 15].

A low limit is not a virtue in itself. It swaps one type of mistake for another, and the size of each depends on who is buying and what.

## The other side of the table knows about silence too
So far silence was a problem inside the house. In contracts with suppliers, it is a clause. "It renews for an equal period, unless thirty days' notice is given." Whoever wrote that knew what people do. In the subscription study, inattention raised sellers' revenue by **89% on average**, from 14% to more than 200% depending on the service [@einav2025, p. 2]. The authors work out that requiring an active choice every six months would remove 45% of that excess [@einav2025, p. 2].

Those are consumers, and a company negotiates better. The calendar, though, is the same. The date that matters in such a contract **is not the expiry date**, but the last day for giving notice. Write that one down, with a month to spare, in the place where the person accountable and the deputy both look. What else to check in the clause is in [aula:clausulas].

## Forty renewals in one afternoon
The stop default creates a new job. If everything expires in December, someone receives forty requests in the same week. Attention is divided, and the person does what anyone would: approves them all and goes home. Silence no longer renews, and the automatic click took its place.

Do the sum. Forty requests in two hours is three minutes per request. The three largest add up to 60% of the amount and get the same three minutes as the smallest. Two defences are cheap. **Spread the dates** over the year, using each service's anniversary month. **Sort by amount**: the three largest get twenty minutes each, and the thirty smallest go into a single list, with anyone entitled to pull one out.

Notice the kinship with the formula. The snag $A$ is not a constant of nature. It grows with the number of renewals that land on the same lap. Terms that are too short everywhere raise $A$, and the best term moves further away.

## When stopping by itself does harm
An invented case, built from parts that everyone recognises. The Baobab association creates a messaging service for the fair, ending in three months. In the second month, the front desk finds that it works well and starts using it to tell families about places in workshops. Nobody changes the request. On the date, the service stops. For nine days families do not get the message, and the places go to those who have the phone number of someone inside.

Look for the mistake. The rule worked as written. The owner was warned, and answered sincerely that the fair was over. What was missing was someone recording that the **purpose had changed**. The authorisation in the first part had five fields, and the first expired without anyone noticing.

Two fixes, neither of them expensive:

- the notice of the end goes to **those who use** the service, and not only to the owner. In the last two weeks, the service itself tells whoever calls it that it is going to stop;
- a new use requires a new request, of one line. "The front desk now depends on this" is enough to change the default from stopping to reviewing.

And look at who paid. It was not the coordinators, nor the fair team. It was the families with no personal contact in the association. The cost of a wrong shutdown often falls on those who were not on the list of people warned.

## The auditor asked for a record, and not for a stamp
Go back to the portrait of the licences. What the audit court recommended was not one more signature. It was that another person should be able to redo the calculation behind the request [@tcu980]. The elements fit in five rows, and the right-hand column is this lesson's.

| What the record of the calculation should have | At Baobab |
|---|---|
| assumptions, with who set them | "the search reduces emails", Mei |
| formula | requests per week, before and after |
| input data, with their source | the archive's mailbox, in August |
| the sum worked out, in view | 300 × 2 = 600 |
| name of whoever prepared it | Mei |

A record like that changes the review. Instead of asking "do we still need it?", which invites a yes, you ask **"did the assumption hold?"**. If the emails did not fall, the trial gave its answer, and the answer was no. A trial that fails clearly on the right date is money well spent. The one that never concludes is the expensive one.

## Who loses when everything needs a request
**Whoever is arriving.** Someone who has been there for years knows whom to ask and how to write it. Someone who joined last month sees five fields and gives up. If only veterans manage to get trials approved, the form has become a filter of prestige.

**Whoever works with things that have no foreseeable end.** Research, archives, security. Demanding a date from someone who cannot have one produces false dates, and a false date is worse than a field that admits "no end; review in March".

**Whoever needs it today.** A week's wait for a service at 30 a month costs more than the service. People solve it with their own card, and the spending leaves everyone's sight. The strictest control often has beside it the largest number of hidden things. In this search we did not find a study measuring that trade-off in the cloud, and the claim stands as practitioners' experience.

One path serves all three: a small amount, **approved on the spot and with an automatic end in thirty days**. There is no queue, and there is no debt. It is the combination that the newspaper experiment suggests: people accept more, and with less fear, whatever ends by itself.

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| people are slow to cancel what they do not use | health clubs, ten subscriptions, a newspaper experiment | high, for people |
| organisations pay for what they do not use | audits in Brazil and the United States | high that it exists, with no general rate |
| the default changes the result | a meta-analysis with 58 studies | high, with a very variable effect |
| a date with a real end improves spending | American states, with opposite readings | medium to low |
| ceilings generate requests cut to measure | public procurement in more than one country | high |
| a name with no machine becomes a security risk | two measurements on the internet | high |
| stopping by itself saves money in a company's cloud | this lesson's model and a supplier's account | we found no experiment in this search |

# agora
## The request that fits on one sheet
The template is filled in with the search trial, on Mei's second attempt.

| Field | Filled in | Question it answers |
|---|---|---|
| purpose | find out whether photo search reduces emails to the archive | how will we know it is over? |
| result that ends it | fewer than 10 email requests in a week, or two months | which news makes it stop earlier? |
| total until the end | 600, plus half a day to switch it off | how much am I authorising? |
| how the cost grows | it does not; the set of photos is fixed | and if it lasts twice as long? |
| role and person accountable | projects; Mei | who do I look for on the last day? |
| who takes over | Nara, who has already accepted | and if Mei leaves? |
| date and default | 30 September; **stops by itself** | what happens in silence? |
| who else uses it | nobody; if anyone does, a new request | who needs to be warned? |
| parts | server, copy of the photos, address name | what to delete, and in what order? |
| what to keep | the trial report, one year, in the archive folder | what must not vanish? |

Two fields do the heavy work. "Result that ends it" allows the trial to finish *before* the date, because the question has been answered. "Who else uses it" is what the families in the earlier story lacked.

**When not to use the whole sheet.** For small amounts, three fields: purpose, person, date. For what has no end, replace the date with a review month and write the default "stays on".

## The notice that makes the right people appear
A closing notice fails when it speaks to those who do not use the service or when it hides the date. This text has six sentences, and each answers a question from whoever receives it.

"**The photo search trial will be suspended on Tuesday, 30 September, at 10 a.m.** It was created for a two-month trial, which is over. Nothing will be deleted before 30 October. If you or any report of yours depends on it, answer this message with one line saying what for. To switch it back on, speak to Mei or Nara: it takes an hour. If nobody answers, we delete it in October and keep the final report in the archive folder."

Send it to those who use it, and not only to the owner. Send it again the day before. And notice what the text does *not* do: it does not ask whether anyone objects. It asks for a concrete use. The first question collects opinions, and the second collects facts.

## Two hours on Monday, with no new tool
Every organisation has a past that went through no request at all. This script finds most of it.

1. **Twenty minutes.** Print the month's bill, by service, from largest to smallest. Cross out whatever everyone in the room recognises.
2. **Twenty minutes.** Beside each remaining row, write a name. If two names come up, write both. If none does, draw a circle.
3. **Thirty minutes.** For the five largest rows with a name, ask the question: "if it did not exist, would we ask for it today?".
4. **Twenty minutes.** For the circles, announce in a place everyone reads: "this will be suspended on such a day, and switched back on within an hour if anyone needs it".
5. **Thirty minutes.** Give a date to everything that stayed, one per month, and never all in the same month.

Step 4 uses the default in the organisation's favour: whoever needs it shows up. It is only safe with a reversible suspension and with the question about long cycles. For personal, financial or health data, speak first to whoever looks after the retention rules.

## If the whole organisation is two people
Baobab has coordinators, a board and a form. Many people read this lesson alone, with eight services and one card. Three habits solve almost everything.

**A diary instead of the form.** In the minute you switch something on, create an appointment for the day it ends, with the steps for switching it off in the body of the text. Write it for a tired person, because that is who will read it.

**A name that already states the end.** "search-trial-until-30sep" warns anyone who opens the list, including you a year from now.

**A second person who knows how to get in.** If only you have the password to the account, your month of holiday or illness is a risk to the association. Agree it with someone, and test it once.

None of this requires a meeting. If in six months the list goes beyond twenty rows, come back and use the sheet.

## The renewal conversation, out loud
Ten months later, Davi comes back with the photo archive. The dialogue is invented.

**Zuleica:** "Who has used this in the last ninety days?"
**Davi:** "I have, to upload photos. And two researchers, in August."
**Zuleica:** "If it did not exist, would you ask for it today?"
**Davi:** "The place, yes. As it is, no. Half of it is repeated copies."
**Zuleica:** "What does it cost a month now?"
**Davi:** "A hundred and seventeen. It started at ninety."
**Zuleica:** "Did you foresee that growth?"
**Davi:** "No. I wrote ninety times twelve."
**Zuleica:** "Then the next request is born better. What is it without the repeats?"
**Davi:** "About seventy. I need a month."
**Zuleica:** "I renew for twelve months, at seventy, with a month's grace at the old amount. You tell me in October if it goes above eighty."

The renewal took four minutes and changed the service. Three things helped. The first question asked for a fact, and not an opinion. Davi was able to say "I did not foresee it" without being punished, and the forecast improved. And the new agreement carries an amount that starts the conversation before the date.

## Exercises, from recognition to qualification
::: exercicio 1. How should this end?
Choose between natural end, term, review and none of the three, and state the default in silence. (a) A server for the July holiday course. (b) The database with the members' register. (c) An account in a drawing tool for an intern. (d) A backup of the system closed in 2023.
:::
::: solucao
(a) Natural, with a date. It stops by itself the day after the course ends, because the natural end switches nothing off.
(b) Yearly review. It stays on. The harm of stopping is enormous.
(c) Term, the same as the internship. It stops by itself, and the files pass to the team first.
(d) Term, set by the retention rule, and not by the taste of whoever looks after it. It is the case in which silence costs most: nobody uses it, and nobody has the courage to delete it.
:::

::: exercicio 2. The total the form hides
A service costs 200 a month and grows 2% a month. (a) What do twelve months add up to? (b) And twenty-four? (c) How far out is the sum without growth in each case?
:::
::: solucao
Add up a progression: $200 \times (1.02^{n} - 1)/0.02$.
(a) $1.02^{12} = 1.2682$, and the total is 2,682. (b) $1.02^{24} = 1.6084$, and the total is 6,084.
(c) Without growth it would be 2,400 and 4,800. The error is 282 in the first case, 12%, and 1,284 in the second, 27%. The error grows faster than the term, which is one more reason for short terms when nobody knows the rate.
:::

::: exercicio 3. Which default?
A dashboard costs 60 a month, is useful for 18 months on average, and the chance of someone noticing the end is 20% a month. Renewing costs 15. Forgetting happens in 10% of renewals, and stopping by mistake costs 250. (a) Work out the snag. (b) Does the stop default win? (c) With what term?
:::
::: solucao
(a) $A = 15 + 0.10 \times 250 = 40$.
(b) The limit is $2\lambda^2AD = 2 \times 0.04 \times 40 \times 18 = 57.6$. The monthly cost is 60. It wins, and by very little.
(c) $\tau^* = \sqrt{2 \times 40 \times 18/60} = \sqrt{24} = 4.9$, or five months.
When the answer lies so close to the limit, the sum says that either default will do. Choose by what it does not see, for example who suffers if the dashboard vanishes.
:::

::: exercicio 4. Show it: the mixture does not win
Someone proposes drawing lots: half of the identical services stop by themselves, half stay on, "so as not to get everything wrong". Show that the mixture is never better than the better of the two defaults. Then say when it would be a good idea all the same.
:::
::: solucao
Let $S$ be the expected cost of stopping and $C$ that of carrying on. With a fraction $f$ stopping, the average cost is $fS + (1-f)C$, a weighted average of the two. No average is smaller than the smaller of its numbers. The minimum is at $f = 1$ or $f = 0$.
The mixture is worthwhile when you **do not know** $S$ and $C$. Drawing lots and comparing is an experiment, and what is lost over a few months buys the answer for the years ahead. It is the research project in this part.
:::

::: exercicio 5. The heap before the line
In one year, the coordinators received 60 requests between 300 and 500, and 6 between 500 and 700. (a) Does this prove that the requests were sliced? (b) What other explanation is there? (c) Which data decide?
:::
::: solucao
(a) No. It is a strong sign. Smaller costs tend to be more numerous, but a tenfold fall from one band to the next, right at the line, calls for an explanation.
(b) People may have *reduced* the request to fit, which is the ceiling doing its job.
(c) The history of each purpose. If the same aim appears in two or three requests a year, it was sliced. If it appears once and the service ends, it was a saving. Look too at what there was before the ceiling existed.
:::

::: exercicio 6. Qualifying exam: the Caraíba museum network
A fictional case, with data that disagree. The network has 140 recurring services, at 46 thousand a month. Thirty-eight have no owner and add up to 3.1 thousand. A single service, at 9 thousand a month, has as its owner someone who left a year ago; it holds the digitised collection. The contract for the ticketing tool, 12 thousand a month, renews by itself for twelve months in 40 days' time, and withdrawal requires 30 days' notice. The board wants to switch off everything that does not answer within 30 days. The technical team warns that it only measures the use of 60% of the services. The exhibitions team says that "something" runs once a year, for the summer show. The auditor wants everything above a thousand a month to go through the board, every month. Write the plan for the first 60 days.
:::
::: solucao
**The clock first.** The contract is worth 144 thousand over the year, and **ten days** are left to decide. That is almost four times what the 38 services with no owner cost in a year, 37 thousand. Three questions fit in ten days: who uses it, what is the alternative, will the supplier accept a shorter term? If there is no answer, send the notice of withdrawal and negotiate from there, after the legal department has read the clause. Saying you may leave tends to cost less than a whole year.

**The large orphan service.** It is 9 thousand, almost 20% of the spending, and the entire collection. The risk is not the money. It is someone failing to see an expiry or failure warning. A new owner this week, with a deputy, and **never** on the stop default.

**The 38 small ones.** They add up to less than 7% of the spending. The board's proposal works, with three changes: suspend instead of deleting; leave out those the measurement does not reach, until someone looks; and ask the exhibitions team first. Thirty days of silence let 92% of yearly tasks slip through.

**The auditor.** Approving every month whatever is above a thousand creates dozens of repeated signatures. Offer something else: total until the end, sum by purpose and a report with the fraction of reviews that changed something.

**Defensible answer A: order by risk**, the one described above.
**Defensible answer B: freeze for 60 days.** Nothing new and nothing switched off, except the contract. All the effort goes into the inventory and the measurement. It wins if the technical team is one or two people, because switching off 38 things without measuring costs nights on call.

| Criterion | Marks |
|---|---|
| sees that the real deadline for the contract is ten days | 3 |
| separates the size of the spending from the size of the harm in the orphan service | 2 |
| uses reversible suspension and deals with the yearly cycle | 2 |
| recognises the limit of measuring only 60% | 1 |
| answers the auditor with a better measure, and not with a refusal | 1 |
| says what would change the plan | 1 |

Marks are lost by anyone who starts with the 38 because there are many. The number of rows is not the size of the problem.
:::

## A research project that fits in one semester
**Question.** In trial services, does the stop default reduce the months paid after the last use, without increasing mistaken stops?

**Method.** By lot, half of the new requests receive the text "stops by itself on day X, unless renewed". The other half receive "we will remind you on day X". Everything else is the same.

**Measure.** Months between the last recorded use and the end of the charge. Stops that someone asked to undo. Number of requests made, because the default may change the wish to ask.

**Size.** If the months paid while unused vary with a spread of 6 and the expected difference is 3, about 63 requests are needed in each group, for an 80% chance of seeing it. Both numbers are assumptions.

**Threats.** People in the two groups talk. "Last use" requires measurement that many organisations do not have. One semester may be short for seeing long forgetting: record the cases still open at the end, instead of throwing them away.

**Ethics.** Tell everyone that the terms are part of a study. Leave out any service that serves the public.

# lembrar
## The debate: should silence stop or continue?
::: debate Silence should stop
Forgetting is normal behaviour, and it has been measured. Whoever writes the rule chooses which mistake forgetting produces. If stopping is cheap to undo, the mistake should fall on the side of saving. And those who know that something ends are less afraid to begin.
:::

::: debate Silence should continue
Stopping by mistake hurts at once, and hurts people who were not heard. Paying too much hurts little and slowly. An organisation that switches things off for lack of an answer teaches people to defend themselves: long dates, automatic renewals by program, services hidden under another name.
:::

This lesson's position is that the question is incomplete without a number: **what does stopping by mistake cost?** With it, the sum in "Line by line" answers case by case. Without it, each side is defending the memory of its latest fright.

## What is still not known
::: aberto How much do companies pay for services nobody uses?
**Why it is open.** Audits count contracts with some waste, 77% in the Brazilian case [@tcu980], and do not say how much of the money was wasted. The studies that measure time are about people [@dellavigna2006].
**How to investigate.** Link the date of last use to the bill, in a sample of services drawn by lot, and estimate how long the paid-but-unused period lasts.
**Threat.** Use measured by machine confuses robots with people. A program that checks the service every day looks like a loyal user.
**What would change the conclusion.** If the median is a few days, a monthly look at the bill is sufficient, and the automatic end is too much zeal.
:::

::: aberto Does a compulsory review improve the decision, or only the record?
**Why it is open.** The readings of the American states differ on the cause and duration of the effect [@waller2009; @quandt2026]. In Brazil, the study with managers measures intention [@sa2024].
**How to investigate.** Compare, in similar contracts, reviews with an open question and reviews with a confirmation box, and see how many end in a change.
**Threat.** People who know they are in a study review better.
**What would change the conclusion.** If the fraction of changes is the same in both formats, the question does not matter, and what is missing is the power to end things.
:::

::: aberto Does the automatic end increase the wish to experiment?
**Why it is open.** The experiment with readers showed that people accept more readily what cancels itself [@miller2026]. In this search we did not find a test of this with teams and technology trials.
**How to investigate.** Count trial requests before and after the rule, in areas that receive it on different dates.
**Threat.** The number may rise because asking became more convenient, and not because the end became guaranteed.
**What would change the conclusion.** If requests fall, the rule was read as distrust.
:::

## What would make this lesson change its mind
If measurements in companies show that forgotten services are switched off within a few weeks, the rate of 10% a month that we used is wrong, and the stay-on default wins almost everywhere. If mistaken stops are frequent even with notice to those who use the service, the snag grows and the result turns as well. Both measurements fit in a spreadsheet of your own. Start with them.

## Four sentences to take away
**Authorise the end together with the beginning.** On the first day, someone still knows where the parts are.

**A warning is not a brake, and an amount is not a date.** What shoots up is caught by the amount. What stays quiet is only caught by the date.

**The default depends on the harm of stopping.** A trial stops by itself. The organisation's memory stays on, and is reviewed by someone who can say no.

**Renewing means asking again.** With the question that Brazilian law asked before us: if this did not exist, would we create it today?
