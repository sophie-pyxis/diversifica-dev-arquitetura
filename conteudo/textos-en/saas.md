# ideia
## Four numbers that describe a single machine
On the first pass, recurring revenue, churn and acquisition cost appeared as parts of one sheet. We can now say precisely why they do not come apart. A subscription is a **stock** with two doors. The stock is the subscriber base. New people come in through one door; those who cancel leave through the other. Everything else is a price placed on top of that movement.

::: definicao The minimal model in this lesson
Let $N_t$ be the base at the end of month $t$, $a$ the arrivals per month, $c$ the fraction that cancels each month, $m$ the monthly margin per subscriber and $C$ the cost of bringing one subscriber in. Then:

$$ N_{t+1} = (1 - c)\,N_t + a \qquad\qquad \text{surplus}_{t+1} = m\,N_{t+1} - C\,a $$

The first line is about people. The second is about money. None of the four letters appears alone.
:::

The model is poor on purpose: it treats $a$, $c$, $m$ and $C$ as constants and every subscriber as the same. The parts that follow break those assumptions one at a time, and each break matches a mistake that real companies have made.

Massimiliano Bonacchi, Kalin Kolev and Baruch Lev, who studied subscription companies listed in the United States, reached the same list by another route: average revenue per customer, cost to acquire, cost of service and churn. They also warn that the parts push against each other. Raising the price or cutting the service lifts the margin and lifts churn too [@bonacchi2015, p. 1025-1026]. Improve one number at a time and you usually pay the bill in another.

## Recurring revenue is not revenue, and it is not cash either
**MRR** stands for monthly recurring revenue; **ARR**, for the annual version. Both sound like accounting terms, and neither is. Accounting revenue is born when the service is delivered. Cash is born when the money arrives. Recurring revenue is a third thing: a **rate**, the speed at which today's contracts would earn if nothing changed.

An annual plan pulls the three apart. A singer pays £600 on 1 October for twelve months of Pauta. The case is invented; the rule comes from CPC 47, the Brazilian revenue standard, equivalent to IFRS 15.

| On 31 December | Amount | Where it comes from |
|---|---|---|
| Cash received | 600 | the October payment |
| Revenue for the year | 150 | three of the twelve months delivered |
| Contract liability | 450 | nine months still owed to the customer |
| MRR | 50 | 600 ÷ 12 |
| ARR | 600 | 50 × 12 |

The third name deserves attention. The standard uses **contract liability** for the obligation to deliver what the customer has already paid for [@cpc47, item 106]. That 450 is not a surplus: it is a debt, owed in service. A company that sells many annual plans in December has full cash, small revenue and a large debt of work. If it spends the cash as if it were profit, it will spend nine months serving people with no new money.

## Every company writes its own definition, and someone counted
The first pass said there is no standard for these acronyms. That statement can be measured. In 2022, Ordway, which sells billing systems and so has an interest in the subject, read the annual reports of about 125 software companies listed in the United States. Sixty-six mentioned ARR or a variant, and 54 of those explained what they meant. The explanations differed on points that change the number: whether monthly plans count; whether a customer who has signed but not started counts; whether a late renewal keeps counting; whether consulting counts [@ordway2022, p. 2-3].

The same report found three families of calculation: the current monthly price times twelve, the total contract value spread over the months, and last month's revenue times twelve [@ordway2022, p. 3]. See what the three do with **one single contract**, invented for the lesson. It runs for 14 months, 2 of them free and 12 at £500. In the latest month there was £300 of extra usage.

| Method | Sum | ARR |
|---|---|---|
| Current price times twelve | 500 × 12 | 6,000 |
| Contract value spread out | 6,000 ÷ 14 × 12 | 5,143 |
| Last month times twelve | 800 × 12 | 9,600 |

The largest is almost double the smallest, and nobody lied. The difference lies in the definition.

Retention behaves the same way. In another study from the same firm, covering 135 companies, 97 published **net retention**, which measures how much the revenue from older customers grew or shrank. There were 30 names for it [@ordway2024, p. 16, 18]. And only 7 of those publishing the net figure also showed the **gross** one, which ignores increases and reveals losses [@ordway2024, p. 20]. We will see later what that absence hides.

::: definicao Six terms, with what each one leaves out
- **MRR:** the sum of monthly prices in active contracts. Leaves out taxes, unpaid bills and cost.
- **Customer churn:** exits in the month ÷ base at the start of the month. Leaves out the size of whoever left.
- **Gross revenue retention:** the revenue that customers from a year ago still pay, capped at what they used to pay. Never above 100%.
- **Net revenue retention:** the same sum, with increases. Can go above 100%.
- **CAC:** sales and marketing spending ÷ new customers. Leaves out those who would have come anyway.
- **LTV:** the margin expected from a customer while they stay. It is a forecast, and the other five are measurements.
:::

The last line is the most often forgotten. Five of these terms look back and can be checked against a database. LTV looks forward. It has a margin of error, and that margin almost never appears.

## LTV has more than one owner too
Siddharth Singh and Dipak Jain gathered the definitions in the academic literature and showed that they differ in subtle ways. Dwyer adds up expected benefits less the costs of serving, and does **not** subtract the acquisition cost. Berger and Nasr do. Kumar, Ramani and Bohling speak of cumulated cash flows, discounted at the cost of capital [@singh2013, p. 3-4]. Their proposal clears up the confusion with two names: the value of a **customer**, for someone who has arrived, and the value of a **prospect**, which includes the cost of bringing them in [@singh2013, p. 4-5].

The difference settles arguments. For someone who already subscribes, the 360 has been spent and will not return: the question is how much it is still worth looking after them, and CAC plays no part. For someone who has not come yet, the 360 is a choice. Using the same LTV in both conversations invites you to count CAC twice or not at all. This lesson follows the first pass: LTV is margin, before CAC, and the two are compared side by side.

## The contract changes what you can see
Fader and Hardie separate two situations. In a **contractual** one, leaving is observed: the person cancels or does not renew. In a **non-contractual** one, nobody tells you. A shop that sells single scores does not know whether the conductor who bought in March has gone or is rehearsing [@fader2007, p. 77, 84].

The word "churn" has a direct meaning only in the first case. In the second, what you have is a probability that the person is still active, inferred from their history. Many companies that sell credits or usage, with no monthly fee, borrow the vocabulary of subscriptions and invent a rule: "anyone who has not bought for 90 days has left". The rule can be useful. It is a decision, and moving from 90 to 120 days changes churn without changing anybody.

## Neighbours that answer other questions
| Question | Where it lives |
|---|---|
| How long does spending take to come back, in general, and what does that hide? | [aula:payback] |
| What does it cost to serve one unit the business recognises? | [aula:unitario] |
| Which customer loses money today? | [aula:margemunit] |
| How do we compare money from different dates? | [aula:vpl] |
| Would this gain have happened without the spending? | [aula:roiarmadilha] |
| Is the base growing, standing still or shrinking, and at what margin? | this lesson |

# imagine
## What the pool shows and what it hides
**Where it is right.** Enrolment costs first and the monthly fee pays back later. Someone who leaves in the second month left a loss. It is all there.

**Where it misleads.** A swimming school has a size. When the lanes are full, enrolling one more person calls for another pool, and the margin per pupil changes in a step. In software, serving one more subscriber costs little up to a point, and the feeling that "there is room for everyone" makes advertising always look good. The limit of software tends to appear elsewhere: in support, in onboarding and, as the next part shows, in churn itself.

**What it hides.** At the pool, absence is seen. The teacher knows who stopped coming. In a digital subscription, someone can pay for eight months without opening the app, and the sheet records a loyal customer. Stefano DellaVigna and Ulrike Malmendier followed 7,752 people at three gyms in the United States. Those who chose the monthly fee of more than 70 dollars went 4.3 times a month on average, at more than 17 dollars a visit, with a 10-dollar pass available [@dellavigna2006, p. 694]. The recurring revenue from those months is real. Whether it signals satisfaction or forgetting, the sheet does not say.

# preveja
## "Twelve months to recover" holds for those who stay twelve months
The answer on the first pass divides 360 by 30 and gets 12 months. The sum is right for **one** subscriber who does not leave. But with 5% leaving each month, a good share go earlier.

Follow a hundred subscribers who arrived together. They cost 36,000. In the first month, all hundred pay and leave 3,000 of margin. In the second, 95 pay. In the third, about 90. After twelve months, the group has left 276 pounds for each person who joined, and not 360. The group's money comes back in month 18.

$$ \text{margin built up to month } n = m\,\frac{1-(1-c)^n}{c} \qquad\Rightarrow\qquad n^* = \frac{\ln\!\left(1 - \dfrac{C\,c}{m}\right)}{\ln(1-c)} $$

With $m = 30$, $c = 0.05$ and $C = 360$, the result is 17.9.

```svg alt="Margin built up per person who joined: the line for one who stays crosses 360 in month 12; the line for the whole group, in month 18" legenda="Both lines start together. The yellow one bends because fewer people pay each month. The group's money comes back six months later."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M50.0 20.0L50.0 230.0L384.0 230.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M50.0 118.4L376.0 118.4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M50.0 230.0L63.0 220.7L76.0 211.4L89.0 202.1L102.0 192.8L115.0 183.5L128.0 174.2L141.0 164.9L154.0 155.6L167.0 146.3L180.0 137.0L193.0 127.7L206.0 118.4L219.0 109.1L232.0 99.8L245.0 90.5L258.0 81.2L271.0 71.9L284.0 62.6L297.0 53.3L310.0 44.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round"/><path d="M50.0 230.0L63.0 220.7L76.0 211.9L89.0 203.5L102.0 195.5L115.0 187.9L128.0 180.7L141.0 173.9L154.0 167.4L167.0 161.2L180.0 155.4L193.0 149.8L206.0 144.5L219.0 139.5L232.0 134.7L245.0 130.2L258.0 125.9L271.0 121.8L284.0 117.9L297.0 114.2L310.0 110.7L323.0 107.3L336.0 104.2L349.0 101.2L362.0 98.3" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><circle cx="206" cy="118" r="7" fill="#6aaeff"/><circle cx="283" cy="118" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50.0 230.0L63.0 220.7L76.0 211.9L89.0 203.5L102.0 195.5L115.0 187.9L128.0 180.7L141.0 173.9L154.0 167.4L167.0 161.2L180.0 155.4L193.0 149.8L206.0 144.5L219.0 139.5L232.0 134.7L245.0 130.2L258.0 125.9L271.0 121.8L284.0 117.9L297.0 114.2L310.0 110.7L323.0 107.3L336.0 104.2L349.0 101.2L362.0 98.3"/></circle><text x="196" y="60" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">one who stays</text><text x="256" y="192" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">the whole group</text><text x="58" y="110.4" font-size="15" text-anchor="start" fill="#a9b7c6">cost: 360</text><text x="206" y="250" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">12</text><text x="282.7" y="250" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">18</text><text x="50" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="362" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="210" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">months after arriving</text></svg>
```

The formula carries a warning that the division does not. If $C$ is greater than $m/c$, the logarithm does not exist: the group **never** pays back what it cost, however long you wait. In that case the simple division still answers with a number of months and an air of normality. That is what happened with the magazine adverts on the first pass: 700 ÷ 30 would give 23 months or so, and the loss is certain.

There is a reading as a ratio that works as a shortcut. Call $k$ the ratio of LTV to CAC. When monthly churn is small, the group's recovery time is roughly $-\ln(1 - 1/k)$ times the average stay.

| LTV ÷ CAC | Share of the average stay used to recover |
|---|---|
| 1.2 | 179% |
| 1.5 | 110% |
| 1.67 (Pauta) | 92% |
| 2 | 69% |
| 3 | 41% |
| 5 | 22% |

The table gives an arithmetic reason to prefer high ratios. Many people repeat that a good ratio is 3. In this search we did not find a study showing that companies above 3 live longer; the pages that repeat the rule belong to suppliers and funds. What can be proved is more modest: below about 1.58, the group takes longer to pay back the spending than a person stays, on average.

## The average stay is not the common stay
"People stay 20 months" is another sentence that intuition misreads. Twenty is the mean, pulled up by a few who stay for a long time. At 5% a month, half of a group has left by month 14, and only 36% reach month 20. Plan support for "the 20-month subscriber" and you plan for a minority.

## A churn rate measured in one month is a wide guess
Ten exits in 200 make 5%. If the month were repeated with the same habits and different luck, 6 might leave, or 14. The Wilson interval, which handles small proportions well, puts the true rate between 2.7% and 9.0%, with 95% confidence.

Now carry that range into LTV. At 2.7%, each customer is worth 1,096. At 9.0%, 335, which is less than the 360 they cost. **The same month of data is compatible with an excellent business and with one that loses money.** No discussion about the decimal places of LTV makes sense before this sum.

```svg alt="Range of customer value, from 335 to 1,096, with 600 in between and the cost mark of 360 near the left end" legenda="The bar shows the values one month of data allows. The dashed line is the cost. A slice of the bar sits to its left: there, every customer loses money."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">measured churn: 10 in 200</text><text x="78.6" y="62" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">9.0%</text><text x="174.0" y="62" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">5.0%</text><text x="352.56" y="62" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">2.7%</text><rect x="79" y="84" width="274" height="26" rx="13" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><circle cx="174" cy="97" r="10" fill="#facc15"/><path d="M87.6 76.0L87.6 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linejoin="round" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M82.2 97.0L349.0 97.0"/></circle><text x="74.6" y="136" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">335</text><text x="174.0" y="136" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">600</text><text x="352.56" y="136" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1,096</text><text x="93.6" y="168" font-size="15" text-anchor="start" fill="#fb8b8b">cost to bring in: 360</text><text x="200" y="198" font-size="15" text-anchor="middle" fill="#a9b7c6">value of each customer (LTV)</text></svg>
```

The interval assumes that exits are independent. If a federation of choirs cancels ten accounts at once, the true uncertainty is larger.

## What people expect from loyalty
Ask someone to predict what changes with tenure. The common answer: an older customer costs less, accepts paying more and brings friends. Werner Reinartz and V. Kumar tested the three ideas in four companies, with more than 16 thousand customers followed for four years [@reinartz2002, p. 87]. The link between tenure and profit was weak to moderate, with correlations from 0.20 to 0.45. In none of the four was the older customer consistently cheaper to serve. In the one selling technology to companies, they paid 5% to 7% **less** [@reinartz2002, p. 88-89].

The text appeared in a management magazine, with the method summarised, and does not describe any of the four as a subscription business. Treat it as a brake on certainty, and not as the opposite law.

## The contract that binds less can hold more
One more prediction to test. A gym offers a monthly plan, which can be cancelled at any time, and an annual plan, with a commitment. Who stays beyond a year more often? The natural bet is the annual plan: the person signed for twelve months.

In DellaVigna and Malmendier's data, it was the other way round. People who chose the monthly plan were 17% more likely to stay enrolled beyond one year, and they paid more for the freedom to leave [@dellavigna2006, p. 694]. The authors' explanation is that people overestimate their own discipline, both to train and to cancel. In the annual plan, the expiry date forces a decision. In the monthly plan, nobody asks anything.

For anyone reading Pauta's sheet, the warning is double. The type of contract changes the exit curve for reasons that are not satisfaction. And comparing churn in the monthly plan with churn in the annual one, without looking at usage, leads you to praise the plan that makes people forget.

# rodar
## The base has a ceiling, and it does not depend on where you started
Jonas celebrated 15 arrivals. Téo counted 10 exits. The base went from 200 to 205, and the room left thinking that Pauta is growing. It is, and we can already say where it stops.

::: teorema The ceiling of the base
With constant arrivals $a$ and constant churn $c$, where $0 < c < 1$, the base converges to $N^* = a/c$, whatever its starting size.
:::

::: demonstracao
Write $D_t = N_t - a/c$, the distance to the ceiling. Substituting in $N_{t+1} = (1-c)N_t + a$:

$$ D_{t+1} = (1-c)N_t + a - \frac{a}{c} = (1-c)\left(N_t - \frac{a}{c}\right) = (1-c)\,D_t $$

So $D_t = (1-c)^t D_0$. Since $0 < 1-c < 1$, the distance shrinks to zero.
:::

For Pauta, 15 ÷ 5% gives **300 subscribers**. The sheet can show growth every month for years, a little less each time, and the base never gets past that point unless one of the two letters changes. The remaining distance halves every 14 months.

```svg alt="Two curves start at 200 subscribers: with 5% churn the base approaches 300; with 4%, 375" legenda="The dashed lines are the ceilings. Both curves have the same 15 arrivals. What moves the ceiling is churn."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M52.0 20.0L52.0 220.0L384.0 220.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M52.0 106.0L376.0 106.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M52.0 34.8L376.0 34.8" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M52.0 201.0L62.6 191.7L73.2 183.4L83.8 175.8L94.4 169.0L105.0 162.9L115.6 157.3L126.2 152.3L136.8 147.8L147.4 143.7L158.0 140.1L168.6 136.7L179.2 133.7L189.8 131.0L200.4 128.6L211.0 126.4L221.6 124.4L232.2 122.6L242.8 121.0L253.4 119.5L264.0 118.2L274.6 117.0L285.2 115.9L295.8 115.0L306.4 114.1L317.0 113.3L327.6 112.6L338.2 112.0L348.8 111.4L359.4 110.8L370.0 110.4" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><path d="M52.0 201.0L62.6 188.0L73.2 176.0L83.8 164.9L94.4 154.7L105.0 145.3L115.6 136.6L126.2 128.6L136.8 121.3L147.4 114.5L158.0 108.2L168.6 102.5L179.2 97.2L189.8 92.3L200.4 87.8L211.0 83.6L221.6 79.8L232.2 76.2L242.8 73.0L253.4 70.0L264.0 67.2L274.6 64.7L285.2 62.3L295.8 60.2L306.4 58.2L317.0 56.3L327.6 54.7L338.2 53.1L348.8 51.7L359.4 50.3L370.0 49.1" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M52.0 201.0L62.6 191.7L73.2 183.4L83.8 175.8L94.4 169.0L105.0 162.9L115.6 157.3L126.2 152.3L136.8 147.8L147.4 143.7L158.0 140.1L168.6 136.7L179.2 133.7L189.8 131.0L200.4 128.6L211.0 126.4L221.6 124.4L232.2 122.6L242.8 121.0L253.4 119.5L264.0 118.2L274.6 117.0L285.2 115.9L295.8 115.0L306.4 114.1L317.0 113.3L327.6 112.6L338.2 112.0L348.8 111.4L359.4 110.8L370.0 110.4"/></circle><text x="46" y="206.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="46" y="111.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">300</text><text x="46" y="39.75" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">375</text><text x="374" y="154.0" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">5% leave a month</text><text x="178" y="68.75" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">4% leave</text><text x="52" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="179.2" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="370.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="215" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">months, with 15 arrivals a month</text></svg>
```

The consequence for Cora's decision is direct. Bringing churn down from 5% to 4% takes the ceiling from 300 to 375. Bringing in 4 more people a month, with the same churn, takes it to 380. They are almost equal, as in the sum on the first pass. What differs is what happens next: the 4 extra people cost 1,440 pounds every month, for ever, and the ceiling drops back in the month the money runs out.

Net growth is a measure that ages badly. "Plus 5 a month" today, with 200 in the base, will be "plus 2" when the base reaches 260, with the same effort and the same product. Nobody got worse. The bucket is fuller and so it leaks more.

::: experimento Find your ceiling in two minutes
Divide last quarter's arrivals by the quarterly churn rate. Compare the result with today's base. If it is smaller than the base, you are already shrinking, even if last month was good. If it is only a little larger, a target of doubling the base calls for another rate, and not another advert. Repeat it with the bad edge of the confidence interval.
:::

## Growing uses up cash, and there is a top speed
Each new subscriber starts as a hole of 360. Bring in many at once and you dig many holes. The program below starts a company from zero, with 15 arrivals in the first month, and raises arrivals at a fixed pace. It returns the lowest cash balance and the month the balance gets back to zero, over five years.

```python rodar
def simulate(growth, months=60):
    margin, cost, churn = 30, 360, 0.05
    base, arrivals = 0.0, 15.0
    cash, low, low_month, back = 0.0, 0.0, 0, None
    for month in range(1, months + 1):
        base = base * (1 - churn) + arrivals
        cash += base * margin - arrivals * cost
        if cash < low:
            low, low_month = cash, month
        if back is None and cash > 0:
            back = month
        arrivals *= 1 + growth
    return low, low_month, back


for g in (0.00, 0.02, 0.03, 0.04, 0.05):
    low, month, back = simulate(g)
    when = f"back to 0 in month {back}" if back else "no return"
    print(f"{g:.0%} a month: low {low:9,.0f} in month {month:2}, {when}")
```

With steady arrivals, the company needs 38 thousand pounds and pays for itself in three and a half years. At 3% a month, it needs more than 65 thousand and is still below zero in the fifth year. At 5% a month, cash only goes down. **It is the same subscription, with the same LTV and the same CAC.** The business that looks better on the customer chart is the one that runs out of money first.

There is an exact boundary, and it takes four lines to reach.

::: teorema The speed that pays for itself
If arrivals have been growing at a constant rate $g > 0$ a month for long enough, monthly cash is positive if and only if $g < g^*$, where

$$ g^* = \frac{m - c\,C}{C - m} \qquad (C > m) $$
:::

::: demonstracao
Let $a$ be this month's arrivals. Those from $k$ months ago were $a/(1+g)^k$, and a fraction $(1-c)^k$ of them is left. This month's margin adds up every cohort:

$$ m\,a \sum_{k=0}^{\infty} \left(\frac{1-c}{1+g}\right)^k = m\,a\,\frac{1+g}{g+c} $$

This month's spending is $C\,a$. Cash is positive when $m(1+g) > C(g+c)$, that is, when $m - cC > g\,(C - m)$. Since $C > m$, we can divide without flipping the sign.
:::

For Pauta, $g^* = (30 - 18) \div 330 = 3.6\%$ a month, or 53% a year. Above that, every month of growth needs an investor, a loan or payment in advance.

The boundary has a second name. It is the internal rate of return of one subscriber: the rate that brings to zero the present value of paying 360 and receiving 30 a month while they stay. The care this kind of rate needs is covered in [aula:tir]. Here it gains a physical meaning: **a subscription company cannot grow, on its own money, faster than each customer returns.**

```svg alt="Cash balance over 60 months: with steady arrivals it falls to minus 38 thousand and recovers; at 3% a month it reaches minus 65 thousand; at 5% it keeps falling" legenda="Same customer, same cost, three growth rates. Above 3.6% a month, the line does not come back."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M58.0 80.0L384.0 80.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M58.0 20.0L58.0 232.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.3L78.8 97.0L89.2 103.2L99.6 108.2L110.0 112.0L120.4 114.7L130.8 116.5L141.2 117.4L151.6 117.5L162.0 116.9L172.4 115.7L182.8 114.0L193.2 111.7L203.6 108.9L214.0 105.8L224.4 102.2L234.8 98.3L245.2 94.1L255.6 89.7L266.0 84.9L276.4 80.0L286.8 74.8L297.2 69.5L307.6 63.9L318.0 58.3L328.4 52.5L338.8 46.6L349.2 40.5L359.6 34.4L370.0 28.2" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.4L78.8 97.8L89.2 105.2L99.6 111.8L110.0 117.6L120.4 122.7L130.8 127.1L141.2 130.9L151.6 134.1L162.0 136.8L172.4 139.1L182.8 140.9L193.2 142.3L203.6 143.3L214.0 143.9L224.4 144.2L234.8 144.2L245.2 143.8L255.6 143.1L266.0 142.2L276.4 140.9L286.8 139.4L297.2 137.6L307.6 135.5L318.0 133.2L328.4 130.5L338.8 127.6L349.2 124.3L359.6 120.8L370.0 117.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.5L78.8 98.4L89.2 106.7L99.6 114.5L110.0 121.9L120.4 129.0L130.8 135.9L141.2 142.6L151.6 149.1L162.0 155.6L172.4 162.2L182.8 168.8L193.2 175.5L203.6 182.5L214.0 189.8L224.4 197.4L234.8 205.4L245.2 214.0L255.6 223.1" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M58.0 80.0L68.4 89.5L78.8 98.4L89.2 106.7L99.6 114.5L110.0 121.9L120.4 129.0L130.8 135.9L141.2 142.6L151.6 149.1L162.0 155.6L172.4 162.2L182.8 168.8L193.2 175.5L203.6 182.5L214.0 189.8L224.4 197.4L234.8 205.4L245.2 214.0L255.6 223.1"/></circle><text x="52" y="85" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="52" y="148.7" font-size="15" text-anchor="end" fill="#facc15">−65</text><text x="52" y="222.2" font-size="15" text-anchor="end" fill="#a9b7c6">−140</text><text x="300" y="36" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">steady arrivals</text><text x="380" y="172" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">+3% a month</text><text x="212" y="222" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">+5% a month</text><text x="182.8" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="307.6" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="215" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">months; balance in thousands</text></svg>
```

Three levers move the boundary without touching the product. Charging for the year in advance brings cash forward, and creates the debt of service seen in the previous part. Paying commission in instalments, while the customer stays, spreads out $C$. Cutting $C$ with referrals instead of adverts changes the whole sum. None of them improves LTV. Any of them can decide whether the company is alive next year.

## The base and the arrivals are two different portraits
The challenge on the first pass showed that half of the subscribers are choirs, with 2% churn, and half are people on their own, with 8%. Now ask: out of every ten people who **arrive**, how many are choirs?

The intuitive answer is five. In a stable base, it is two. Of the 100 choirs, 2 leave each month; of the 100 people, 8 do. For the base to stay as it is, 2 choirs and 8 people must arrive. Those who leave quickly must be replaced quickly, and so they dominate the entrance and are a minority in the room.

| | Choirs | People on their own | All |
|---|---|---|---|
| In the base | 100 | 100 | 200 |
| Arrive each month, in equilibrium | 2 | 8 | 10 |
| LTV | 1,500 | 375 | |
| Average of those who **arrive** | | | 600 |
| Average of those who **are here** | | | 937.50 |

The last two lines settle an argument that often ends in a vote. The average value of an arrival is $0.2 \times 1{,}500 + 0.8 \times 375 = 600$. That is exactly the LTV on the sheet. The average future value of someone already here is $0.5 \times 1{,}500 + 0.5 \times 375 = 937.50$.

::: teorema A single rate gets arrivals right and the base wrong
In a stable base made of groups with constant churn $c_i$, the LTV calculated from the aggregate rate equals the average LTV of those who arrive. If the groups have different churn, it is lower than the average future value of those who are here.
:::

::: demonstracao
Let $w_i$ be the share of group $i$ in the base. The aggregate rate is $\bar c = \sum w_i c_i$. In equilibrium, group $i$ accounts for $w_i c_i / \bar c$ of the arrivals. The average LTV of those who arrive is

$$ \sum_i \frac{w_i c_i}{\bar c}\cdot\frac{m}{c_i} = \frac{m}{\bar c}\sum_i w_i = \frac{m}{\bar c} $$

The average for those who are here is $m \sum w_i / c_i$. The function $1/c$ is convex, and by Jensen's inequality $\sum w_i/c_i \ge 1/\sum w_i c_i$, with equality only if all the $c_i$ are equal.
:::

The first half is Little's Law in other clothes: base equals arrivals times stay. The general version is in [aula:little]. The second half is the result Fader and Hardie made well known. In their example, with five yearly cohorts of 10 thousand customers, a sum with a single rate values the base at 4.95 million dollars, and the sum by group, at 7.94 million. That is 38% too low [@fader2010, p. 85-87]. At Pauta, 600 against 937.50 is 36% too low.

The proof belongs to this lesson and holds for a stable base. Pauta is still growing, and there the equality is approximate.

**What changes in the meeting.** The group that dominates arrivals leaves 375 and costs 360. The profit on the sheet comes almost entirely from two choirs a month. Jonas's question stops being "how many arrived?" and becomes "how many **choirs** arrived?".

## Discounting for time first sinks whoever was near the edge
The LTV on the first pass adds today's pounds to pounds from three years ahead. With a discount rate $d$ a month and the first payment on arrival, the sum becomes:

$$ \text{LTV} = m\,\frac{1+d}{d+c} $$

At 1% a month, overall LTV falls from 600 to 505. The figure for choirs falls from 1,500 to 1,010, and for people on their own, from 375 to 337. The last one is the one that matters: 337 is **less** than 360. The group that reached profit by 15 pounds, without discounting, makes a loss once we admit that money has a cost.

The choice of $d$ is not a spreadsheet detail, and the finance team is the one that supplies it. The way there is in [aula:vpl].

## Three months are not enough to know whether churn fell
Téo proposed bringing churn among new arrivals down from 5% to 4%. Cora will want to check. Work out what she will see in one quarter.

Fifteen arrive each month. Adding up the months each one spends as a customer, the first three months yield about 87 months of observation. At 5% churn, we expect to lose 4.4 people. At 4%, 3.5. The difference between the plan working and not working is **one person**. Chance produces larger differences every week.

How many people would it take? To tell 5% from 4% in one month, with an 80% chance of noticing the improvement and a 5% chance of false alarm, the usual formula for two proportions asks for about 6,700 subscribers **in each group**. Pauta has 200.

This does not condemn the plan. It condemns the way of checking it. Téo had already given the clue: seven of the ten who left never opened a second score. Opening the second score is an event that happens within days, to almost everyone, and that changes a lot if the help works. To notice a rise from 50% to 80% in that step, with the same confidence, takes about 39 people per group. At 15 a month, half with help and half without, that is a little over five months.

::: exemplo The agreement Cora can sign
- **What we measure first:** the share of new choirs that open the second score within 14 days, with and without Téo's call, chosen by lot.
- **What we decide with it:** if it does not rise, we stop after five months, with 7,500 pounds spent.
- **What we still will not know:** whether those who open the second score stay longer because they were helped, or whether helping only speeds up a habit that holds nobody. That takes a year, and it is written here so that nobody forgets.
:::

The early indicator is a bet about the path between the action and the result. If Téo's call makes people open the score out of politeness, the number rises and churn stays put. That is why the last sentence of the agreement matters as much as the first. Choosing this kind of signal continues in [aula:arvore].

# linhas
## Line 1: recurring revenue needs a ledger, and not a photograph
"At the start of the month, 200 subscribers were paying 50 each." That sentence is a balance. A balance does not explain why it changed. In growing companies, this is the question that eats the most time: recurring revenue went from 150 to 210, and nobody can say whether it was new people, increases or returns.

The remedy is old and comes from bookkeeping: record **movements**, and get the balance by adding them up. Five kinds cover almost everything: new, expansion, contraction, exit and return. The example below is invented.

```sql rodar
create table movement (
  month integer, subscriber text, kind text, amount integer);
insert into movement values
  (1, 'Aurora Choir',  'new',         50),
  (1, 'Goodsong Choir','new',         50),
  (1, 'Davi',          'new',         50),
  (2, 'Eunice',        'new',         50),
  (2, 'Aurora Choir',  'expansion',   30),
  (2, 'Davi',          'exit',       -50),
  (3, 'Goodsong Choir','contraction',-20),
  (3, 'Davi',          'return',      50);
select month,
  sum(amount) filter (kind in ('new', 'return')) as came_in,
  sum(amount) filter (kind = 'expansion') as grew,
  sum(amount) filter (kind = 'contraction') as shrank,
  sum(amount) filter (kind = 'exit') as went,
  sum(sum(amount)) over (order by month) as closing_mrr
from movement group by month order by month;
```

Nobody typed the last column. It is the sum of everything that came before, and so it always closes. Four questions now have an immediate answer: how much came in, how much grew among older customers, how much shrank and how much went.

The ledger also forces decisions that the photograph hides:

- **When does it start?** At signature, at go-live or at the first payment. Ordway found companies that count contracts signed and not yet implemented [@ordway2022, p. 3].
- **When does it end?** At the request to cancel, at the end of the paid period or after ninety days unpaid.
- **Is a return new?** Davi left in month 2 and came back in month 3. Counting him as new raises arrivals and lowers CAC. Counting him separately shows how many "wins" are people who already belonged.
- **Does a discount count?** Is a choir that pays 25 for three months, and 50 after that, worth 25 or 50 in today's line?

None of the answers is the right one. What matters is that there is one, written down, with a date, and that a change of rule recalculates the past. It is the same care that the securities commission of the United States asked for in 2020 from anyone who publishes metrics: a clear definition, how it is calculated, why it is useful, how management uses it. And, when the method changes, say what changed, why and with what effect, recalculating old numbers if need be [@sec2020, p. 4-5].

## Line 2: what goes into the 20 of cost
"Out of every 50, 30 is left after the cost of serving." Almost every dispute about LTV lives on that line. What is a cost of serving?

| Spending | Does it belong in the cost of serving? | Why |
|---|---|---|
| Servers and databases that grow with use | Yes | more subscribers, more spending |
| Card fees | Yes | arise with each payment |
| Support that answers subscribers | Yes | follows the base, in steps |
| Copyright fees for scores, per view | Yes | follow usage |
| The team building new features | No | would exist with 100 or with 400 subscribers |
| Whoever helps a new choir in its first week | It depends | is it a cost of serving or a cost of bringing in? |

The last line is Téo's proposal, and it shows that the boundary is a choice. If first-week help counts as bringing in, CAC rises and the margin stays. If it counts as serving, the reverse happens. Total profit does not change. The ratios do, and the comparison with last month breaks if the rule changes halfway. Decide by what makes the spending grow: first-week help grows with **arrivals**, so it belongs to the cost of bringing in.

Johanna Rantanen interviewed eight subscription software companies, from Finland and the United States, for her master's at Aalto University. She starts from the observation that operating the software and providing services around it cause significant variable costs. And she notes a common movement: charging less for separate services and folding more into the subscription [@rantanen2019, p. i]. Every service folded in is margin that leaves line 2 without anyone touching the price. The 60% figure ages in silence.

**What about taxes?** The price of 50 is what the person pays, and not what the company receives. In Brazil, that gap is changing. As read on 28 December 2026, Lei Complementar 214, the consumption tax reform law, charges the CBS, the new federal contribution, at 0.9% during 2026, as a test, and at the rate the federal government sets, less a tenth of a point, from 1 January 2027 [@lc214, arts. 346, 347]. On the same date, provisions of the old contributions are repealed [@lc214, art. 542]. The IBS, for states and cities, follows another calendar. The margin series of a Brazilian company will show a step in January 2027 that has nothing to do with the product. Ask accounting for revenue net of taxes under both regimes, and mark the step on the chart. To learn which regime applies to your company, talk to whoever answers for its taxes: this lesson does not replace that person.

## Line 3: ten exits, and what lies behind the average
Line 3 looks like the simplest to measure, and it holds the most studied phenomenon in the field. Follow a cohort of customers who joined in the same year and work out, year by year, what fraction renewed. The fraction **rises**. In Fader and Hardie's example, it goes from 63% to 80% over four renewals [@fader2010, p. 86].

The explanation that comes to mind is loyalty: the longer the stay, the stronger the bond. Fader and Hardie showed that it is unnecessary. Imagine that each customer tosses their own coin at the end of each period; if it lands on tails, they cancel. Each person's coin **never changes**. The coins differ from one another. The bad coins leave first. The good coins remain. The group's rate rises, and nobody became more loyal [@fader2007, p. 80-82].

::: definicao The varied coin
Each customer's chance of leaving $\theta$ is constant, and it varies from one customer to another following a beta distribution with parameters $\alpha$ and $\beta$. The fraction of the cohort that renews in period $t$ is

$$ r_t = \frac{\beta + t - 1}{\alpha + \beta + t - 1} $$

It grows with $t$ whenever $\alpha > 0$. The literature calls this model the shifted beta-geometric [@fader2007, p. 80-81].
:::

Their test is a hard one. They took twelve years of real data for two groups, fitted the model using only the first seven and tried to guess the other five. A straight line and an exponential missed year 12 by 81% and 30%, on the low side; a parabola, by 92% on the high side [@fader2007, p. 78]. Redo the model's sum with the data in the table the article publishes:

```python rodar
def varied_coin(a, b, years):
    stays, series = 1.0, []
    for year in range(1, years + 1):
        stays *= (b + year - 1) / (a + b + year - 1)
        series.append(stays)
    return series


# parameters and data: Fader and Hardie (2007), High End group
observed = {1: 86.9, 7: 49.1, 12: 39.4}
model = varied_coin(0.668, 3.806, 12)
single_rate = [0.869**year for year in range(1, 13)]
print("year  observed  single rate   model")
for year, real in observed.items():
    print(f"{year:4} {real:8.1f}% {single_rate[year - 1]:11.1%} {model[year - 1]:7.1%}")
```

The first year's single rate predicts 18.5% of survivors in year 12. The model predicts 37.8%. The figure observed was 39.4%. Project with the early rate and you throw away half of the customers who are going to stay.

::: limite A difference we found when redoing it
The article prints $\alpha = 0.688$ for this group. When we refitted it with the numbers in the table, we obtained 0.668, with the same $\beta$, and that is the value in the program. The text also says the model errs 4% on the high side; with the published data, the error is 4% on the **low** side. The size of the error and the conclusion stay the same.
:::

An honest doubt remained: what if the coins change over time, besides being different? Eleven years later, the same authors and three others built a model that allows for it. When an individual's chance of leaving changes, the data point more towards a **rise** with tenure than a fall. Novelty that wears off, boredom, a new competitor. And the variation between people explained far more than any change within each one [@fader2018, p. 24-25].

**A trap with units.** Five per cent a month is not 60% a year. Each month takes 5% of what is **left**, and over twelve months $1 - 0.95^{12} = 46\%$ leave. Going the other way, annual churn of 20% is not 1.67% a month but 1.84%. The error grows with the rate: 10% a month makes 72% a year, and not 120%, which does not even exist. Anyone who compares their monthly rate, times twelve, with a competitor's annual rate takes fright for no reason. And a company that sells annual contracts has no monthly churn to measure: in eleven of the twelve months, nobody can leave. In that case, the honest sum is about renewals that came due: "of 40 contracts that could leave in October, 6 did".

**For Monday morning.** If your overall churn fell this month, there are three explanations: the product improved, fewer new people came in, or the unstable members of an older cohort have finished leaving. Only the first deserves a party. The table that separates the three has one row per joining cohort and one column per month of tenure.

## Line 4: who arrives depends on the door
"Fifteen arrived." From where? Philipp Schmitt, Bernd Skiera and Christophe Van den Bulte followed for 33 months the 5,181 customers a German bank gained through referrals in 2006, and 4,633 gained by other routes. Referred customers gave a higher margin at first, an advantage that shrank with time, and left less throughout [@schmitt2011, p. 46-47]. Once differences in demographic profile and joining month are removed, they were worth about 16% more over six years; adding the saving in the cost of bringing them in, 25% [@schmitt2011, p. 55].

The number calls for two cautions. After 33 months, 82.0% of the referred were still there, against 79.2% of the others [@schmitt2011, p. 53]: the difference exists and is small in points. And there was no random assignment. People who get referred may differ for other reasons that the bank's data do not show.

In Brazil, Luís Fernando Ferreira studied, in his master's at Insper, a case even closer to Pauta: subscribers to an antivirus sold by an internet provider, over four years of data. The joining channel, the use of promotions and the media investment all influenced the value each customer generated later [@ferreira2016]. The abstract does not give the sizes.

The most used door in software is the free trial, and intuition about it also fails. A leading company in its field assigned 337,724 people in six markets at random to 7, 14 or 30 days of trial, and followed them for two years. The shortest was best when everyone gets the same: 5.59% more subscriptions than with 30 days, which was the house standard [@yoga2020, p. 1-2]. Hema Yoganarasimhan and colleagues also found that the rules designed to maximise immediate conversion did well on retention and profit too. The result comes from a company with almost no competitor. It does not say that 7 days suit Pauta, where a choir rehearses once a week and, in seven days, opens the app a single time.

The practical consequence is that average CAC hides two numbers that should travel together. A promotion that brings people in at half the price, and brings people who leave twice as fast, improves CAC and harms the company. **CAC without the LTV of the same channel is half the information.**

## Line 5: 5,400, and the gap between the average customer and the next one
The first pass already corrected one mistake: sales salaries count. There is another, and it costs more. The 360 is the **average** of the fifteen. What does the sixteenth cost?

| Monthly budget | Arrive | Average CAC | Cost of each extra one |
|---|---|---|---|
| 1,800 | 7 | 257 | |
| 3,600 | 12 | 300 | 360 |
| 5,400 | 15 | 360 | 600 |
| 7,200 | 17 | 424 | 900 |

The table is invented and its shape is the one the first pass foresaw: "the closest people have already joined". On the 5,400 line, the average says 360 and the LTV says 600: there is room. Each of the last three cost 600. The room ran out **there**, and the average will take a while to tell you. Whoever doubles the budget because "LTV is higher than CAC" compares the gain from one customer with the cost of another. The general story, with other examples, is in [aula:roiarmadilha].

Line 5 also has an accounting effect that surprises people in technology. Suppose 1,500 of the 5,400 are commissions paid only when someone signs. CPC 47 requires the incremental cost of obtaining a contract, the one that would not exist without the sale, to be recognised as an **asset** when the company expects to recover it. Commission is the example the standard itself gives. Adverts and fixed salaries, which would exist anyway, are an expense at once. And there is a shortcut: if the asset would last a year or less, it can go straight to expense [@cpc47, items 91-94]. After that, the asset is amortised as the service is delivered [@cpc47, item 99].

Two companies with the same CAC and the same churn can show quite different profits in a year of growth, depending on how much of the spending is commission. When you compare your business with another company's, look for that note. The general reasoning about assets is in [aula:ativo].

## The elasticity everyone quotes, and what it compares
The sentence is famous: 1% more retention is worth five times more than 1% more margin. It comes from a serious article. Sunil Gupta, Donald Lehmann and Jennifer Stuart valued five companies in March 2002 with public data, and calculated that a 1% improvement in retention raises customer value by 3% to 7%; in margin, about 1%; in acquisition cost, 0.02% to 0.3% [@gupta2003, p. 1].

The number is right, and the comparison misleads. See where it comes from. With $r = 1 - c$ and discounted LTV:

$$ \text{LTV} = \frac{m(1+d)}{1+d-r} \qquad\Rightarrow\qquad \varepsilon_r = \frac{r}{\text{LTV}}\frac{\partial\,\text{LTV}}{\partial r} = \frac{r}{1+d-r} $$

With annual retention of 85% and a discount of 12%, $\varepsilon = 0.85 \div 0.27 = 3.1$, the start of the article's range. Now put in Pauta's monthly numbers: $0.95 \div 0.06 = 15.8$. Is Pauta's retention five times more "powerful"? No. What changed was the size of the step. Raising 95% by 1% means going to 95.95%, that is, cutting **19% of exits**. Cutting a fifth of cancellations and improving a hundredth of the margin are not equal efforts, and elasticity places them side by side as if they were.

The management question has another shape: how much does each improvement **cost**, and how much does it return? In pounds per pound spent, retention can win or lose. In Cora's case, the two almost tied.

Fader and Hardie add that, when customers differ from one another, published elasticities sit **below** the true value [@fader2010, p. 85]. The two criticisms point in opposite directions and live together: sensitivity is high, and comparing percentages does not tell you where to put the money.

## What the software must keep for these sums to exist
The sums in this lesson do not come out of a ready-made dashboard if the system did not keep the facts. Whoever designs the platform decides, in the first year, what can be asked in the third.

1. **Movement, and not state.** A subscriber table with an "active" column erases history. Keep each change with a date and a reason.
2. **Two dates on each movement.** When it happened and when it was recorded. A backdated cancellation must not change a report the board has already seen without leaving a trace.
3. **Cohort and joining channel, written on arrival.** Rebuilding the channel afterwards is guesswork.
4. **Reasons for leaving kept apart:** asked to leave, or the card failed. They are two problems, with two repairs.
5. **Usage that causes cost, per subscriber.** It is the bridge to [aula:margemunit].
6. **One definition in one place.** If sales, finance and product each calculate churn in their own spreadsheet, the meeting will be about the spreadsheet. That subject belongs to [aula:conflitonumero].

Item 4 pays back quickly and almost never appears. Someone who left because their card expired did not give up singing.

## What changes in Brazilian reports on 1 January 2027
On 28 December 2026, there are four days to go before CPC 51 applies to listed companies in Brazil. It replaces the presentation rules and creates a category: the **management-defined performance measure**. It is a subtotal of income and expenses that the company uses in public and that conveys management's view of performance. Anyone who uses one must explain and reconcile it in a note, inside the audited statements [@cvm237, items 117, 121-123]. The same resolution repeals the 2022 rule on LAJIDA, the Brazilian name for EBITDA [@cvm237, art. 2].

The detail that matters here is in the list of what **stays out**. A subtotal of income only, a financial ratio and a non-financial measure do not belong to the category [@cvm237, item B116]. By our reading, ARR, churn, net retention and LTV÷CAC fall outside. They remain free, outside the note, with no compulsory reconciliation. An "adjusted profit before acquisition cost", on the other hand, would fall inside. The next part shows a company that published exactly that. The interpretation belongs to this lesson; whoever signs the statements should confirm it.

# quebre
## Groupon: the profit that appeared once the cost of bringing people in was removed
The mistake on the first pass was to use revenue instead of margin. Its sibling is more elegant: use margin and hide CAC. One company did that in an official document, and the story sits in the files of the securities commission of the United States.

In 2011, Groupon applied to register for a share sale. It created its own measure of profit, which left out three kinds of spending: marketing to bring in subscribers, pay in shares and the costs of acquisitions. In 2010, the operating loss was 420 million dollars. In the company's own measure, the year showed a **profit** of 60.5 million. Not all of the gap is CAC, and it was CAC that the commission challenged, in a letter of 29 June, because it is spending that repeats. The company replied that it was only removing what served to win new subscribers. Two months and three rounds later, it agreed to drop the measure [@auditanalytics2012].

A later letter shows that the discussion went on from another side. The company expected to reduce its marketing, which had added up to 345.1 million dollars in the first half of 2011 alone, and said that existing customers would not be affected, because that spending was not aimed at them. The commission told it to explain that expectation to the public. It also found that gross billings, which include the merchants' share, received too much prominence next to revenue [@sec2011, p. 1-2].

It was not an isolated case. The following year, Vonage, an internet telephone company, published a profit "before marketing" and received the same objection: spending that repeats cannot vanish from the sum [@auditanalytics2012].

The argument both made has something true in it. Spending to bring people in buys years of future margin, and treating it as this month's expense distorts the reading of a growing company. This lesson has defended that from its first line. What brings the measure down is the missing half, by our reading: it removed the cost **without putting the question of staying in its place**. If those who arrived go away, that spending has to be repeated every year, and it becomes a cost of existing. A number that removes CAC and does not show churn promises the future without presenting it.

**The question that remains:** if you stopped marketing today, how many customers would you have twelve months from now? Anyone who cannot answer cannot call marketing an investment.

## Retention above 100% while almost half of the customers leave
Net retention is the favourite number in investor presentations. Above 100%, it says that revenue from older customers grows by itself. Look at the same Pauta base twelve months later, with one invented detail: ten choirs became federations and went from £50 to £500 a month.

| One year later | Sum | Result |
|---|---|---|
| Subscribers left | 115 of 200 | 57.5% |
| Gross revenue retention | 115 × 50 ÷ 10,000 | 57.5% |
| Increase from ten choirs | 10 × 450 | 4,500 |
| Net revenue retention | (5,750 + 4,500) ÷ 10,000 | 102.5% |

The sheet says 102.5%. Eighty-five people have gone. All the good news lives in ten contracts, and almost half of the revenue now depends on them. If two do not renew, net retention falls to 92.5%.

The net number answers a legitimate question: if I stop selling today, does revenue shrink? It does not answer another: does the product work for most of the people who buy it? That is why gross retention should stand beside it. Remember that, in Ordway's count, 90 companies showed the net figure without the gross one, and only 7 showed both [@ordway2024, p. 20].

## The people you try to hold may leave because of it
The path looks natural. A model points to those most at risk of leaving. The team rings them, offers a better plan, and churn falls. Eva Ascarza, Raghuram Iyengar and Martin Schleicher tested the most generous version of this with a mobile operator, by random assignment: recommending a plan that would be **cheaper** for the customer. In the group that received nothing, 6% left within three months. In the group that received the recommendation, 10% [@ascarza2016].

The offer increased churn. Part of the explanation lies in those who declined: they left far more than the comparison group [@wharton2015]. The call interrupted a habit and invited people to do sums. Those who never thought about their phone bill started to.

Ascarza took the idea further with two field experiments. The highest-risk customers were not the best targets. It pays to look for those who **change their mind because of the action**, which is another list [@ascarza2018].

| | Would leave without contact | Would stay without contact |
|---|---|---|
| **Stays after contact** | here the action pays | the contact was wasted |
| **Leaves after contact** | the contact was wasted | the action **caused** the exit |

A risk model fills in the columns. The money depends on the rows, and the rows only appear with a group that receives nothing. A model can guess every exit right and help nobody to prevent one.

Eino Rask, in a master's at Aalto University, shows the care this needs in software for companies. With data from 2019 to 2024 from a supplier in Finland, the best model found **every** exit in the test set. The variable with most weight was an internal score of "relationship strength" [@rask2025, p. 3]. The author warns that it is a single company, that the calculation of the score is not public and that part of the training examples was created by a statistical technique [@rask2025, p. 89]. Add one question: the score is given by whoever looks after the customer. If it drops once the customer has already said they are leaving, the model learnt to read the notice, and not to foresee it.

In Brazil, Douglas Martinelli studied what happens when churn becomes a target on each account manager's portfolio at a bank. He compared one year before and one after. The result was **negative** for retention [@martinelli2020]. It is a before-and-after study, read here only in abstract, and other things may have changed at the bank. It is enough to shake the certainty that measuring improves. The general mechanism is the one in [aula:goodhart].

## Retaining people by hiding the door
There is a cheap way to lower churn, and it improves nothing: make cancelling hard. Recent research lets us say how much that earns and what it costs.

::: debate Is inertia good business?
**It earns a lot, from those who have already signed.** Liran Einav, Ben Klopack and Neale Mahoney used data from a large card network. In the month a card is replaced, and the person has to renew on purpose, cancellations soar. They estimate that friction in cancelling doubles sellers' revenue on average, **holding fixed the initial number of subscribers** [@einav2025].

**It scares off those who have not signed yet.** Klaus Miller, Navdeep Sahni and Avner Strulov-Shlain randomised offers to 1.4 million readers of a European newspaper. Some received a trial that turned into a paid subscription if nothing was done. The others, a trial that ended by itself. Automatic renewal cut take-up of the trial by 35%, and the total number of people who became subscribers over 20 months by 23% [@miller2026, p. 1-3]. In the first months, the newspaper earned more. After a year, the advantage flipped [@miller2026, p. 3].

**Where each side is right.** The first group speaks about the base; the second, about the door. The numbers do not contradict each other: the condition in bold, "holding fixed", is exactly what the second study released. A company that measures only the base will see the gain and miss the loss, because those who declined the offer are not in any table.
:::

In the newspaper experiment, those who stayed through automatic renewal hardly used the site [@miller2026, p. 3]. The estimate is that 83% to 92% of the people prone to forget **know** it and protect themselves [@miller2026, p. 4]. The trap catches the minority who do not know. An ethical question remains: what share of your recurring revenue comes from people who forgot?

The most expensive case so far is public. In September 2025, Amazon accepted, in the United States, a negotiated court order with the Federal Trade Commission over Prime: a civil penalty of 1 billion dollars and a fund of 1.5 billion for consumers [@ftc2025, p. 8]. The definition of who is eligible includes anyone who **tried to cancel and did not manage to finish** the process, or accepted by mistake an offer to stay [@ftc2025, p. 4]. Cancelling can no longer be difficult, costly, confusing or time consuming, and it must exist through the same medium used to sign up [@ftc2025, p. 6-7]. The company neither admitted nor denied the allegations [@ftc2025, p. 3].

Brazil has a new rule. Decreto 13.135, of 9 October 2026, in force since November, replaced the 2022 decree on customer service. A request to cancel is processed at once, through every channel used to sign up, in the same menu, without sending the person to another agent [@decreto2026, art. 20]. Read its reach before applying it: it covers services regulated by the federal government and digital financial services under the Central Bank [@decreto2026, art. 1]. A sheet-music app, in principle, is outside it and inside the Consumer Protection Code. Check with your lawyers.

**A test of decency that is also a test of management.** Give notice before renewing. If the notice brings revenue down, what fell was not recurring revenue. It was recurring forgetfulness.

## The value worked out from customers is not the price of the company
If each subscriber has a value, adding them up ought to give the value of the company. The idea succeeds in part. In the article by Gupta, Lehmann and Stuart, the total came close to market value for Capital One, Ameritrade and E*Trade. For Amazon and eBay, it fell far below: 0.82 billion dollars against 5.36 billion, in Amazon's case. The authors wrote, honestly, that either the market was exaggerating or the model was missing something [@gupta2003, p. 16-17].

More than twenty years later, we know that the model was missing something. It counted customers buying the same products. It had no line for businesses that did not exist yet. The lesson serves any LTV spreadsheet: it projects the present with care and is blind to what the company has still to invent, for better and for worse.

With more data, the relation reappears. Bonacchi, Kolev and Lev gathered 576 quarters from 31 subscription companies, from 2002 to 2010. The estimated value of customers moves with the share price and helps to predict future profit, even after allowing for what the balance sheet already showed [@bonacchi2015, p. 1025, 1030]. It is an association, in companies that **chose** to publish these data, and the authors treat that choice with a statistical adjustment. Daniel McCarthy, Peter Fader and Bruce Hardie were harder on the field: they said earlier models did not portray well how customers arrive and leave, nor reach the standard of finance, and proposed another, applied to DISH and Sirius XM [@mccarthy2017].

## Maximising the value of each customer can shrink the company
The last mistake is the subtlest, because whoever makes it is doing everything this lesson taught. Xavier Drèze and André Bonfrer showed, with a model, that choosing actions to maximise each customer's LTV leads to a smaller and less profitable base than maximising the value of the whole, present and future [@dreze2008, p. 1].

Their comparison is with natural resources. Looking at one customer at a time treats them as a mine: you extract as much as you can until it runs out. Looking at the base treats it as a lake with fish: what you take today changes what there will be tomorrow, and there is replenishment [@dreze2008, p. 4-5]. In practice, whoever maximises LTV squeezes harder, with more messages, more offers, more increases, because the individual sum does not see the cost of rebuilding the base. And they pay too much to replace people, because they accept spending up to the whole LTV on each arrival.

It is a theoretical result, with its own assumptions, and not a measurement in companies. It works as a counterweight: LTV serves to ask whether a customer pays their way. It does not serve, alone, to decide how to treat them.

## When to leave these metrics in the drawer
- **Fewer than a hundred customers, or less than a year of history.** Count people, read the conversations of those who left, and do not calculate LTV. The range of uncertainty will be larger than the decision.
- **Long contracts, and few of them.** With eight customers on three-year terms, "monthly churn" means nothing. Make a list of renewals, with the date and risk of each.
- **One-off purchases.** Without a contract, leaving is not seen. Use models made for that, or the repurchase rate, under that name.
- **Public services, health, social care.** Someone who stops coming may have got better. Retaining them is not the aim.

# agora
## A one-page sheet for the next meeting
Copy it, change the numbers and take it with you. Each line exists because of a mistake shown in this lesson. The example is Pauta.

| Field | Filled in |
|---|---|
| Definitions | MRR = sum of monthly prices in active contracts already live. Exit = request to cancel, on the date of the request. Version 2, of 01/12/2026 |
| Base and movement | 200 at the start; +15 new; 0 returns; −10 exits; 205 at the end |
| Churn with its range | 5.0% in the month; between 2.7% and 9.0% |
| Reasons for leaving | 7 never opened a second score; 2 expired cards; 1 asked to leave |
| Churn by group | choirs 2%; people on their own 8% |
| Margin per subscriber | 30, after servers, card fees, support and copyright |
| Cost of bringing in | 360 on average; 600 for the last three; salaries included |
| Money back | 12 months for one who stays; 18 months for the group |
| Ceiling of the base | 300, at today's rates |
| Speed that pays for itself | up to 3.6% a month |
| Net and gross retention | both, side by side |
| What we do not know | whether early help changes how long people stay; answer in 12 months |

The last line is the one that changes a meeting most. It frees the presenter from the duty of being certain.

## The same meeting, with and without the sheet
The dialogue is invented, with the people from Pauta, a month later.

**Without the sheet.** Jonas: "Eighteen arrived, a new record." Téo: "But 13 left." Jonas: "Because the base grew." Téo: "Because the product confuses people." Cora: "Let us invest in both." Nobody changed their mind, and the budget was split in half.

**With the sheet.** Jonas: "Eighteen arrived. Three were choirs." Mirela: "A sixth of the arrivals. What did each choir cost?" Jonas: "I did not separate them. The choirs came from the regional gathering, which cost 900." Mirela: "Three hundred per choir, against 1,500 of margin: 3,600 left over from the three. The other fifteen people took 4,500 of the budget and should leave 5,625: 1,125 left over from the fifteen." Téo: "Thirteen left. With a base this size, it may be the same 5% as before: between 3.7% and 10.6%." Cora: "So we do not know whether it got worse, and we do know where the choirs are. When is the next gathering?"

The second conversation has no more data. It has the same data with the joining channel, the range and the margin beside them. The number of choirs, which was a detail, became the decision. And the discussion about churn, which would have taken an hour, ended in one sentence: we cannot tell yet.

## Six questions for the LTV someone else brought
1. Is it revenue or margin? What spending came off first?
2. How many customers and how many months did the churn rate come from? What is its range?
3. Is it one rate for everybody? What happens if you separate by joining channel?
4. Does the cost of bringing in include salaries? Is it the average, or that of the last ones to arrive?
5. How many months of stay does the calculation assume, and how many months has the company existed?
6. Who gains if this number is high?

The fifth tends to end conversations. A company 14 months old that publishes an LTV of 60 months is showing, for the most part, an assumption.

## Exercises, from warm-up to qualifying level

::: exercicio 1. The community radio's ceiling
A radio station has 480 monthly supporters. Each month 24 arrive and 6% leave. What is the ceiling? Is the station growing or shrinking? How many arrivals would it take to reach 600?
:::

::: solucao
The ceiling is 24 ÷ 0.06 = 400. The base is above it and shrinking: next month 28.8 leave and 24 arrive. A ceiling of 600 needs 600 × 0.06 = 36 arrivals a month. With the same 24, churn would have to fall to 4%. The team may have been celebrating "24 new ones a month" for a year.
:::

::: exercicio 2. Three portraits of the same plan
On 1 September, a cooperative sells an annual plan for £1,200, paid up front. Give, on 31 December, the cash, the revenue recognised, the contract liability, the MRR and the ARR. Which number would someone use to look bigger?
:::

::: solucao
Cash: 1,200. Revenue: four months of 100, or 400. Contract liability: 800. MRR: 100. ARR: 1,200. Anyone who wants to look bigger shows ARR or cash as if it were the year's revenue. The warning sign is hearing "we made" without knowing which of the five lines the word refers to.
:::

::: exercicio 3. Is this door worth it?
Margin of 40 a month, churn of 10% a month, cost of bringing in of 320. Work out the LTV, the payback time for one who stays and the payback time for the group. Then include a discount of 1% a month.
:::

::: solucao
LTV = 40 ÷ 0.10 = 400. For one who stays, 320 ÷ 40 = 8 months. For the group: $\ln(1 - 320 \times 0.10 / 40) \div \ln 0.9 = \ln 0.2 \div \ln 0.9 = 15.3$, that is, in month 16. The average stay is 10 months: the group returns the money after the average person has already left. With discounting, LTV = $40 \times 1.01 \div 0.11 = 367$. It still covers the 320, with 47 to spare. A 15% rise in the cost of bringing in would finish it off.
:::

::: exercicio 4. Prove the discount limit
Show that, if each customer pays at the start of the month and the discount rate is $d$, then $\text{LTV} = m(1+d)/(d+c)$. Then show that it tends to $m/c$ when $d$ tends to zero, and that it is always lower than $m/c$ if $d > 0$ and $c < 1$.
:::

::: solucao
The payment in month $k$, counting from zero, happens with probability $(1-c)^k$ and is worth $m/(1+d)^k$ today. The sum is geometric, with ratio $q = (1-c)/(1+d) < 1$:

$$ \text{LTV} = \frac{m}{1-q} = \frac{m(1+d)}{(1+d)-(1-c)} = \frac{m(1+d)}{d+c} $$

With $d \to 0$, $m/c$ is left. To compare, $\frac{1+d}{d+c} < \frac{1}{c}$ is equivalent to $c + cd < d + c$, that is, $cd < d$, which holds when $d > 0$ and $c < 1$.
:::

::: exercicio 5. The improvement nobody made
A company has 100 customers with 2% churn and 100 with 8%, and stops marketing. Show that the overall churn rate falls every month without any customer changing. What wrong decision can this cause?
:::

::: solucao
After $t$ months, $100 \times 0.98^t$ and $100 \times 0.92^t$ are left. The weight of the first group is $w_t = 1/(1 + (0.92/0.98)^t)$, which grows with $t$. The overall rate is $0.08 - 0.06\,w_t$, and so it falls. It goes from 5% to 3.9% in twelve months.

The wrong decision is to give the credit to whatever was done in the period, such as cutting the support team. The opposite direction misleads too: when marketing returns and new people arrive, the rate rises, and someone concludes that the product got worse.
:::

## A case with more than one defensible answer

::: exercicio 6. Compasso Network, a qualifying case
A fictional case. Compasso sells diary software to music schools. You have four hours and one page to advise the board on whether to accept £6 million from a fund, on condition of doubling the base in 12 months.

- **Sales:** MRR of 400 thousand, 1,000 schools at 400 a month. LTV÷CAC of 5. "We lack money to grow, not a market."
- **Finance:** margin of 70% of the price. In the quarter, 90 schools came in and 60 left. Sales and marketing spending in the quarter: 540 thousand. Commissions sit in the assets, and not in that spending: another 135 thousand.
- **Support:** of the 60 that left, 41 had been there less than four months. Ten large networks account for 30% of revenue, and three renew in April.
- **Product:** net retention is 108%. Gross retention "is not tracked".
- **Fund:** cites a similar company that doubled in a year.

Do the missing sums, point out the conflicts and make a recommendation.
:::

::: solucao
**The sums.** Quarterly churn: 60 ÷ 1,000 = 6%, or about 2% a month. With 60 exits, the 95% range goes from 4.7% to 7.7% in the quarter. Margin: 280 a month. LTV with a single rate: 280 ÷ 0.02 = 14 thousand. Sales's CAC: 540 ÷ 90 = 6 thousand, a ratio of 2.3. CAC with commissions: 675 ÷ 90 = 7.5 thousand, a ratio of 1.9. **Sales's 5 does not appear in any sum**; using revenue instead of margin, 20 thousand ÷ 6 thousand would give 3.3. Ask how it was obtained.

**The ceiling.** 30 arrivals a month ÷ 2% = 1,500 schools. Doubling to 2,000 does not fit today's rates, with any amount of patience. Reaching 2,000 in 12 months takes about 113 arrivals a month, almost four times today's pace, or 1,355 in the year.

**The money.** If each arrival cost the same 7.5 thousand, 1,355 arrivals would cost 10.2 million. The 6 million do not pay for the target, and the cost tends to rise when the pace almost quadruples. The speed that pays for itself is $(280 - 0.02 \times 7{,}500) \div (7{,}500 - 280) = 1.8\%$ a month.

**The conflicts.** Two thirds of the exits are recent arrivals: speeding up arrivals multiplies exactly that group, and the overall rate will rise. The net figure of 108% lives alongside the loss of customers, and the missing gross figure hides it. Three renewals in April may move the result more than the whole plan.

**Defensible recommendations.**

- *A. Refuse the condition and propose another.* Accept less money, in stages, with the first tied to schools still being there at four months.
- *B. Accept, with the target renegotiated* to 1,350 schools and a separate budget for onboarding, because a competitor with money may sign the large networks first.
- *C. Wait for April.* It costs three months and reveals what three of the ten networks that make up 30% of revenue will do.

**Marking criteria (10 points).** Recalculates CAC with commissions and notices that the 5 does not add up (2). Uses margin, and not revenue (1). Works out the ceiling and shows that the target does not fit (2). Compares the money with the number of arrivals needed (1). Links early exits to the plan to speed up arrivals (1). Asks for the gross figure and the renewal of the three networks (1). Recommends with a condition that would change their mind (1). Says what they do not know, with a range (1). An answer that chooses B with these sums is worth more than one that chooses A without them.
:::

## A research project that fits in one semester
**Question.** Does a notice before automatic renewal change how long Brazilian subscribers stay, and their trust?

**Method.** With a partner company, random assignment: half receive a notice seven days before the charge, with a button to cancel; half receive only the receipt. Follow cancellations, usage and the return of those who left for six months.

**Size.** To notice a change from 5% to 7% churn in the month of the notice takes about 2,200 people per group. Redo it with the company's own rate.

**Threats.** The company that agrees to take part already thinks of itself as fair. Assignment by person leaks if two people from the same school compare messages. Six months do not show the effect on reputation, which Miller and colleagues only saw after a year.

**Ethics.** People in the group without notice must be able to cancel as readily as the others. Set in advance the difference that ends the study. Usage data are personal: see [aula:lgpd].

# lembrar
## Where the discussion is open
::: debate Retain or bring in?
**For retaining first.** Retention has the highest elasticity [@gupta2003, p. 1], those who leave early do not return what they cost, and churn puts a ceiling on the base.

**For bringing in.** Older customers are not, as a rule, cheaper or more profitable [@reinartz2002, p. 88-89]. Retention campaigns can increase churn [@ascarza2016]. And a company with 200 customers does not yet know its own rate.

**Where each side is right.** The ceiling sum settles part of the conflict. Far from the ceiling, arrivals dominate growth. Near it, only churn moves it. Work out how far away you are before choosing a side. The synthesis belongs to this lesson.
:::

::: debate Do customers become more loyal with time?
**Yes**, says the practice of the trade, leaning on cohort curves that rise. **Not necessarily**, say Fader and Hardie: the curve rises by selection, even with each person unchanged [@fader2007, p. 81-82]. The 2018 work went further and found, where individuals change, signs of weariness [@fader2018, p. 25]. The dispute has a consequence: whoever believes in growing loyalty relaxes about older customers.
:::

## Open problems, and how to investigate them
::: aberto Do subscription metrics help investors, or select who publishes them?
The evidence that customer value moves with share prices comes from 31 companies that decided to release the data, up to 2010 [@bonacchi2015, p. 1030]. The authors themselves point to the lack of uniformity as an obstacle. **Data:** annual reports since 2018, with the definition each company used. **Method:** compare what happens when a company changes its definition of ARR or stops publishing gross retention. **Threat:** whoever changes the definition is often changing the business too.
:::

::: aberto How long does the effect of making it easier to leave last?
Miller and colleagues ask that the finding be read as one specific case [@miller2026, p. 6]: one newspaper, with one price, in one country. It remains to be repeated in software for companies, where the person who cancels is not the person who uses it. **Data:** the Brazilian decree of 2026 created a cut-off date for regulated services. **Method:** compare cancellations and new sign-ups before and after, between services covered and not covered. **Threat:** the two groups were already different, and companies may have adapted before the date.
:::

::: aberto How do we calculate LTV when the cost of serving is artificial intelligence?
The 60% margin in this lesson is the same for everybody. If each request to a language model costs money, the most active customer may be the one who leaves least. The premise that heavy use signals health, built into many "customer health" scores, falls into doubt. In this search we did not find a study that tests it with cost data. The sum per customer is the subject of [aula:margemunit].
:::

## What would make this lesson change its mind
- A study with random assignment, in subscription software, showing that holding the highest-risk customers **is** the best choice. It would bring down the four-box table.
- Cohort data in which individual churn falls with time once the difference between people has been separated out. It would give strength back to the idea of loyalty.
- Evidence that a fixed LTV÷CAC ratio, such as 3, predicts survival better than the group's payback time.

## What to take with you
**The base has a ceiling.** Arrivals divided by churn. Before asking for more budget, work out how far you are from it.

**The group's money comes back after the individual's.** Twelve months for one who stays, eighteen for the group. Plan cash by the second.

**The rate comes with a range, a group and a reason.** Without the three, it serves for conversation and not for decisions.

**Ask about those who are not in the table.** Those who declined the offer, those who forgot to cancel, those who tried to leave and could not. The prettiest number on the sheet may be counting those people as a success.
