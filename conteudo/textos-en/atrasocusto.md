# ideia
## The useful question is what one more week costs, starting today
The short version multiplies a loss by a number of weeks. It works as long as all weeks are alike. For the general case, it helps to separate two things that often share the same name.

::: definicao Cost of the delay and cost of delay
Let $V(d)$ be the value of the project when delivery comes $d$ weeks after the best possible date. The **accumulated cost of the delay** is what has already been lost:
$$ D(d) = V(0) - V(d) $$
The **cost of delay** is the speed at which that loss grows, in other words the price of one more week from where you stand:
$$ c(d) = D'(d) = -V'(d) $$
:::

The first is an amount of money. The second is an amount of money **per week**. The two get confused in sentences such as "the cost of delay is 300 thousand", which do not say whether the loss is a total or comes back every month. Joshua Arnold and Özlem Yüce, who took the idea into a shipping company, also use two terms: the rate per week and what piles up while the request waits [@arnoldyuce2013].

The definition has three consequences.

**The past stays out.** If the project has already lost twelve weeks, $D(12)$ is history. Today's decision uses $c(12)$, the price of week thirteen.

**The number depends on when you ask.** A system for income tax returns has almost no cost of delay in August and a very high one in March.

**The date you compare with has to be possible.** $V(0)$ is the value on the best date the team could have met, not on the date somebody wished for. Comparing with an impossible date manufactures a loss that nobody could have avoided.

## Buying some day and buying today are two decisions
The short text compares the loss over 12 weeks, 96, with the price of the alarm, 90. That sum answers one question: **is the alarm worth having?** If it stays in use for more than 11 weeks, the loss it prevents covers the price.

"Do we buy today or in 12 weeks?" is a different question, and in it the price of the alarm almost disappears. Whoever waits also pays the 90, only later. What changes between the two dates is this:

| What waiting brings | In the case of the cold store | Sign |
|---|---|---|
| the loss that carries on | 12 weeks of 8, measured: 96 | against waiting |
| money kept for longer | 90 at 12% a year, for 12 weeks: 2.3 | in favour |
| a price that may fall | nothing was reported | in favour, if it exists |
| information that may change the choice | worth zero if nobody said what it is | in favour, if it exists |
| a team freed for something better | depends on the queue of work | in favour, if it exists |

Call this table the **scales of waiting**. Putting off costs 96 and returns 2.3 in interest. The last three rows are the only place where a good reason to wait can live. When someone proposes a postponement and cannot fill in any of them, the proposal is not prudence. It is spending without a justification.

The separation also protects you from the opposite mistake. A project can have a high cost of delay and still not be worth doing, when its price is higher than everything it prevents. Urgency is not value.

## Six relatives that live in the same spreadsheet
| Name | The question it answers | Unit |
|---|---|---|
| cost of delay | what does one more week without the delivery cost? | money per week |
| cost of doing nothing | what does it cost to stay as we are for a period? | money per period |
| cost of prolonging | what does it cost to keep the team, the site and the contract going for longer? | money per week |
| penalty for lateness | how much does the contract say we pay? | money, by rule |
| discounting | what is money that arrives later worth today? | percentage per period |
| opportunity cost | what do I give up by choosing this? | money |

The third row deserves attention, because many famous statistics about delay are about it and not about the first. Prolonging a building project makes the building more expensive. Delivering it late takes away from people what the building would do. These are different sums, and they add up. A report that shows only the rise in construction cost hides the larger part.

The fourth misleads in another way. A penalty is what someone agreed to pay, and it seldom matches the loss. A team that only watches penalties runs towards the customer who wrote the best contract, and not towards the one who suffers most.

Discounting is in [aula:vpl]. What to do when two deliveries compete for the same team is in [aula:wsjf].

## The law got there before product management
What lost time is worth is an old problem for the courts. Someone who failed to receive something on the right date has to prove how much that was worth. The Brazilian Civil Code splits the answer in two: what the person **actually lost** and what they **reasonably failed to earn** [@cc2002, art. 402]. The next article sets a limit: only losses that are a direct and immediate effect of the breach count [@cc2002, art. 403].

Read that again with the spreadsheet in your hand. The first part is the loss measured on an invoice. The second is the estimated one, with an adverb that carries weight: reasonably. And the limit in article 403 is the rule of counting only what the solution would prevent. The lesson's three precautions fit into two articles of law.

The clearest case is the flat that is delivered late. Brazil's Superior Court of Justice decided, in a ruling that guides later cases, that once the contract deadline has passed, grace period included, the buyer's loss is presumed. The person does not need to prove that they would have let the property. The compensation is monthly and is based on the rent of a similar property, until possession is handed over [@stj996].

The court built a complete cost of delay:

| Part | In the ruling | In a technology project |
|---|---|---|
| unit of time | month | week or month |
| reference price | rent of a similar property | what it would cost to hire a similar solution |
| start of the count | end of the deadline, with the grace period | first date that was really possible |
| end of the count | possession of the property | use, and not go-live |
| doubt about the loss | presumed | a range, with its origin stated |

The second row is a technique that almost no team uses. When nobody knows what having the system is worth, ask **what it would cost to hire something equivalent for a month**. If a market service exists, it gives you an order of magnitude. The technique has a limit: rent measures what the market charges, and the person may gain more or less than that.

The ruling was made for contracts in a public housing programme, and a real case calls for a specialist lawyer. What matters here is the shape of the reasoning.

## Putting off, running late, stopping and not doing
Four similar verbs describe situations in which different people answer for the result.

**Putting off** is a choice with a date. Someone decided to start later.

**Running late** is the result of a delivery that missed its date.

**Stopping** means starting and then breaking off. It is the worst of the four for cash: the money has gone out, the benefit has not come and what was built falls apart.

**Not doing** is a choice without a date. It tends to dress up as a postponement, renewed at every budget.

The cost per week may be the same in all four. The remedy changes. Those who put off need a date to reopen the decision. Those running late need to review their estimate and their capacity. Those who stopped have to choose between finishing and closing down. And those who are not going to do it should say so, because waiting for an answer also costs the people who were counting on it.

# imagine
The tap gets three things right. The loss is small each day, nobody receives a bill called "waiting", and the total only appears to someone who adds it up.

It misleads in two. The first is the rhythm. The water always drips at the same rate, and the cupboard does not follow it: it swells slowly, then goes mouldy, then falls apart. One loss can run in a straight line while another speeds up beside it, under the same sink. If you only measure the water bill, you will think you have time.

The second is who pays. In your home, the person who decides to wait is the one who pays for the water. In a rented building, the owner puts off the repair and the tenant pays the bill. Most organisations work like that. The department that holds up the approval does not feel the loss, and the one that feels it does not approve. In this arrangement the cost of delay does not vanish. It moves to another pocket, and so it vanishes from the report.

The picture also hides that sometimes the good plumber is only free next week. Waiting for her may be better than calling the first one who answers. That is information that arrives on a known date, and it is different from "let's see".

# preveja
## A risk added up week by week runs past its limit
The lesson counts the risk of the cold store as 2% a week times 100 of damage, or 2 a week. Over twelve weeks, 24. It is a good approximation, and it is worth knowing when it stops being one.

If the store breaks down, is repaired and may break down again, the sum is right on average. If the disaster can only happen once, such as losing a licence or a customer who never comes back, each week only counts if the earlier ones went by without trouble.

::: teorema A risk that happens at most once
If the chance per week is $p$, always the same and independent of the others, the chance that the event happens within $n$ weeks is $1-(1-p)^n$, which is less than $np$ for $n \ge 2$.
:::

::: demonstracao
Escaping every week has a chance of $(1-p)^n$, and the event is the complement. For the inequality, use induction. With $n=2$, $(1-p)^2 = 1-2p+p^2 > 1-2p$. If $(1-p)^n > 1-np$ and $np<1$, multiply by $1-p>0$: $(1-p)^{n+1} > (1-np)(1-p) = 1-(n+1)p+np^2 > 1-(n+1)p$. If $np \ge 1$, the claim is immediate, because a chance below 1 does not reach $np$.
:::

| Weeks | Straight addition | Real chance |
|---|---|---|
| 4 | 8% | 7.8% |
| 12 | 24% | 21.5% |
| 26 | 52% | 40.9% |
| 52 | 104% | 65.0% |

Up to about twelve weeks, straight addition will do. Over a year, it gives a chance above 100%. Anyone who presents that number loses the room, and rightly so.

## The mind treats waiting as if it were free
Christopher Anderson brought together research from several fields on why people avoid deciding. He found four related effects: leaving the choice for later, preferring what already exists, preferring harm by omission to harm by action, and letting a chance go by because a better one has already gone. His model combines sums of cost and benefit with anticipated regret and the difficulty of choosing [@anderson2003].

The third effect explains many meetings. Approving a project that goes wrong has an owner. Putting off a project that would have gone well does not. The loss may be the same, and only the first shows up in a performance review. Working out the cost of delay is a way of giving both the same size on the table.

## A small preference for today can postpone for ever
Ted O'Donoghue and Matthew Rabin studied people who have to do a task once and choose when. Their model gives extra weight to the present. When the cost comes at once and the benefit comes later, those who are unaware of their own bias put things off; and a small bias can cause great damage [@odonoghue1999]. You can see this in the case of the alarm with a one-line sum. The example is ours, simplified from their idea.

::: teorema The postponement that renews itself
A task costs $K$ on the day it is done. While it is not done, $c$ is lost each week. The person multiplies everything in the future by $\beta$, between 0 and 1, and believes they will do the task next week. If
$$ \beta < \frac{K}{K+c} $$
they put it off every week, and never do it.
:::

::: demonstracao
Doing it now weighs $K$. Leaving it until next week weighs $\beta(c+K)$: one week's loss plus the cost of the task, both in the future. The person puts it off when $K > \beta(K+c)$, which is the condition in the statement. The following week, the comparison is identical, with the same numbers. So they put it off again, and so on.
:::

For the alarm, $K=90$ and $c=8$, and the limit is $90/98 = 0.918$. A bias of a little over 8% in favour of the present is enough to postpone for a whole year, lose 416 and still think, each week, that the decision was reasonable. Each postponement is small. The mistake is in the sequence.

Replace "person" with "financial quarter" and you have a familiar portrait. This quarter's budget feels the 90. The loss belongs to the next one. The way out also comes from the theorem: raise $c$ from outside, with a date that charges. A postponed decision should only leave the meeting with a day to come back and with someone in charge of bringing the total lost by then.

## "First to market wins" is a weak prediction
The sentence is used to inflate any cost of delay. Peter Golder and Gerard Tellis examined about 500 brands in 50 product categories, using historical research so as to include the ones that died. Almost half of the pioneers failed. The companies that led early on entered, on average, 13 years after the pioneers [@golder1993].

The study looks at whole categories, over decades, in the markets that the authors were able to reconstruct. It does not say that your delivery can wait 13 years. It says that "we will lose the market" needs a mechanism: which customer, which contract, which date. Without that, the closing window is a feeling.

# rodar
## The same delay costs 3, 40 or 7, depending on what happens at the end
The co-operative's sum assumes that every week is worth the same. Almost no delivery works like that. A new system gains little at first, while people learn, and then settles. When it is late, which weeks disappear: the weak ones at the start or the strong ones at the end?

The answer depends on a detail that seldom appears in the proposal: **what ends the life of the system.** There are three possible clocks.

::: teorema Three clocks
A system produces a gain per week and is delivered $d$ weeks late.

**The calendar clock.** The gain depends on the date, not on the age of the system: $g(t)$ is the loss it would prevent in week $t$. The delay costs the first weeks:
$$ \int_0^d g(t)\,dt $$

**The fixed window.** The gain depends on age, $b(s)$, and everything ends on a date $H$ that does not move. The delay costs the **last** weeks, those of mature age:
$$ \int_{H-d}^{H} b(s)\,ds $$

**The shifted life.** The gain depends on age, and the system lives for the same time, starting later. With a rate $r$ per week and present value $V$ at delivery, the delay costs only the discount:
$$ \left(1-e^{-rd}\right)V $$
:::

::: demonstracao
In the first case, the punctual system prevents $\int_0^T g$, and the late one prevents $\int_d^T g$. The difference is $\int_0^d g$.

In the second, the punctual system reaches $H$ at age $H$ and yields $\int_0^H b$. The late one reaches $H$ at age $H-d$ and yields $\int_0^{H-d} b$. The difference is $\int_{H-d}^{H} b$.

In the third, each receipt is the same, $d$ weeks later, and is worth $e^{-rd}$ of what it was. The total goes from $V$ to $e^{-rd}V$.
:::

The result in the middle goes against intuition. "The first weeks yield little anyway, so a month's delay does no harm" is true on the first clock and false on the second. With a fixed end date, whoever is a month late still goes through the weak weeks at the start. What they lose is a month of the best phase.

Let us compare the three with the same gain curve: it grows for 26 weeks, stays at 10 a week and lasts two years. The numbers are invented.

Do the four-week row on paper:

- **Calendar.** The first four weeks disappear, the weak ones. The gain climbs in a straight line to $10 \times 4/26 = 1.54$ a week. The loss is the area of the triangle: $4 \times 1.54/2 = 3.1$.
- **Fixed window.** The last four disappear, the full ones: $4 \times 10 = 40$.
- **Shifted life.** Nothing disappears; everything arrives four weeks later. The system's whole life is worth 802 today, discounted at 0.22% a week, about 12% a year. Four weeks of discounting take 0.876% of that: 7.0.

| Delay, in weeks | Calendar | Fixed window | Shifted life |
|---|---|---|---|
| 1 | 0.2 | 10.0 | 1.8 |
| 4 | 3.1 | 40.0 | 7.0 |
| 12 | 27.7 | 120.0 | 20.9 |
| 26 | 130.0 | 260.0 | 44.6 |

Read the row for four weeks: 3.1, 40.0 and 7.0. **The same system, the same delay, and a thirteenfold difference.** None of the three sums is wrong. They describe different businesses.

```svg alt="Three copies of the same weekly gain chart, which rises for 26 weeks and then stays level. In the first, a small triangle at the start is lost, 3. In the second, a tall block at the end is lost, 40. In the third, the whole shape slides to the right and the loss is 7" legenda="The same four-week delay costs 3, 40 or 7, depending on what happens at the end. The coloured part is what is lost. In the third shape nothing disappears: everything arrives later, and only discounting charges for it. Values from the table above, in thousands, invented."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">A loss tied to the calendar</text><path d="M20 92L82 40H270V92Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><path d="M20 92L50 67V92Z" fill="#34d399"/><text x="388" y="66" font-size="22" fill="#34d399" text-anchor="end" font-weight="700">3</text><text x="388" y="86" font-size="15" fill="#a9b7c6" text-anchor="end">lost</text><text x="20" y="116" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">An end with a fixed date</text><path d="M20 180L82 128H270V180Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="240" y="128" width="30" height="52" fill="#fb8b8b"/><text x="388" y="154" font-size="22" fill="#fb8b8b" text-anchor="end" font-weight="700">40</text><text x="388" y="174" font-size="15" fill="#a9b7c6" text-anchor="end">lost</text><text x="20" y="204" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">The whole life moves along</text><path d="M20 268L82 216H270V268Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><path d="M50 268L112 216H300V268" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 5"/><text x="388" y="242" font-size="22" fill="#6aaeff" text-anchor="end" font-weight="700">7</text><text x="388" y="262" font-size="15" fill="#a9b7c6" text-anchor="end">lost</text><text x="20" y="296" font-size="15" fill="#a9b7c6" text-anchor="start">Each shape: gain per week over two years.</text></svg>
```

How do you know which clock is yours? Look for whatever would cause the system to be switched off.

| If the end comes from | Clock | Example |
|---|---|---|
| a loss that is already running today, with or without a project | calendar | spoilt fish, monthly fine, rework |
| a patent, concession, contract, harvest, election, end of the school year | fixed window | patented medicine, campaign, enrolment system |
| its own wear, replacement of technology by age | shifted life | internal tool that lasts five years from delivery |

Many projects have two clocks. An enrolment system loses by the calendar on days with queues and by the fixed window when the school year ends. Add the parts, without counting the same week twice.

## The shape of the loss comes before its value
The clocks tell you which weeks are lost. What remains is how the loss builds up, and five shapes cover most cases. The team at the shipping company worked with four similar ones: a short cycle whose peak is affected by delay, a long cycle whose peak is affected, a long cycle whose peak is untouched, and an external deadline. The third was the most common there, because most requests automated or improved something that would go on existing [@arnoldyuce2013].

```svg alt="Five small curves of accumulated loss: a straight line, a step, a line at zero that then rises, a curve that climbs quickly and levels off, and a curve that speeds up" legenda="Before estimating the value, choose the shape. The slope of the curve where you stand is the cost of waiting one more week. In the fourth shape it is high at first and almost zero later."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><g transform="translate(14 16)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50L96 6" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="36" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Constant</text><text x="130" y="57" font-size="15" fill="#e6edf3" text-anchor="start">the loss repeats every week</text><g transform="translate(14 74)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50H48V22H96" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="94" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Step</text><text x="130" y="115" font-size="15" fill="#e6edf3" text-anchor="start">one date charges all at once</text><g transform="translate(14 132)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50H56L96 10" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="152" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Zero, then a ramp</text><text x="130" y="173" font-size="15" fill="#e6edf3" text-anchor="start">there is slack, and it runs out</text><g transform="translate(14 190)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50C10 20 30 8 50 6H96" fill="none" stroke="#c084fc" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="210" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Closing window</text><text x="130" y="231" font-size="15" fill="#e6edf3" text-anchor="start">almost all is lost early</text><g transform="translate(14 248)"><path d="M0 0V50H100" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M0 50C46 48 74 34 96 4" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" /></g><text x="130" y="268" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Accelerating</text><text x="130" y="289" font-size="15" fill="#e6edf3" text-anchor="start">each week hurts more</text><text x="14" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">Waiting runs across; the accumulated loss runs up.</text></svg>
```

The shape decides what is worth discussing.

- **Constant.** Discuss the value per week. This is the lesson's case.
- **Step.** Discuss the date, not the value. A week before expiry and a week after are different worlds. Between one step and the next, the cost of delay is zero.
- **Zero, then a ramp.** Discuss how much slack there is, and whether someone is using it up without saying so.
- **Closing window.** Discuss whether there is still time. Once almost everything has been lost, hurry recovers nothing, and the right move may be to cancel.
- **Accelerating.** Discuss where the knee of the curve is. Debt with interest, a service queue that grows and a fault that spreads tend to have this shape.

A trap lives in the fourth shape. The project that is furthest behind is the one that shouts loudest, and its cost of delay may already be close to zero. Felt urgency and cost of delay part company exactly when the window ends.

## With a fixed date, starting by the most common duration means starting late
Go back to the third shape. A new rule comes into force on a given date, and the delivery takes about 13 weeks. The usual sum subtracts: start 13 weeks before. The shipping company's paper does this and calls the result the last responsible moment. Until then, the cost of delay is zero; afterwards, it rises [@arnoldyuce2013].

The problem is in "takes about 13 weeks". The duration is uncertain. If 13 is the most common value, there is a good chance of taking longer. The last responsible moment stops being a date and becomes a **level of protection**.

::: teorema When to start
Each week of early delivery costs $h$, and each week of late delivery costs $p$. The duration $L$ is random. The lead time $s$ that minimises the average cost is the smallest one at which the chance of finishing on time reaches
$$ \Pr[L \le s] \ge \frac{p}{p+h} $$
:::

::: demonstracao
Compare starting with $s+1$ and with $s$ weeks of lead time. If the delivery would already finish on time, that is, $L \le s$, the extra week costs $h$ more. If it would not, the extra week saves $p$. The average difference is $h\Pr[L \le s] - p\,(1-\Pr[L \le s])$. It is negative while $\Pr[L \le s] < p/(p+h)$, and from there on it no longer is. So it pays to start earlier up to the first $s$ that reaches this proportion, and no further.
:::

It is the same rule that guides how much stock to keep or how much capacity to contract, as in [aula:capex]. Here the stock is time. Let us use invented durations, where being late costs 8 a week and arriving early costs 1:

| Length of the work | 10 weeks | 13 | 16 | 20 | 26 |
|---|---|---|---|---|---|
| Chance | 20% | 40% | 20% | 15% | 5% |

The average duration is $2 + 5.2 + 3.2 + 3 + 1.3 = 14.7$ weeks. Now choose a lead time and work out the average cost. With 20 weeks, you are almost always early: by 10 weeks with a 20% chance, by 7 with 40%, by 4 with 20%. That is $2 + 2.8 + 0.8 = 5.6$. In the 26-week case, you are 6 weeks late, at 8 each, with a 5% chance: another 2.4. In total, 8.0. The other rows come out the same way:

| Start ahead, in weeks | Chance of being late | Average cost |
|---|---|---|
| 13 | 40% | 19.0 |
| 15 | 40% | 13.8 |
| 16 | 20% | 11.2 |
| 20 | 5% | 8.0 |
| 26 | 0% | 11.3 |

The theorem gets to the same place without trying each row. The ratio is $8/(8+1) = 89\%$. The chances of finishing on time, added up, are 20%, 60%, 80%, 95% and 100%. The first to reach 89% is the one at 20 weeks.

Starting 13 weeks ahead costs 19 on average, with a 40% chance of being late. Starting 20 weeks ahead costs 8. The average duration, 14.7, is also a poor starting point.

```svg alt="A valley-shaped curve. Starting 13 weeks ahead, the average cost is 19; at 20 it reaches its minimum of 8; at 26 it is back at 11" legenda="Starting by the most common duration is expensive, because being late costs eight times as much as being early. The valley lies well to the right of the average duration, which is 14.7 weeks. Invented numbers, from the table above."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M50 34V200H376" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M54.9 48.6L59.8 55.1L64.6 61.6L69.5 68.1L74.4 74.6L79.2 81.1L84.1 87.6L89.0 94.2L93.9 100.7L98.8 107.2L103.6 113.7L108.5 120.2L113.4 122.9L118.2 125.7L123.1 128.4L128.0 131.1L132.9 133.8L137.8 136.6L142.6 139.3L147.5 142.0L152.4 144.8L157.2 147.5L162.1 150.2L167.0 153.0L171.9 153.8L176.8 154.6L181.6 155.5L186.5 156.3L191.4 157.2L196.2 158.0L201.1 158.8L206.0 159.7L210.9 160.5L215.8 161.4L220.6 162.2L225.5 163.0L230.4 163.9L235.2 164.7L240.1 165.6L245.0 166.4L249.9 165.8L254.8 165.2L259.6 164.7L264.5 164.1L269.4 163.5L274.2 162.9L279.1 162.4L284.0 161.8L288.9 161.2L293.8 160.6L298.6 160.0L303.5 159.5L308.4 158.9L313.2 158.3L318.1 157.7L323.0 157.2L327.9 156.6L332.8 156.0L337.6 155.4L342.5 154.8L347.4 154.3L352.2 153.7L357.1 153.1L362.0 152.5L366.9 151.5L371.8 150.4" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><text x="50.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="108.5" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">13</text><text x="167.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="245.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="362.0" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="42" y="163.0" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="42" y="121.0" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="42" y="79.0" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><circle cx="108.5" cy="120.2" r="7" fill="#fb8b8b"/><text x="120.5" y="112.2" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">the most common duration</text><circle cx="245.0" cy="166.4" r="7" fill="#34d399"/><text x="245.0" y="132.4" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">best</text><text x="245.0" y="151.4" font-size="15" fill="#34d399" text-anchor="middle">20 weeks</text><text x="50" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">average cost</text><text x="213" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">weeks ahead when you start</text></svg>
```

Notice what the formula asks for: two cost estimates and the distribution of past durations. Almost every team has the third in its records and does not look. And notice what it does not ask for: that the estimate of duration be good. A team with widely spread durations can meet dates, as long as it starts early enough. The price of unpredictability is lead time.

## Slack: the delay that costs nobody anything
Not every delay reaches the end of the line. If the screen is ready a week late, but the payment contract only comes through in a month, that week cost the customer nothing.

::: teorema Slack
In a project with dependent stages, let $S$ be the slack of a stage: the difference between the duration of the project and that of the longest path through it. If that stage is $\delta$ late and the rest does not change, the final delivery is late by $\max(0,\ \delta - S)$.
:::

::: demonstracao
The project lasts $T$, the length of the longest path. The longest path through the stage measures $T-S$. With the delay, it measures $T-S+\delta$, and the paths that do not go through it still have at most $T$. The new duration is $\max(T,\ T-S+\delta) = T + \max(0,\ \delta-S)$.
:::

This leads to a seldom remembered use of the cost of delay: telling a team **not** to rush. If the stage has three weeks of slack and the loss is 10 a week, paying overtime to gain a week buys zero. The same money on the stage without slack buys 10. When managers ask every team for the same hurry, they pay for a great deal of hurry that gets nowhere.

Slack also disappears without a sound. The first team that runs late uses the slack free of charge. The second, which depends on it, finds out that it has become the critical path. That is why the cost of delay of a stage changes during the project, and a number worked out in January is no good in May.

## How much to pay to gain a week
The cost of delay also puts a price on haste. If each extra week loses $c$, it pays to spend money on shortening the schedule while the next week gained costs less than $c$. The first tends to be cheap: hiring a ready-made service, taking a report out of scope. The next one costs more.

| Week gained | Extra cost | Prevents | Balance |
|---|---|---|---|
| first | 4 | 10 | +6 |
| second | 7 | 10 | +3 |
| third | 12 | 10 | −2 |
| fourth | 20 | 10 | −10 |

At 10 a week, the right thing is to buy two weeks and stop. The amounts are invented. The common mistake is to look at the total: the first three add up to 23 and prevent 30, which looks good and hides the fact that the third made a loss. Always compare the **next** week.

The table is only honest with a column that almost nobody adds: what the hurry damages. The part "Break it on purpose" deals with it.

## Buying speed before you know whether it will work
There is a bolder way to gain time: starting the next stage before the previous one finishes, and accepting that the work is lost if the first one fails.

::: teorema Overlap
The first stage fails with chance $f$. Bringing the second forward costs $K$, which is lost in case of failure, and gains $w$ weeks in case of success, at $c$ per week. The spending itself would happen anyway if all went well. Bringing it forward pays off when
$$ (1-f)\,w\,c > f\,K $$
:::

::: demonstracao
If the first stage works, $K$ would be spent under both plans, and whoever brought it forward gains $wc$. If it fails, only they have spent $K$. The average gain from bringing it forward is $(1-f)wc - fK$, which is positive under the condition in the statement.
:::

The covid-19 pandemic was the largest recent example. A vaccine factory takes months to get ready, and the usual practice is to build it after approval, which creates a wait of at least six months. A group of economists used a worldwide loss of 1 trillion dollars a month and worked out the value of having capacity early. If all the planned capacity had been ready in January 2021, instead of half arriving in April, the benefit would have been 1.3 trillion higher [@castillo2021, p. 1]. Faced with a $c$ of that size, paying for factories that might never produce was cheap.

The same work carries a lesson about contracts. Whoever buys "so many doses" leaves the supplier free to set up a smaller factory and deliver over a longer time. Whoever buys **capacity on a date** pays for speed [@castillo2021, p. 2]. Replace doses with features: a contract that pays for scope delivered, with no date and no pace, tells the supplier that time is worth nothing.

In software, the modest version is to prepare the environment, the data contract and the training while the pilot is still running. What you lose, if the pilot fails, tends to be small. What you gain is the weeks of queueing that would have come afterwards.

## The queue charges rent on everything inside it
So far, one project at a time. Now add up the approval queue, the analysis queue, the development queue and the release queue.

::: teorema The queue has a price per week
If each item $i$ loses $c_i$ per week of waiting and waits $W_i$ weeks, the total cost is
$$ \sum_i c_i W_i = \int \Big(\sum_{i \text{ in the queue at } t} c_i\Big)\,dt $$
:::

::: demonstracao
Write $W_i$ as the integral, over time, of a function that is 1 while $i$ is in the queue and 0 outside it. Multiply by $c_i$, add over $i$ and swap the order of the sum and the integral.
:::

The right-hand side is what matters to whoever manages. On any given day, add up the costs of delay of everything that is standing still: that is the queue's rent for the week. If 40 requests are waiting and each one is worth 2 a week, the queue costs 80 a week, even if nobody is working badly.

In the shipping company's report, one request with a cost of delay of about 210 thousand dollars a week spent 38 weeks in queues. That is almost 8 million dollars, and no invoice recorded it [@arnoldyuce2013]. The same report describes a pattern you may recognise: before approval, urgency is low even for valuable ideas; once approved, everybody runs. The value did not change on the day of approval. What changed was that somebody's name was now on the deadline.

The size of the queue and the waiting time are tied by an exact law, in [aula:little]. What goes through it first is the subject of [aula:wsjf].

# linhas
## Seven questions that separate an estimate from a guess
The lesson's sheet has three lines of losses. Each one hides choices. This is the list a careful person goes through before accepting a "per week".

| Question | The mistake it prevents | In the cold store |
|---|---|---|
| What happens **without** the project? | comparing with today, when the future without the project is different | waste may rise in the summer |
| What part does the solution **prevent**? | counting the whole loss | the alarm warns; somebody has to get there in time |
| When does the loss **stop**? | counting from go-live | it starts when the team uses it, not at installation |
| What is **recovered** later? | treating a postponed sale as a lost sale | spoilt fish does not come back; a late order may |
| **Whose** loss is it? | adding up someone else's loss as if it were the company's | the time of people in the queue is not on the invoice |
| Is it already on **another line**? | counting twice | the overtime may be the very hours that saved the fish |
| Who **checks** six months from now? | an estimate that nobody follows up | the waste records for the period |

The second row often cuts the number in half. The fourth often cuts more. A shop that is offline for a day loses sales on that day, and some of them happen the day after. Only the difference is a loss.

## The seven questions applied to the cold store
The lesson assumes that the alarm prevents everything. Take that assumption away and see what happens to the 10 a week. The adjustments are invented, and each one has a reason that someone can dispute.

| Line | Loss per week | Part prevented | Why | Cost of delay |
|---|---|---|---|---|
| fish thrown away | 6 | 80% | at night, nobody arrives in time for one warning in five | 4.8 |
| overtime | 2 | 50% | half of it comes from public holidays, not from the store | 1.0 |
| store failing | 2 | 60% | the alarm warns, and the old motor is still old | 1.2 |
| **total** | **10** | | | **7.0** |

The decision does not change: 7 a week is still far more than the 0.19 that waiting earns in interest. What changed was the defence of the number. Whoever presents 10 loses the argument at the first question about the small hours. Whoever presents 7 has already answered it.

Notice also what the table suggests without anyone asking. If one warning in five arrives with nobody to attend to it, an on-call rota may be worth 1.2 a week. The sum about delay found a second solution.

## What is incremental stays, what would exist anyway goes
The first and the sixth questions share a root. The cost of delay is the difference between two worlds: the one where delivery happens on the date and the one where it happens later. Everything that is equal in both cancels out.

The directors' salaries exist in both. The rent of the head office exists in both. The salaries of the project team need some thought: if those people would do something else that is useful, the cost of holding them for longer is the value of that other thing. If they would be idle, it is zero, even though the payroll keeps coming.

The test is a question asked out loud: **if we delivered today, which line on this statement would cease to exist next month?** Whatever would not cease to exist is not cost of delay, even if it is allocated to the project. In the exercises there is a Brazilian dissertation in which this question changes a third of the result.

## Four origins for a number, from strongest to weakest
The lesson separates invoices from estimates. You can be finer than that.

1. **Money records.** Receipts, payroll, contracts. They prove that the money went out. They do not prove that it would stop going out.
2. **Operating records.** Hours, tickets, items thrown away. They prove the quantity. The price per unit is an assumption.
3. **Comparison.** Two sites, one with the solution and one without, or a careful before and after. It is the only one that measures the part *prevented*.
4. **Judgement.** Someone with experience gave a number.

The order is about risk, and not about respect. The third answers the hardest question, and a four-week trial at one site may be worth more than a year of invoices. The fourth is legitimate when it is declared and when it comes as a range.

Ask for the range before the central number. "Between what and what would you be surprised if it fell outside?" brings more information than "how much do you think?". And record who answered and on what day, because six months from now that is what allows you to learn.

## How much precision the decision needs
A team can spend a month refining an estimate that changes nothing. There is a shortcut: first work out the value at which the decision flips.

In the co-operative, the question "wait 12 weeks or buy now" has a gain of 2.3 in interest in favour of waiting. The flip is at $2.3/12 = 0.19$ a week. Any preventable loss above 190 pounds a week already decides for buying at once. The invoices show 8 thousand. Arguing over whether the risk of failure is worth 2 thousand or 5 thousand does not change the answer, and the meeting can end.

If the project competes for the team with another that loses 9 a week, the situation is reversed. Now 8, 10 and 12 lead to different orders, and the estimate of the risk deserves a week of work.

The rule: **the precision you need is the distance to the flip value.** Far from it, an order of magnitude will do. Close to it, either you measure better or you admit a tie and decide by another criterion.

This explains why precision is often spent in the wrong place. It is more pleasant to refine the number you already know well. What lies close to the flip is, in general, what nobody wants to estimate.

## An imperfect trial is worth less than it seems
In the lesson's challenge, the four-week trial is always right. Real trials get things wrong on both sides: they pass the bad model and fail the good one. The right sum uses the chance of each mistake.

Suppose that there are two models and that choosing the wrong one costs 100, whichever way the mistake goes. Without a trial, you take the favourite and lose $100 \times 30\% = 30$ on average. A good trial flags the wrong model in 90% of the cases where it is wrong, and passes the right one in 80% of the cases where it is right.

The outcomes fall into four cases. With 30% of doubt and the good trial, in every 100 decisions:

- in 27, the favourite is wrong and the trial warns you;
- in 3, the favourite is wrong and the trial does not notice;
- in 14, the favourite is right and the trial fails it by mistake;
- in 56, the favourite is right and the trial passes it.

When the trial fails it, you switch, and you are wrong in the 14. When it passes it, you stay, and you are wrong in the 3. That is 17 mistakes in 100, at 100 each: an average loss of 17. Without a trial, it was 30. The trial is worth 13. The four-week wait costs 40. Repeat it with other doubts and other trials. The weak one is right 60% of the time in both cases:

| Doubt | Trial | Loss without a trial | Loss with the trial | The trial is worth | Does it beat the wait of 40? |
|---|---|---|---|---|---|
| 30% | perfect | 30 | 0 | 30 | no |
| 30% | good | 30 | 17 | 13 | no |
| 30% | weak | 30 | 30 | 0 | no |
| 50% | perfect | 50 | 0 | 50 | yes |
| 50% | good | 50 | 15 | 35 | no |
| 50% | weak | 50 | 40 | 10 | no |

With 30% of doubt, the perfect trial is worth 30, the good one 13 and the weak one zero. The last case deserves a pause. A trial that is right 60% of the time sounds better than nothing, and it is useless here: even when it fails the favourite, the favourite is still more likely to be the right one, $0.28$ against $0.18$. You would hear the result and make the same choice. **Information that changes the decision in none of its outcomes is worth zero, however interesting it may be.**

With 50% of doubt and a good trial, the value is 35, and waiting costs 40. Almost. The team has three ways out before giving up: shorten the trial, test while using, or improve the question the trial asks. A three-week version costs 30 and would already pay off, if the quality did not drop.

This is where the cost of delay meets the value of waiting. The full theory, with the option of abandoning halfway, is in [aula:opcoes].

## A loss that accelerates changes the order of the queue over time
When the loss is constant, a request's place in the queue can be decided once. When it accelerates, it cannot. A request that loses little today may, a month from now, lose more than all the others.

Jan Van Mieghem studied queues in which the cost grows faster and faster with the wait. The rule he proposes uses the **marginal** cost of each type of request at its present age, divided by its service time. With convex costs and the system almost full, this rule comes close to the best possible [@vanmieghem1995].

::: exemplo The old request overtakes
Request A always loses 10 a week. Request B has lost little so far, and its accumulated loss is $0.5\,t^2$, where $t$ is its age in weeks. The marginal cost of B is the derivative, $t$. With the same duration for both, A goes first while B is under 10 weeks old. In the eleventh week, B overtakes.
:::

Whoever works out the priority on the day the request arrives, and never again, leaves B behind for ever. The consequence is a habit rather than a formula: **recalculate the list by age**, at least for items whose loss accelerates.

## One unit, three currencies
Some losses fit in money, some fit in other people's time and some fit in safety or health. Adding everything up in money gives you a single number and a fight about the conversion rate.

An honest way out is to present three lines, without adding them up:

| Line | Unit | Who checks it |
|---|---|---|
| the organisation's money | pounds per week | finance |
| the time of the people served | hours per week, and of how many people | operations |
| risk to people | cases per week, with a range | whoever answers for safety |

The person who decides weighs the three, and their weighting is visible. Converting beforehand hides the choice inside a multiplication.

# quebre
## A famous number that went thirty years without review
Anyone who works with medicines learns early on that a day of delay costs 4 to 5 million dollars in lost sales. The figure appears in proposals, contracts and presentations. The study centre at Tufts University went looking for its origin. It came from estimates made in 1993, which took the yearly sales of a bestseller of the time and divided them by 365 [@tufts2024, p. 2].

The team redid the sum with 645 medicines launched since 2000. A day of sales was worth, on average, about 800 thousand dollars. A day of clinical trials in the middle and final phases cost close to 40 thousand [@tufts2024, p. 2-5]. The number that guided decisions for decades was five to six times larger than the average product justified.

Three mistakes add up here, and none is exclusive to the pharmaceutical industry.

**The extreme case became the rule.** The sum used an exceptional product and was applied to any other.

**Nobody gave it an expiry date.** Each person who quoted the figure quoted whoever had quoted it before.

**A total became a rate by division.** This mistake survives in the new sum, and here the reading is ours. Dividing total sales by the number of days gives the *average* day. A patented medicine has a fixed end, the second clock in this lesson. What a day of delay takes away is a day of the mature phase, not an average day. Whether higher or lower, depending on each product's curve and on discounting, the right value is a different one.

The study has limits of its own: it measures sales and not profit; it leaves out products with no sales in 2022; and the centre that published it lives close to the sector it studies. Even so, it does what is missing in almost every company: it goes back to the origin of a repeated number and shows the method.

## The emergency network that nobody could switch off
In 2015, the British interior ministry approved the replacement of the radio network used by the police, the fire service and ambulances with a new one, running over the commercial mobile network. The old one would be switched off in 2020. It is one of the few cases where the cost of delay was calculated, published and followed by an independent audit over the years.

```svg alt="Four forecasts on a timeline from 2015 to 2030. In 2015, switch off in 2020. In 2018, at the end of 2022. In 2021, at the end of 2026. In 2023, no date" legenda="The switch-off date for the old network moved three times. The blue dot is the year the forecast was made; the arrow, the year promised. In 2023, the ministry would only say it would be after 2026. Data from the reports of the UK audit office."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M34 200H364" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M34 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="34" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2015</text><path d="M144 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="144" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2020</text><path d="M254 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="254" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2025</text><path d="M364 196V204" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><text x="364" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">2030</text><path d="M34 50H138" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="34" cy="50" r="5" fill="#6aaeff"/><path d="M130 43l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="148" y="55" font-size="15" fill="#e6edf3" text-anchor="start">2020</text><path d="M100 86H202.900000000001" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="100" cy="86" r="5" fill="#6aaeff"/><path d="M194.900000000001 79l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="212.900000000001" y="91" font-size="15" fill="#e6edf3" text-anchor="start">end of 2022</text><path d="M166 122H290.900000000001" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle cx="166" cy="122" r="5" fill="#6aaeff"/><path d="M282.900000000001 115l9 7-9 7" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="300.900000000001" y="127" font-size="15" fill="#e6edf3" text-anchor="start">end of 2026</text><path d="M210 158H349.199999999998" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="7 7"/><circle cx="210" cy="158" r="5" fill="#6aaeff"/><path d="M341.199999999998 151l9 7-9 7" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /><text x="200" y="163" font-size="15" fill="#fb8b8b" text-anchor="end">no date</text><text x="40" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">When the old network was due to be switched off</text><text x="200" y="250" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">every extra year: the old network is still paid for</text></svg>
```

In 2016, the auditors recorded the estimate: a 12-month delay would cost up to 475 million pounds [@nao2016, p. 10]. That is about 9 million a week. In 2019, with the programme already reset, the estimate came in another form: the old network cost 1.7 million pounds a day, and the new one, once complete, would cost 0.7 [@nao2019, p. 8]. In 2023, keeping the old one would cost at least 250 million a year, the new one had already used up 2 billion, and the switch-off date had ceased to exist [@nao2023, p. 6-7].

Read it like someone auditing their own spreadsheet.

**The gross cost is not the cost of delay.** The number that catches the eye in 2019 is 1.7 million a day. That is the price of the old network. With the new one ready, 0.7 would still be paid. The difference, 1.0 million a day, is what the delay charges. Whoever uses the gross figure inflates the sum by 70%.

**Someone who gained from the delay was inside the project.** In 2016, one of the main suppliers of the new network bought the owner of the old one. The auditors warned that it might benefit from the delay [@nao2019, p. 12]. Years later, the competition authority, in a provisional finding, said that the double role reduced the incentive to deliver, and that the lack of an alternative left the government in a weak position to negotiate [@nao2023, p. 17]. The cost of delay on one side of the table was revenue on the other.

**Knowing the number did not speed anything up.** The programme used the estimate to design incentives and contracts. The delays came from integration, requirements and badly defined roles, which a value per week does not solve.

**The hurry was a problem too.** The 2023 recommendation is that the new plan should use realistic deadlines, and not an arbitrary date for switching off the old network [@nao2023, p. 11]. A high cost of delay, repeated for years, pushes the organisation into promising dates it does not meet. Each broken promise costs more than the week it tried to save.

Our reading stops in March 2023. What happened afterwards was not checked here.

The lesson about contracts fits into one question to ask every supplier: **"how much do you invoice per month while this is not ready?"** If the answer is more than zero, the incentive has to be dealt with in writing.

## The sector's most cited case, read calmly
The report from the shipping company Maersk Line is the main shop window for the cost of delay in software. The numbers are impressive. The time between the queue and production fell from 208 to 108 days in one system. The average return per dollar invested was six times the company average in one system and eleven times in the other. And the top quarter of requests was worth a thousand times more than the bottom quarter [@arnoldyuce2013].

What does the report allow us to conclude? The storyteller has an interest: one of the authors sells consultancy in the method. That invalidates nothing, and it calls for a second reading.

| What the text says | What is missing for it to be evidence |
|---|---|
| the gains appeared after the change | eight practices came in together; the authors themselves say that the effect does not come from one alone |
| a return 6 and 11 times higher | it is an *estimated* return, with estimates created by the new method; before it, there was no measure per request |
| two systems improved | they were chosen, not drawn at random; there is no comparison system |
| some requests are worth 1,000 times more than others | it measures the spread of the estimates; if they contain large errors, the real spread is smaller |

The last row is subtle. If every true value were equal and people made large errors, the list would also show a few enormous requests. Part of the distance between top and bottom is a difference in value, and part is a difference in optimism. The report does not separate the two. In [aula:vpl] there is a sum of how much the first on the list tends to disappoint.

And there is one result that survives the criticism, because it does not depend on any estimate being right. The most experienced person in the room insisted that one request was the most urgent. When the group estimated all of them with the same method, eight went ahead of it [@arnoldyuce2013]. The value of the exercise lay in making every request answer the same questions, and in leaving the assumptions visible to anyone who wanted to dispute them.

The authors also say that senior managers wanted to hold people to account for wrong estimates, and that they resisted: with punishment, only safe ideas would appear, such as cutting staff. Keep that passage for the part about ethics.

## "Each year of delay costs 4.64%": what that sentence measures
Bent Flyvbjerg, Mette Skamris Holm and Søren Buhl analysed transport projects. For each extra year between the decision and the delivery, the cost overrun rises by 4.64 percentage points on average [@flyvbjerg2004, p. 10]. It is one of the sentences most often used to argue for speed in infrastructure. Four details are in the paper itself.

- **The range is wide.** The 95% interval runs from 2.10 to 7.17 [@flyvbjerg2004, p. 10].
- **Time explains little of the variation.** The $R^2$ is 0.117 [@flyvbjerg2004, p. 9]. Almost nine tenths of the difference between projects comes from something else.
- **There are 111 projects**, those with information on duration, out of a total of 258 [@flyvbjerg2004, p. 12].
- **It is construction cost**, without financing [@flyvbjerg2004, p. 10]. The benefit that did not arrive is also left out. In this lesson's vocabulary, it is a cost of prolonging, not a cost of delay.

And the direction of cause is uncertain. A slow project may become expensive, and a project that became expensive may be slow while it looks for money. The data show that the two go together. Using them to promise that cutting a year saves 4.64% goes beyond what they support.

## Does the market punish the delay, or the bad news?
Kevin Hendricks and Vinod Singhal studied 101 companies in the United States that announced a delay in launching a product. On the announcement, market value fell by 5.25% on average [@hendricks1997]. In another study, with 450 companies, profitability was worse in the three years around the announcement, and the effect was stronger in smaller companies [@hendricks2008].

They are the best large-scale measures we found, and they have a filter. Only **announced** delays get in, from companies listed on the stock market. Those who announce tend to have a delay too large to hide, and the announcement reveals more than the date: it says that the project is in trouble. The fall measures the price of the whole piece of news. Applying 5.25% to an internal system that slipped by two weeks makes no sense.

## Does delivering fast bring more success? It depends on how you measure "fast"
A doctoral thesis from Erasmus University Rotterdam brought together the studies on development speed and product success. At first sight the answer is clear: speed and success go together, on every measure [@cankurtaran2014, p. 42].

Then the author separated the studies by the quality of their method. In those that measured speed in absolute terms, such as months, instead of asking whether the team was "faster than the competition", the link with financial success stopped being significant. Random samples also weakened the relation. She notes the irony herself: the more rigorous choices tend to erase the effect, and the less rigorous ones tend to produce it [@cankurtaran2014, p. 46-47].

There is a plausible explanation, and it is ours. People who launched a successful product remember the project as fast. The question "were you quick?" partly measures the result.

For your report, the consequence is practical. "Fast companies earn more" does not support a cost of delay. What supports it is the mechanism of your own case: which loss is running, since when, and what part of it the delivery prevents.

## Rushing has a price too, and it does not appear in the same report
If being late costs 10 a week, is it worth paying up to 10 to gain a week? Only if the hurry does not damage something else.

::: debate What schedule pressure does to software
**It speeds up and makes worse.** A systematic review from the University of Oulu selected 102 papers. Most of the higher-quality studies report higher productivity and lower quality under time pressure [@kuutila2020, p. 1].

**It may help, up to a point.** The same review describes a study of 66 projects in which more schedule pressure reduced time and effort, and in which *budget* pressure had a U shape: a little helps, too much gets in the way [@kuutila2020, p. 40].

**It may even improve quality, under narrow conditions.** A laboratory experiment with students at a German university tested a model in which people take shortcuts to meet impossible deadlines. When the unrealistic deadlines were seen as permanent, and missing one stopped being shameful, the shortcuts decreased [@basten2021].

The three fit together. In the short term and on familiar tasks, pressure buys speed. The bill for quality arrives later, for another team, and so it seldom enters the spreadsheet of whoever asked for the hurry.
:::

Kathleen Eisenhardt found something similar in deciding, rather than in delivering. In eight microcomputer companies, the leadership teams that decided quickly used **more** information and considered **more** alternatives than the slow ones [@eisenhardt1989]. They were eight companies in a frantic sector, in the 1980s. The clue is still good: deciding fast is not deciding with less. It is already looking at the data when the question arrives.

## Three dissertations, the same kind of delay, three pockets
A civil engineering programme at the Federal University of Pará, in northern Brazil, produced something rare between 2016 and 2019: three dissertations that calculate the opportunity cost of delayed buildings, each from a different person's point of view. Read together, they show that "what does the delay cost" does not have a single answer.

| Who loses | What was counted | Result |
|---|---|---|
| the builder, with data from 30 projects by one company | site, head office, rising price of materials, late receipts, image | 946 thousand reais a month; almost 21 million over the most frequent delay, of 22 months [@tomas2016, p. 81] |
| the buyer of the flat, in a case study | rent paid while waiting, court and lawyers' fees, psychological treatment in two of the three scenarios | 164 thousand reais on average in the scenario without treatment, about 20% of the value of the property [@franca2019, p. 79] |
| society, in a project of the university itself | care for children that did not take place | 41 children seen in five years, against 160 planned [@estumano2019, p. 64] |

The three pockets belong to different people, and a company's internal report tends to have only the first. The second comes in when it turns into a lawsuit. The third almost never comes in, because there is nobody to send the invoice.

Notice the unit in the third as well. The author could have stopped at the cost of the building. She counted children, and then looked for what the same care would cost in private clinics. It is the technique of equivalent rent, the same one the court used, applied to a public service.

These are case studies, with debatable choices: a single company, a single building, prices from a few clinics. Two exercises further on redo part of the sums.

## Stalled public works: a cost of delay with no line in the budget
In 2018, Brazil's Federal Court of Accounts gathered 38,412 contracts for works with federal money. More than 14 thousand, or 37.5%, were stalled or unfinished, with a planned value of 144 billion reais [@tcu1079, p. 8]. In the survey of April 2025, there were 11,469 out of 22,621, or 50.7%, with education and health accounting for 70% of the stoppages [@tcu2025]. The two lists differ in size and in composition, so the higher percentage does not prove that things got worse.

The 2019 report attempts what almost nobody does: translating the stoppage into **a service that did not exist**. It counted the nurseries of a federal programme whose building had stalled, multiplied by the capacity of each model and reached almost 75 thousand places [@tcu1079, p. 17]. The number has an owner, a unit and a method. That is why it can be checked, and the check yields one of the exercises in this lesson.

Why do works that have already been paid for stay half built? A postgraduate study at PUC-Rio used a database of more than 75 thousand small projects and estimated that more than 40% of those started never finish. It then compared municipalities where the election was decided by the narrowest of margins, a design that comes close to a lottery. Where the group in power changed, the inherited works that were under construction were delivered less often; the more recent projects, more often. The author's reading is one of electoral incentive: finishing an opponent's project gives the credit to the opponent [@anesi2020].

This is cost of delay with political theory inside. The loss belongs to whoever would use the nursery. The gain from not finishing belongs to whoever decides. No spreadsheet corrects a delay that serves the person who controls it. Before presenting the number, ask: **who is better off if this does not come out?** In companies, the answer shows up when directors change, and the previous management's projects lose priority without anyone redoing a single sum.

## Who waits and who makes others wait
The sociologist Javier Auyero spent six months watching the waiting room of the main welfare office in Buenos Aires. He takes up an idea from Barry Schwartz: waiting time is distributed in society more or less as power is [@auyero2011, p. 7]. And he adds what waiting does to people. With no date, with muddled information and orders to come back next week, they learn that they have to be patient. They become, in his words, patients of the state rather than citizens [@auyero2011, p. 5].

Bring that to the queue of requests. The directors' requests have a cost of delay worked out by an analyst. Those from the contact centre have an open ticket. When prioritisation uses cost of delay, whoever knows how to do the sum gains priority over whoever only knows about the problem. The method that promised to end the reign of the loudest voice may reward the best-made spreadsheet.

There is also the loss that nobody records because it falls on people outside. A two-hour queue to collect a test result costs the clinic zero. If the spreadsheet only has a line for the organisation, the system that would solve the queue appears with no cost of delay, and loses to an internal dashboard.

Three practices reduce the damage:

- **The same form and the same help for everyone.** Whoever has no analyst is given one.
- **A compulsory line for the time of the people served**, even if the amount in money is left blank.
- **A wrong estimate does not become a judgement of a person.** If it does, estimates begin to protect the estimator, as the Maersk report describes.

## When the unit is not money
Timothy Hanna and colleagues gathered 34 studies, with more than 1.2 million patients, on delays in cancer treatment. For surgery, every four extra weeks were associated with a risk of death 6% to 8% higher [@hanna2020]. At the start of the pandemic, a guide from the United Kingdom's public health service considered that several operations, among them all colorectal ones, could wait 10 to 12 weeks with no predicted effect on the outcome. The authors calculated that going from 6 to 12 weeks, in that case, would raise the risk by about 9% [@hanna2020].

The case teaches method, not medicine.

**A rate per period lets you answer for any length of time.** The authors assume that the risk multiplies every four weeks. For breast surgery, 1.08 per period becomes $1.08^2 = 1.17$ in eight weeks and $1.08^3 = 1.26$ in twelve. It is a curve that accelerates, the fifth shape.

**The evidence is observational.** Nobody draws lots for who waits. Those who waited longer may already have been in worse condition, and the authors name this as the main limitation [@hanna2020].

**A time limit can be a rule rather than a sum.** Brazilian law gives anyone who receives a cancer diagnosis the right to start treatment in the public health system within 60 days, or sooner if the case requires it [@lei12732, art. 2]. The law does not calculate. It sets a ceiling, because some waits should not be negotiated case by case with those who have the least strength to negotiate.

If your system is part of such a chain, such as appointments, reports or the allocation of places, do not put it in a queue ordered by money. Treat the time limit as a constraint and optimise the rest. Clinical decisions belong to health professionals.

## When not to calculate
- **The decision is small and reversible.** If discussing it costs more than getting it wrong, decide.
- **There is a legal duty or a risk to people.** Comply. The sum helps you choose *how*, not *whether*.
- **The organisation is not going to change the order of anything.** A number that moves no decision is wasted work, and it also teaches people that estimating is pointless.
- **The value would be used to squeeze people.** "Each day of your holiday costs 30 thousand" is an indecent use of a correct sum. The cost of delay measures the project. The cause of the delay is almost always in the queue, the dependency or the decision that took too long, and not in the person at the end of the line.

# agora
## Exercises, from warm-up to qualifying exam

::: exercicio 1. The library moves
A library is moving to another building, and the new one is six weeks late. Per week, in thousands: rent on the old building, 9, with a receipt; removal company on standby, 4, with a contract; five members of staff tied up with packing, who would otherwise be cataloguing the collection, 6. What does the delay cost?
:::

::: solucao
Cash goes out at 13 a week, or 78 over six weeks. The 6 for the staff is not cash: the payroll would be paid in any case. It is the value of the work that was not done. With it, the total is 19 a week and 114 over six.

Show both lines. If someone asks "how much do we save if the building is ready tomorrow?", the answer in cash is 13 a week. And look for what is missing: how many people went without the library. That does not fit in any of the three lines.
:::

::: exercicio 2. Which clock is it?
An enrolment system grows from 0 to 12 of gain per week over eight weeks, and then stays at 12. The school year ends 40 weeks after the planned date, and the system will then be rebuilt. The delivery will be five weeks late. Work out the loss if the end is fixed. Then work it out supposing that the gain depended on the calendar.
:::

::: solucao
**Fixed end.** The last five weeks are lost, all in the mature phase: $5 \times 12 = 60$.

**Calendar.** The first five are lost, during the climb. The gain in week $t$ is $12t/8$, and the area is $\tfrac{12}{8}\cdot\tfrac{5^2}{2} = 18.75$.

The difference is more than threefold. Whoever says "those are the weak weeks" is using the wrong clock for a system with an end date.
:::

::: exercicio 3. How much lead time?
Use the durations in the table: 10 weeks with a 20% chance, 13 with 40%, 16 with 20%, 20 with 15% and 26 with 5%. A penalty charges 30 per week of delay, and arriving early costs 2 a week. When should you start? And if the penalty is 60?
:::

::: solucao
The level of protection is $30/32 = 93.75\%$. The cumulative chances are 20%, 60%, 80%, 95% and 100%. The first to reach 93.75% is the one at 20 weeks.

With a penalty of 60, the level is $60/62 = 96.8\%$, and only 26 weeks reach it. **Doubling the penalty brought the start forward by six weeks**, because the tail of the distribution is long. Reducing the chance of the 26-week case, for example with a prototype of the most uncertain integration, may be cheaper than buying that lead time.
:::

::: exercicio 4. The date that makes people decide
A task costs 50 and stops a loss of 4 a week. The board weighs next quarter with $\beta = 0.8$. Show that it puts the task off. What penalty per week, created from outside, would make it act?
:::

::: solucao
The limit in the theorem is $50/54 = 0.926$. As $0.8 < 0.926$, it puts the task off, every week.

To act, it needs $K \le \beta(K+c+m)$, or $c + m \ge K(1-\beta)/\beta = 50 \times 0.25 = 12.5$. As $c=4$, the extra charge has to be 8.5 a week.

The "charge" may be symbolic: a duty to open the next meeting by reading out the total lost since the last one. The theorem says that it has to weigh more than twice the real loss, which helps to explain why gentle reminders do not work.
:::

::: exercicio 5. Check the court
The 2019 report states that type 1 nurseries take 188 children and type 2, 376. The table below it uses 376 for project 1, with 79 stalled buildings, and 188 for project 2, with 60 buildings [@tcu1079, p. 17]. The table's total is 74,392 places. How much changes if the text is right and the table is swapped?
:::

::: solucao
In the table, the two projects add up to $79 \times 376 + 60 \times 188 = 29{,}704 + 11{,}280 = 40{,}984$. With the values in the text, $79 \times 188 + 60 \times 376 = 14{,}852 + 22{,}560 = 37{,}412$. The total falls by 3,572, to 70,820.

The headline "75 thousand children" would become "71 thousand". The report's conclusion does not change, and neither version can be chosen without seeing the nursery designs. The exercise shows something else: a number can only be corrected by someone outside when it comes with its unit, its quantity and its method. That is what the court published.

A second caution: a place is not the same as a child out of school. Some of the children may have a place elsewhere. "Places that do not exist" is what the sum supports.
:::

::: exercicio 6. Two dissertations, pencil in hand
**(a)** At the builder, the monthly cost of 945,991 reais includes 316,334 for running the head office [@tomas2016, p. 81]. Would that amount cease to exist if the buildings were ready on time? Redo the total for 21.92 months without it.

**(b)** For the university building, the author uses 34,056 reais per child per year, the average price in private clinics, and works out the value of the care that *did* take place [@estumano2019, p. 63-65]. Work out the value of the care that did not, and compare it with the building's budget of 2,224,814 reais.
:::

::: solucao
**(a)** The head office exists for the whole company. Without the delay, it would still be open, looking after other projects. Unless the delay forced the company to hire people or rent space, it is not incremental. Without it, the figures are 629,656 a month and about 13.8 million in total, instead of 20.7. A third of the result was on that line.

There is a defence: if the delay stopped the company from starting new projects, the office was tied to old ones, and the true cost is the profit of the projects that never started. It may even be more than 316 thousand. But it is a different number, with a different proof.

**(b)** With 160 planned and 41 seen, 119 child-years of care were missing. At 34,056 each, that is 4,052,664 reais, or 1.8 times the building's budget. The loss lies in the missing ones; the 41 were seen.

The result has three weak points. It assumes that the 160 children would have come. It uses the price of two clinics with very different hourly rates. And it does not deduct what the university would spend to see more people. The third is the most important: the gain from a delivery is the benefit *minus* the cost of running it.
:::

::: exercicio 7. Prove that waiting can pay
A project yields 10 a week, for ever, and costs $K$. The price $K$ falls at a rate of $q$ per week, that is, $K(t) = K_0(1-q)^t$. Ignore interest. Show that there is a date when buying is right and that, before it, waiting is better.
:::

::: solucao
Waiting from week $t$ to week $t+1$ loses 10 and saves $K(t)-K(t+1) = qK(t)$. Waiting pays while $qK(t) > 10$, that is, while $K(t) > 10/q$.

As $K(t)$ always decreases, and tends to zero, there is a first week in which $K(t) \le 10/q$. From then on the inequality never holds again, because $K$ keeps falling. So you buy in that week, neither before nor after.

With $K_0 = 2{,}000$ and $q = 1\%$, the frontier is $K = 1{,}000$, and the purchase happens in week 69. If $K_0 \le 10/q$, you buy at once. The exercise is a portrait of storage, solar panels and AI models: "it will get cheaper" is a good reason to wait when the fall per week is larger than the loss per week, and not as a matter of principle.
:::

## A case with more than one defensible answer

::: exercicio 8. The portal at the Nascente Laboratory
The laboratory is fictional and the numbers, in thousands of pounds, were invented. A portal to deliver test results costs 600 and takes 14 weeks, with a 30% chance of taking 20. The same team has another project, lasting 10 weeks, with a cost of delay of 18 a week, accepted by everyone. On the table:

- **Operations:** the call centre spends 14 a week on giving out results alone. There are invoices.
- **Sales:** "we lose 40 a week in customers". No source. A trial at two sites, for six weeks, suggested 10 a week, with a range of 4 to 16.
- **Contracts:** the old system's contract ends in week 26. Renewal charges 180 for the whole year.
- **Finance:** prefers to wait for the next budget, in 20 weeks. Money earns 12% a year.
- **Security:** wants three weeks of tests before publication. There is a 25% chance of finding a flaw that would cost 100 more if it appeared later.
- **Clinical management:** 35 patients a week receive their result two days later. It does not want to put a price on that.
- **Engineering:** the part that eliminates the phone calls can be delivered in 5 weeks.

Recommend an order and say what would change it.
:::

::: solucao A defensible answer, with comments
**The portal's cost of delay.** 14 measured, plus 10 from the trial, with a range: 24 a week, between 18 and 30. The 40 from sales stays out until it has a source, along with the question of where it came from.

**Waiting for the budget.** Twenty weeks at 24 is 480. The contract ends before delivery, for certain: another 180. Interest returns 26. Even using only what has invoices, waiting costs 434. It is ruled out in every scenario, and it is the only conclusion that does not depend on any disputed estimate.

**Which project first.** With the portal ahead, the other one is 15.8 weeks late on average and loses 284. With the other one ahead, the portal is 10 weeks late and loses 240, and in 30% of cases it goes past week 26: another 54. Total, 294. It is a tie.

The flip is at 23 a week. At 14, the other one goes first. At 54, the number from sales, the portal wins comfortably. **The order depends on precisely the value that nobody has confirmed.** Whoever presents 284 against 294 as the answer has not understood their own sum.

**Breaking the tie by slicing the portal.** First the 5 weeks that eliminate the phone calls, then the other project, then the rest. Compared with doing the whole portal first, the other project loses 90, the sales part loses 100 and the contract risk costs 54. In return, the call centre stops spending almost 11 weeks earlier, on average, and that gives back 151. The balance is 93, against 284 and 294. The best option was on nobody's list.

**Security.** The tests prevent 25 on average. If they hold up the delivery by three weeks, they cost 72. The answer is not to cut the tests. It is to run them during construction, and the first slice lets them start early. If the flaw could expose health data, the 100 is wrong, and the sum stops being the criterion.

**The patients.** They are 35 people a week. The line goes into the recommendation, without conversion. It weighs in favour of including the delivery of results in the first slice, if it fits.

**What would change the recommendation:** the slice not being ready in 5 weeks; the contract accepting monthly renewal, which would remove the step; or sales showing where the 40 comes from.

**How to mark it.** Two points for each item: separates measured from estimated and deals with the 40; sees the step in week 26 and the chance of crossing it; works out the flip and recognises the tie; proposes splitting the delivery; keeps the patients visible without inventing a price. Two points off for anyone who hands in an order without saying what would reverse it.
:::

## For Monday: one page that fits any proposal
Fill it in before the next meeting where someone says "let's look at this later". The example is the cold store.

| Field | Example filled in (fictional) | What it prevents |
|---|---|---|
| What stops happening with the delivery | fish thrown away because of temperature | a vague benefit |
| Loss per week, measured | 4.8 of waste, plus 1.0 of overtime | a number without an origin |
| Loss per week, estimated | 1.2; range of 0.5 to 3; by whom, on what day | a guess dressed as an invoice |
| What ends the project | nothing fixed; calendar loss | the wrong clock |
| Dates when the price jumps | replacement of the store, planned for October | a straight line |
| What waiting would bring | nothing was named | postponement without a reason |
| Who pays for the wait | the co-operative and those who lose a day's fishing | a cost that changes pockets |
| Flip value | 0.19 a week, against interest | precision spent in the wrong place |
| If it is "not now", when it returns and with whom | 15 March, with the waste records | not doing in disguise |

The last row is the one that changes meetings most. Accept the postponement, and ask for the date. A "no" with a date is a decision. A "later" without a date is a cost without an author.

For the conversation, three sentences that tend to work better than the number alone:

- "We measured 5.8 a week. The rest is my estimate, and I can show where it came from."
- "What would you need to see to decide today? Could I bring it within a week?"
- "If we wait until March, it will have been 70, and nothing we know will have changed. Is that what we want?"

## A small study you can do
**Question.** In an organisation, how much of the time between request and use is deciding, and how much is work?

**Method.** Choose 30 deliveries from the last year, drawn at random from the full list, cancelled ones included. For each, note five dates: request, approval, start, delivery and first real use. Ask two people to date ten of them separately, to see whether they agree on what counts as "use".

**Analysis.** Compare the median of each stretch rather than the mean, because a few very long deliveries distort it. Multiply the stretches of waiting by a cost of delay given as a range. Show the points, one by one.

**Threats to validity.** Informal requests have no date. Cancelled deliveries vanish from the systems. And people who know that the queue is being measured may approve faster only while the study lasts.

**Care.** The study is about the queue. Agree in writing that no name appears in the result. A report that turns into a league table of who is slow puts an end to the honesty of the next one.

# lembrar
## What is still under discussion

::: aberto Are cost of delay estimates accurate?
The reports show that estimating changes the order of the queue. We did not find, in this search, a study comparing the predicted cost of delay with the one measured after delivery, in software. The most cited report describes the pressure to hold people to their estimates and does not present that check [@arnoldyuce2013]. **How to investigate:** choose deliveries from the last two years with a recorded estimate and measure, with the data source that the estimate itself named, how much of the loss stopped. **Threat:** only the estimates of approved projects are kept. **What would change practice:** if the order holds even with wrong values, rough estimates are enough.
:::

::: aberto Does speed cause financial success?
The best synthesis we read shows that the link disappears when speed is measured in absolute terms, and asks future studies to report their context better [@cankurtaran2014, p. 46-47]. **How to investigate:** use delays caused by something external, such as the bankruptcy of a supplier shared by several companies, to compare similar products. **Threat:** the shock that delays may also change the market.
:::

::: aberto How much of the hurry comes back as defects?
The review from Oulu found contradictory results on schedule pressure, and asks for studies with a better described context [@kuutila2020, p. 2]. **How to investigate:** in a single codebase, match the weeks before an external date with the defects found in the following six months. **Threat:** the hardest work is also delivered close to the deadline. **What would change the conclusion:** equal defects in both periods, on tasks of the same kind.
:::

## What would change this lesson's mind
**"Separate measured from estimated."** The rule assumes that an invoice is more reliable than a judgement. That is true for what was spent, and may be false for what would be prevented. If trials showed that invoices in your area predict real savings badly, the comparison column should come first.

**"Postponing without a reason is spending."** It assumes that someone thought about the reasons and found none. Experienced people sometimes feel that it is too early and cannot say why. Give them a week and a question, "what would you need to see?", before you treat silence as an answer.

**"Calculating helps."** The British emergency network had the number from the start and ran late all the same. The number is useful when there is someone with the power to change the order, the contract or the scope. Without that person in the room, it becomes decoration.

## If you keep four questions
1. **What ends this project?** A loss that is already running, a date that does not move or its own wear. The answer changes the sum tenfold.
2. **If we delivered today, which line would cease to exist next month?** The rest is not cost of delay.
3. **What will waiting bring, and on what day?** Without an answer, it is spending.
4. **Who waits, and who gains from the waiting?** If they are different people, the number alone will not convince anyone.
